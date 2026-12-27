# CORE One-Bridge / Six-Hub Spider Web Map

**Status:** OPEN FOR REVIEW — DOCUMENTATION / NAVIGATION ONLY  
**Central node:** TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE  
**Direct Parent:** [CORE PR #773](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/773)  
**Permanent Mother:** [CORE PR #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682) — OPEN / DRAFT / UNMERGED; Owner-controlled.

## One central bridge, six canonical hubs

This record defines one central CORE bridge as the common navigation and governance entry point for the six canonical operating hubs. Each hub remains an independent repository and source of truth for its own responsibility. The six hub references below branch from this single CORE map; they are not six separate CORE bridges.

| Hub node | Canonical repository | Role | Hub-side bridge PR |
|---|---|---|---|
| 1 — CORE / Factory | [TRTT-LOOP-BOSS-CORE](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE) | Central orchestration and control plane | [CORE #773](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/773) |
| 2 — Governance | [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | Governance and policy | [TheRules #281](https://github.com/TRTT-VOYAGE/TheRules/pull/281) |
| 3 — CRM Product | [TRTT-LOOP-BOSS-CRM](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM) | CRM product and customer workflows | [CRM #78](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM/pull/78) |
| 4 — Discovery | [TRTT-LOOP-BOSS-DISCOVERY](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY) | Repository discovery and Spider Web catalogue | [Discovery #724](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/pull/724) |
| 5 — Publishing | [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | Editorial and publishing handoff | [Publishing #266](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/266) |
| 6 — Presentation | [TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER) | Blogger theme source and presentation | [Presentation #27](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER/pull/27) |

## Topology

```text
                   THE RULES
                       |
                       |
CRM PRODUCT ---- CORE / ONE BRIDGE ---- DISCOVERY
                       |
              +--------+--------+
              |                 |
          PUBLISHING        PRESENTATION

CORE is the single coordination root; each hub remains independently owned.
```

## Relationship and evidence rules

1. CORE is the central coordination point; this map is the single common navigation entry for these six hubs.
2. Each hub PR is a repository-local bridge record pointing back to CORE and its parent lineage. Hub PRs remain independent and require their own review/merge.
3. This map does not merge, replace, close, or modify any of the six hub PRs.
4. The relationship represented here is repository navigation and governance traceability only. It does not create APIs, shared databases, credentials, code dependencies, automated synchronization, runtime communication, deployment coupling, or production integration.
5. The hub-side PRs are OPEN/UNMERGED at the time this map is authored; verify their live status before any later promotion.
6. Mark a hub **ONBOARDED** only after its hub PR is merged, the exact file is read back from that repository's default branch, the backlink to this CORE map is verified, and any separately required technical integration is independently tested. A merged document alone is not proof of runtime integration.
7. No tests, workflows, runtime checks, deployments or publications are claimed by this documentation-only map.

## Acceptance checklist

- [ ] Owner reviews and merges this CORE map PR.
- [ ] Add/verify reciprocal links from the six hub-side PR conversations to this exact CORE map PR.
- [ ] After each hub PR is merged, read back its bridge file from that hub's default branch.
- [ ] Reconcile the six hub statuses individually; do not infer completion from the map.
- [ ] Keep Mother #682 OPEN / DRAFT / UNMERGED.

**Current state:** Six hub-side bridge PRs are identified; the one-bridge map is proposed in this PR. All six remain pending their own Owner review/merge and post-merge read-back.