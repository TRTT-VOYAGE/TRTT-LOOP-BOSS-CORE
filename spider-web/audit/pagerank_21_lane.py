#!/usr/bin/env python3
"""Evidence-based PageRank for the 6-Hub + 15-Team TRTT Spider Web.

Snapshot: 2026-12-27. No network calls. All edges below are transcribed from
the exact GitHub files/comments identified in SOURCE_DOCS and COMMENT_IDS.
Mother #682 is an external control record, not a 22nd node, so Mother links
are reported separately and excluded from the 21-node transition matrix.
"""
from collections import defaultdict

DAMPING = 0.85
TOLERANCE = 1e-12
MAX_ITERATIONS = 10000

HUB_ASSIGNMENTS = {
    "H-CORE": ["T04", "T14", "T15"],
    "H-GOV": ["T05", "T06", "T10"],
    "H-DISC": ["T01", "T02", "T03"],
    "H-CRM": ["T09", "T11"],
    "H-PUB": ["T07", "T08"],
    "H-PRES": ["T12", "T13"],
}
HUBS = list(HUB_ASSIGNMENTS)
TEAMS = [f"T{i:02d}" for i in range(1, 16)]
NODES = HUBS + TEAMS
CORE = "H-CORE"

# Exact source snapshots: repository, branch, path, blob SHA.
SOURCE_DOCS = {
    "H-CORE": "TRTT-LOOP-BOSS-CORE@main:HUB-TEAMS.md#41611c6252d2fa8f2f9e4b5b8eb754a36d2d58eb",
    "H-GOV": "TheRules@feat/spider-web-team-bridge-20261227:HUB-TEAMS.md#3246c973023df0c85e9edca270849beaa78a7775",
    "H-DISC": "TRTT-LOOP-BOSS-DISCOVERY@feat/spider-web-team-bridge-20261227:HUB-TEAMS.md#864a43babcfd64183b9ee87f2c04279f1aad7709",
    "H-CRM": "TRTT-LOOP-BOSS-CRM@feat/spider-web-team-bridge-20261227:HUB-TEAMS.md#9d94b71c3c538c603abaf9fddb2887e3a134886b",
    "H-PUB": "TRTT-Voyage-Publishing-Website@feat/spider-web-team-bridge-20261227:HUB-TEAMS.md#8659c20cdacfe902b0dcea5088f5c53840566e93",
    "H-PRES": "TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER@feat/spider-web-core-hub-bridge-20261227:HUB-TEAMS.md#8e3ab701d285a578ba358874f1e9963449a8cb32",
    "T01": "TRTT-LOOP-BOSS-DISCOVERY@feat/spider-web-team-bridge-20261227:MY-HUB.md#aacfb8361b2bdc18e8cb95850ce7892d9df407b3",
    "T02": "TRTT-LOOP-BOSS-GRAPH-ENGINE@feat/spider-web-team-bridge-20261227:MY-HUB.md#c7e72d2ad04f97c0f2b1947be5849679db86c8d9",
    "T03": "TRTT-LOOP-BOSS-PROJECT-DIRECTORY@feat/spider-web-team-bridge-20261227:MY-HUB.md#4ca10bb1e8980d01c73a2cc8a68832428db27f10",
    "T04": "TRTT-AI-TEAM-PLATFORM@feat/spider-web-team-bridge-20261227:MY-HUB.md#e63e754f7dc1bfac99ee76bd5826423dcc0ce49f",
    "T05": "TheRules@feat/spider-web-team-bridge-20261227:MY-HUB.md#3b80026090d141deff045cabc0b30cdb5e8fea29",
    "T06": "TRTT-LOOP-BOSS-FRAMEWORK@feat/spider-web-team-bridge-20261227:MY-HUB.md#d920c6b9eb485d89e108c6a88391a4a5f9d01121",
    "T07": "TRTT-Voyage-Publishing-Website@feat/spider-web-team-bridge-20261227:MY-HUB.md#6c87140fc8261d2ca0b212d3fd88204d1ed1496a",
    "T08": "TRTT-LOOP-BOSS-WORKFLOW-ENGINE@feat/spider-web-team-bridge-20261227:MY-HUB.md#31ab3dbabe60e1350e0e61e1cdae4a6caa04e3d5",
    "T09": "Personal-AI-Governance-Memory-Vault@feat/spider-web-team-bridge-20261227:MY-HUB.md#b605df6a614807a3fed283b80ade3a167270e46f",
    "T10": "Zero-Trust-Secret-Backup-Guardian@feat/spider-web-team-bridge-20261227:MY-HUB.md#2a9f5a2c7379accdb430b68565faa69669e3233c",
    "T11": "TRTT-LOOP-BOSS-CRM@feat/spider-web-team-bridge-20261227:MY-HUB.md#5466f39ca0bf407e29b2cdf7ec0ddf16aed60f45",
    "T12": "Private-Algorithm-Free-Utility-Hub@feat/spider-web-team-bridge-20261227:MY-HUB.md#f3695d029cbe629b715fac48154eb3e9dd8199b1",
    "T13": "TRTT-LOOP-BOSS-AGENT-ENGINE@feat/spider-web-team-bridge-20261227:MY-HUB.md#8d012e4dc1c7beed6cd17ecd81e8ed664c74edab",
    "T14": "TRTT-LOOP-BOSS-CORE@main:MY-HUB.md#b418cc02f48353bebe6a59453c369409b314f13d",
    "T15": "TRTT-LOOP-BOSS-GITHUB-INSIGHTS@feat/spider-web-team-bridge-20261227:MY-HUB.md#972b864977336c68da1398be9b91a6e3c1e22fe2",
}
HUB_ROSTER_COMMENTS = {
    "H-CORE": 8127813716, "H-GOV": 8127815923, "H-DISC": 8127818163,
    "H-CRM": 8127820136, "H-PUB": 8127821802, "H-PRES": 8127823376,
}
TEAM_RECIPROCAL_COMMENTS = {
    "T01": 8127818633, "T02": 8127819053, "T03": 8127819596,
    "T04": 8127814184, "T05": 8127816415, "T06": 8127817039,
    "T07": 8127822320, "T08": 8127822791, "T09": 8127820637,
    "T10": 8127817583, "T11": 8127821234, "T12": 8127823979,
    "T13": 8127841668, "T14": 8127814852, "T15": 8127815380,
}
HUB_TO_CORE_MAP_COMMENTS = {
    "H-GOV": 8126590183, "H-DISC": 8126591225,
    "H-CRM": 8126590713, "H-PUB": 8126591819,
    "H-PRES": 8126592353,
}
SPECIAL_LINKS = {
    ("H-CORE", "H-PRES"): "CORE Bridge PR #773 comment #8126525480",
    ("H-PRES", "H-GOV"): "Presentation Bridge PR #27 body",
    ("H-PRES", "H-DISC"): "Presentation Bridge PR #27 body",
    ("H-PRES", "H-CRM"): "Presentation Bridge PR #27 body",
    ("H-PRES", "H-PUB"): "Presentation Bridge PR #27 body",
}
MOTHER_REGISTER_COMMENT = 8127845987
MOTHER_PR_URL = "https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682"

