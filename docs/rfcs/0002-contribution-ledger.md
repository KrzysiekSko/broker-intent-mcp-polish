# RFC-0002: Contribution Ledger v0.1

- Status: **Discussion Draft**
- Mode: **Reputational only**
- Date: **2026-08-10**
- Implementation: **Not authorized**
- Existing balances: **None**
- Economic conversion: **Prohibited in this RFC**
- Proposed public review deadline: **2026-09-06 23:59 Europe/Warsaw**

## 1. Summary

This RFC proposes an auditable, non-financial Contribution Ledger for recording
independently verified project work. It does not create tokens, compensation,
equity, employment rights, governance voting power or contributor balances.

The proposal exists to test whether a small team can document accepted work
consistently without confusing open workload, project titles or Git activity
with completed contributions.

## 2. Current formal state

> **Financial/Contribution Status:** Tokenization system: **NOT IMPLEMENTED**.
> No contributor, author or project-manager balances currently exist.
> `snapshot.csv` is used exclusively for workload tracking, not for reputation
> or payment purposes.

No entry may be created and no historical work may be scored while this RFC is
`Discussion Draft`.

## 3. Problem

As the project grows, contributors need a transparent answer to three separate
questions:

1. What work was accepted and what evidence proves it?
2. Who independently reviewed that work?
3. How can corrections be recorded without silently rewriting history?

Git commits, issue counts, job titles and triage workload do not answer these
questions. They can be noisy, automated, split artificially or unrelated to an
accepted outcome.

## 4. Goals

- Record accepted contributions with durable evidence.
- Apply the same event rules regardless of title or seniority.
- Require independent approval for every award.
- Support explicit reversals and corrections instead of destructive edits.
- Make conflicts of interest and provisional records visible.
- Keep reputational recognition separate from money, equity and access rights.
- Permit an independently reviewed one-time historical inventory after this
  RFC is accepted.

## 5. Non-goals

This RFC does not:

- issue blockchain, crypto or transferable tokens;
- promise salary, fees, equity, profit sharing or future conversion;
- rank a person's general worth or professional competence;
- assign GitHub permissions, project roles or voting rights automatically;
- reward issue ownership, open workload, raw commit counts or lines of code;
- authorize a production ledger implementation;
- determine tax, employment or securities-law treatment.

## 6. Terminology

- **Contribution Unit (CU)** — a proposed non-monetary recognition unit. A CU
  has no exchange value and does not exist before implementation is authorized.
- **Evidence item** — a durable reference to an accepted PR, commit, issue,
  ADR/RFC decision, review finding or signed artifact.
- **Beneficiary** — the person whose accepted work is being recorded.
- **Submitter** — the person proposing a ledger entry.
- **Approver** — an independent person accepting or rejecting the entry.
- **Provisional entry** — a historical claim awaiting independent approval; it
  contributes nothing to any displayed total.
- **Reversal** — a new entry correcting a prior entry without deleting it.
- **Genesis inventory** — the one-time inventory of eligible historical work;
  it is not an automatic award.

## 7. Governing principles

1. **Evidence before points.** No evidence means no entry.
2. **Four eyes.** The beneficiary, submitter and approver constraints must
   prevent self-approval.
3. **No title multiplier.** Architect, author, maintainer and manager titles do
   not multiply points.
4. **Outcome over activity.** Accepted results may qualify; attendance,
   ownership and activity volume do not.
5. **One outcome, one award.** Splitting work across commits or PRs must not
   create additional credit.
6. **Corrections are additive.** Errors are reversed, never silently edited.
7. **No economic expectation.** A CU cannot be sold, transferred, redeemed or
   promised as future compensation.
8. **No automatic authority.** CU totals cannot grant access, merge rights,
   project hierarchy or governance votes.

## 8. Proposed contribution event matrix

The values below are a discussion proposal. They must be frozen before any
Genesis assessment and cannot be tuned after seeing contributor totals.

