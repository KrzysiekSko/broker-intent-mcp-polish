# Triage priority and workload table

This document is the normative MVP policy used by `triage.py` and
`snapshot_generator.py`.

> **Financial/Contribution Status:** Tokenization system: **NOT IMPLEMENTED**.
> No contributor, author or project-manager balances currently exist.
> `snapshot.csv` is used exclusively for workload tracking, not for reputation
> or payment purposes.

## Priority labels

Matching is case-insensitive and exact after normalization.

| Priority | Accepted labels | Open-work weight |
|---|---|---:|
| P0 | `p0`, `priority:p0`, `critical`, `security`, `blocker`, `sev:0`, `sev0` | 100 |
| P1 | `p1`, `priority:p1`, `bug`, `regression`, `high`, `sev:1`, `sev1` | 40 |
| P2 | `p2`, `priority:p2`, `enhancement`, `perf`, `performance`, `important`, `sev:2`, `sev2` | 15 |
| P3 | no recognized priority label | 5 |

If labels from multiple rows match, the most severe priority wins.

## Owner proposal

Order of evidence:

1. existing GitHub assignee — confidence `HIGH`;
2. last matching CODEOWNERS rule for a file mentioned in the issue body —
   confidence `MEDIUM`;
3. no evidence — empty suggestion, `needs_review=true` and `UNASSIGNED` in the
   aggregate snapshot.

Recent commit authors are intentionally not used as fallback owners.

## Snapshot badges

| Badge | Condition |
|---|---|
| `P0_ATTENTION` | owner has at least one open P0 |
| `P1_ATTENTION` | no P0 and at least one open P1 |
| `OWNER_REVIEW` | no P0/P1 and at least one row requires manual owner review |
| `BACKLOG` | remaining open P2/P3 workload |

`open_score` is the sum of open-work weights. It is a queue-sorting aid only.
It must not be interpreted as reputation, remuneration, token allocation or
proof that a person completed any work.

## Human gate

Automation is read-only. A maintainer remains responsible for confirming the
priority, owner and any subsequent GitHub assignment.
