# Owner Directive — One Fresh Child PR per Loop

**Owner:** ABU TAHER  
**Recorded:** 2026-12-27  
**Control hub:** [CORE](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE)  
**Permanent ledger:** [Mother PR #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)

## Binding operating rule

For every new finite Loop action, create a **new, distinct Child PR** for the new bounded outcome. Do not make a second commit to an already-open Child PR.

1. Start each new task on a fresh feature branch from the correct base.
2. Complete the task in that branch before opening its Child PR. The PR's initial commit is its only assistant-authored commit.
3. After the PR is opened, do not push another commit, amend, force-push, or otherwise update that PR branch. A required correction or genuinely new outcome must be proposed in a separate fresh branch and a separate Child PR, with explicit lineage to the relevant parent.
4. Never split, rename, duplicate, or repackage an unchanged outcome merely to increase the PR count. Every Child PR must contain a distinct, bounded, reviewable change and its own evidence.
5. Keep each Child PR OPEN and READY FOR REVIEW (not Draft) for the Owner. The assistant does not merge or close PRs. Only the Owner decides whether and when to merge.
6. Cross-link every Child PR to Mother #682 and its direct Parent. Record the PR URL, repository, branch, initial head SHA, scope, status, checks and blockers in the Mother ledger without rewriting its branch.
7. If no distinct, authorized and evidence-backed task is ready, stop and report zero new PRs. Never manufacture work to satisfy a numerical growth target.

## Evidence and safety

- Use feature branches; never write directly to a default branch.
- Read repository instructions and inspect existing PRs, diffs, reviews, workflow triggers, licensing, provenance and privacy before starting a task.
- Report checks only when they ran against the exact PR head. Missing checks are NOT VERIFIED; unrun tests are NOT TESTED.
- No self-approval, gate bypass, unauthorized workflow dispatch, deployment, release, publication, production activation or default-branch write.
- Mother #682 remains OPEN / DRAFT / UNMERGED and is the durable accounting anchor, not a branch for repeated implementation commits.

## Reporting contract

At the end of each finite Loop, report only the newly opened Child PR link(s), the number opened in that Loop, and the cumulative Child PR count. If none could safely be opened, report zero and the concrete blocker.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