| Class | Proposed CU | Eligible accepted outcome | Ineligible shortcut |
|---|---:|---|---|
| C3 — critical impact | 8 | accepted threat model, critical security remediation, release-blocking CI/CD control, accepted architecture/RFC with material project impact | title of architect, issue marked critical without delivery |
| C2 — standard impact | 3 | merged feature, accepted technical research, substantive documentation, validated test suite | raw PR creation, generated boilerplate, LOC count |
| C1 — maintenance | 1 | accepted focused fix, dependency maintenance, typo or small refactor with evidence | automated formatting without an accepted task |
| R2 — critical review | 3 | independently verified finding that prevents a security, compliance or data-integrity defect | general objection without a reproducible finding |
| R1 — substantive review | 1 | actionable finding accepted and resolved before merge | `LGTM`, mechanical approval or self-review |
| M1 — project coordination | 1 | independently accepted milestone closure, decision log or release coordination artifact | meeting attendance, project-manager title or routine merge click |

### 8.1 No role multipliers

Roles describe the kind of evidence a person may produce; they do not change
the value of the same outcome. In particular:

- an author/architect may receive credit for an accepted RFC, not for ownership
  of the idea or repository;
- a maintainer may receive credit for a substantive review or independently
  evidenced release outcome, not for clicking merge;
- a contributor may receive credit for an accepted artifact;
- a reviewer may receive credit for an actionable, independently verified
  finding;
- a project manager may receive credit for an accepted coordination artifact,
  not for holding the role.

### 8.2 Anti-splitting rule

Closely related commits, PRs or documents that implement one accepted outcome
form one evidence bundle. The approver must record the bundle boundary and
reject artificial splitting.

## 9. Four-eyes approval and conflicts of interest

An entry is valid only when:

- `beneficiary != approver`;
- `submitter != approver`;
- the approver did not author the underlying contribution;
- the approver records an evidence-based rationale;
- the approver declares relevant conflicts of interest;
- approval occurs after the referenced outcome is accepted or merged.

The author of a PR must not approve points for its reviewer. A second
independent maintainer or reviewer must approve both code and review entries.
Where no independent approver exists, the entry remains `PROVISIONAL` and does
not contribute to totals.

## 10. Evidence requirements

Each proposed entry must reference at least one durable item:

- merged pull request URL and merge commit hash;
- closed issue URL linked to the delivered outcome;
- accepted RFC/ADR and its decision record;
- signed release, compliance or security artifact with checksum;
- review comment containing the actionable finding and its resolution.

Raw branch commits, unverifiable chat statements, job descriptions, issue
assignment and triage suggestions are insufficient evidence.

## 11. Genesis inventory

Historical recognition is permitted only after this RFC is `Accepted` and a
ledger implementation is separately authorized.

The process must:

1. define the cutoff timestamp and repository scope before scoring;
2. export the complete candidate evidence inventory;
3. apply the frozen event matrix without role multipliers;
4. mark every founder, author and manager claim as `PROVISIONAL` until an
   independent approver verifies it;
5. publish rejected and accepted evidence identifiers with reasons;
6. provide a fixed appeal window;
7. freeze the final inventory with a checksum and signed release tag.

The project author cannot approve their own Genesis entries. If no independent
approver is available, the Genesis inventory must remain unscored.

## 12. Proposed ledger record

JSON Lines is preferred over CSV for the normative ledger because each record
can carry structured evidence and hash links. CSV may be generated as a
read-only report.

Required fields:

```json
{
  "ledger_version": "0.1",
  "entry_id": "uuid",
  "entry_type": "AWARD|REVERSAL",
  "status": "PROVISIONAL|APPROVED|REJECTED",
  "beneficiary_github_id": 0,
  "beneficiary_handle_at_event": "example",
  "event_code": "C1|C2|C3|R1|R2|M1",
  "contribution_units": 0,
  "evidence": ["https://github.com/owner/repo/pull/1"],
  "rationale": "Evidence-based decision",
  "submitted_by_github_id": 0,
  "approved_by_github_id": 0,
  "approved_at": "RFC3339 timestamp",
  "reverses_entry_id": null,
  "previous_entry_hash": "sha256",
  "entry_hash": "sha256"
}
```

The GitHub numeric ID is the stable identity key. The handle is preserved for
readability and historical context.

## 13. Append-only controls

A protected branch alone does not guarantee immutability. A future
implementation must require:

