# Design-First CORE LOOP — Operating Contract

**Document ID:** `TRTT-CORE-DESIGN-FIRST-LOOP-001`  
**Owner / final authority:** ABU TAHER  
**Coordinator:** LOOP BOSS / CORE  
**Execution partner:** DIAMOND KING  
**Bounded executor:** TRTT LOOP  
**Status:** Proposed operating clarification; effective only after Owner review and merge.

> **BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## 1. Purpose

This contract aligns the six-hub navigation map with the canonical Spider Web + GUP architecture and the CORE LOOP. The six-hub map is one navigation layer inside the larger design; it does not replace the Giant Bridge, Mother Bridges, Queue, GUP gates, TRTT LOOP execution, Owner decision gate, or verified return path.

This document is a design clarification, not proof of deployed automation, runtime connectivity, live cross-repository transport, or production readiness.

## 2. Authority and source precedence

1. **ABU TAHER is the human Owner and final authority.** The Owner controls scope, authorization, review, merge, and production decisions.
2. **TheRules is the canonical constitution and policy source.** CORE coordinates; it does not outrank or rewrite TheRules.
3. **Mother PR #682 is the permanent CORE control record** and must remain OPEN / DRAFT / UNMERGED / NEVER CLOSED.
4. **The approved TheRules Master Spider Web + GUP Blueprint** is the canonical architecture reference.
5. **The CORE Operating Playbook and this contract** define the local execution procedure under that architecture.
6. **Repository-local AGENTS.md, security, licence, contribution, branch-protection, review, and test rules** apply to every target. The stricter applicable rule wins; no platform gate is bypassed.

No portfolio delegation or short command grants permission to merge, self-approve, bypass checks, alter protections, write to a default branch, deploy, publish, or activate runtime in this Spider Web workflow. All merges remain Owner-only.

## 3. The complete bridge hierarchy

The architecture is layered. These layers are related, not interchangeable:

1. **Owner + TheRules — Giant Bridge:** authority, constitution, policy, privacy, licensing, and authorization boundaries.
2. **Three Mother Bridges — protected anchors:** CORE Mother #682, Web Mother #703, and Open Source Mother #17. They are governance/control anchors, not competing rule-makers. Preserve each record's own lifecycle and authority.
3. **Queue #708 — Medium Bridge:** candidate inventory, grouping, routing, and freshness tracking. A queue row is only a candidate until live repository identity, eligibility, authorization, duplicate state, and evidence are rechecked.
4. **Six Operating Hubs:**  
   - Factory / LOOP BOSS — `TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE`  
   - Governance / TheRules — `TRTT-VOYAGE/TheRules`  
   - CRM — `TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM`  
   - Discovery — `TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY`  
   - Publishing — `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website`  
   - Presentation — `TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER`
5. **Small Bridges — repository Child PRs:** one bounded task, one owning repository, one fresh branch, and one Child PR. Every descendant identifies its exact direct Parent and permanent Mother. A navigation link is not a code dependency or runtime connection.
6. **GUP — shared planning and preflight:** resolves exactly one owning Hub/repository, checks authorization, identity, exclusions, local instructions, duplicates, base SHA, scope, dependencies, licence/provenance, acceptance criteria, tests, and stop conditions. GUP is an internal component, not a seventh Hub.
7. **LOOP BOSS acceptance:** independently accepts or holds the complete task envelope before execution.
8. **TRTT LOOP:** CONNECT → PLAN → BUILD → CHECK → VERIFY → REPORT. Missing, stale, skipped, or unrun evidence is never PASS.
9. **Owner decision and verified return:** Owner reviews and, if satisfied, merges. The merge commit and default-branch state are independently read back. Only then may the completed task return to Spider Web as verified. An open PR is proposed work, not an onboarded or completed repository.

The five supporting-engine repositories and other team repositories are supporting/candidate layers, not extra Operating Hubs. They require their own task authorization, GUP preflight, and LOOP BOSS acceptance. Their links do not create automatic routing or write permission.

## 4. One DESIGN command — one finite work cycle

When the Owner says **DESIGN**, DIAMOND KING performs one finite, bounded design-and-PR cycle without asking routine clarification questions when the intended scope can be safely inferred:

