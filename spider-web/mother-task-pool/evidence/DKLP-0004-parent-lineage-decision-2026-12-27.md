# DKLP-0004 Parent lineage decision — 2026-12-27

## Decision

**Direct Parent PR: [TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE#616](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/616) — MERGED.**

This is the historical merged control-hub Parent baseline explicitly identified by the Golden Child contract and by PR #683's implementation record. DKLP-0004 has `parent_task_id: DKLP-0001`; DKLP-0001 is the permanent task-pool foundation. PR #682 is its live registry/evidence pointer, not a Git ancestry parent.

## Related references — not the direct Parent

- [PR #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682): permanent Mother Task Pool and task registry pointer; not a mergeable code Parent.
- [PR #622](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/622): merged historical Golden Child baseline; supporting lineage reference.
- [PR #683](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/683): merged DKLP-0002 implementation of the task-lineage contract; related sibling/contract implementation, not DKLP-0004's direct Parent because both DKLP-0002 and DKLP-0004 descend from DKLP-0001.
- [PR #763](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/763): merged DKLP-0004 scope, inventory and lineage evidence package.

## Child requirement

The future Discovery Child PR must:
1. Link Mother #682 and direct Parent #616 in its description.
2. Identify task DKLP-0004 and generation 1.
3. Branch from the Discovery repository's current default branch.
4. Link this lineage record and PR #763.
5. Preserve the existing pilot scope and allowed paths; do not broaden permissions or claim technical integration without read-back evidence.

## Gate and workflow boundary

This lineage decision resolves only the missing direct-Parent reference. It does not convert the First-Step Gate to PASS and does not authorize workflow execution.

For the future Discovery Child PR, the required one-time automatic validation scope is:
- `.github/workflows/gup-spider-web-quality-gates.yml`: `pull_request: opened` only; timeout ceiling 25 minutes.
- `.github/workflows/child-pr-sha-integrity.yml`: `pull_request: opened` only; timeout ceiling 20 minutes.

No `synchronize`, `reopened`, `merge_group` or `workflow_dispatch` authorization is implied. Because the current workflow YAML omits `types`, GitHub's default pull-request activity types include more than `opened`; this record does not modify workflow configuration or suppress those events. Do not open the Discovery PR until the Owner explicitly authorizes the exact resulting event behavior.

## Truth labels

- Direct Parent selection: **DECIDED / EVIDENCE-LINKED**.
- Mother #682 registry pointer: **VERIFIED**.
- Discovery Child PR: **NOT OPENED**.
- First-Step Gate after lineage correction: **NOT RE-RUN**.
- Workflow execution: **NOT AUTHORIZED / NOT RUN**.
