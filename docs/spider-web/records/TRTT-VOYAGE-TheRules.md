# Loop009 — First Leaf Selection & Evidence Record

> **Loop:** L009  
> **Parent PR:** #745 (merged)  
> **Selected first leaf:** `TRTT-VOYAGE/TheRules`  
> **Selection status:** FIRST EVIDENCE-BACKED PICK — not a claim of exhaustive ranking across private or fork candidates.  
> **L009 connection status at completion:** **NOT CONNECTED**

## 1. Decision

Select **TRTT-VOYAGE/TheRules** as the first repository-specific evidence-record candidate in the canonical 104 public non-fork target lane.

This is the strongest *currently evidenced* first pick from the material inspected: its public inventory identity is confirmed; it has an existing repository-spoke manifest in its default branch; the manifest names the control-plane repository and records repository-search discovery; and its README clearly defines its governance purpose and technical boundary. This is a readiness-for-documentation decision only. It is not proof of a Spider Web connection, runtime edge, integration, or operational control.

**Comparison boundary:** the source inventory records 438 owner-affiliation repositories as 436 public identities plus 2 private repositories whose identities are intentionally omitted. The public set is split into 104 canonical non-fork targets and 332 public fork candidates. This Loop009 selection uses the 104-target lane. The private identities were not inspected, and this record does not claim a complete comparative audit of all 438 repositories or all 332 forks.

## 2. Repository identity

| Evidence item | Verified finding | Direct evidence | Verification timestamp (UTC) | Status |
|---|---|---|---|---|
| Canonical inventory membership | `TRTT-VOYAGE/TheRules`, repository ID `1487013965`, classified `PUBLIC_NON_FORK_TARGET`; public, not archived, default branch `main`. | https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/blob/main/spider-web/inventory/public-owner-inventory-2026-12-24.json | 2026-12-26T22:08:55.045Z | PASS |
| GitHub repository metadata | Full name and owner match; public, non-fork, not archived; default branch `main`; repository is not disabled. | https://api.github.com/repos/TRTT-VOYAGE/TheRules | 2026-12-26T22:08:55.045Z | PASS |
| Default branch | `main` resolves to `7a66058ba82e9adc7a7ce6a8625ec81b3703c319`. | https://api.github.com/repos/TRTT-VOYAGE/TheRules/branches/main | 2026-12-26T22:08:55.045Z | PASS |
| Published licence | A repository LICENSE file exists and states a custom TRTT VOYAGE free-use, attribution and original-materials-preservation licence. It is not represented as MIT/OSI-approved. Third-party materials retain their own terms. | https://github.com/TRTT-VOYAGE/TheRules/blob/main/LICENSE | 2026-12-26T22:08:55.045Z | PASS |
| Repository purpose | README identifies TheRules as the canonical TRTT Voyage governance/architecture repository and describes its public documentation role. | https://github.com/TRTT-VOYAGE/TheRules/blob/main/README.md | 2026-12-26T22:08:55.045Z | PASS |

## 3. Why this is the first pick

1. **Correct target class:** the dated owner inventory explicitly classifies this repository as one of the 104 public non-fork targets, rather than a fork candidate.
2. **Existing node declaration:** `.github/TRTT-SPIDER-WEB-NODE.yml` is present on `main`, names `TRTT-VOYAGE/TheRules`, identifies its role as `repository-spoke`, and names `TRTT-LOOP-BOSS-DISCOVERY` as the control-plane reference.
3. **Discovery evidence already declared:** the manifest records `REPOSITORY_SEARCH_VERIFIED` and references fleet registry PR #603. PR #603 is merged in `TRTT-LOOP-BOSS-DISCOVERY`; its body describes the 104-public-repository inventory and explicitly says discovery is not technical integration.
4. **Purpose and boundary are documented:** the README states the repository's governance purpose and explicitly distinguishes public documentation/navigation references from runtime, API, shared-data or deployment dependencies.
5. **Evidence gaps are visible rather than hidden:** the manifest itself says `technical_edge_status: NOT_RUNTIME_TESTED`, `workflow_status: PENDING`, and `integration_status: NOT_YET_MERGED_OR_RUNTIME_TESTED`. That makes it a suitable first evidence-record candidate because the unknowns can be recorded honestly.

These points justify prioritizing TheRules for a first *documentation-only evidence record*. They do not prove that no other leaf has equally strong evidence; the remaining target repositories have not been exhaustively scored in this Loop.

## 4. Spider Web node evidence

