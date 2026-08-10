"""Convert a triage CSV into an auditable open-workload snapshot.

The score is a prioritization aid, not contributor reputation, compensation,
token allocation or proof of completed work. Suggested owners are proposals
until a maintainer confirms them in GitHub.
"""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from typing import Iterable


PRIORITY_WEIGHT = {"P0": 100, "P1": 40, "P2": 15, "P3": 5}
REQUIRED_COLUMNS = {"issue_number", "title", "priority", "suggested_owner", "url"}
OUTPUT_FIELDS = [
    "owner",
    "open_score",
    "badge",
    "p0",
    "p1",
    "p2",
    "p3",
    "issue_count",
    "manual_review_count",
]


def load_triage(path: str) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        columns = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - columns
        if missing:
            raise ValueError(f"triage CSV is missing columns: {', '.join(sorted(missing))}")
        return list(reader)


def badge_for(counts: dict[str, int], manual_review_count: int) -> str:
    if counts["P0"]:
        return "P0_ATTENTION"
    if counts["P1"]:
        return "P1_ATTENTION"
    if manual_review_count:
        return "OWNER_REVIEW"
    return "BACKLOG"


def generate_snapshot(triage_rows: Iterable[dict[str, str]]) -> list[dict[str, object]]:
    owners: dict[str, dict[str, object]] = defaultdict(
        lambda: {
            "open_score": 0,
            "counts": {priority: 0 for priority in PRIORITY_WEIGHT},
            "issue_count": 0,
            "manual_review_count": 0,
        }
    )
    seen_issue_numbers: set[str] = set()

    for row in triage_rows:
        issue_number = (row.get("issue_number") or "").strip()
        if not issue_number:
            raise ValueError("triage row has no issue_number")
        if issue_number in seen_issue_numbers:
            raise ValueError(f"duplicate issue_number in triage CSV: {issue_number}")
        seen_issue_numbers.add(issue_number)

        priority = (row.get("priority") or "").strip().upper()
        if priority not in PRIORITY_WEIGHT:
            raise ValueError(f"unsupported priority for issue {issue_number}: {priority!r}")

        owner = (row.get("suggested_owner") or "").strip() or "UNASSIGNED"
        state = owners[owner]
        state["open_score"] = int(state["open_score"]) + PRIORITY_WEIGHT[priority]
        state["counts"][priority] += 1
        state["issue_count"] = int(state["issue_count"]) + 1
        if (row.get("needs_review") or "true").strip().lower() != "false":
            state["manual_review_count"] = int(state["manual_review_count"]) + 1

    snapshot = []
    for owner, state in owners.items():
        counts = state["counts"]
        manual_review_count = int(state["manual_review_count"])
        snapshot.append(
            {
                "owner": owner,
                "open_score": int(state["open_score"]),
                "badge": badge_for(counts, manual_review_count),
                "p0": counts["P0"],
                "p1": counts["P1"],
                "p2": counts["P2"],
                "p3": counts["P3"],
                "issue_count": int(state["issue_count"]),
                "manual_review_count": manual_review_count,
            }
        )

    badge_rank = {"P0_ATTENTION": 0, "P1_ATTENTION": 1, "OWNER_REVIEW": 2, "BACKLOG": 3}
    return sorted(snapshot, key=lambda row: (badge_rank[row["badge"]], -row["open_score"], row["owner"].lower()))


def save_snapshot(rows: Iterable[dict[str, object]], path: str) -> None:
    with open(path, "w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--triage", required=True, help="Path to triage-output.csv")
    parser.add_argument("--out", required=True, help="Path to snapshot.csv")
    args = parser.parse_args()

    snapshot = generate_snapshot(load_triage(args.triage))
    save_snapshot(snapshot, args.out)
    print(f"Snapshot saved to {args.out}. Rows: {len(snapshot)}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as error:
        print(f"Error: {error}")
        raise SystemExit(1) from error
