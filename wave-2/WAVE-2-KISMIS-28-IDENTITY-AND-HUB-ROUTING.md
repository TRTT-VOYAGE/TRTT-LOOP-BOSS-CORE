# Wave 2 — 28-member >60 cohort: identity, README links and proposed Hub routing

**Task ID:** W2-KISMIS-IDENTITY-ROUTING-20261228  
**Status:** PROPOSAL FOR OWNER DECISION — no Hub designation or technical integration is asserted.  
**Parent:** [TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)  
**Prepared:** 2026-12-28

## Scope and counting truth

The Wave 1.5 scoring ledger in [Mother #682 comment #8144590573](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682#issuecomment-8144590573) records **28 repositories scoring above 60**. Its six top entries are the already Owner-accepted Saffron six; the other 22 are explicitly labelled Kismis in that ledger. This document treats the requested “28” as that complete **28-member >60 cohort** and preserves the prior labels rather than silently changing the scoring taxonomy.

- **26 public identities** are listed below.
- **2 private identities** in the cohort are intentionally omitted from this public document. No private repository name, URL, identifier, score, content, link or evidence is copied here. Their public-facing routing remains NOT PROPOSED.
- Live metadata was re-read on 2026-12-28 for the listed public repositories: default branch `main`, visibility `public`, archived `false`. The current connector response did not expose a fork flag, so the prior Wave 1 non-fork classification is not independently reasserted here.
- Two listed public repositories have a README-vs-metadata privacy conflict and are **BLOCKED** below; their content is not being promoted or copied.

## Six canonical Hub destinations

The canonical role mapping is taken from TheRules public Spider Web registry `hub_roles` and the CORE Operating Playbook:

| Hub lane | Canonical repository | Responsibility |
|---|---|---|
| Factory / CORE | [TRTT-LOOP-BOSS-CORE](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE) | Control plane and orchestration |
| Governance | [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | Owner authority, policy, privacy, security and evidence |
| CRM Product | [TRTT-LOOP-BOSS-CRM](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM) | CRM product |
| Discovery | [TRTT-LOOP-BOSS-DISCOVERY](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY) | Repository discovery and catalogue |
| Publishing | [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | Editorial and publishing |
| Presentation | [TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER) | Blogger theme and visual presentation |

## Public cohort — one-line identity and routing proposals

“README links” below are portfolio/navigation references, not proof of API, code, workflow, data or runtime dependency. Link relationships are drawn from the public graph snapshot observed 2026-12-22 (SHA `7825a633dca2c0e6700e89d616192beaf125fc1a`) plus the current README read-backs where stated. The graph classifies these as `portfolio_reference` only.

| Repository | What it does (README-based) | Other repository links observed | Proposed Hub direction — Owner decides | Current README blob |
|---|---|---|---|---|
| [ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | Founder profile and public TRTT Voyage identity/directory. | Publishing Website; Command Center; CORE; TheRules; Learning Journey; Presentation. | **Governance** | `eb893a141cab8402bafec30d1847227d4c3dca9d` |
| [DK-IDEAS-GODOWN](https://github.com/TRTT-VOYAGE/DK-IDEAS-GODOWN) | README describes a private idea/research warehouse, but live repository metadata says PUBLIC; privacy intent conflicts with visibility. | CORE; TheRules; Publishing Website; Presentation (2026-12-22 graph references only). | **BLOCKED — Governance review first; no promotion until Owner resolves visibility.** | `875e722abcd012f29fb8f5379a56c673c46870f8` |
| [DR-DK-CORE-KERNEL](https://github.com/TRTT-VOYAGE/DR-DK-CORE-KERNEL) | Shared policy, command-validation, task-state and audit core; README says live run/webhook/database integrations are not implemented. | CORE; TheRules; Publishing Website; Presentation. | **Factory / CORE** | `2cd987667ab60ba07a5b577215c17520ae2a3b79` |
| [DR-DK-SAAS-NEW](https://github.com/TRTT-VOYAGE/DR-DK-SAAS-NEW) | Browser-based collection of 30 standalone tools plus a browser-local 500 Tools discovery workspace; not a hosted multi-user SaaS. | Command Center; ABU-TAHER; Learning Journey; TheRules; Publishing Website; Presentation. | **Presentation** | `4128db7176ea5f2ee1c5520d82f17b780d6f6976` |
| [Immutable-Audit-Trail-Changelog-Vault](https://github.com/TRTT-VOYAGE/Immutable-Audit-Trail-Changelog-Vault) | Local-first append-only JSONL audit log with SHA-256 chain verification; README warns it is tamper-evident, not independently immutable storage. | TheRules; Publishing Website; Presentation. | **Governance** | `34575410d88d38f3af03b6d606fc987943032402` |
| [news-automation](https://github.com/TRTT-VOYAGE/news-automation) | RSS-to-Bengali editorial rewrite prototype with optional Facebook/Blogger publishing paths; external APIs and credentials are not verified. | CORE; TheRules; Publishing Website; Presentation. | **Publishing** | `9941877b07aaa040b870b90d6b2043730c3f5b5f` |
| [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | Canonical governance constitution, policies, schemas, validators, registry and Spider Web architecture. | No outbound portfolio edge in the 2026-12-22 graph snapshot; internal governance references only. | **Governance (canonical hub)** | `b7ce0386370809b4d7041e66d54f3d2947220cfb` |
| [TRTT-LOOP-BOSS-CORE](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE) | Central LOOP BOSS orchestration/control plane and Spider Web map; architecture docs distinguish portfolio links from runtime integration. | Publishing Website; TheRules. | **Factory / CORE (canonical hub)** | `9d4c6061fa98e648767529fece3f48e867f3d1c7` |
| [TRTT-LOOP-BOSS-CRM](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM) | CRM product and operations workspace; README references CORE, Publishing, Discovery and TheRules. | CORE; Publishing Website; Discovery; TheRules. | **CRM Product (canonical hub)** | `97a451852875748eb640fa14e516b9cb509eafcd` |
| [TRTT-LOOP-BOSS-DISCOVERY](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY) | Public repository discovery/catalogue with a separately opt-in, bounded, read-only SEO metadata crawler. | TheRules; Publishing Website; Private-Algorithm-Free-Utility-Hub; Zero-Trust-Secret-Backup-Guardian. | **Discovery (canonical hub)** | `de1adaa02dcd00b345ddda49d469bea23a9e23bc` |
| [TRTT-LOOP-BOSS-GRAPH-ENGINE](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-GRAPH-ENGINE) | Spider graph-engine workspace for graph topology and related graph operations; code/runtime quality not audited in this pass. | TheRules; Publishing Website. | **Discovery** | `104f87abfafb88a5ae70bb207faa33f33080ff28` |
| [TRTT-LOOP-BOSS-WORKFLOW-ENGINE](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-WORKFLOW-ENGINE) | Defines governed cross-team task/workflow contracts, approval gates, accountability and evidence-based execution; live six-agent integrations are not claimed. | CORE. | **Factory / CORE** | `768f687d19d8e86154d93399a9b296e8d57d5b3d` |
| [TRTT-Python-100](https://github.com/TRTT-VOYAGE/TRTT-Python-100) | Python engineering/learning repository with reusable examples, a text-normalization utility, unittest coverage and PR CI (README-described). | CORE; TheRules; Publishing Website; Presentation. | **Publishing** | `22e8fa8b6614d9845122e103b85c6f150fd1f41c` |
| [TRTT-OPEN-SOURCE-CONTINUATION](https://github.com/TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION) | Fork Registry Control Center for fork identity, upstream provenance, licence evidence, care history and reconciliation; not a source-code mirror. | README links to CORE / Mother v3 #703 and its own Fork Registry CSV + Fork Ledger; no node in the 2026-12-22 public graph snapshot. | **Discovery** | `ba261dd0fe29d7f608f60d36056af1f64698e11c` |
| [TRTT-GitHub-Studio](https://github.com/TRTT-VOYAGE/TRTT-GitHub-Studio) | Browser-based Bangla studio for GitHub profile README content and developer portfolio pages. | CORE; TheRules; Publishing Website; Presentation. | **Presentation** | `7a4137f2812a88eccda1dbb4d02c62f70450bae2` |
| [TRTT-VOYAGE-AMAZON](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-AMAZON) | Static directory of six Owner-approved Amazon items with search/filter and affiliate disclosure; current prices/availability are not independently verified. | CORE; TheRules; Publishing Website; Presentation. | **Publishing** | `7d428649f22625365a1de005067f38b17780ddc7` |
| [TRTT-VOYAGE-ALL-BACK-UP](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-BACK-UP) | Backup/recovery repository; README says it must remain private, while current GitHub metadata reports PUBLIC — treat as a privacy-policy conflict. | CORE; TheRules; Publishing Website; Presentation (2026-12-22 graph references only; no backup contents copied). | **BLOCKED — Governance review first; no routing until visibility intent is resolved.** | `f326919ba2a97f376ef3457159e0c5f21fdaaba8` |
| [TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-) | Owner-facing command center and version-controlled project knowledge/archive; not proof that every listed integration or idea is live. | ABU-TAHER; CORE; Publishing Website; Learning Journey; DR-DK-SAAS-NEW; TheRules; Presentation. | **Factory / CORE** | `76edffcfda0219c8ce0dde75fc01e706b7055be7` |
| [TRTT-VOYAGE-DIAMOND-KING---TRTT-MAGIC-HTML](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING---TRTT-MAGIC-HTML) | Standalone HTML command-center presentation artifact; README says canonical project memory lives in the separate Command Center repository. | CORE; TheRules; Publishing Website; Presentation. | **Presentation** | `64568a940d098437362e3e0d51ca8f268f2b6bfd` |
| [TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-) | Public human–AI learning journal/project journey; README explicitly says it is not a live SaaS or automatic chat archive. | CORE; Command Center; ABU-TAHER; DR-DK-SAAS-NEW; Publishing Website; TheRules; Presentation. | **Publishing** | `c44bffe228f9e3360d4c6e449ab9badebaad9be9` |
| [TRTT-VOYAGE-NEWS-BOT-BACKUP-787950](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-NEWS-BOT-BACKUP-787950) | News-bot backup workspace (category in public registry); backup completeness, restoreability and provenance were not tested here. | CORE; TheRules; Publishing Website; Presentation. | **Publishing — after backup/provenance validation** | `c0b9a91dfcda92563839bb8093d7f846a5f64cde` |
| [TRTT-VOYAGE-Travelpayout](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-Travelpayout) | Static travel-partner directory with 40 active partner placements and affiliate disclosures; link resolution/commission attribution are not verified. | CORE; TheRules; Publishing Website; Presentation. | **Publishing** | `a455f871c681065e390a47fbfbadf0d6e5e4f167` |
| [TRTTVOYAGE](https://github.com/TRTT-VOYAGE/TRTTVOYAGE) | Proposed central public entry-point/visitor-route workspace; README says production routes, deployment and live integrations are NOT IMPLEMENTED / NOT VERIFIED. | CORE; TheRules; DR-DK-SAAS-NEW; Publishing Website; Learning Journey; ABU-TAHER; Presentation. | **Discovery** | `36b64f413d0deb9eb1f831ed3f276caa78939f45` |
| [TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER) | Blogger theme candidate, visual presentation system, static-page source and offline package validation; live publishing remains separate. | Publishing Website; TheRules; CORE. | **Presentation (canonical hub; Saffron selection does not itself assign Hub status)** | `02383fcee175dbf8cbc06ac25a2e6392a6d87dfe` |
| [TRTT-AIOS-BLUEPRINT-ENGINE](https://github.com/TRTT-VOYAGE/TRTT-AIOS-BLUEPRINT-ENGINE) | Blueprint creation, versioning, validation and implementation planning. | CORE; TheRules; Publishing Website; Presentation. | **Factory / CORE** | `ae5d18adbc7e685336ac2cec11aa23f3bbb685dc` |
| [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | Public publishing platform/editorial website; README explicitly labels its Spider Web relation as public navigation only, not a technical dependency. | TheRules. | **Publishing (canonical hub; Saffron selection does not itself assign Hub status)** | `9c36dc4ca127d34dac22b82ed7c364e68cffcb15` |

## Private-lane boundary

Two additional cohort entries currently report `visibility=private` in live GitHub metadata. They are deliberately not named or described in this public Child PR. Their identities, content, relationships and routing require a separate private, access-controlled Owner decision; do not infer them from this document.

## Privacy and evidence blockers

1. **DK-IDEAS-GODOWN:** live metadata says `public`, while its README describes a private idea/research warehouse. Proposed status: **BLOCKED — Governance/Owner visibility decision first**. Existing public README-reference edges do not resolve the privacy conflict.
2. **TRTT-VOYAGE-ALL-BACK-UP:** live metadata says `public`, while its README explicitly says to keep the repository private. Proposed status: **BLOCKED — Governance/Owner visibility decision first**. No backup contents were copied or summarized.
3. **TRTT-VOYAGE-NEWS-BOT-BACKUP-787950:** backup purpose is recorded in the public graph, but backup completeness, source provenance and isolated restore are **NOT TESTED**. Publishing routing is only a proposal after those gates.
4. **TRTT-OPEN-SOURCE-CONTINUATION:** README references CORE / Mother v3 #703 and its fork registry/ledger, but it has no node in the cited 2026-12-22 104-node graph snapshot. Its graph registration is **NOT VERIFIED** in that snapshot; Discovery is only a proposed destination.
5. The public graph snapshot is dated 2026-12-22. It is not a fresh 2026-12-28 edge scan. Existing links are navigation evidence only; no runtime connection is claimed.

## Owner decision register

- Proposed Hub routing: **AWAITING OWNER DECISION** for every row.
- Saffron six: remain the Owner-approved Saffron selection; **Hub designation remains NOT DECIDED**.
- Two private cohort entries: withheld from this public record; no public routing proposal.
- Two public privacy-conflict repositories: **BLOCKED** pending Owner decision.
- No repository content, branch, settings, visibility, permissions, workflow, deployment, release or publication was changed by this task.

## Source evidence

- Wave 1.5 score ledger: [Mother #682 comment #8144590573](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682#issuecomment-8144590573).
- Canonical Hub mapping and relationship semantics: [TheRules public Spider Web graph](https://github.com/TRTT-VOYAGE/TheRules/blob/main/registry/public-spider-web-graph.json), observed 2026-12-22, blob SHA `7825a633dca2c0e6700e89d616192beaf125fc1a`.
- Operating contract: [CORE Operating Playbook](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/blob/feat/diamond-king-loop-mother-task-pool-20261224/spider-web/OPERATING-PLAYBOOK.md).
- Current public README blob SHAs are listed row-by-row above. These verify the exact README versions read during this task; they do not prove code correctness or runtime behavior.

**Acceptance:** Owner reviews the proposed one-line descriptions, observed links, privacy blockers and Hub directions, then decides which proposals (if any) to adopt. No Hub is assigned by this document.