1. Inspect Mother #682, the current task/queue evidence, relevant open PRs, exact heads, reviews, checks, repository instructions, and the complete relevant lineage.
2. Select one real, eligible, non-duplicate task from the canonical design. Prefer the next safe dependency in the architecture; do not invent work to increase PR counts.
3. Complete GUP preflight and LOOP BOSS acceptance. If required authorization, identity, scope, access, provenance, or a hard gate is missing, record the exact blocker and do not write around it.
4. Create one fresh feature branch from the verified base and implement one coherent bounded change in one repository.
5. Run the applicable checks, inspect the complete diff, and read every changed file back from the exact branch head.
6. Open one Child PR with the exact Parent and Mother references, scope, acceptance criteria, head SHA, test evidence, untested areas, and known risks.
7. Keep the Child PR OPEN and READY FOR REVIEW for the Owner. Mother #682 alone remains DRAFT. The assistant never merges or closes a PR.
8. Stop after the finite cycle and report the factual result. A new Owner DESIGN command starts the next cycle; there is no hidden background execution or unbounded repetition.

If the selected task is blocked, do not bypass the gate or silently change its scope. Report the blocker. A different task is selected in a later finite cycle.

## 5. PR and lineage integrity

- Every new bounded task uses a **new branch and a new Child PR**.
- **Never make a second commit to an existing PR branch.** Never amend, force-push, or reuse an old PR branch. If a review identifies a correction, create a separate corrective Child PR on a fresh branch and cross-link the original and corrective PRs with explicit lineage.
- One Child PR targets one repository and one coherent task.
- Each Child PR references Mother #682 and its exact direct Parent where applicable; both link directions and the lineage record must be verified.
- Parent → Child → Grandchild order is sequential. Do not skip generations. Do not claim code dependency when the relationship is documentation/navigation only.
- No empty, duplicate, artificial, quota-driven, or count-only PRs. No numerical growth target is an acceptance criterion.
- A PR being open, mergeable, or linked does not prove tests passed, onboarding completed, merge, or runtime integration.
- Preserve history and evidence. Do not silently rewrite append-only records or erase prior states.

## 6. PR staircase and evidence vocabulary

The lifecycle is:

`OPENED → REVIEWED → TESTED → READY FOR OWNER REVIEW → OWNER-ONLY MERGE → POST-MERGE VERIFY → RETURN TO SPIDER WEB`

The assistant stops at **READY FOR OWNER REVIEW**. The Owner alone decides and performs the merge. If the PR is not merged, the task remains pending and must not be reported as complete or ONBOARDED.

Use only evidence-backed states:

- `PASS` — the named check ran on the exact head and passed.
- `FAIL` — the named check ran and failed.
- `SKIPPED` — the check was skipped; not a pass.
- `NOT TESTED` — the check was not run.
- `NOT VERIFIED` — evidence is missing, stale, or insufficient.
- `BLOCKED` — a specific dependency, permission, or gate prevents progress.
- `WAITING FOR OWNER` — an explicit Owner decision is required.

## 7. Safety and live-state boundaries

- No direct default-branch writes, self-approval, branch-protection bypass, force-push, branch deletion, silent fan-out, automatic permission renewal, workflow dispatch without authorization, deployment, release, publication, secret/environment change, or production activation.
- No private repository identity, secret, personal data, customer data, or restricted evidence is copied into public records.
- Repository links, bridge diagrams, PRs, graph edges, and documentation do not establish API integration, shared credentials, shared databases, runtime communication, automatic synchronization, or live worker execution.
- Runtime dispatch, cross-hub transport, automatic candidate ingestion, persistent cycle state, and production readiness remain NOT IMPLEMENTED / NOT VERIFIED unless separately implemented and proven.
- If an applicable source contract conflicts, stop and preserve the stricter safety/authority gate; record the contradiction for a separate Owner-reviewed correction. This document does not silently rewrite TheRules or the approved Master Blueprint.

## 8. Six-Hub Bridge interpretation

The one-CORE-bridge-to-six-hubs map is the **navigation view** of the six Operating Hubs. It sits beneath the Giant Bridge / Mother / Queue governance layers and above repository-specific Small Bridges. CORE is the coordination root; the other hubs retain their own source, data, licence, runtime, and release ownership. The map is documentation/navigation only until each repository-specific connection is separately verified.

---

**Owner review required.** This proposed contract becomes operational only after the Owner reviews and merges its PR.  
**Truth rule:** HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.
