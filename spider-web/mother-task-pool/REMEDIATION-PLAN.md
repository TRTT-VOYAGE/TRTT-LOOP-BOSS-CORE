# Mother #682 — Pre-Promotion Remediation Plan

**Status:** PARTIALLY IMPLEMENTED IN THE MOTHER BRANCH — TECHNICAL VALIDATION EXISTS ON PRIOR HEAD; FORMAL OWNER APPROVAL NOT RECORDED  
**Scope:** Resolve the event-integrity validation failure and public/private repository-identity exposure before any Master Promote execution.  
**Safety boundary:** This document does not modify the event log, task records, repository history, access controls, or any other repository. It does not authorize a promotion, child PR creation, merge, force-push, or history rewrite.

## 1. Current evidence

- The original failure snapshot concerned event-hash mismatches on records 97–101. That is historical context, not the current validator result.
- The checked-in overlay covers historical records 97–103; the event log contains 103 records. On exact head `20c8cb2c387dc37880d781a08f689b29aaabfe6e`, JSON Schema enforcement, snapshot reconciliation, append-after-overlay validation and all 17 regression tests passed. The next revision adds an explicit broken-effective-link regression test and requires a fresh exact-head run.
- Historical failed run on intermediate head `6ea32a73ac98f15c40ab0fb47a7e11876c9caa7a` exposed an unsafe dependency-cycle traversal; the workflow log was inspected and the defect was corrected in commit `a03933bf15b3506bfd3b80e20ae9d77412b77983`.
- The overlay compares parsed JSON source payloads and preserves original event hashes as anchors. It does not currently store raw-line SHA-256 digests, so byte-for-byte source-line immutability is not independently proven.
- No explicit Owner approval for the overlay-based repair method was found in the reviewed decision record. Technical validator success does not imply governance approval; this decision remains WAITING_FOR_OWNER.
- Current public projection redactions and Owner-merged containment PR #701 are recorded, but historical commit/tree/blob contents across 573 enumerated refs and fork history/provenance/licence remain unaudited.
- This plan intentionally does not repeat any private identifiers.

## 2. Event integrity — implemented overlay and remaining limits

**Do not edit or delete existing `events.jsonl` records in this phase.** The overlay-based method is already present in this branch, but its explicit Owner approval is not recorded. Preserve that distinction.

1. Preserve the current `events.jsonl` byte-for-byte as the immutable source record.
2. Independently recompute the canonical payload hash for records 97–103 using the checked-in validator algorithm.
3. Produce a separate, reviewable integrity-repair manifest keyed by sequence and event_id. It should record:
   - the SHA-256 of each original raw JSONL line (to prove the source line was not altered);
   - the recomputed canonical event hash;
   - the effective previous-event hash after applying the repair overlay;
   - the reason, repair version, and validation method.
4. The validator now verifies the parsed source payload against the overlay and verifies the effective event chain, including new append-only records after the overlay. Remaining work: add raw-line SHA-256 anchors to the overlay and validate them to prove byte-for-byte source-line immutability.
5. The current suite covers untouched history, overlay tampering/missing records, modified payloads, broken dependencies, snapshot drift and appended events. The next revision adds the explicit broken effective previous-hash-link case; raw-line tamper testing remains pending until raw-line digests exist.
6. Keep the original `event_hash` values visible in the source log; never silently replace them. The validator must clearly report that records are verified through an explicit repair overlay, not pretend the original embedded hashes were valid.

**Owner decision still required:** approve or reject the already-implemented overlay-based repair method. No embedded event hashes have been rewritten as part of this update. Any future event-log rewrite, raw-history rewrite or force-push is a separate decision requiring explicit Owner authorization and a preservation plan.

## 3. Public/private identity exposure — current containment and remaining audit

1. Keep Master Promote and all new cross-repository PR work paused.
2. Do not copy, quote, or repeat the exposed private identifiers in new public files, PR descriptions, comments, logs, or reports.
3. Perform a complete read-only exposure inventory across:
   - current PR branch and default branch files;
   - task-pool records and event history;
   - PR descriptions, issue/comment/review content;
   - workflow logs and artifacts, release assets, and other published references where accessible.
4. Report findings with opaque finding IDs, file paths, line numbers, and counts only; do not reproduce the private values.
5. Determine whether the exposure is limited to repository names/identifiers or includes credentials, tokens, private URLs, or other secrets. If credentials are found, notify the Owner and rotate/revoke them immediately using the relevant provider controls. The current branch redaction and merged PR #701 are containment evidence only, not proof that historical copies are clean.
6. Prepare a redaction proposal for Owner approval. The proposal must preserve a restricted, access-controlled original evidence copy and publish only a sanitized projection. Do not assume a normal follow-up commit removes content from public Git history.
7. If public Git history contains the exposed values, the Owner must explicitly approve the full history-remediation plan before any history rewrite or force-push. That plan must cover affected refs, open PRs, forks, clones, cached views, and GitHub Support escalation where needed.
8. After approval, validate the sanitized public view and rescan all accessible public surfaces. Keep the remediation record free of the values being removed.

## 4. Required gates before Master Promote

All of the following must be true:

- [ ] Owner has explicitly approved the overlay-based event-integrity repair method (approval not found in the reviewed record).
- [ ] Raw-line SHA-256 anchors are added and independently validated.
- [x] Schema-enforcing validator, snapshot reconciliation and append-after-overlay support passed with 17 tests on exact head `20c8cb2c387dc37880d781a08f689b29aaabfe6e`; next revision requires fresh exact-head revalidation.
- [ ] Owner has approved the privacy-remediation scope and any required history operation.
- [ ] Public surfaces have been sanitized and independently rescanned; no private identifiers remain in the approved public scope.
- [ ] All required workflows on the exact current PR head have completed successfully.
- [ ] Mother #682 remains OPEN and UNMERGED.
- [ ] No repository promotion starts until the preflight is fully clear.

## 5. Authority and stop conditions

- This plan is not an Owner approval to rewrite history, change append-only records, or disclose private data.
- The assistant may prepare evidence and implement only the specific remediation steps the Owner explicitly approves.
- The assistant must stop at PR Staircase Stage 4. Merge remains Owner-only.
- No `MASTER PROMOTE` or `CONTINUE` cycle begins while any hard blocker remains.
- Never claim validation PASS from a queued, skipped, stale, or failed workflow.

**Current decision:** AWAITING OWNER APPROVAL — event integrity and privacy remediation.
