# 21-Lane Spider Web PageRank Audit

**Snapshot:** 2026-12-27  
**Scope:** 6 Hub lanes + 15 Team lanes = 21 distinct graph nodes  
**Damping:** 0.85  
**Convergence:** L1 difference < 1e-12  
**Calculation code:** [pagerank_21_lane.py](pagerank_21_lane.py)

## 1. Node identity and source records

Lane identity, not repository identity, defines a node. Five Hub/Team pairs share the same repository and Bridge PR but remain two distinct role nodes: CORE/T14, Governance/T05, Discovery/T01, CRM/T11 and Publishing/T07. The graph therefore has 21 lane nodes across 16 repositories.

| Node | Lane | Repository / Bridge PR |
|---|---|---|
| H-CORE | Loop Boss / CORE | [TRTT-LOOP-BOSS-CORE #773](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/773) |
| H-GOV | Governance | [TheRules #281](https://github.com/TRTT-VOYAGE/TheRules/pull/281) |
| H-DISC | Discovery | [TRTT-LOOP-BOSS-DISCOVERY #724](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/pull/724) |
| H-CRM | CRM | [TRTT-LOOP-BOSS-CRM #78](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM/pull/78) |
| H-PUB | Publishing | [TRTT-Voyage-Publishing-Website #266](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/266) |
| H-PRES | Presentation | [Presentation #27](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER/pull/27) |
| T01 | Repository Discovery & Radar | [Discovery #724](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/pull/724) |
| T02 | Graph Integrity & Relationship Audit | [Graph Engine #11](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-GRAPH-ENGINE/pull/11) |
| T03 | Public Registry & Repository Catalogue | [Project Directory #10](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-PROJECT-DIRECTORY/pull/10) |
| T04 | Task Planning & Team Assignment | [AI Team Platform #7](https://github.com/TRTT-VOYAGE/TRTT-AI-TEAM-PLATFORM/pull/7) |
| T05 | Repository Preflight & Policy Check | [TheRules #281](https://github.com/TRTT-VOYAGE/TheRules/pull/281) |
| T06 | Child PR Contract & Acceptance | [Framework #11](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-FRAMEWORK/pull/11) |
| T07 | Website, Blog & Publishing | [Publishing Website #266](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/266) |
| T08 | Publishing Workflow & Public Reach | [Workflow Engine #13](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-WORKFLOW-ENGINE/pull/13) |
| T09 | Feedback Listening & Decision Memory | [Personal AI Governance Memory Vault #11](https://github.com/TRTT-VOYAGE/Personal-AI-Governance-Memory-Vault/pull/11) |
| T10 | Quality, Trust & Resilience Improvement | [Zero Trust Guardian #9](https://github.com/TRTT-VOYAGE/Zero-Trust-Secret-Backup-Guardian/pull/9) |
| T11 | CRM & Customer Workflow | [CRM #78](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM/pull/78) |
| T12 | EPM / ERP & Business Utility Workflow | [Private Algorithm Free Utility Hub #14](https://github.com/TRTT-VOYAGE/Private-Algorithm-Free-Utility-Hub/pull/14) |
| T13 | Bounded Business Automation & Product QA | [Agent Engine #10](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-AGENT-ENGINE/pull/10) |
| T14 | Central Scheduler & Task Controller | [CORE #773](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/773) |
| T15 | Evidence & Owner Decision Gate | [GitHub Insights #11](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-GITHUB-INSIGHTS/pull/11) |

### Exact file evidence

All six Hub files and all 15 Team files were fetched from GitHub and their blob SHAs were captured. The executable contains the complete repository/branch/path/blob manifest.

| Hub file | Branch | Blob SHA |
|---|---|---|
| CORE | main | `41611c6252d2fa8f2f9e4b5b8eb754a36d2d58eb` |
| Governance | feat/spider-web-team-bridge-20261227 | `3246c973023df0c85e9edca270849beaa78a7775` |
| Discovery | feat/spider-web-team-bridge-20261227 | `864a43babcfd64183b9ee87f2c04279f1aad7709` |
| CRM | feat/spider-web-team-bridge-20261227 | `9d94b71c3c538c603abaf9fddb2887e3a134886b` |
| Publishing | feat/spider-web-team-bridge-20261227 | `8659c20cdacfe902b0dcea5088f5c53840566e93` |
| Presentation | feat/spider-web-core-hub-bridge-20261227 | `8e3ab701d285a578ba358874f1e9963449a8cb32` |

The 15 Team `MY-HUB.md` blob SHAs and their exact branches are recorded in `SOURCE_DOCS` inside the calculation script.

## 2. Edge construction — only observed links

**One directed edge means one source lane has at least one real hyperlink to the target lane.** Multiple hyperlinks or comments from the same source lane to the same target lane are evidence for that edge, not extra votes.

Evidence used:
- Six `HUB-TEAMS.md` files: Hub → assigned Team links, own Hub Bridge link, and CORE repository link.
- Fifteen `MY-HUB.md` files: Team → assigned Hub links, own repository/Team Bridge links, and CORE repository/CORE Bridge links.
- Six Hub-side reciprocal roster comments: [CORE #8127813716](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/773#issuecomment-8127813716), [Governance #8127815923](https://github.com/TRTT-VOYAGE/TheRules/pull/281#issuecomment-8127815923), [Discovery #8127818163](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/pull/724#issuecomment-8127818163), [CRM #8127820136](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM/pull/78#issuecomment-8127820136), [Publishing #8127821802](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/266#issuecomment-8127821802), [Presentation #8127823376](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER/pull/27#issuecomment-8127823376).
- Fifteen Team-side reciprocal comments; their exact comment IDs are in `TEAM_RECIPROCAL_COMMENTS` in the script. Each one links the Team lane back to its assigned Hub.
- Presentation PR #27 body links to the five other canonical Hub PRs; CORE #773 comment [#8126525480](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/773#issuecomment-8126525480) links CORE to Presentation.
- Each lane's direct Mother #682 hyperlink is recorded as an external control reference, not a vote within the 21-node graph.

### Normalized outgoing edge list

These are the 73 unique directed edges actually used by PageRank. Self-links are shown because they are real links in the source files/comments.

| Source node | Links to (target nodes) | Votes given |
|---|---|---:|
| H-CORE | H-CORE, H-PRES, T04, T14, T15 | 5 |
| H-GOV | H-GOV, H-CORE, T05, T06, T10 | 5 |
| H-DISC | H-DISC, H-CORE, T01, T02, T03 | 5 |
| H-CRM | H-CRM, H-CORE, T09, T11 | 4 |
| H-PUB | H-PUB, H-CORE, T07, T08 | 4 |
| H-PRES | H-PRES, H-CORE, H-GOV, H-DISC, H-CRM, H-PUB, T12, T13 | 8 |
| T01 | T01, H-DISC, H-CORE | 3 |
| T02 | T02, H-DISC, H-CORE | 3 |
| T03 | T03, H-DISC, H-CORE | 3 |
| T04 | T04, H-CORE | 2 |
| T05 | T05, H-GOV, H-CORE | 3 |
| T06 | T06, H-GOV, H-CORE | 3 |
| T07 | T07, H-PUB, H-CORE | 3 |
| T08 | T08, H-PUB, H-CORE | 3 |
| T09 | T09, H-CRM, H-CORE | 3 |
| T10 | T10, H-GOV, H-CORE | 3 |
| T11 | T11, H-CRM, H-CORE | 3 |
| T12 | T12, H-PRES, H-CORE | 3 |
| T13 | T13, H-PRES, H-CORE | 3 |
| T14 | T14, H-CORE | 2 |
| T15 | T15, H-CORE | 2 |
| **Total** | **73 unique directed edges** | **73** |

### Mother #682 external control links

All 21 Hub/Team source files contain a direct link to [Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682). Mother #682's [Owner Master Register comment #8127845987](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682#issuecomment-8127845987) links back to the six Hub and 15 Team Bridge PRs.

Mother is deliberately **not** added as a 22nd node because the requested PageRank universe is exactly 21 nodes. Therefore these 21 outgoing and 21 incoming Mother references are listed as external governance links and do not alter the 21-node PageRank values.

## 3. PageRank calculation

- Formula: `PR(v) = (1-d)/N + d × Σ(PR(u)/outdegree(u))` over incoming edges.
- `N=21`, `d=0.85`.
- Initial rank: `1/21` for every node.
- Dangling mass, if present, is redistributed uniformly.
- Stop condition: total L1 change between successive rank vectors < `1e-12`.
- Self-links are included because they are real observed links; they are also explicitly flagged in the integrity checks.
- Unique edges: **73**. Total PageRank mass: **1.000000000000000**.

**Converged in 50 iterations.** Final L1 delta: approximately `8.52e-13`.

| ক্রম | Node | PageRank | Votes received | Votes given |
|---:|---|---:|---:|---:|
| 1 | H-CORE — Loop Boss / CORE | 0.27303457 | 21 | 5 |
| 2 | T04 — Task Planning & Team Assignment | 0.09314563 | 2 | 2 |
| 3 | T14 — Central Scheduler & Task Controller | 0.09314563 | 2 | 2 |
| 4 | T15 — Evidence & Owner Decision Gate | 0.09314563 | 2 | 2 |
| 5 | H-PRES — Presentation | 0.07311815 | 4 | 8 |
| 6 | H-GOV — Governance | 0.03721270 | 5 | 5 |
| 7 | H-DISC — Discovery | 0.03721270 | 5 | 5 |
| 8 | H-CRM — CRM | 0.03318850 | 4 | 4 |
| 9 | H-PUB — Publishing | 0.03318850 | 4 | 4 |
| 10 | T12 — EPM / ERP & Business Utility Workflow | 0.02080697 | 2 | 3 |
| 11 | T13 — Bounded Business Automation & Product QA | 0.02080697 | 2 | 3 |
| 12 | T07 — Website, Blog & Publishing | 0.01980755 | 2 | 3 |
| 13 | T08 — Publishing Workflow & Public Reach | 0.01980755 | 2 | 3 |
| 14 | T09 — Feedback Listening & Decision Memory | 0.01980755 | 2 | 3 |
| 15 | T11 — CRM & Customer Workflow | 0.01980755 | 2 | 3 |
| 16 | T01 — Repository Discovery & Radar | 0.01879398 | 2 | 3 |
| 17 | T02 — Graph Integrity & Relationship Audit | 0.01879398 | 2 | 3 |
| 18 | T03 — Public Registry & Repository Catalogue | 0.01879398 | 2 | 3 |
| 19 | T05 — Repository Preflight & Policy Check | 0.01879398 | 2 | 3 |
| 20 | T06 — Child PR Contract & Acceptance | 0.01879398 | 2 | 3 |
| 21 | T10 — Quality, Trust & Resilience Improvement | 0.01879398 | 2 | 3 |

Ties are ordered by node ID for deterministic display. Votes received/given count unique in-graph edges, including one self-edge per lane.

## 4. Integrity / cheating checks

| Check | Result | Evidence and interpretation |
|---|---|---|
| Self-link | **FOUND — 21/21 nodes** | Each Hub file links its own Hub Bridge PR; each Team file links its own repository/Team Bridge PR. These are real self-loops, not fabricated edges. They are included in PageRank and can affect scores; their existence is not by itself proof of malicious intent. |
| Two-node link farm | **NOT FOUND** | Reciprocal Hub↔Team pairs exist, but none is a closed two-node-only voting pair. Every node has other outgoing destinations (including CORE or its other assigned lanes); no pair has only each other as non-self out-neighbour. |
| Dangling node | **NOT FOUND** | Every node has at least 2 outgoing unique edges; no zero-outdegree node. |
| Duplicate edge | **FOUND IN RAW REFERENCES; NONE LEFT IN NORMALIZED GRAPH** | 68 source→target pairs have multiple real file/comment hyperlink references; 105 repeated references beyond the first were collapsed. The adjacency set has 73 unique edges, with no duplicate pair counted twice. |

### Why the self-links matter

The self-links are genuine repository-navigation pointers. They are not silently discarded: the primary calculation includes them, and the integrity report flags all 21. As a sensitivity check, removing all self-loops still leaves H-CORE ranked first (approximately 0.33558739); that is a separate model, not the primary requested result.

## 5. Validation and recovery

- Initial PR check #52169893968 failed at the duplicate-evidence assertion. Diagnosis: Presentation PR #27 cross-Hub references were represented once in the Presentation-body link loop and a second time in a redundant special-link map.
- Recovery: removed the redundant evidence-map entries; the actual Presentation links remain represented once each. The 21-node edge set and PageRank model are unchanged. The dedicated `pagerank-audit.yml` workflow passed on corrected code-bearing head `50ff1e000407a88e59c66beb9f6bf7c44d14a426`: run #52170201640, job `reproduce-pagerank` SUCCESS. Final documentation/checkpoint head is re-tested automatically and its exact result is recorded in Mother #682.

## 6. Scope limitations

- This measures only the observed navigation/PR-link graph at the stated snapshot. It does **not** prove code dependency, runtime/API integration, deployment, actual work contribution, repository quality or business value.
- The graph treats Hub and Team roles as separate nodes even where they share one repository/PR; this is required to preserve the requested 21-lane model.
- Mother #682 is external to the 21-node matrix as explained above.
- Link existence is evidence of a hyperlink, not proof that the target PR is merged or technically onboarded.
- The audit is a point-in-time snapshot; edits to files/comments can change future scores.

## 7. Reproduction

Run from the repository root:

```bash
python3 spider-web/audit/pagerank_21_lane.py
```

The script includes the full node roster, source blob manifest, reciprocal comment IDs, evidence map, deduplication, PageRank iteration, edge list and integrity assertions. It asserts 21 nodes, 73 unique edges, 68 duplicated source-target evidence pairs, 105 repeated references, 50 iterations at the recorded tolerance, and a normalized PageRank sum. The dedicated [pagerank-audit.yml](../../.github/workflows/pagerank-audit.yml) workflow runs the PageRank script on this PR when audit artifacts change.

**Result:** H-CORE / Loop Boss is rank 1 with PageRank **0.27303457**.
