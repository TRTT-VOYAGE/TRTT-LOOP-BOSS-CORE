# Proposal — Protect CORE Default Branch

**Status:** PROPOSAL ONLY — awaiting Owner decision  
**Date:** 2026-12-28  
**Repository:** `TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE`  
**Parent / Mother:** [TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)

## Observed issue

The read-back performed for the Owner-authorized waiver on Child PR #790 found that CORE's `main` branch had no active repository ruleset and was reported as unprotected. This proposal records the risk and options only. It does not configure branch protection or change repository settings.

## Risk

Without enforced default-branch controls, a permitted actor may be able to write directly to `main`, force-update it, or merge changes without a consistent required-check gate. This weakens reviewability, recovery and audit evidence.

## Proposed remediation options — Owner decision required

### Option A — Default-branch ruleset (preferred for evaluation)
Create an active ruleset targeting only `~DEFAULT_BRANCH` with:
- Require pull requests before changes reach `main`.
- Require the repository's selected, stable CI and policy status checks; use strict up-to-date checks where practical.
- Block branch deletion and non-fast-forward updates.
- Require linear history if compatible with the repository's merge policy.
- Require code-owner review only after an independent reviewer/team is configured and the author cannot satisfy their own review gate.
- Define bypass actors narrowly and explicitly; do not grant broad bot bypass.

### Option B — Classic branch protection
Apply equivalent protections using GitHub branch protection if rulesets are not selected. Document required contexts, review counts, stale-review handling and administrator enforcement.

## Rollout and acceptance checklist

1. Owner chooses ruleset or classic protection and confirms exact required status-check names.
2. Confirm an independent reviewer/team and code-owner map before enabling required code-owner approval.
3. Apply settings through an authorized GitHub settings route; this proposal PR does not perform that action.
4. Verify live settings read-back on `main`.
5. Test a harmless PR to confirm direct pushes are blocked and required checks/reviews are enforced.
6. Record settings evidence and a rollback plan in Mother #682.

## Explicit non-actions

- No branch-protection or ruleset settings were changed.
- No workflow, CODEOWNERS file, default branch, secrets, environment or repository permissions were changed.
- No deployment, release or runtime activation was performed.
- This is not authorization to apply the proposal. **Owner decision pending.**

## Evidence and lineage

- Waiver-related Child PR: [#790](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/790), merged at `0059acbb6d948a9f94669af8d72cc12d1e60108e`.
- Parent / Mother: [#682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682).
