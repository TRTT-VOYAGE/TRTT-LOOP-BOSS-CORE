# DKLP-0004 — Bounded Pilot Scope and Allowed Paths

**Status:** Prepared for Owner review; implementation not started.  
**Target:** `TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY` (repository ID `1491147427`)  
**Observed default branch:** `main`  
**Pilot type:** Read-only public repository metadata evidence.

## Objective

Prove one bounded, reproducible read-only metadata connection for the Discovery repository by retrieving its public GitHub repository record and comparing stable identity fields. This is a metadata/API read pilot only. It does **not** prove code dependency, application API integration, runtime integration, write permission, or deployment.

## Exact operation

- Request: `GET https://api.github.com/repos/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY`
- Record and compare: numeric repository ID, `full_name`, public visibility, `fork`, `archived`, and `default_branch`.
- Expected identity: ID `1491147427`; full name `TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY`; public; non-fork; not archived; default branch `main`.
- Read-only only. Do not probe write access by attempting a write.

## Exact allowed paths in the target repository

1. `SPIDER-WEB/pilots/DKLP-0004/README.md` — pilot contract, method, result and limitations.
2. `SPIDER-WEB/pilots/DKLP-0004/evidence/metadata-readback.json` — minimal public metadata fields and observation timestamp.

These are proposed target paths. This commit records the scope in the control repository; it does not write either file into the Discovery repository.

## Explicitly prohibited

- No changes to workflows, branch protection, rulesets, repository settings, secrets, environments or permissions.
- No private repository identities or metadata.
- No fork content copying, licence conclusions, historical Git-object scan or bulk crawl.
- No API write, runtime call, deployment, release, publication or production activation.
- No tests or workflow dispatch until the Owner grants the separate bounded authorization described in the Gate report.

## Acceptance evidence

1. Read-only metadata response is captured and stable ID/full name match the expected repository.
2. Public visibility, fork/archive state and default branch are recorded.
3. The two allowed-path files are committed through a Draft Child PR after the Gate clears.
4. The exact PR head and resulting files are read back.
5. Edge classification remains `portfolio_listing` unless repository-owned endpoint/call-site or source/config evidence proves a stronger edge. This pilot alone must not be described as runtime integration.

## Gate relationship

This scope resolves only the missing bounded-scope definition for DKLP-0004. It does not clear the current-state/provenance audit, task-specific test authorization, or Parent/Child lineage requirements.
