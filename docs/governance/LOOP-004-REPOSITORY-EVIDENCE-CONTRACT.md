Parent-Loop: #731
Claimed-Loop: 004
Claimed-Files: 1

# Loop 004 — Repository Identity and Connectivity Evidence Contract

## Purpose

Turn the Spider Web's visual repository model into an auditable evidence process. The master SVG represents 438 repository leaves, but artwork is not proof that those repositories are connected, reachable, correctly identified, or governed.

This document defines the minimum evidence required before any repository is described as connected.

## Scope

- Define a consistent inventory record for each repository.
- Separate repository identity, access/reachability, governance, and automation evidence.
- Require dated evidence and an explicit verification result.
- Make missing, stale, ambiguous, or inaccessible evidence visible instead of treating it as success.

This is a documentation-only planning contract. It does not connect repositories, change permissions, run workflows across repositories, or claim that any repository has passed verification.

## Required inventory fields

Each repository record should contain:

| Field | Requirement |
|---|---|
| Repository full name | Exact `OWNER/REPOSITORY` identifier |
| Repository URL | Canonical GitHub URL |
| Cohort | Assigned Hub/Team identifier, or `UNASSIGNED` |
| Default branch | Read from GitHub; never inferred |
| Visibility | Public, private, or internal as reported by GitHub |
| Access check | PASS, FAIL, or NOT RUN, with timestamp |
| Identity check | PASS, FAIL, or NOT RUN, with evidence |
| Governance check | PASS, FAIL, or NOT RUN, with evidence |
| Automation check | PASS, FAIL, or NOT RUN, with workflow/run reference |
| Last verified | UTC timestamp |
| Evidence references | Stable URLs or commit/run identifiers |
| Owner disposition | ACCEPTED, NEEDS REVIEW, or BLOCKED |

## Evidence rules

1. A repository counts as **identified** only when its exact GitHub full name and canonical URL are verified.
2. A repository counts as **reachable** only when an authorized read check succeeds and its timestamp is recorded.
3. A repository counts as **governed** only when the required governance evidence is present and reviewed.
4. A repository counts as **automation-verified** only when the relevant workflow run is linked and completed successfully.
5. Missing, skipped, pending, stale, or inaccessible evidence is never PASS.
6. A visual leaf, repository count, name in a list, or successful check in a different repository is not connectivity proof.
7. Do not expose credentials, tokens, private URLs, or sensitive repository metadata in public evidence.

## Status model

- **PASS** — the exact check ran and its evidence is available.
- **FAIL** — the exact check ran and failed.
- **NOT RUN** — no check was executed.
- **STALE** — evidence exists but is outside the Owner-approved freshness window.
- **BLOCKED** — verification cannot proceed safely or access is unavailable.

No aggregate percentage or green status may hide a FAIL, NOT RUN, STALE, or BLOCKED repository.

## Acceptance criteria for this loop

- [ ] The inventory schema above is reviewed by the Human Owner.
- [ ] Cohort assignment is backed by an explicit repository-to-Hub/Team mapping.
- [ ] Every claimed PASS has a direct evidence reference and UTC timestamp.
- [ ] Unverified repositories remain visibly unverified.
- [ ] No repository permission, branch protection, workflow, or production setting is changed by this documentation PR.

## Next implementation boundary

Any later automation that reads repository inventories or checks multiple repositories must be proposed separately, with its exact repository scope, permissions, rate-limit behavior, failure handling, and evidence-retention policy stated before implementation.

**Owner authority:** The Human Owner decides cohort assignments, access policy, freshness windows, and when a repository may be called connected.
