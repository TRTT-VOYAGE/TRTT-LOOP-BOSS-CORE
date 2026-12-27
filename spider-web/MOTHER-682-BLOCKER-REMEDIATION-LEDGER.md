# Mother PR #682 — Spider Web Blocker & Remediation Ledger

**Status:** NOT READY — MASTER PROMOTION BLOCKED  
**Control PR:** #682 (must remain OPEN / DRAFT / UNMERGED)  
**Golden Child:** #761 (must remain OPEN / DRAFT / UNMERGED)  
**Policy:** No new PRs, no merge, no deployment, no workflow dispatch, and no default-branch writes without separate explicit Owner authorization.

## 1. Verified baseline and limits

- Task Pool snapshot: 126 tasks = 37 DONE, 1 ACTIVE, 86 QUEUED, 2 BLOCKED, 0 WAITING_FOR_OWNER.
- DKLP-0006 is BLOCKED although its task record currently says `gate_status: PASS`; this is internally inconsistent and must be corrected only after checking the gate evidence.
- DKLP-0023 is BLOCKED pending Owner resolution of a visibility/confidentiality conflict.
- DKLP-0126 is ACTIVE. Its task-pool record still cites Golden Child head `d23fd51aa767dfcf28151281a6c720b000622db3`; live PR #761 has since advanced. Refresh the exact head and checks before updating any reference.
- Privacy record says 573 current refs were enumerated, but historical commit/tree/blob content audit is incomplete.
- Public inventory snapshot #695 records 436 public repositories: 104 non-fork targets + 332 fork candidates. It is a dated snapshot, not proof of a fresh all-436 current-state refresh or technical onboarding.
- #761 and #682 validation histories contain SKIPPED checks. SKIPPED is not PASS.
- The readiness-gate file exists on this branch. Its references and status must be reconciled against live PR heads before calling it current.

## 2. Blocker register

| ID | Area | Finding | Evidence/status | Required resolution |
|---|---|---|---|---|
| B-01 | GitHub governance | Main-branch protection / required-check enforcement was reported absent in the prior audit; re-query authoritative repository settings before changing anything. | RECHECK REQUIRED | Verify branch protection and rulesets; propose exact required checks/review policy; Owner approves settings changes. |
| B-02 | PR governance | Independent review/approval requirements are not yet evidenced as enforced. | NOT VERIFIED | Inspect rulesets, review settings and branch policy; distinguish a self-authored check from independent human approval. |
| B-03 | Automation | `gitops-repository-reconciliation.yml` has a weekly schedule, read-token requirement, and creates/updates a PR using create-pull-request. | WORKFLOW CONTENT VERIFIED | Disable or gate scheduled PR creation only after Owner approval; preserve read-only observation and proposal semantics. |
| B-04 | Automation | `daily-saas.yml` has a daily schedule and creates a work-queue Issue. | WORKFLOW CONTENT VERIFIED | Decide whether scheduled issue creation is allowed under the Human-wakes-machine rule; no dispatch now. |
| B-05 | Fleet side effects | `fleet-command-dispatcher.yml`, `sovereign-multi-repo-dispatcher.yml`, and `fleet-worker-receiver-rollout.yml` can dispatch events or open receiver PRs across repositories. | WORKFLOW CONTENT VERIFIED | Audit allowlists, credentials, recipient behavior, bounds, and approval gates. Keep dormant; do not dispatch. |
| B-06 | Write probe / promotion | `kings-trigger-app-write-probe.yml` can create a branch, audit file and PR; `godown-approved-resource-promotion.yml` can commit/push and open a PR. | WORKFLOW CONTENT VERIFIED | Review permissions, environment approvals, input validation and exact resource scope. Do not run. |
| B-07 | Event integrity | Event overlay governance approval and raw-line SHA-256 anchors for events 97–103 are unresolved. | BLOCKED / OWNER DECISION | Approve a canonical immutable-byte hashing scheme, anchor format and migration procedure before modifying event history. |
| B-08 | Event integrity | Event 27 has a sanitized tombstone and preserved chain anchor, but byte-level source integrity must be independently tested. | PARTIAL / NOT FULLY VERIFIED | Verify canonical original hash proof without re-exposing private values; add tamper tests. |
| B-09 | Event schema | Overlay purpose range text and actual covered event range appear inconsistent (97–101 vs 97–103). | RECONCILIATION REQUIRED | Compare source JSON, validator and overlay; correct documentation only after exact range proof. |
| B-10 | Privacy | 573 refs are inventoried, but historical commit/tree/blob scan is incomplete. | BLOCKED | Complete historical content scan, document coverage and remediation; no history rewrite without Owner approval. |
| B-11 | Privacy | Prior public exposure audit is incomplete. | BLOCKED | Reconcile all known findings against current and historical public surfaces; prove containment and residual risk. |
| B-12 | Inventory | 436-repository inventory is a 2026-12-24 snapshot; full current-state revalidation is pending. | SNAPSHOT VERIFIED; CURRENT STATE NOT VERIFIED | Refresh all pages and fields, deduplicate stable IDs, record omissions/errors and exact timestamp. |
| B-13 | Forks | 332 fork candidates lack complete content, provenance, licence and privacy audit. | BLOCKED | Audit source/parent, commits, copied content, licences and privacy before intake. |
| B-14 | Identity scope | Prior inventory used an organization-style query while the owner identity is a User account. | METHOD RECONCILIATION REQUIRED | Confirm API search scope covers all intended user-owned public repositories and pagination; document exclusions. |
| B-15 | Graph semantics | TheRules graph reports 104 nodes / 771 edges, with edges classified as portfolio references and nodes metadata-only. | NOT TECHNICAL ONBOARDING | Keep metadata graph separate from verified runtime/API/repository connectivity. |
| B-16 | Task Pool | DKLP-0006 is BLOCKED while `gate_status` says PASS. | DATA INCONSISTENCY | Reconcile gate evidence and set status fields consistently; do not mark PASS by assumption. |
| B-17 | Task Pool / PR | DKLP-0006 references TheRules PR #275 as OPEN, but current issue metadata says CLOSED. Closed does not prove merged. | STATE RECONCILIATION REQUIRED | Fetch PR merge state and exact-head checks; update task record from evidence. |
| B-18 | Task Pool / PR | DKLP-0126 and some documentation retain an outdated #761 head SHA. | STALE REFERENCE | Refresh live PR head, exact-head runs, files and checks; update all references consistently. |
| B-19 | Architecture | Canonical shard index, schema, range allocation, naming and materialization/read-back contract are not identified. | DKLP-0006 BLOCKED | Owner/governance defines contract before implementation; do not fabricate shards. |
| B-20 | Confidentiality | Visibility/confidentiality conflict remains unresolved. | DKLP-0023 BLOCKED | Obtain explicit Owner decision before inspecting or copying affected repository content. |
| B-21 | Appendix | Appendix Loop Rule requires a complete entry for every loop; active Appendix task still needs Owner review. | ACTIVE / REVIEW REQUIRED | Reconcile Appendix file, loop IDs, dates, PR links, files, exact checks and Owner decisions. |
| B-22 | Validation | Current exact-head checks include SKIPPED outcomes; some runs may be pending. | NOT 100% PASS | Require all mandatory checks to finish successfully; SKIPPED, QUEUED, RUNNING and CANCELLED are not PASS. |

