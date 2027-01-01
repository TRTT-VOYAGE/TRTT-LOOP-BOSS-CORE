# LOOP BOSS — TASK QUEUE

**Queue contract:** process the first PENDING row in ascending ID order; one item per manual run.  
**Status vocabulary:** PENDING · DONE · FAIL · NOT TESTED  
**Evidence rule:** evidence links must point to a real GitHub run, PR, commit or report. Never invent evidence.

| ID | Job | Status | Evidence |
|---|---|---|---|
| 001 | Verify one Owner-started manual hand-off: select one PENDING row, create one isolated scaffold branch, and open/read back one Draft PR | NOT TESTED | [Runbook](LOOP-BOSS-RUNBOOK.md) · [Workflow](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/blob/feat/auto-machine-by-pull-request-20261226/.github/workflows/loop-boss.yml) |
| 002 | Verify by workflow configuration that execution is manual-only and no scheduled/cron trigger exists | NOT TESTED | [Workflow](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/blob/feat/auto-machine-by-pull-request-20261226/.github/workflows/loop-boss.yml) |
| 003 | Verify the manual Owner gate with LOOP_BOSS_OWNER_LOGIN configured | NOT TESTED | [Runbook](LOOP-BOSS-RUNBOOK.md) · [Workflow](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/blob/feat/auto-machine-by-pull-request-20261226/.github/workflows/loop-boss.yml) |
| 004 | Verify that pull-request events alone do not start this workflow | NOT TESTED | [Workflow](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/blob/feat/auto-machine-by-pull-request-20261226/.github/workflows/loop-boss.yml) |
| 005 | Verify NO WORK summary and no branch/PR creation when no PENDING jobs remain | NOT TESTED | [Runbook](LOOP-BOSS-RUNBOOK.md) |
| 006 | Verify the Draft PR read-back metadata in the Actions run summary against GitHub | NOT TESTED | [Runbook](LOOP-BOSS-RUNBOOK.md) |
| 007 | Verify one Owner-started run selects this task and opens/read-backs exactly one isolated Draft PR with its generated scaffold | DONE | [Run #52029191660](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/actions/runs/52029191660) · [Draft PR #753](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/753) |
| 008 | Verify the duplicate guard: first Owner-started run creates one Draft PR; a second run for the still-PENDING task reports DUPLICATE BLOCKED and creates no second branch/commit/PR | PENDING | [Runbook](LOOP-BOSS-RUNBOOK.md) |

## Queue update rule

A job becomes DONE only after the required action has actually run and its GitHub evidence has been read back. The workflow does not update this file. Update statuses through a separate reviewed change with the evidence URL. A PENDING row is not a claim that work has run.

## Scheduling boundary

There is deliberately no scheduled or cron task in this queue. The Owner is the clock and must explicitly start each run. Do not add a schedule trigger or describe scheduled execution as supported without a separate Owner-approved change.
