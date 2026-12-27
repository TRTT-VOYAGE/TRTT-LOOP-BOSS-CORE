# Spider Web Loop — Consolidated Operating Rulebook

**Control record:** [CORE Owner Merge Queue PR #708](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/708)  
**Human Owner / final decision:** Abu Taher  
**AI collaborator:** DIAMOND KING  
**Status:** DRAFT — operating instructions consolidated for review; not a claim of live fleet automation.  
**Canonical architecture location:** `docs/architecture/JAL-BRIDGE-LOOP.md` (source proposal: PR #713).  
**Queue snapshot:** `spider-web-index/OWNER-MERGE-QUEUE-2026-12-25.md` (345 entries captured 2026-12-25; historical snapshot, not a live queue).

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.

## 0. What this rulebook consolidates

This document brings the operating rules from four existing Draft PRs into one navigable control record inside #708:

| Source PR | Source purpose | Source file / exact source head |
|---|---|---|
| [#713](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/713) | JAL-Bridge Loop architecture placed in CORE docs | `docs/architecture/JAL-BRIDGE-LOOP.md` · `71d3e13641880b7d9f6515a230f2804225b09965` |
| [#712](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/712) | JAL-Bridge governance, connection contract, recovery and stop rules | `factory-supply/architecture/jal-bridge-loop.md` · `0bb42549fab1efe61c2ab4c6fbd4b74ed1cf4cc7` |
| [#711](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/711) | Factory Supply Lane, Green/Red boundaries, provenance and iteration log | `factory-supply/README.md` · `4c65da2d984c557ac68ffa88d92737146508e307` |
| [#710](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/710) | Persistent Loop checkpoint and five-part work record | `spider-web/loop-checkpoint-protocol.md` · `1f908f8b53fe17ee49be4c9640a7cfbfb3332b9e` |

**Consolidation decision:** #713 is the canonical architecture document location in CORE. #712 remains the source/provenance record for the governance-and-recovery draft; its architecture overlaps #713 and is not treated as a second competing canonical architecture. #711 and #710 supply the lane and checkpoint procedures. This #708 rulebook summarizes their rules and links back to each source; it does not silently merge or close any source PR.

All four source PRs were read as Draft, open and unmerged when this consolidation was prepared. Their separate PR histories remain intact. This file is a consolidation proposal in #708, not proof that any source PR has been merged into `main`.

## 1. Authority and non-negotiable boundaries

1. **Abu Taher is the human Owner and final decision-maker.** DIAMOND KING is an AI collaborator and may act only within the currently authorized scope.
2. **Merge authority for this workstream stays with the Owner.** The assistant may prepare and validate Draft PRs but must not approve or merge them. No merge is performed by this rulebook.
3. **THE RULES** at https://github.com/TRTT-VOYAGE/TheRules is the canonical governance source. CORE coordinates; it does not outrank or rewrite THE RULES.
4. Every repository remains the source of truth for its own code, data, issues, releases, licence, maintainers and runtime.
5. A URL, backlink, diagram, workflow definition or graph edge is not proof of permission, live integration, synchronization, dispatch, failover or runtime operation.
6. No empty, duplicate, artificial, quota-driven or count-only PRs. One repository and one coherent bounded task per implementation PR.
7. Preserve upstream owner identity, licence, copyright notices, attribution, provenance and history. Unclear rights mean `BLOCKED — RIGHTS REVIEW`.
8. Keep secrets, credentials, private data and confidential material out of public PRs and logs. Red Zone work stops and waits for the Owner.

## 2. JAL-Bridge: ten layers and their operating meaning

The bridge-to-loop design is a governance and routing model:

1. **Giant Bridge — THE RULES:** canonical authority, security, privacy, licensing and scope.
2. **Three Mother Bridges — #682, #703 and Open Source Mother #17:** protected historical/governance anchors. Respect their protected state; this rulebook grants no authority to merge or close them.
3. **Medium Bridge — #708:** queue inventory, freshness checks, exclusions, evidence and candidate routing. #708 is not an automatic merge engine.
4. **Small Bridges — repository Child PRs:** one repository, one coherent task, one reviewable diff.
5. **Ghat — Owner Decision Gate:** explicit human decision; unresolved or reserved actions remain WAITING FOR OWNER.
6. **Road — normal GitHub PR path:** required reviews, checks, branch protections and repository-specific rules; never bypass.
7. **Vehicle — proposed code/artifact:** the actual diff and tests, not a design promise.
8. **House — repository:** independent source of truth and maintainer authority.
9. **Stairs — internal layers:** modules, packages, tests, workflows, documentation and dependencies.
10. **Spider Web — verified repository relationships:** provenance, status, freshness, failure signals and evidence backlinks.

The governing distinctions remain:

- **REDUNDANCY ≠ AUTHORITY**
- **SUPPORT ≠ COMMAND**
- **LINK ≠ LIVE INTEGRATION**

## 3. Factory Supply Lane: what may proceed and what must stop

### Green Zone — bounded preparation

Within existing repository access and task scope, the assistant may prepare drafts, research, blueprints, architecture, design alternatives, checklists, test fixtures and safe non-destructive tests. It may record mistakes, verified causes, fixes and learning. It must keep source references and attribution.

Green Zone permission does not authorize publication, release, deployment, paid services, external account changes, destructive actions or changes to another repository's source of truth.

### Red Zone — WAITING FOR OWNER

Stop the affected item and ask the Owner before any merge/permanence decision, licence or copyright change, attribution/name removal, private/confidential data handling, publication, release, deployment, external commitment or reuse with unclear rights. Do not continue that item by changing scope silently.

## 4. Repository connection contract — THE RULES backlink

For each eligible repository that adopts the architecture, keep a repository-local reference (recommended `docs/governance/THE-RULES-LINK.md`, or an existing equivalent) recording:

- canonical THE RULES URL and the exact relevant policy file(s);
- immutable THE RULES commit SHA;
- repository owner/name, visibility and default branch;
- UTC verification timestamp and verifier/workflow;
- applicable policy areas and local maintainer route;
- evidence URL and one of `PASS`, `FAIL`, `NOT TESTED`, `NOT VERIFIED`, `BLOCKED`.

### Connection verification steps

1. Confirm exact repository identity, visibility, default branch, eligibility and exclusions.
2. Fetch THE RULES and the applicable policy from GitHub; do not treat a typed URL as verification.
3. Record the resolved immutable commit SHA and commit-pinned evidence link.
4. Identify which authority, privacy, licence/provenance, security and PR rules apply.
5. Read back the local backlink and confirm the same source SHA and timestamp.
6. Refresh before policy-sensitive changes and before gated actions; mark stale references stale.
7. Record repository, path, SHA, UTC time, result and evidence in the PR/checkpoint.

A connection is `PASS` only after all applicable steps have actually been completed and read back. A missing, stale or inaccessible source is not PASS.

## 5. Persistent work record — mandatory five-part checkpoint

Every bounded work PR maintains these sections:

### Problem
Observed problem, impact, scope and evidence.

### Attempt
Actions, files, commands or workflows tried, with the result of each attempt.

### Error
Exact failure evidence; separate confirmed root cause from hypothesis. If unknown, write `ROOT CAUSE: NOT VERIFIED`.

### Fix
The scoped correction, rationale and validation. Unrun checks remain `NOT TESTED`.

### Next
One next action, responsible owner/dependency, current PR stage, blocker and acceptance evidence.

Each checkpoint also records branch, exact head SHA, changed paths, completed actions, check states, blocker, recovery point and UTC timestamp. Target roughly five-minute checkpoints during active work and always checkpoint before handoff or stopping. This is a work cadence, **not** a guaranteed timer or background process. Never backdate a checkpoint.

### Resume procedure

Before continuing after interruption:
1. Re-read the current PR and its latest checkpoint.
2. Re-fetch the branch head and exact SHA.
3. Inspect the current diff and changed paths.
4. Read current reviews and checks.
5. Confirm authorization and dependencies remain valid.
6. Continue only from the verified state; do not infer success from chat history.

## 6. The actual Spider Web Loop — execution sequence

This is the required sequence for each work cycle. A stage advances only when its evidence exists.

| Stage | Action | Required evidence / exit condition |
|---|---|---|
| 1 — FIRST-STEP GATE | Read CORE README and applicable THE RULES; identify task, repository, owner, scope, permissions, exclusions, privacy, rights and acceptance criteria. | README/policy source and immutable SHA; repository identity; explicit eligibility decision. Any uncertainty = HOLD/BLOCKED. |
| 2 — RECONCILE | Inspect the live open-PR inventory and the relevant existing ledger before creating work. Search for same repository, task, files and intended outcome. | Current PR number/state/head/base, duplicate comparison, prior work links and timestamp. Never rely on the 2026-12-25 345-entry snapshot as current state. |
| 3 — BRIDGE / ROUTE | Map the task through THE RULES → protected Mother anchors → #708 queue → repository Child PR → Owner gate → normal GitHub checks. | Named source/parent relationship, task boundary, repository owner and dependencies. |
| 4 — ELIGIBILITY | Verify licence, provenance, repository visibility, permissions, source ownership and relevant policy. | `PASS` only with fetched and read-back evidence; otherwise `BLOCKED` or `WAITING FOR OWNER`. |
| 5 — FACTORY PREP | Prepare one useful, bounded Green Zone change; preserve upstream identity and existing work. | Real diff or reviewable proposal, exact paths, acceptance criteria, no duplicate/empty work. |
| 6 — DRAFT PR | Open or update one Draft PR for the one bounded task. Do not target upstream or another repository without separate authorization. | PR URL, base/head branch, exact head SHA, changed-file list and five-part log. |
| 7 — CHECKPOINT | Append Problem / Attempt / Error / Fix / Next and the recovery point. | UTC checkpoint, branch/SHA, changed paths, actual actions and explicit blockers. |
| 8 — VERIFY | Read back exact diff, reviews, required checks, conflicts, licence/scope and security/privacy constraints. Run only authorized checks. | Per-check PASS/FAIL/NOT TESTED; exact run links; no self-approval or bypass. |
| 9 — GHAT / OWNER | Present the evidence and recommendation. Stop at Owner decision for merge, permanence or Red Zone action. | Recorded Owner decision. No implied approval from silence or previous PR approval. |
| 10 — MERGE READ-BACK | Only the human Owner merges. After the Owner's merge, read back the PR state and default-branch commit/content. | GitHub merged state, merge commit SHA, timestamp and default-branch read-back. Until then: OPEN/DRAFT, not live. |
| 11 — LOOP RETURN | Refresh the live queue, preserve history, update the task/evidence ledger, then choose the next distinct eligible task and restart at Stage 1. | Fresh inventory, prior task status and new First-Step Gate evidence. No automatic child count or quota. |

### Required status vocabulary

Use only evidence-backed states:

- Work: `DRAFT`, `IN_PROGRESS`, `WAITING FOR OWNER`, `BLOCKED`, `DONE`.
- Verification: `PASS`, `FAIL`, `NOT TESTED`, `NOT VERIFIED`.
- Connection: `PASS`, `FAIL`, `NOT TESTED`, `NOT VERIFIED`, `BLOCKED`.

Do not convert a PR being open, a workflow existing, a diagram being present or an isolated check passing into a claim of live fleet operation.

## 7. Recovery and stop protocol

Use this sequence:

`DETECT → CLASSIFY → CONTAIN → RECORD → SUPPORT → VERIFY → RESUME OR HOLD`

- **Detect:** identify the failed link, dependency, check or authority condition.
- **Classify:** affected repository/task, severity and whether cause is confirmed.
- **Contain:** pause the affected task; prevent unsafe merge, publication or propagation.
- **Record:** append the five-part log, checkpoint and exact SHA.
- **Support:** repository maintainer owns repository-local repair; CORE coordinates evidence; Owner decides reserved actions.
- **Verify:** re-fetch source/head and rerun affected authorized checks.
- **Resume or HOLD:** resume only after gates pass; otherwise preserve the blocker.

Stop the affected task if policy or authorization is unclear; repository is excluded/private/externally governed; rights/privacy/security issue is unresolved; head/diff cannot be verified; required review/check fails or is missing; the same material failure repeats three times without a verified new diagnosis; scope drifts; or a dependency is stale with no tested authorized fallback.

A stop is scoped to the affected item. Independent eligible Green Zone work may continue. No false green status, no invented root cause, no hidden failure and no unverified failover claim.

## 8. Queue #708 operating policy

- #708 is the **inventory and routing ledger**, not a merge bot or blanket authorization.
- The 345 entries are a dated snapshot from 2026-12-25. Each candidate must be refreshed from GitHub before action.
- Audit each candidate individually: repository identity/access, current state, draft status, diff, reviews, required checks, mergeability/conflicts, licence/provenance, scope and Owner decision.
- Prepare only eligible candidates in batches of at most 10, and fewer when fewer pass. Never pad with blocked or unreviewed entries.
- Preserve permanent Mother exclusions #682, #703 and Open Source Mother #17. Exclude #708 from its own source queue.
- After every Owner-completed batch, refresh GitHub state before preparing the next.
- This rulebook does not approve any of the 345 entries and does not authorize the assistant to merge.

## 9. Truth boundary and live-start acceptance

The following remain `NOT TESTED` / `NOT VERIFIED` until separately implemented, authorized, exercised and read back:

- repository-wide adoption of THE RULES backlinks;
- live cross-repository graph synchronization or status propagation;
- automatic PR dispatch, queue consumption, retries or recovery;
- shared authentication, cross-repository permissions or command authority;
- tested failover, backup restoration or uninterrupted operation;
- always-on/background agents, deployment, production runtime or live service integration.

A live start is not proven by this rulebook. To prove a first real cycle, complete Stages 1–11 for one eligible repository/task and attach GitHub evidence for each stage, including the Owner's merge and default-branch read-back. Until then the system state is **DOCUMENTED / READY FOR CONTROLLED PILOT**, not LIVE.

## 10. Consolidation work record

- **Problem:** Four Draft PRs held connected architecture, governance/recovery, Factory Supply and checkpoint rules in separate locations.
- **Attempt:** Read the CORE README first; fetched the four source PRs and their exact source files; checked current PR state and #708 branch.
- **Error / limitation:** The source PRs remain separate Open/Draft proposals. Their CI/diagram/runtime evidence is not transferred by copying their text. The 345-entry queue is historical and must be refreshed.
- **Fix:** Consolidate their non-conflicting rules here, make #713 the canonical CORE architecture location, keep #712 as provenance/supporting governance source, and define one operational sequence with explicit evidence gates.
- **Next:** Run exact-head checks on this updated #708 Draft; inspect the resulting diff and checks; Owner reviews the consolidated record and decides separately what to merge or retain.
- **Authority:** No merge, approval, publication, deployment or cross-repository rollout is performed by this consolidation.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.**