# Evidence map: multiple raw links to the same lane pair are preserved here,
# then collapsed to one PageRank edge. Each reference below is independently
# identifiable as a file anchor or a specific GitHub PR comment/body.
evidence = defaultdict(list)
def record(source, target, reference):
    evidence[(source, target)].append(reference)

for hub, teams in HUB_ASSIGNMENTS.items():
    record(hub, hub, SOURCE_DOCS[hub] + " — own Hub Bridge link")
    record(hub, hub, f"Hub roster comment #{HUB_ROSTER_COMMENTS[hub]} — own Hub Bridge link")
    for team in teams:
        record(hub, team, SOURCE_DOCS[hub] + " — Team repository link")
        record(hub, team, SOURCE_DOCS[hub] + " — Team Bridge PR link")
        record(hub, team, f"Hub roster comment #{HUB_ROSTER_COMMENTS[hub]}")

for team in TEAMS:
    hub = next(h for h, assigned in HUB_ASSIGNMENTS.items() if team in assigned)
    record(team, team, SOURCE_DOCS[team] + " — own repository link")
    record(team, team, SOURCE_DOCS[team] + " — own Team Bridge PR link")
    if team != "T13":
        record(team, team, f"Team reciprocal comment #{TEAM_RECIPROCAL_COMMENTS[team]} — own Team Bridge PR link")
    record(team, hub, SOURCE_DOCS[team] + " — Assigned Hub Bridge link")
    record(team, hub, f"Team reciprocal comment #{TEAM_RECIPROCAL_COMMENTS[team]}")
    record(team, CORE, SOURCE_DOCS[team] + " — Loop Boss CORE repository link")
    record(team, CORE, SOURCE_DOCS[team] + " — CORE Bridge PR #773 link")

