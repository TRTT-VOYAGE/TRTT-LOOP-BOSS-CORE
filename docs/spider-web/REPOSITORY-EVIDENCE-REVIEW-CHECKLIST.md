Parent-Loop: #741
Claimed-Loop: 006
Claimed-Files: 1

# Spider Web — Repository Evidence Review Checklist

**Purpose:** provide a repeatable, evidence-first review record for one repository leaf. This checklist is a documentation control; completing the form requires independent verification and linked evidence.

## 1. Repository identity

- [ ] Exact owner/repository name confirmed from the canonical GitHub repository page.
- [ ] Canonical repository URL recorded.
- [ ] Default branch confirmed from repository metadata and its branch page.
- [ ] Visibility recorded as public, private, or internal from GitHub metadata.
- [ ] Repository purpose and ownership/provenance source recorded.

| Field | Recorded value |
|---|---|
| Exact `OWNER/REPOSITORY` | `NOT VERIFIED` |
| Canonical URL | `NOT VERIFIED` |
| Default branch | `NOT VERIFIED` |
| Visibility | `NOT VERIFIED` |
| Repository owner / provenance | `NEEDS REVIEW` |
| Review status | `NOT RUN` |

## 2. Licence and provenance

- [ ] Licence presence/absence checked on the repository's default branch.
- [ ] Licence name and canonical licence-file URL recorded; do not infer a licence from a topic, README badge, or fork relationship.
- [ ] Original source repository and upstream relationship recorded where applicable.
- [ ] Copyright, attribution, notices, and third-party material reviewed.
- [ ] Reuse rights and redistribution constraints reviewed independently.
- [ ] Missing, ambiguous, or conflicting licence evidence marked `BLOCKED` or `NEEDS REVIEW`; do not copy or reuse material until resolved.

## 3. Access and governance — independently verified

- [ ] Required access was tested using an authorized account and least privilege.
- [ ] The access test's scope and result are recorded without exposing credentials or private data.
- [ ] Applicable repository governance instructions (for example, `AGENTS.md`, contribution rules, and security policy) were inspected.
- [ ] Required reviews, branch protections, rulesets, and Actions permissions were inspected where relevant.
- [ ] Governance claims are supported by direct repository or GitHub settings evidence, not by a README statement alone.

## 4. Evidence record

Every PASS or FAIL must have a direct evidence URL and a UTC verification timestamp. A link without a recorded review is not a PASS.

| Check | Status | Evidence URL | Verified at (UTC) | Reviewer / method |
|---|---|---|---|---|
| Identity and canonical URL | NOT RUN | — | — | — |
| Default branch | NOT RUN | — | — | — |
| Visibility | NOT RUN | — | — | — |
| Licence | NOT RUN | — | — | — |
| Provenance and attribution | NOT RUN | — | — | — |
| Access | NOT RUN | — | — | — |
| Governance and security controls | NOT RUN | — | — | — |

## 5. Status vocabulary

Use only these review states:

- `NOT RUN` — the check has not been performed.
- `PASS` — the named check ran and direct evidence was read back.
- `FAIL` — the named check ran and evidence shows it failed.
- `STALE` — previously valid evidence is no longer current.
- `BLOCKED` — a specific access, licence, policy, or dependency issue prevents verification.
- `NEEDS REVIEW` — evidence exists but requires human interpretation or a decision.

**Missing evidence is never PASS.** Do not promote a repository's overall status above its least-verified required control.

## 6. Portfolio connectivity boundary

**Recorded baseline: 438 repository leaves are NOT CONNECTED.** This is a declared portfolio boundary, not a live scan result or a claim that this checklist has tested all 438 repositories. A diagram, directory entry, hyperlink, fork listing, or repository mention does not establish technical connectivity.

For each repository, record a connection only after the specific relationship has been independently tested and its evidence URL, method, scope, and UTC timestamp have been read back. Do not infer runtime, API, shared-data, deployment, or automation integration from navigation links.

## 7. Review disposition

- Repository-level result: `NEEDS REVIEW`
- Unresolved risks / blockers: `NOT RUN`
- Owner decision required: `NEEDS REVIEW`
- Last reviewed (UTC): `NOT RUN`

## Scope and safety boundary

This document is a checklist only. It does not scan or connect repositories, test access, change permissions, alter workflows, create integrations, or change production/deployment settings. Do not place credentials, tokens, private repository names, or sensitive personal data in a public evidence record.
