"""
Snapshot generator for tokenization pipeline (MVP).

Usage:
  python snapshot_generator.py --triage triage-output.csv --out snapshot.csv

Inputs:
 - triage-output.csv: CSV with columns [issue_number,title,priority,suggested_owner,url]
 - Optional: contributions.csv (detailed contributions with actor, type)

Output:
 - snapshot.csv: username,score,badge

Behavior:
 - Map priority -> base score (from scoring_table.md)
 - Attribute base score to suggested_owner (if present)
 - Apply simple bonuses for review/triage if contributions file provided
 - Compute badge thresholds
"""
import csv
import argparse
from collections import defaultdict

PRIORITY_BASE = {
    'P0': 100,
    'P1': 40,
    'P2': 15,
    'P3': 5,
}

BADGES = [
    (1500, 'Contributor Gold'),
    (500, 'Contributor Silver'),
    (100, 'Contributor Bronze'),
]


def load_triage(path):
    rows = []
    with open(path, newline='', encoding='utf-8') as f:
        r = csv.DictReader(f)
        for row in r:
            rows.append(row)
    return rows


def load_contributions(path):
    # optional CSV: actor,type,weight
    contribs = []
    with open(path, newline='', encoding='utf-8') as f:
        r = csv.DictReader(f)
        for row in r:
            contribs.append(row)
    return contribs


def badge_for(score):
    for thresh, name in BADGES:
        if score >= thresh:
            return name
    return ''


def generate_snapshot(triage_rows, contributions=None):
    scores = defaultdict(float)
    # Attribute triage rows
    for r in triage_rows:
        pr = (r.get('priority') or '').strip().upper()
        owner = (r.get('suggested_owner') or '').strip()
        if not owner:
            continue
        base = PRIORITY_BASE.get(pr, 0)
        # detect keywords in title/body for security
        title = r.get('title') or ''
        bonus = 1.0
        if 'security' in title.lower() or 'vulner' in title.lower():
            bonus = 1.5
        scores[owner] += base * bonus

    # Apply contributions if provided
    if contributions:
        for c in contributions:
            actor = c.get('actor') or c.get('user') or ''
            ctype = (c.get('type') or '').lower()
            try:
                weight = float(c.get('weight', 0))
            except:
                weight = 0
            if actor:
                scores[actor] += weight

    # finalize
    out = []
    for user, score in sorted(scores.items(), key=lambda x: -x[1]):
        badge = badge_for(score)
        out.append({'user': user, 'score': int(score), 'badge': badge})
    return out


def save_snapshot(out_rows, path):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['user','score','badge'])
        w.writeheader()
        for r in out_rows:
            w.writerow(r)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--triage', required=True, help='triage-output.csv')
    p.add_argument('--contribs', help='optional contributions CSV')
    p.add_argument('--out', required=True, help='snapshot.csv')
    args = p.parse_args()

    triage_rows = load_triage(args.triage)
    contributions = None
    if args.contribs:
        contributions = load_contributions(args.contribs)
    snapshot = generate_snapshot(triage_rows, contributions)
    save_snapshot(snapshot, args.out)
    print(f'Snapshot saved to {args.out}. Users: {len(snapshot)}')