for hub in ["H-GOV", "H-DISC", "H-CRM", "H-PUB", "H-PRES"]:
    record(hub, CORE, SOURCE_DOCS[hub] + " — Loop Boss CORE repository link")
    record(hub, CORE, f"Hub Bridge PR comment #{HUB_TO_CORE_MAP_COMMENTS[hub]} — CORE map PR #774 link")

# Presentation PR #27 also directly links to the five other canonical Hub PRs.
for hub in ["H-CORE", "H-GOV", "H-DISC", "H-CRM", "H-PUB"]:
    record("H-PRES", hub, "Presentation Bridge PR #27 body — Hub-side PR reference")
record("H-PRES", "H-PRES", "Presentation Bridge PR #27 body — own Hub-side PR reference")

for (source, target), reference in SPECIAL_LINKS.items():
    record(source, target, reference)

EDGES = set(evidence)
assert len(NODES) == 21
assert len(EDGES) == 73
assert set(source for source, _ in EDGES) == set(NODES)
assert set(target for _, target in EDGES) == set(NODES)

outgoing = {node: sorted(target for source, target in EDGES if source == node) for node in NODES}
incoming = {node: sorted(source for source, target in EDGES if target == node) for node in NODES}
outdegree = {node: len(outgoing[node]) for node in NODES}
indegree = {node: len(incoming[node]) for node in NODES}

# PageRank: uniform initialization, standard damping, equal redistribution
# of any dangling-node mass, L1 convergence threshold 1e-12.
rank = {node: 1.0 / len(NODES) for node in NODES}
for iteration in range(1, MAX_ITERATIONS + 1):
    dangling_mass = sum(rank[node] for node in NODES if outdegree[node] == 0)
    next_rank = {node: (1.0 - DAMPING) / len(NODES) for node in NODES}
    for source, target in EDGES:
        next_rank[target] += DAMPING * rank[source] / outdegree[source]
    if dangling_mass:
        share = DAMPING * dangling_mass / len(NODES)
        for node in NODES:
            next_rank[node] += share
    delta = sum(abs(next_rank[node] - rank[node]) for node in NODES)
    rank = next_rank
    if delta < TOLERANCE:
        break
else:
    raise RuntimeError("PageRank did not converge within MAX_ITERATIONS")

# Cheating / integrity checks.
self_links = sorted(node for source, target in EDGES if source == target for node in [source])
dangling_nodes = sorted(node for node in NODES if outdegree[node] == 0)
nonself_out = {node: set(outgoing[node]) - {node} for node in NODES}
link_farms = []
for a in NODES:
    for b in sorted(nonself_out[a]):
        if a < b and nonself_out[a] == {b} and nonself_out[b] == {a}:
            link_farms.append((a, b))
duplicate_pairs = sorted(pair for pair, refs in evidence.items() if len(refs) > 1)
duplicate_reference_count = sum(len(refs) - 1 for refs in evidence.values())

ranking = sorted(NODES, key=lambda node: (-rank[node], node))
assert abs(sum(rank.values()) - 1.0) < 1e-12
assert len(self_links) == 21
assert not dangling_nodes
assert not link_farms
assert len(duplicate_pairs) == 68
assert duplicate_reference_count == 105

print(f"nodes={len(NODES)} unique_edges={len(EDGES)} damping={DAMPING}")
print(f"iterations={iteration} L1_delta={delta:.15g} rank_sum={sum(rank.values()):.15f}")
print("rank | node | pagerank | votes_received | votes_given")
for position, node in enumerate(ranking, 1):
    print(f"{position} | {node} | {rank[node]:.8f} | {indegree[node]} | {outdegree[node]}")
print(f"self_links={len(self_links)}: {', '.join(self_links)}")
print(f"link_farms={len(link_farms)}: {link_farms}")
print(f"dangling_nodes={len(dangling_nodes)}: {dangling_nodes}")
print(f"duplicate_source_target_pairs={len(duplicate_pairs)}")
print(f"duplicate_references_collapsed={duplicate_reference_count}")
print("edges:")
for source in NODES:
    print(f"{source} -> {', '.join(outgoing[source])}")
print(f"external_mother_links: {len(NODES)} lane nodes -> Mother #682; Mother register comment #{MOTHER_REGISTER_COMMENT} links back to the 21 Bridge PRs; excluded from 21-node PageRank.")
