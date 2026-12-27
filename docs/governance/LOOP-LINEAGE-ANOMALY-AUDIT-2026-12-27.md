# Loop Lineage Anomaly Audit — 2026-12-27

## Status

**AUDIT ONLY — DRAFT PR — NO HISTORICAL REWRITE**

This report records the observed duplicate Loop 004 label and the missing Loop 003 label. It does not change existing PR bodies, bot comments, labels, workflow code, or the Mother ledger.

## Verified GitHub evidence

| Item | Observed evidence |
|---|---|
| Root parent | PR #728 body declares `Parent-Loop: #726` and explicitly expects `001 (#726) -> 002 (this PR)`. PR #728 is not merged. |
| PR #731 | PR #731 body declares `Parent-Loop: #728`. Its lineage bot comment records #731 as Loop 004, not 003. |
| PR #740 | PR #740 body declares `Parent-Loop: #731` and `Claimed-Loop: 004`. Its lineage bot comment also records #740 as Loop 004. |
| Later chain | The bot comment on PR #740 (updated 2026-12-26T22:32:52Z) records #741 as 005, #742 as 006, #743 as 007, #745 as 008, #746 as 009, #747 as 010, #748 as 011, and #749 as 013. |
| Current workflow | `.github/workflows/loop-lineage.yml` reads the parent's bot comment as the source chain, calculates the next number as `chain.length + 1`, then writes the same descendant chain comment to every PR in that chain. |

## Confirmed anomaly

- #731 and #740 both carry Loop 004 in the bot's shared lineage chain.
- No PR in the observed chain is labelled Loop 003.
- The later chain consequently reaches #749 as 013 while the Mother ledger independently identifies #749 as L012. The ledger and lineage bot therefore disagree; neither history should be silently rewritten.

## Workflow design risk

The current workflow uses a mutable bot comment on the parent PR as the input for the next child. It then propagates the newly computed full chain by updating or creating that same lineage comment on every ancestor in the chain.

That makes an ancestor's comment cease to be an immutable record of that PR's own lineage. A later child can read a comment that has already been rewritten by a descendant. Since the next number is derived from the length of that mutable chain, a duplicated or stale chain entry can shift subsequent numbering.

This is a concrete design flaw in the current data flow. The available evidence establishes the duplicate label and the mutable-comment propagation. It does not, by itself, prove the exact historical event that first inserted the extra chain entry for #731; that initiating event remains **NOT DETERMINED**.

## Recommended repair design — not implemented here

1. Treat each PR's own lineage record as immutable after initial creation, except for a narrowly defined correction record.
2. Derive a PR's parent from its own `Parent-Loop: #N` metadata and fetch that parent's own immutable record; do not overwrite ancestor records with a descendant's chain.
3. Compute depth by traversing verified parent links with cycle detection and duplicate-PR rejection, not by trusting a mutable copied array.
4. Keep human-facing labels as display metadata only; never use labels or previously propagated chain text as authoritative ancestry.
5. Add fixture tests for: #726 → #728 → #731 → #740; repeated workflow delivery; edited PR body; sibling PRs; missing parent record; malformed parent; cycle; closed/unmerged parent; and duplicate PR IDs.
6. Before any future bot correction, produce a read-only proposed mapping and compare it with PR bodies, merge states, and the Mother ledger. Preserve all old comments and labels as historical evidence.

## Acceptance criteria for a future repair PR

- A rerun on the same PR produces the same result (idempotence).
- A child never changes an ancestor's stored lineage record.
- Each PR number occurs once in a chain.
- A child number is derived from verified parent ancestry only.
- Existing PR numbers, merge states, merge SHAs, and Mother ledger entries remain unchanged.
- All fixture tests pass; otherwise stop and report the failing case.

## Scope and safety

- This is a documentation-only audit.
- No workflow was dispatched or rerun.
- No PR was marked Ready or merged.
- No issue, label, PR body, bot comment, or historical record was changed.
- PR #386, #738, and #739 remain outside this audit and untouched.
