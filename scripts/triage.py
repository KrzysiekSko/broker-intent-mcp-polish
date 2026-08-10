"""Generate a deterministic, read-only triage report for GitHub issues.

The script never modifies issues or assignments. It reads issue labels,
existing assignees and CODEOWNERS, then writes a CSV for human review.
Authentication is accepted only through the GITHUB_TOKEN environment variable.
"""

from __future__ import annotations

import argparse
import base64
import csv
import fnmatch
import json
import os
import re
import sys
from pathlib import PurePosixPath
from typing import Iterable
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


GITHUB_API = "https://api.github.com"
GITHUB_API_VERSION = "2022-11-28"
OWNER_REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
FILE_PATH_RE = re.compile(r"(?<![\w/])([\w@+.,() -]+(?:/[\w@+.,() -]+)+\.[A-Za-z0-9]+)")

PRIORITY_LABELS = {
    "P0": {"p0", "priority:p0", "critical", "security", "blocker", "sev:0", "sev0"},
    "P1": {"p1", "priority:p1", "bug", "regression", "high", "sev:1", "sev1"},
    "P2": {"p2", "priority:p2", "enhancement", "perf", "performance", "important", "sev:2", "sev2"},
}

CSV_FIELDS = [
    "issue_number",
    "title",
    "priority",
    "suggested_owner",
    "owner_source",
    "owner_confidence",
    "needs_review",
    "labels",
    "updated_at",
    "url",
]


def get_headers(token: str | None = None) -> dict[str, str]:
    token = token or os.environ.get("GITHUB_TOKEN")
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": GITHUB_API_VERSION,
        "User-Agent": "broker-intent-triage/1.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def github_get_json(
    url: str,
    token: str | None = None,
    *,
    not_found_ok: bool = False,
) -> tuple[object | None, object | None]:
    request = Request(url, headers=get_headers(token))
    try:
        with urlopen(request, timeout=30) as response:
            return json.load(response), response.headers
    except HTTPError as error:
        if not_found_ok and error.code == 404:
            return None, None
        raise RuntimeError(f"GitHub API returned HTTP {error.code} for {url}") from error
    except URLError as error:
        raise RuntimeError(f"GitHub API is unavailable for {url}: {error.reason}") from error


def fetch_issues(
    owner: str,
    repo: str,
    token: str | None = None,
    *,
    state: str = "open",
    per_page: int = 100,
    max_pages: int = 10,
) -> list[dict]:
    issues: list[dict] = []
    for page in range(1, max_pages + 1):
        query = urlencode({"state": state, "per_page": per_page, "page": page})
        url = f"{GITHUB_API}/repos/{owner}/{repo}/issues?{query}"
        raw_items, _ = github_get_json(url, token)
        if not isinstance(raw_items, list):
            raise RuntimeError("GitHub issues response is not a list")
        if not raw_items:
            break

        issues.extend(item for item in raw_items if "pull_request" not in item)

        # Use the unfiltered API page length. A page containing pull requests
        # must not terminate pagination early.
        if len(raw_items) < per_page:
            break
    return issues


def fetch_codeowners(owner: str, repo: str, token: str | None = None) -> list[tuple[str, list[str]]]:
    for path in (".github/CODEOWNERS", "docs/CODEOWNERS", "CODEOWNERS"):
        encoded_path = quote(path, safe="/")
        url = f"{GITHUB_API}/repos/{owner}/{repo}/contents/{encoded_path}"
        payload, _ = github_get_json(url, token, not_found_ok=True)
        if not isinstance(payload, dict):
            continue
        if payload.get("encoding") != "base64" or not payload.get("content"):
            continue
        content = base64.b64decode(payload["content"]).decode("utf-8", errors="strict")
        return parse_codeowners(content)
    return []


def parse_codeowners(content: str) -> list[tuple[str, list[str]]]:
    rules: list[tuple[str, list[str]]] = []
    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = re.split(r"\s+", line)
        if len(parts) < 2:
            continue
        owners = [part.lstrip("@") for part in parts[1:] if part.startswith("@")]
        if owners:
            rules.append((parts[0], owners))
    return rules


def codeowners_pattern_matches(path: str, pattern: str) -> bool:
    normalized_path = path.strip().lstrip("/").replace("\\", "/")
    normalized_pattern = pattern.strip().lstrip("/")
    if not normalized_path or not normalized_pattern or normalized_pattern.startswith("!"):
        return False
    if normalized_pattern in {"*", "**"}:
        return True
    if normalized_pattern.endswith("/"):
        return normalized_path.startswith(normalized_pattern)
    if "/" not in normalized_pattern:
        return fnmatch.fnmatchcase(PurePosixPath(normalized_path).name, normalized_pattern)
    return PurePosixPath(normalized_path).match(normalized_pattern)


