Triage scripts (session files)

Files:
 - triage.py : Fetches open issues from a repo and suggests priority + owner using CODEOWNERS and recent committers.

Usage:
 - Export GITHUB_TOKEN or pass --token
 - Run: python triage.py owner/repo > triage-output.csv

Notes and next steps:
 - For private repos or higher rate limits provide a token.
 - Enhance heuristics: use issue reactions, comment activity, CI status, labels mapping, and GraphQL for faster queries.
 - To auto-assign owners, integrate with GitHub Actions or a triage bot that uses this script's output.
