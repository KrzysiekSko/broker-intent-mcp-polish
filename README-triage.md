# Issue Triage Automation

Read-only automation for generating a deterministic review queue from GitHub
Issues. It does not add labels, assign users or modify issues.

## Files

- `scripts/triage.py` — reads open issues, maps labels to P0–P3 and proposes an
  owner only from an existing assignee or a matching CODEOWNERS rule;
- `scripts/snapshot_generator.py` — aggregates open workload by proposed owner;
- `scoring_table.md` — normative priority and workload rules;
- `.github/workflows/triage-workflow.yml` — scheduled/manual GitHub Action;
- `tools/triage-output-sample.csv` — synthetic format example;
- `tests/` — dependency-free unit tests.

Python 3.11 or newer is sufficient. The scripts use only the standard library.

## Local use

For a public repository, the token is optional. For authenticated API limits,
provide it through the environment; never pass or commit a token in a file.

```powershell
$env:GITHUB_TOKEN = "<token>"
python scripts/triage.py KrzysiekSko/broker-intent-mcp-polish --output triage-output.csv
python scripts/snapshot_generator.py --triage triage-output.csv --out snapshot.csv
```

Run tests:

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```

## GitHub Actions

`Issue Triage` runs daily at 03:00 UTC and supports `workflow_dispatch`. It
uses the built-in read-only `github.token`; no custom secret is required. The
`triage-output` artifact contains:

- `triage-output.csv` — issue-level decisions and review flags;
- `snapshot.csv` — workload grouped by proposed owner.

An empty CSV containing only headers is a valid result when the repository has
no open issues.

## Decision boundaries

> **Financial/Contribution Status:** Tokenization system: **NOT IMPLEMENTED**.
> No contributor, author or project-manager balances currently exist.
> `snapshot.csv` is used exclusively for workload tracking, not for reputation
> or payment purposes.

- A suggestion is not an assignment. Rows other than `existing_assignee` must
  be confirmed by a maintainer.
- Missing ownership is emitted as `UNASSIGNED`; it is never guessed from recent
  commit activity.
- The snapshot score measures current open workload. It is not contributor
  reputation, compensation, a token allocation or evidence of completed work.
- CODEOWNERS matching is deliberately conservative and marked as medium
  confidence.
- Issue-controlled text is neutralized against spreadsheet formula injection.
