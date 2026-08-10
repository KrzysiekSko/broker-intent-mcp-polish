"""
Simple GitHub issue triage script.

Usage:
  set GITHUB_TOKEN environment variable (recommended) or pass --token
  python triage.py owner/repo

Outputs CSV to stdout with columns: issue_number,title,priority,suggested_owner,url

Heuristics:
 - P0: label contains critical, security, production, blocker
 - P1: label contains bug, regression, high
 - P2: label contains enhancement, perf, important
 - P3: otherwise

Owner suggestion order:
 - CODEOWNERS match for files mentioned in issue (if any)
 - CODEOWNERS default (root wildcard)
 - Most recent commit author(s)

Note: This script uses only the REST API and requires GITHUB_TOKEN for private repos or higher rate limits.
"""

import os
import sys
import re
import csv
import argparse
import requests
from urllib.parse import quote_plus

GITHUB_API = "https://api.github.com"

PRIORITY_LABELS = {
    'p0': ['critical', 'security', 'production', 'blocker', 'sev:0', 'sev0'],
    'p1': ['bug', 'regression', 'high', 'sev:1', 'sev1'],
    'p2': ['enhancement', 'perf', 'performance', 'important', 'sev:2', 'sev2'],
}


def get_headers(token=None):
    headers = {'Accept': 'application/vnd.github.v3+json'}
    if not token:
        token = os.environ.get('GITHUB_TOKEN')
    if token:
        headers['Authorization'] = f'token {token}'
    return headers


def fetch_issues(owner, repo, token=None, state='open', per_page=100, max_pages=5):
    headers = get_headers(token)
    issues = []
    for page in range(1, max_pages+1):
        url = f"{GITHUB_API}/repos/{owner}/{repo}/issues?state={state}&per_page={per_page}&page={page}"
        r = requests.get(url, headers=headers)
        if r.status_code != 200:
            raise SystemExit(f"Failed to fetch issues: {r.status_code} {r.text}")
        page_items = r.json()
        if not page_items:
            break
        # Filter out PRs
        page_items = [i for i in page_items if 'pull_request' not in i]
        issues.extend(page_items)
        if len(page_items) < per_page:
            break
    return issues


def fetch_codeowners(owner, repo, token=None):
    headers = get_headers(token)
    paths = [".github/CODEOWNERS", "docs/CODEOWNERS", "CODEOWNERS"]
    for p in paths:
        url = f"{GITHUB_API}/repos/{owner}/{repo}/contents/{quote_plus(p)}"
        r = requests.get(url, headers=headers)
        if r.status_code == 200:
            j = r.json()
            if j.get('encoding') == 'base64':
                import base64
                content = base64.b64decode(j['content']).decode('utf-8', errors='ignore')
                return parse_codeowners(content)
        # continue if not found
    return []


def parse_codeowners(content):
    owners = []  # list of (pattern, [owners])
    for line in content.splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = re.split(r'\s+', line)
        pattern = parts[0]
        owners_list = [p.lstrip('@') for p in parts[1:]]
        owners.append((pattern, owners_list))
    return owners


def suggest_owner_from_codeowners(owners_list, issue_body):
    # Try to find file paths in issue body and match patterns simply by substring
    # Fallback to first owner of root wildcard or pattern '*'
    files = re.findall(r"[\w\-./]+\.[a-zA-Z0-9]+", issue_body or "")
    for f in files:
        for pattern, owners in owners_list:
            if pattern == '*' or pattern == '/*' or pattern == '/' or pattern == '':
                return owners[0] if owners else None
            # simple suffix match
            pat = pattern.lstrip('/')
            if f.endswith(pat) or pat in f:
                return owners[0] if owners else None
    # root fallback
    for pattern, owners in owners_list:
        if pattern == '*' or pattern == '/' or pattern == '/*':
            return owners[0] if owners else None
    # otherwise first owner in file
    if owners_list:
        return owners_list[0][1][0] if owners_list[0][1] else None
    return None


def recent_commit_authors(owner, repo, token=None, per_page=30):
    headers = get_headers(token)
    url = f"{GITHUB_API}/repos/{owner}/{repo}/commits?per_page={per_page}"
    r = requests.get(url, headers=headers)
    if r.status_code != 200:
        return []
    auths = []
    for c in r.json():
        author = c.get('author')
        if author and author.get('login'):
            auths.append(author['login'])
    # dedupe preserving order
    seen = set()
    res = []
    for a in auths:
        if a not in seen:
            seen.add(a)
            res.append(a)
    return res


def determine_priority(labels):
    label_names = [l['name'].lower() for l in labels]
    for p, keywords in PRIORITY_LABELS.items():
        for k in keywords:
            for ln in label_names:
                if k in ln:
                    return p.upper()
    # Heuristic: many comments -> higher
    return 'P3'


def triage(owner_repo, token=None, max_issues=500):
    owner, repo = owner_repo.split('/')
    issues = fetch_issues(owner, repo, token=token)
    codeowners = fetch_codeowners(owner, repo, token=token)
    recent_auths = recent_commit_authors(owner, repo, token=token)

    writer = csv.writer(sys.stdout)
    writer.writerow(['issue_number', 'title', 'priority', 'suggested_owner', 'url'])
    count = 0
    for i in issues:
        if count >= max_issues:
            break
        num = i['number']
        title = i['title']
        body = i.get('body') or ''
        labels = i.get('labels', [])
        url = i.get('html_url')
        priority = determine_priority(labels)
        owner = None
        if codeowners:
            owner = suggest_owner_from_codeowners(codeowners, body)
        if not owner and recent_auths:
            owner = recent_auths[0]
        writer.writerow([num, title, priority, owner or '', url])
        count += 1


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('repo', help='owner/repo')
    p.add_argument('--token', help='GitHub token (optional)')
    args = p.parse_args()
    token = args.token or os.environ.get('GITHUB_TOKEN')
    try:
        triage(args.repo, token=token)
    except Exception as e:
        print('Error:', e, file=sys.stderr)
        sys.exit(1)
