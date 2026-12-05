#!/usr/bin/env python3
"""Builds public/search-index.json for instant Cmd+K header search."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ART_DIR = ROOT / "src/content/articles"
OUT = ROOT / "public/search-index.json"

items = [
    {"t": "Pool Volume & Fill Cost Calculator", "p": "/pool-volume-and-fill-cost-calculator/", "c": "calculator"},
    {"t": "Garden Hose vs. Water Delivery Truck Calculator", "p": "/garden-hose-vs-water-truck-calculator/", "c": "calculator"},
    {"t": "Seasonal Pool Maintenance Cost Calculator", "p": "/seasonal-pool-maintenance-cost-calculator/", "c": "calculator"},
]

for f in sorted(ART_DIR.glob("*.json")):
    a = json.loads(f.read_text())
    row = {"t": a["title"], "p": a["path"], "c": a["pillar"]}
    if a.get("isTransactional"):
        row["tr"] = True
    items.append(row)

OUT.write_text(json.dumps(items, separators=(",", ":")))
print(f"Wrote {len(items)} items to {OUT} ({OUT.stat().st_size/1024:.1f} KB)")