## 3. Remediation sequence

1. **Governance first:** verify branch protection/rulesets and independent review requirements. Present proposed settings for Owner approval; do not alter settings without approval.
2. **Automation safety:** inventory all scheduled and manually dispatched workflows, permissions, secrets, recipient actions and side effects. Keep fleet dispatch, write probes, promotions and scheduled PR automation dormant until approved.
3. **Event integrity:** settle overlay governance, raw-line hashing, event-27 proof and validator tamper tests.
4. **Privacy:** complete historical refs/content audit and public exposure reconciliation; keep private identifiers out of public artifacts.
5. **Inventory and fork intake:** refresh all 436 records and complete the 332-fork provenance/licence/privacy review.
6. **Task/lineage reconciliation:** fix DKLP-0006 status contradiction, verify #275 merge state, refresh #761 head references and Appendix.
7. **Architecture:** resolve shard materialization contract and DKLP-0023 confidentiality decision.
8. **Final validation:** run mandatory checks on exact current heads, read back every changed file, and report PASS / FAIL / BLOCKED / NOT VERIFIED with direct evidence.

## 4. Acceptance criteria for “Spider Web Ready”

Readiness may be declared only when:
- governance protections and independent review policy are verified as enforced;
- no unapproved scheduled or manual automation can create PRs, dispatch fleet events, write branches or deploy;
- event integrity and privacy controls pass their documented tests;
- all 436 inventory records are freshly reconciled and fork audits are complete;
- all blocking task and architecture decisions are resolved;
- Appendix and PR lineage are complete and current;
- every mandatory exact-head check is SUCCESS, with no unresolved SKIPPED/QUEUED/RUNNING/CANCELLED gate;
- Owner has reviewed the evidence and explicitly approved the readiness declaration.

## 5. Execution boundary

This ledger is an audit and plan, not authorization to execute fleet operations. No new PRs are to be opened before the Owner explicitly asks. Keep #682 and #761 OPEN / DRAFT / UNMERGED. Do not merge, deploy, publish, dispatch workflows, alter repository settings, or rewrite history without separate explicit authorization.

