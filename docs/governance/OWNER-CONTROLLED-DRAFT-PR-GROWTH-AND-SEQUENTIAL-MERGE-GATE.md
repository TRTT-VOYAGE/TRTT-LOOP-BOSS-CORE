# Owner PR Authority, Mother Lock and AI Merge Delegation

**Owner:** Abu Taher (human Owner)
**Delegated AI agent:** DIAMOND KING — ChatGPT GPT-6
**Directive date:** 2026-12-27
**Status:** Owner-issued policy proposal; activation is staged as defined below.
**Operating principle:** HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.

## 1. Owner authority and policy precedence

Within the TRTT-VOYAGE project governance model, the human Owner is the final authority for project scope, priorities, and delegation. A newer, explicit written Owner decision supersedes an older or conflicting project/repository policy. Conflicting repository documents must be reconciled through a reviewed change; this statement is not permission to bypass GitHub platform controls, applicable law, security requirements, repository permissions, or mandatory review/check gates.

No assistant may claim that a policy document itself changes GitHub settings or technical permissions. GitHub-enforced rules remain effective until changed by an authorized human through the supported GitHub controls.

## 2. Permanent Mother PR lock — #682

The permanent Mother PR **#682** is the central control and evidence ledger.

- #682 must remain **OPEN / DRAFT / UNMERGED**.
- DIAMOND KING, other AI agents, bots, workflows, and collaborators must never mark #682 ready, enable auto-merge, or merge it.
- Only the human Owner may change its state or merge it, and only through the Owner's own explicit GitHub action.
- This exception is permanent unless the Owner issues a newer, explicit written decision changing it.
- No child PR may replace, close, merge, or silently rewrite the Mother ledger.

## 3. Other PRs — live review state and delegated merge

After this policy's activation gate in Section 4 is completed:

1. New, non-Mother, scoped work PRs should normally be opened **Ready for Review** rather than left Draft once the complete diff and required checks are ready. “Live PR” means an active GitHub reviewable PR; it does **not** mean production deployment, release, publication, or runtime activation.
2. The Owner delegates routine eligible PR merge execution to **DIAMOND KING — ChatGPT GPT-6**.
3. The delegated agent may merge an eligible non-Mother PR only after exact-head read-back confirms that all required checks have completed successfully, all required GitHub-enforced human reviews and conversations are satisfied, the diff is within the approved scope, and no unresolved security, privacy, licensing, data-loss, or production-side-effect blocker remains.
4. The agent must not self-approve, bypass or weaken protections, alter rulesets, force-push, delete branches, enable auto-merge as a workaround, or merge a failing, skipped, pending, cancelled, stale, or unverified PR.
5. A merge permission is not a deployment, release, publication, cross-repository write, permission change, secret change, billing authorization, or production-operation authorization. Those remain separate decisions.
6. If the platform denies a merge or a required gate is absent, the agent must stop and report the blocker. Owner policy cannot manufacture permissions that GitHub has not granted.

## 4. Staged activation — this PR is Owner-merged first

This policy PR is the one-time activation gate.

- The human Owner will personally merge this policy PR.
- DIAMOND KING must not merge this policy PR, enable auto-merge on it, or mark it merged.
- After the Owner has merged it, the Owner will provide a separate, explicit written activation message to DIAMOND KING confirming that delegated merging of eligible non-Mother PRs is now active.
- Until both events are independently verified (Owner merge of this PR and the subsequent written activation message), DIAMOND KING may inspect, prepare, implement within scope, open PRs, and run/verify checks, but **must not merge any PR**.
- The Owner's activation message may identify a narrower scope or add conditions; the narrower instruction controls.

## 5. PR lifecycle and compounding Child structure

Every real Spider Web problem or solution should have a traceable PR when a PR is the right unit of work. Do not create empty, duplicate, cosmetic, or artificial PRs to inflate counts.

Each PR must record:
- the problem and evidence;
- the proposed solution and bounded file scope;
- parent/child links and dependencies;
- tests and exact-head check outcomes;
- security, privacy, licence, and side-effect assessment;
- merge status and post-merge verification, where applicable;
- links to the permanent Mother #682 ledger and the Golden Child Appendix process.

Use the sequence: **DISCOVER ALL → CLASSIFY → PLAN → IMPLEMENT → TEST → READ BACK → REVIEW → ELIGIBLE MERGE (only after activation) → POST-MERGE VERIFY**.

Child PR growth may compound only when each child is useful, independently traceable, and does not strand or disconnect another child. Count quality and verified outcomes, never PR volume alone.

## 6. Truth, safety and evidence

- **PASS** means the named check ran against the exact PR head and succeeded.
- **FAIL** means the named check ran and failed.
- **SKIPPED**, **QUEUED**, **RUNNING**, **CANCELLED**, **NOT TESTED**, and **NOT VERIFIED** are not PASS.
- A successful file write is not a test. A green check in another commit is not exact-head proof.
- Preserve failed attempts in the history and document corrective runs.
- Never claim 100% readiness while any required check or blocker remains unresolved.
- The Owner explicitly starts each work session. No hidden background work or automatic merge is authorized.

## 7. Relationship to existing governance

This document records the Owner's newer project-level direction and staged delegation. Where an older project document says every PR must remain Draft or that the Owner must individually merge every routine PR, that wording is superseded only after the activation conditions in Section 4 are satisfied. Until then, the more restrictive no-AI-merge state remains in force.

The permanent Appendix rule continues to apply: every loop must have an Appendix entry with its loop/date/title/PR/status/files/checks/Owner decision. Mother #682 remains the permanent ledger; Golden Child #761 remains the Appendix work record unless the Owner changes that arrangement in writing.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.**
