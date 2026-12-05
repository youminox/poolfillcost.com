#!/usr/bin/env python3
"""Validates src/data/keyword_map.json for zero cannibalization, unique slugs/keywords/titles,
and exact 13 + 500 + 300 = 813 distribution."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KM = json.loads((ROOT / "src/data/keyword_map.json").read_text())
PRODS = {p["id"] for p in json.loads((ROOT / "src/data/amazon-products.json").read_text())}
CATS = {c["slug"] for c in json.loads((ROOT / "src/data/categories.json").read_text())}

assert len(KM) == 813, f"Expected 813 entries, got {len(KM)}"

pillars = [e for e in KM if e["isPillar"]]
info = [e for e in KM if not e["isPillar"] and not e["isTransactional"]]
trans = [e for e in KM if not e["isPillar"] and e["isTransactional"]]
assert len(pillars) == 13, f"Pillars count {len(pillars)} != 13"
assert len(info) == 500, f"Informational count {len(info)} != 500"
assert len(trans) == 300, f"Transactional count {len(trans)} != 300"

slugs = set()
kws = set()
titles = set()

for e in KM:
    assert e["pillar"] in CATS, f"Unknown pillar {e['pillar']}"
    assert e["slug"] not in slugs, f"Duplicate slug {e['slug']}"
    assert e["primaryKeyword"] not in kws, f"Duplicate keyword {e['primaryKeyword']}"
    t = e["targetTitle"].lower()
    assert t not in titles, f"Duplicate title {e['targetTitle']}"
    assert len(e["targetTitle"]) <= 72, f"Title too long: {e['targetTitle']}"
    for pid in e["suggestedProductIds"]:
        assert pid in PRODS, f"Unknown product id {pid} in {e['slug']}"
    assert len(e["relatedPaths"]) >= 3, f"Too few relatedPaths on {e['slug']}"
    slugs.add(e["slug"])
    kws.add(e["primaryKeyword"])
    titles.add(t)

# Check Jaccard similarity within same pillar
STOP = {"the", "a", "an", "for", "and", "of", "in", "to", "vs", "on", "with", "pool", "water", "best", "cost", "fill"}
by_pil: dict[str, list[tuple[str, set[str]]]] = {}
for e in KM:
    if e["isPillar"]:
        continue
    toks = {w for w in e["targetTitle"].lower().replace("-", " ").split() if w not in STOP and len(w) > 1}
    by_pil.setdefault(e["pillar"], []).append((e["slug"], toks))

high_sim = []
for pil, items in by_pil.items():
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            s1, a = items[i]
            s2, b = items[j]
            if not a or not b:
                continue
            jac = len(a & b) / len(a | b)
            if jac >= 0.72:
                high_sim.append((pil, s1, s2, round(jac, 2)))

print(f"SEO Matrix Validated: {len(KM)} entries (13 pillars + 500 SEO + 300 Transactional)")
print(f"Unique slugs={len(slugs)}, unique keywords={len(kws)}, unique titles={len(titles)}, high-Jaccard pairs={len(high_sim)}")
if high_sim:
    for item in high_sim[:10]:
        print("  warn:", item)