**Current decision: NOT READY. Master promotion remains BLOCKED.**


## 6. Automation Safety deep inspection — 2026-12-27

This section records a second-pass read of the seven workflow files on the default branch and the corresponding worker paths. No workflow was dispatched and no settings were changed.

### Confirmed scheduled side effects
- `.github/workflows/gitops-repository-reconciliation.yml` is present on the default branch with a weekly schedule. It declares `contents: write` and `pull-requests: write`, observes repository metadata with a read credential, then uses `peter-evans/create-pull-request` with `GITHUB_TOKEN` to create/update a PR. This is scheduled PR creation, not strictly human-woken execution.
- `.github/workflows/daily-saas.yml` is present on the default branch with a daily schedule and `issues: write`; it creates or reuses a daily issue. This is a scheduled write to the issue tracker.
- Whether scheduled workflows are enabled in repository Actions settings was not exposed by the metadata endpoint; runtime enablement is NOT VERIFIED. Their default-branch workflow configuration is confirmed.

### Cross-repository dispatch and rollout
- `fleet-command-dispatcher.yml` and `sovereign-multi-repo-dispatcher.yml` are manually dispatched and actor-gated to the Owner login. They use `OS_AI_FLEET_TOKEN` and can send repository_dispatch events. HTTP 204 would only prove event acceptance, not recipient execution.
- The sovereign dispatcher defaults to `ALL_CORE_REPOS`; its public workflow allowlist includes a destination classified as private elsewhere in project records. This is a public/private boundary conflict. Do not dispatch until the public allowlist is corrected and the intended private lane is separately governed. The private destination identity is intentionally omitted from this public ledger.
- `fleet-worker-receiver-rollout.yml` is manually dispatched and actor-gated; it can open receiver-installation PRs across selected owned forks using `OS_AI_FLEET_TOKEN`. Its default is one repository, while batch and fleet-wide modes are also selectable.

### Confirmed workflow-to-script path mismatches
The workflow files are at repository root and run commands from the checkout root. The following root-level paths returned 404, while the corresponding worker source exists under `operations/scripts/`:
- `scripts/dispatch_owned_forks.py` — actual source found at `operations/scripts/dispatch_owned_forks.py`.
- `scripts/rollout_worker_receivers.py` — actual source found at `operations/scripts/rollout_worker_receivers.py`.
- `scripts/promote_godown_resource.py` and `scripts/record_godown_transfer.py` — actual source found under `operations/scripts/`.
The workflow commands currently reference the root-level paths/module names. Unless an additional root package or copy is supplied at runtime (not evidenced in the checked tree), these workflows are likely to fail before the intended worker executes. This is a source-path defect, not a successful safety gate.
- `kings-trigger-app-write-probe.yml` references `scripts/probe_github_app_write.mjs`; the root path returned 404 and no matching worker source was located in this pass. Its executable target remains NOT VERIFIED.
- The Godown workflow's root-level registry path also returned 404. A valid manifest path was not established in this pass.

### Additional write-surface findings
- `kings-trigger-app-write-probe.yml` requires the exact confirmation string and mints a GitHub App token scoped to one named repository with Contents and Pull Requests write. The token action is pinned to a full commit SHA. The workflow's worker path is unresolved, so the end-to-end probe is NOT VERIFIED.
- `godown-approved-resource-promotion.yml` has workflow-level `contents: write` and `pull-requests: write`, checkout persists credentials, and the job uses a protected environment. It creates a branch, commits, pushes and opens a PR.
- The Godown workflow interpolates the user-controlled `resource_id` directly into a shell command inside double quotes. Shell command substitution can still occur inside double quotes. This is a potential command-injection surface; no execution test was run. Pass the value through an environment variable and validate a strict numeric ID before use.
- Several third-party actions are referenced by version tags rather than immutable commit SHAs (for example checkout/setup and create-pull-request). Pinning to verified full SHAs is recommended as supply-chain hardening.

### Remediation decision
1. Keep all fleet dispatch, receiver rollout, write-probe and promotion workflows unexecuted.
2. Owner approval is required before changing schedules, disabling/enabling workflows, secrets, environment protection, repository permissions or workflow code.
3. Before any future execution, repair and test script/manifest paths; resolve the private-target allowlist conflict; harden the Godown input handling; verify token scopes and environment reviewers; pin third-party actions; then test only in a single approved canary.
4. Scheduled PR and Issue creation must receive an explicit Owner policy decision under the Human-wakes-machine rule.

**Automation Safety result: BLOCKED — configuration and execution-path defects remain. No runtime execution was attempted.**