def file_candidates(issue_body: str) -> list[str]:
    candidates = []
    for match in FILE_PATH_RE.finditer(issue_body or ""):
        candidate = match.group(1).strip(" `\"'.,:;()")
        if candidate and candidate not in candidates:
            candidates.append(candidate)
    return candidates


def suggest_owner_from_codeowners(
    rules: Iterable[tuple[str, list[str]]],
    issue_body: str,
) -> str | None:
    suggested = None
    for path in file_candidates(issue_body):
        matched_for_path = None
        for pattern, owners in rules:
            if owners and codeowners_pattern_matches(path, pattern):
                # CODEOWNERS applies the last matching rule.
                matched_for_path = owners[0]
        if matched_for_path:
            suggested = matched_for_path
            break
    return suggested


def normalize_labels(labels: Iterable[object]) -> list[str]:
    normalized = []
    for label in labels:
        name = label.get("name", "") if isinstance(label, dict) else str(label)
        name = name.strip().lower()
        if name:
            normalized.append(name)
    return sorted(set(normalized))


def determine_priority(labels: Iterable[object]) -> str:
    names = set(normalize_labels(labels))
    for priority in ("P0", "P1", "P2"):
        if names & PRIORITY_LABELS[priority]:
            return priority
    return "P3"


def owner_suggestion(issue: dict, codeowners: list[tuple[str, list[str]]]) -> tuple[str, str, str]:
    assignees = issue.get("assignees") or []
    for assignee in assignees:
        login = assignee.get("login") if isinstance(assignee, dict) else None
        if login:
            return login, "existing_assignee", "HIGH"

    suggested = suggest_owner_from_codeowners(codeowners, issue.get("body") or "")
    if suggested:
        return suggested, "codeowners_heuristic", "MEDIUM"
    return "", "unresolved", "NONE"


def safe_csv_text(value: object) -> str:
    text = "" if value is None else str(value)
    if text.startswith(("=", "+", "-", "@")):
        return "'" + text
    return text


def build_rows(issues: Iterable[dict], codeowners: list[tuple[str, list[str]]]) -> list[dict[str, str]]:
    rows = []
    for issue in issues:
        owner, owner_source, confidence = owner_suggestion(issue, codeowners)
        labels = normalize_labels(issue.get("labels") or [])
        rows.append(
            {
                "issue_number": str(issue["number"]),
                "title": safe_csv_text(issue.get("title")),
                "priority": determine_priority(issue.get("labels") or []),
                "suggested_owner": owner,
                "owner_source": owner_source,
                "owner_confidence": confidence,
                "needs_review": "false" if confidence == "HIGH" else "true",
                "labels": safe_csv_text(";".join(labels)),
                "updated_at": safe_csv_text(issue.get("updated_at")),
                "url": safe_csv_text(issue.get("html_url")),
            }
        )
    priority_rank = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
    return sorted(rows, key=lambda row: (priority_rank[row["priority"]], int(row["issue_number"])))


def write_csv(rows: Iterable[dict[str, str]], output_path: str) -> None:
    if output_path == "-":
        stream = sys.stdout
        close_stream = False
    else:
        stream = open(output_path, "w", newline="", encoding="utf-8")
        close_stream = True
    try:
        writer = csv.DictWriter(stream, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    finally:
        if close_stream:
            stream.close()


def triage(owner_repo: str, output_path: str, token: str | None = None) -> int:
    if not OWNER_REPO_RE.fullmatch(owner_repo):
        raise ValueError("repo must use the owner/repo format")
    owner, repo = owner_repo.split("/", 1)
    issues = fetch_issues(owner, repo, token=token)
    codeowners = fetch_codeowners(owner, repo, token=token)
    rows = build_rows(issues, codeowners)
    write_csv(rows, output_path)
    return len(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", help="GitHub repository in owner/repo form")
    parser.add_argument("--output", default="-", help="CSV path, or - for stdout")
    args = parser.parse_args()
    count = triage(args.repo, args.output, token=os.environ.get("GITHUB_TOKEN"))
    if args.output != "-":
        print(f"Triage saved to {args.output}. Open issues: {count}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        raise SystemExit(1) from error