| Evidence item | Verified finding | Direct evidence | Verification timestamp (UTC) | Status |
|---|---|---|---|---|
| Node manifest presence | The manifest exists on the default branch and identifies the repository as a spoke. | https://github.com/TRTT-VOYAGE/TheRules/blob/main/.github/TRTT-SPIDER-WEB-NODE.yml | 2026-12-26T22:08:55.045Z | PASS |
| Control-plane reference | Manifest names `https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY`. This is a declared reference, not a tested connection. | https://github.com/TRTT-VOYAGE/TheRules/blob/main/.github/TRTT-SPIDER-WEB-NODE.yml | 2026-12-26T22:08:55.045Z | PASS |
| Discovery declaration | Manifest says `REPOSITORY_SEARCH_VERIFIED`; registry PR #603 is merged. This supports repository discovery only. | https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/pull/603 | 2026-12-26T22:08:55.045Z | PASS |
| Manifest lifecycle field | The manifest currently still says `PROPOSED_IN_THIS_PULL_REQUEST` even though the file is readable from `main`. This internal lifecycle field needs reconciliation; it is not silently upgraded here. | https://github.com/TRTT-VOYAGE/TheRules/blob/main/.github/TRTT-SPIDER-WEB-NODE.yml | 2026-12-26T22:08:55.045Z | NEEDS REVIEW |
| Technical edge | Manifest explicitly says `NOT_RUNTIME_TESTED`; no runtime test was performed by Loop009. | https://github.com/TRTT-VOYAGE/TheRules/blob/main/.github/TRTT-SPIDER-WEB-NODE.yml | 2026-12-26T22:08:55.045Z | NOT RUN |
| Workflow/integration | Manifest reports workflow `PENDING` and integration `NOT_YET_MERGED_OR_RUNTIME_TESTED`. No workflow or integration test was run by Loop009. | https://github.com/TRTT-VOYAGE/TheRules/blob/main/.github/TRTT-SPIDER-WEB-NODE.yml | 2026-12-26T22:08:55.045Z | NEEDS REVIEW |

## 5. L009 connection and safety boundary

- **L009 connection status: NOT CONNECTED.**
- The manifest, registry reference, repository listing and README were discovery/documentation evidence only.
- No repository was connected, linked through credentials, integrated, scanned, permission-tested, or runtime-activated in L009.
- No branch protection, workflow, secret, permission, deployment, release or production setting was changed.
- No private repository identity or metadata is included.
- The 438-repository NOT CONNECTED boundary was unchanged at L009 completion. This record was not a live scan of those repositories.

## 6. Status vocabulary

Use only: `NOT RUN`, `PASS`, `FAIL`, `STALE`, `BLOCKED`, `NEEDS REVIEW`, and (for the bounded L010 management-plane scope only) `CONNECTED`.

Missing evidence is never PASS. A completed evidence record is not a runtime integration. A public repository listing is not proof of user access or runtime integration.

## 7. Loop009 completion boundary

- One new evidence record only.
- Documentation only; no target-repository write.
- No connection or integration action.
- Draft PR only; do not mark Ready and do not merge.

---

# Loop010 — TheRules GitHub management-plane connection proof

> **Loop:** L010  
> **Parent PR:** #746 (merged)  
> **Leaf:** `TRTT-VOYAGE/TheRules`  
> **Connection status:** **CONNECTED — GITHUB MANAGEMENT-PLANE ACCESS ONLY**  
> **Verification date:** 2026-12-26  
> **Verification timestamp (UTC):** 2026-12-26T22:14:40Z

## 8. Connection proof

The active GitHub connection successfully read the canonical repository metadata for `TRTT-VOYAGE/TheRules`. The response matched repository ID `1487013965`, owner `TRTT-VOYAGE`, public visibility, non-fork status, and default branch `main`.

The same authenticated GitHub API response exposed the repository permission object:

- `admin: true`
- `maintain: true`
- `push: true`
- `pull: true`

**Direct proof:** https://api.github.com/repos/TRTT-VOYAGE/TheRules

This establishes a live GitHub management-plane/API access path to this specific repository from the connected GitHub integration at the timestamp above. It is the basis for the bounded `CONNECTED` status in this Loop. It is not merely the existence of a public URL or a discovery-manifest reference.

## 9. Connection scope and limits

- `CONNECTED` means the active GitHub integration successfully read this repository's metadata and GitHub returned the listed repository permissions.
- This Loop did not exchange repository credentials, create deploy keys, change collaborators, alter permissions, install or modify webhooks, or change branch protection.
- The existing node manifest explicitly sets `no_credential_exchange: true` and `no_runtime_activation: true`; those constraints are preserved.
- The manifest still reports `technical_edge_status: NOT_RUNTIME_TESTED`, `workflow_status: PENDING`, and `integration_status: NOT_YET_MERGED_OR_RUNTIME_TESTED`. These remain unverified and are **not** upgraded by this management-plane proof.
- No write was made to `TRTT-VOYAGE/TheRules`; this Loop changes only this control-plane evidence record.
- This is one leaf-level connection proof only. It does not claim the other 437 inventory entries are connected, and it does not claim any fleet-wide runtime integration.

## 10. L010 completion boundary

- Exactly one file changed: this existing evidence record.
- Parent is merged PR #746.
- TheRules is marked `CONNECTED` only in the explicitly bounded GitHub management-plane/API sense above.
- Runtime edge, workflow, and integration remain NOT RUN / PENDING as declared by the leaf manifest.
- Draft first; Ready only after zero FAIL; merge only after all five required gates are PASS.
- L011 is not created or started by L010.
