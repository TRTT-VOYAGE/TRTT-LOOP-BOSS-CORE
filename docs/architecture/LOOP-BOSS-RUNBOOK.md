# LOOP BOSS — AUTO MACHINE RUNBOOK

**Status:** DRAFT — NOT TESTED  
**Owner:** Abu Taher  
**Repository:** TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE  
**Workflow:** `.github/workflows/loop-boss.yml`  
**Queue:** [TASK-QUEUE.md](TASK-QUEUE.md)

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.

## 1. Trigger and Owner gate

- The only trigger is manual `workflow_dispatch`.
- There is no `schedule`, cron, push, pull-request, or background trigger. The human Owner starts every run explicitly.
- The Owner selects a branch that contains this workflow and `docs/architecture/TASK-QUEUE.md`.
- The workflow compares `github.actor` with the repository Actions variable `LOOP_BOSS_OWNER_LOGIN`. An empty or non-matching value stops the job before repository work begins.
- No `head_branch` or `task_prompt` workflow inputs are defined.

## 2. Permissions and execution

The workflow requests these token permissions:

- `contents: write` — create and push the isolated scaffold branch and commit.
- `pull-requests: write` — open a Draft PR and list open PRs for the duplicate guard.
- `issues: write` — declared by the workflow; the current steps do not post an issue or PR comment.

The job checks out the Owner-selected ref (`github.ref_name`) with checkout credentials persisted for the later Git push. It has a 30-minute timeout and one repository-wide concurrency group with `cancel-in-progress: false`, serializing runs of this workflow in the repository.

## 3. Queue selection, duplicate guard and actual output

- The workflow reads `docs/architecture/TASK-QUEUE.md` and selects the first row whose status is exactly `PENDING`, in ascending file order.
- It processes at most one queue row per run.
- If no PENDING row exists, it writes **NO WORK** to the Actions run summary and creates no branch, file, commit, or PR.
- Before creating a branch, it lists open PRs and matches the stable task ID in the LOOP BOSS title prefix or the `Queue item:` body marker. If a matching open PR exists, it writes **DUPLICATE BLOCKED**, reports the existing PR URL and exits before creating a branch, file, commit or new PR.
- For a PENDING row with no matching open PR, it creates a unique branch named `loop-boss/task-<ID>-run-<RUN_ID>` from the Owner-selected ref.
- It creates exactly one deterministic scaffold at `draft-work/<ID>/README.md`, commits it, and pushes the branch.
- It opens one Draft PR using the Owner-selected ref as the PR base.
- It reads the new Draft PR back from GitHub and appends the returned PR metadata JSON to the Actions run summary.

The scaffold is a runner proof artifact, not generated application code. This workflow does not call an AI model, write production code, activate leaf repositories, merge, release, or deploy.

### Task 008 — duplicate-guard verification sequence

1. Owner starts the workflow manually on the branch containing the PENDING Task 008 row. Confirm the run passes the Owner gate, reports no existing open PR for Task 008, creates exactly one isolated branch and scaffold, opens one Draft PR titled `[LOOP BOSS] 008 — ...`, and reads it back from GitHub.
2. Do not close or merge that Draft PR. With Task 008 still PENDING, the Owner may start the workflow once more to exercise the duplicate path. The expected result is `DUPLICATE BLOCKED`, with the existing PR URL in the summary and no new branch, file, commit, or PR.
3. Read back both run summaries and the existing PR. Only then may a separate reviewed queue update mark Task 008 DONE with both run URLs and the PR URL. If either run differs from the expected result, record FAIL with the exact evidence; do not retry blindly.
4. Both runs are Owner-started and finite. No schedule, cron, background worker, Ready conversion, merge, deployment, or live activation is part of this test.

## 4. Queue status contract

Allowed statuses are:

- `PENDING` — eligible for selection; not proof that work has begun.
- `DONE` — only after a separately authorized verification has produced and read back the required evidence.
- `FAIL` — an attempted task failed; include the run evidence.
- `NOT TESTED` — not executed or not verified.

The runner does not update the queue file. Queue status changes require a separate reviewed repository change. Never mark a task DONE merely because a Draft PR was opened.

## 5. Boundaries and recovery

- There is no scheduled execution. Queue items about cron or scheduled runs are out of scope unless the Owner separately authorizes a design change.
- A successful run proves only the steps that actually completed. It does not prove autonomous AI coding, cross-repository orchestration, production activation, or deployment.
- If the Owner gate fails, the queue file is missing, a branch collision occurs, Git push fails, Draft PR read-back fails, or the duplicate guard finds an existing open PR, the job stops with an error.
- On a duplicate block, inspect the existing PR and queue evidence before changing status or retrying. Do not close the existing PR or blindly retry.
- Recovery begins by inspecting the exact failed run and step. Do not retry blindly or convert a Draft PR to Ready.
- Keep generated PRs Draft for review. Merge remains outside this workflow.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.**