- branch protection and blocked force-push/deletion;
- pull-request-only changes;
- CODEOWNERS review by governance maintainers;
- at least one independent approving reviewer, and two for Genesis;
- signed commits or signed release tags;
- sequential hash chaining and verification in CI;
- uniqueness checks for `entry_id` and evidence bundles;
- corrections through `REVERSAL` records only;
- published checksums for released ledger snapshots;
- least-privilege, read-only public reporting.

Administrators can still alter Git history. The documentation must say
`tamper-evident` rather than `immutable` unless an external anchoring mechanism
is independently validated.

## 14. Threat model

The design must address:

- self-approval and founder privilege;
- collusion between beneficiary and approver;
- Sybil identities and account renames;
- spam, PR splitting and inflated severity;
- duplicate awards across multiple evidence links;
- compromised approver accounts;
- deleted or force-pushed evidence;
- retroactive changes to the scoring matrix;
- privacy leakage and unnecessary personal data;
- misleading presentation as money, compensation or ownership;
- automated use of CU totals to grant authority.

## 15. Privacy and retention

- Store only the minimum identity data needed for audit: GitHub numeric ID and
  handle at the time of the event.
- Do not store addresses, tax identifiers, payment data or private employment
  information in the public ledger.
- Define a documented correction process for identity mistakes.
- Preserve approved evidence required for audit while respecting applicable
  privacy law and repository retention policy.
- Obtain separate advice before publishing personal information beyond public
  GitHub activity.

## 16. Legal and financial boundary

Contribution Units under this proposal:

- have no monetary value;
- are non-transferable and non-redeemable;
- do not represent shares, securities, debt or project ownership;
- do not constitute salary, fees or deferred compensation;
- create no promise of future payment or conversion;
- do not replace employment, B2B, IP-assignment or tax agreements.

Any economic program requires a new RFC, written legal and tax analysis,
explicit contracts and a new opt-in decision. Historical CU must not be
converted automatically or advertised as convertible.

## 17. Reporting rules

Any dashboard displaying Contribution Ledger data must:

- show whether the ledger is `PROVISIONAL` or `ACTIVE`;
- separate approved from provisional entries;
- link totals to their evidence and approval records;
- state that CU is non-financial and non-transferable;
- never combine `snapshot.csv` workload scores with Contribution Units;
- never label workload, suggested ownership or open issues as reputation.

## 18. Implementation gate

Implementation remains prohibited until all conditions are met:

1. this RFC receives `Accepted` status after public review;
2. the event matrix and anti-splitting rules are frozen;
3. an independent approver exists;
4. a conflicts-of-interest policy is approved;
5. privacy and compliance review is documented;
6. branch protections and hash-verification design are reviewed;
7. Genesis scope and appeal process are preregistered;
8. a separate implementation PR is explicitly authorized.

Dates are targets, not authorization. Missing a gate postpones the ledger.

## 19. Proposed schedule

| Milestone | Target | Gate |
|---|---|---|
| Publish Discussion Draft | by 2026-08-20 | no implementation |
| Compliance/privacy review | by 2026-08-30 | written opinion required |
| RFC decision | no earlier than 2026-09-06 | `Accepted`, `Revised` or `Rejected` |
| Genesis inventory | unscheduled | only after acceptance and independent reviewer availability |

## 20. Decision outcomes

- **Accepted** — the reputational model is approved for a separately
  authorized implementation.
- **Revised** — material issues require a new revision and another review.
- **Rejected** — the expected value does not justify the governance, privacy or
  manipulation risk.

Acceptance of this RFC does not authorize economic tokenization.

## 21. Questions for public review

1. Are C1/C2/C3 and R1/R2/M1 sufficiently objective to apply consistently?
2. Which outcomes are still vulnerable to double counting or role privilege?
3. Is one independent approver sufficient outside Genesis?
4. What evidence should qualify for project coordination work?
5. Should public reporting omit CU totals until the team has at least two
   independent maintainers?
6. Which privacy or employment-law risks remain even in reputational mode?
7. Is a ledger necessary, or would an evidence-only contribution register be
   safer and sufficient?

## 22. Proposed decision

Publish this document for discussion only. Do not create balances, score
historical work, deploy a ledger or promise economic conversion during the
review period.
