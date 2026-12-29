# Permanent No-AI-Merge Rule — Two Mother PRs

**Owner:** Abu Taher  
**Recorded:** 2026-12-29  
**Control repository:** `TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE`  
**Principle:** BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. Purpose

This record prevents the AI execution agent from mistakenly treating either of the two named Mother PRs as an ordinary delegated Child PR. The rule is explicit, cross-repository, and must be checked before any PR lifecycle action involving either Mother.

## 2. Protected Mother PRs

| Repository | Mother PR | Required standing |
|---|---|---|
| `TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE` | [#682 — DIAMOND KING Central PR Ledger & Bridge-to-Loop Control](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682) | OPEN / DRAFT / UNMERGED |
| `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM` | [#53 — DIAMOND AI Permanent Master Plan & Design Ledger](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/53) | OPEN / DRAFT / UNMERGED |

These are separate repositories and separate Mother PRs. This policy does not combine them, retarget them, or make either one a base for the other.

## 3. Absolute AI and automation prohibition

DIAMOND KING — ChatGPT GPT-6, any other AI agent, bot, script, GitHub Action, or automation must **never** do any of the following to PR #682 or PR #53:

1. Merge the PR, enable auto-merge, or invoke any merge queue.
2. Mark the PR Ready for Review or otherwise remove its Draft state.
3. Close the PR, retarget its base branch, or replace it with another PR.
4. Rewrite or remove its Mother identity, permanent ledger, or historical record.
5. Treat general delegated non-Mother merge authority as permission to act on either Mother PR.

The AI must leave both PRs OPEN / DRAFT / UNMERGED and preserve their existing branches and history.

## 4. Owner-only decision

Only the human Owner, Abu Taher, may change this protected status or authorize a merge of either named Mother PR. Any exception must be a clear, explicit, written instruction from the Owner that identifies the exact PR number and the requested action.

A general instruction to continue work, open Child PRs, run a Loop, or merge eligible non-Mother PRs is **not** authorization to merge either Mother PR.

Until such an exact-PR Owner instruction is received, the AI must refuse to merge, mark ready, close, or otherwise change the protected state of #682 or #53. The Owner may perform the GitHub action personally.

## 5. Child PRs remain independent

- New work must use separate, scoped feature branches and independent Child PRs.
- Child PRs must not depend on either permanently unmerged Mother branch as their base.
- Child PRs may link to the relevant Mother for traceability, but the Mother PRs remain planning, governance, and evidence ledgers.
- The ordinary Child PR lifecycle and any delegated merge authority apply only to eligible non-Mother PRs, subject to all repository and GitHub-enforced gates.

## 6. Evidence and limits

- Before acting on a PR, verify its repository, number, title, base, head, Draft state, open/closed state, and merged state.
- If the live state conflicts with this record, stop and report the discrepancy; do not silently repair a Mother PR's state.
- This document is a governance instruction. It does **not** itself configure GitHub branch protection, rulesets, permissions, or an API-level merge lock. Technical enforcement must be assessed separately and changed only by an authorized human.
- This PR changes documentation only. It does not merge either Mother PR, change their metadata, activate a workflow, deploy, publish, or modify production systems.

## 7. Permanent reminder

**#682 — NEVER AI-MERGE. OWNER ONLY.**  
**#53 — NEVER AI-MERGE. OWNER ONLY.**  
**Both remain OPEN / DRAFT / UNMERGED until the Owner explicitly decides otherwise.**

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.**
