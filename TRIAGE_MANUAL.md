# Triage Workflow - Manual Execution Guide

This guide explains how to manually trigger the triage workflow and interpret its output.

## Manual Trigger (workflow_dispatch)

### Via GitHub Web UI

1. Navigate to your repository: https://github.com/KrzysiekSko/broker-intent-mcp-polish
2. Click **Actions** tab
3. Select **Issue Triage** workflow from the left panel
4. Click **Run workflow** button
5. Confirm trigger by clicking **Run workflow** in the dropdown

### Via GitHub CLI

```bash
gh workflow run triage-workflow.yml --repo KrzysiekSko/broker-intent-mcp-polish
```

Or from repository root:
```bash
gh workflow run triage-workflow.yml
```

## What to Expect

### Execution Time
- Typical runtime: **30-60 seconds**
- Status: watch the workflow run in real-time on Actions tab

### Output Artifact

After successful completion, a `triage-output.csv` artifact will be generated containing:

```
issue_number,title,priority,suggested_owner,url
1,Critical security bug,P0,security-team,https://github.com/.../issues/1
2,Fix failing tests,P1,john-dev,https://github.com/.../issues/2
3,Update documentation,P2,docs-owner,https://github.com/.../issues/3
```

## Retrieving the Artifact

### Via GitHub Web UI

1. Open the completed workflow run in Actions tab
2. Scroll down to **Artifacts** section
3. Click **triage-output** to download `triage-output.csv`

### Via GitHub CLI

```bash
gh run download <RUN_ID> -n triage-output
```

To find the latest run:
```bash
gh run list --workflow=triage-workflow.yml --limit=1
```

## Using Triage Output

### Direct CSV Usage

The CSV can be imported into:
- Excel/Google Sheets for sorting/filtering by priority
- GitHub Issues API for bulk assignment
- Custom dashboards for team velocity tracking

### With Snapshot Generator

To generate contributor reputation snapshots from triage output:

```bash
python scripts/snapshot_generator.py \
  --triage triage-output.csv \
  --out snapshot.csv
```

Output `snapshot.csv`:
```
user,score,badge
security-team,150,Contributor Bronze
john-dev,40,
docs-owner,7,
```

## Troubleshooting

### Workflow Fails with "Failed to fetch issues"

**Cause:** GitHub API rate limiting or token issues

**Solution:**
1. Check if repository is public (needs full GITHUB_TOKEN for private repos)
2. Wait 1 hour for rate limit reset
3. Provide a Personal Access Token (PAT):
   - In repo Settings → Secrets → New repository secret
   - Name: `TRIAGE_GITHUB_TOKEN`
   - Value: PAT with `repo` and `workflow` scopes
   - Edit `triage-workflow.yml` line 28: replace `${{ secrets.GITHUB_TOKEN }}` with `${{ secrets.TRIAGE_GITHUB_TOKEN }}`

### No Issues Found (Empty CSV)

**Possible causes:**
- Repository has no open issues
- All issues are filtered as PRs (workflow filters PRs automatically)
- Token doesn't have read access

**Action:** Check manually:
```bash
gh issue list --state open
```

### Permissions Error

**Cause:** Token lacks necessary scopes

**Solution:**
- Use a PAT with `repo` (full control) or at minimum `issues:read` + `contents:read`
- For scheduled runs, ensure token has sufficient permissions
- Test locally first:
  ```bash
  GITHUB_TOKEN=your-token python scripts/triage.py owner/repo
  ```

## Scheduling vs Manual

### Automated Schedule (Daily)

The workflow runs automatically every day at **03:00 UTC** (configurable in `.github/workflows/triage-workflow.yml` line 6):

```yaml
schedule:
  - cron: '0 3 * * *'  # Adjust as needed
```

To disable schedule, remove the `schedule:` block and keep only `workflow_dispatch`.

### Manual Trigger Only

Edit `.github/workflows/triage-workflow.yml` and remove the `schedule` section:

```yaml
on:
  workflow_dispatch: {}
  # schedule:  # <- Comment out or delete
  #   - cron: '0 3 * * *'
```

## Next Steps

1. **First run:** Manually trigger workflow and inspect CSV
2. **Refine scoring:** Adjust `PRIORITY_LABELS` in `scripts/triage.py` if needed
3. **Customize:** Update CODEOWNERS file to tune owner suggestions
4. **Automate:** Set up scheduled runs or integrate with other workflows
5. **Integrate:** Pass CSV to `snapshot_generator.py` for reputation snapshots

## Questions?

For issues or enhancements, refer to:
- Main documentation: `README-triage.md`
- Scoring reference: `scoring_table.md`
- Python script source: `scripts/triage.py`
