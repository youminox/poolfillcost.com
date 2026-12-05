#!/usr/bin/env python3
"""Generates src/data/pool-sizes.json with 85 standard US pool sizes,
exact gallon volumes, 8.5 GPM vs 14.5 GPM fill times, tanker loads, and startup doses."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src/data/pool-sizes.json"

# (slug, label, poolType, shape, dimensionsLabel, shallowFt, deepFt, multiplier, areaFactor)
# For round: areaFactor = diameter^2; for rect/oval/kidney: areaFactor = L * W
SPECS = [
    # Round Above-Ground & Frame Pools (24)
    ("10ft-x-30in-round-frame-pool", "10 ft x 30 in Round Frame Pool", "above-ground-frame", "round", "10 ft dia x 2.0 ft water depth", 2.0, 2.0, 5.87519, 100),
    ("12ft-x-30in-round-frame-pool", "12 ft x 30 in Round Frame Pool", "above-ground-frame", "round", "12 ft dia x 2.1 ft water depth", 2.1, 2.1, 5.87519, 144),
    ("12ft-x-36in-round-above-ground", "12 ft x 36 in Round Above-Ground Pool", "above-ground", "round", "12 ft dia x 2.5 ft water depth", 2.5, 2.5, 5.87519, 144),
    ("14ft-x-42in-round-frame-pool", "14 ft x 42 in Round Frame Pool", "above-ground-frame", "round", "14 ft dia x 3.0 ft water depth", 3.0, 3.0, 5.87519, 196),
    ("15ft-x-36in-round-above-ground", "15 ft x 36 in Round Above-Ground Pool", "above-ground", "round", "15 ft dia x 2.6 ft water depth", 2.6, 2.6, 5.87519, 225),
    ("15ft-x-48in-round-above-ground", "15 ft x 48 in Round Above-Ground Pool", "above-ground", "round", "15 ft dia x 3.5 ft water depth", 3.5, 3.5, 5.87519, 225),
    ("15ft-x-52in-round-steel-wall", "15 ft x 52 in Round Steel-Wall Pool", "above-ground", "round", "15 ft dia x 3.8 ft water depth", 3.8, 3.8, 5.87519, 225),
    ("16ft-x-48in-round-frame-pool", "16 ft x 48 in Round Frame Pool", "above-ground-frame", "round", "16 ft dia x 3.5 ft water depth", 3.5, 3.5, 5.87519, 256),
    ("18ft-x-48in-round-above-ground", "18 ft x 48 in Round Above-Ground Pool", "above-ground", "round", "18 ft dia x 3.5 ft water depth", 3.5, 3.5, 5.87519, 324),
    ("18ft-x-52in-round-above-ground", "18 ft x 52 in Round Above-Ground Pool", "above-ground", "round", "18 ft dia x 3.9 ft water depth", 3.9, 3.9, 5.87519, 324),
    ("18ft-x-54in-round-resin-pool", "18 ft x 54 in Round Resin Above-Ground", "above-ground", "round", "18 ft dia x 4.0 ft water depth", 4.0, 4.0, 5.87519, 324),
    ("20ft-x-48in-round-frame-pool", "20 ft x 48 in Round Frame Pool", "above-ground-frame", "round", "20 ft dia x 3.6 ft water depth", 3.6, 3.6, 5.87519, 400),
    ("21ft-x-52in-round-above-ground", "21 ft x 52 in Round Above-Ground Pool", "above-ground", "round", "21 ft dia x 3.9 ft water depth", 3.9, 3.9, 5.87519, 441),
    ("21ft-x-54in-round-above-ground", "21 ft x 54 in Round Above-Ground Pool", "above-ground", "round", "21 ft dia x 4.0 ft water depth", 4.0, 4.0, 5.87519, 441),
    ("22ft-x-52in-round-frame-pool", "22 ft x 52 in Round Frame Pool", "above-ground-frame", "round", "22 ft dia x 3.9 ft water depth", 3.9, 3.9, 5.87519, 484),
    ("24ft-x-48in-round-above-ground", "24 ft x 48 in Round Above-Ground Pool", "above-ground", "round", "24 ft dia x 3.5 ft water depth", 3.5, 3.5, 5.87519, 576),
    ("24ft-x-52in-round-above-ground", "24 ft x 52 in Round Above-Ground Pool", "above-ground", "round", "24 ft dia x 3.9 ft water depth", 3.9, 3.9, 5.87519, 576),
    ("24ft-x-54in-round-above-ground", "24 ft x 54 in Round Above-Ground Pool", "above-ground", "round", "24 ft dia x 4.0 ft water depth", 4.0, 4.0, 5.87519, 576),
    ("26ft-x-52in-round-frame-pool", "26 ft x 52 in Round Ultra Frame Pool", "above-ground-frame", "round", "26 ft dia x 3.9 ft water depth", 3.9, 3.9, 5.87519, 676),
    ("27ft-x-52in-round-above-ground", "27 ft x 52 in Round Above-Ground Pool", "above-ground", "round", "27 ft dia x 3.9 ft water depth", 3.9, 3.9, 5.87519, 729),
    ("27ft-x-54in-round-above-ground", "27 ft x 54 in Round Above-Ground Pool", "above-ground", "round", "27 ft dia x 4.0 ft water depth", 4.0, 4.0, 5.87519, 729),
    ("28ft-x-52in-round-above-ground", "28 ft x 52 in Round Above-Ground Pool", "above-ground", "round", "28 ft dia x 3.9 ft water depth", 3.9, 3.9, 5.87519, 784),
    ("30ft-x-54in-round-above-ground", "30 ft x 54 in Round Above-Ground Pool", "above-ground", "round", "30 ft dia x 4.0 ft water depth", 4.0, 4.0, 5.87519, 900),
    ("33ft-x-54in-round-above-ground", "33 ft x 54 in Round Above-Ground Pool", "above-ground", "round", "33 ft dia x 4.0 ft water depth", 4.0, 4.0, 5.87519, 1089),

    # Oval & Rectangular Above-Ground Pools (16)
    ("12ft-x-24ft-oval-above-ground", "12x24 ft Oval Above-Ground Pool", "above-ground", "oval", "12 x 24 ft x 3.9 ft water depth", 3.9, 3.9, 6.08, 288),
    ("15ft-x-24ft-oval-above-ground", "15x24 ft Oval Above-Ground Pool", "above-ground", "oval", "15 x 24 ft x 3.9 ft water depth", 3.9, 3.9, 6.08, 360),
    ("15ft-x-26ft-oval-above-ground", "15x26 ft Oval Above-Ground Pool", "above-ground", "oval", "15 x 26 ft x 3.9 ft water depth", 3.9, 3.9, 6.08, 390),
    ("15ft-x-30ft-oval-above-ground", "15x30 ft Oval Above-Ground Pool", "above-ground", "oval", "15 x 30 ft x 4.0 ft water depth", 4.0, 4.0, 6.08, 450),
    ("16ft-x-24ft-oval-above-ground", "16x24 ft Oval Above-Ground Pool", "above-ground", "oval", "16 x 24 ft x 4.0 ft water depth", 4.0, 4.0, 6.08, 384),
    ("16ft-x-32ft-oval-above-ground", "16x32 ft Oval Above-Ground Pool", "above-ground", "oval", "16 x 32 ft x 4.0 ft water depth", 4.0, 4.0, 6.08, 512),
    ("18ft-x-33ft-oval-above-ground", "18x33 ft Oval Above-Ground Pool", "above-ground", "oval", "18 x 33 ft x 4.0 ft water depth", 4.0, 4.0, 6.08, 594),
    ("18ft-x-34ft-oval-above-ground", "18x34 ft Oval Above-Ground Pool", "above-ground", "oval", "18 x 34 ft x 4.0 ft water depth", 4.0, 4.0, 6.08, 612),
    ("9ft-x-18ft-rectangular-frame-pool", "9x18 ft Rectangular Frame Pool", "above-ground-frame", "rectangular", "9 x 18 ft x 3.8 ft water depth", 3.8, 3.8, 7.48052, 162),
    ("12ft-x-24ft-rectangular-frame-pool", "12x24 ft Rectangular Frame Pool", "above-ground-frame", "rectangular", "12 x 24 ft x 3.8 ft water depth", 3.8, 3.8, 7.48052, 288),
    ("16ft-x-32ft-rectangular-frame-pool", "16x32 ft Rectangular Frame Pool", "above-ground-frame", "rectangular", "16 x 32 ft x 3.8 ft water depth", 3.8, 3.8, 7.48052, 512),
    ("10ft-x-20ft-rectangular-frame-pool", "10x20 ft Rectangular Frame Pool", "above-ground-frame", "rectangular", "10 x 20 ft x 3.6 ft water depth", 3.6, 3.6, 7.48052, 200),
    ("8ft-stock-tank-pool", "8 ft Round Galvanized Stock Tank Pool", "stock-tank", "round", "8 ft dia x 2.0 ft water depth", 2.0, 2.0, 5.87519, 64),
    ("10ft-stock-tank-pool", "10 ft Round Galvanized Stock Tank Pool", "stock-tank", "round", "10 ft dia x 2.0 ft water depth", 2.0, 2.0, 5.87519, 100),
    ("6ft-x-12ft-plunge-pool", "6x12 ft Backyard Plunge Pool", "plunge", "rectangular", "6 x 12 ft x 4.2 ft water depth", 4.2, 4.2, 7.48052, 72),
    ("8ft-x-14ft-cocktail-spool", "8x14 ft Cocktail Pool / Spool", "plunge", "rectangular", "8 x 14 ft x 4.5 ft water depth", 4.0, 5.0, 7.48052, 112),

    # Rectangular Inground Pools (22)
    ("10ft-x-20ft-inground-rectangular", "10x20 ft Small Inground Pool", "inground-rectangular", "rectangular", "10 x 20 ft (3.5–5.0 ft)", 3.5, 5.0, 7.48052, 200),
    ("12ft-x-24ft-inground-rectangular", "12x24 ft Compact Inground Pool", "inground-rectangular", "rectangular", "12 x 24 ft (3.5–5.5 ft)", 3.5, 5.5, 7.48052, 288),
    ("12ft-x-26ft-inground-rectangular", "12x26 ft Inground Pool", "inground-rectangular", "rectangular", "12 x 26 ft (3.5–5.5 ft)", 3.5, 5.5, 7.48052, 312),
    ("14ft-x-28ft-inground-rectangular", "14x28 ft Inground Pool (4.5 ft avg)", "inground-rectangular", "rectangular", "14 x 28 ft (3.5–5.5 ft)", 3.5, 5.5, 7.48052, 392),
    ("14ft-x-28ft-deep-inground", "14x28 ft Deep-End Inground Pool", "inground-rectangular", "rectangular", "14 x 28 ft (3.5–7.5 ft)", 3.5, 7.5, 7.48052, 392),
    ("14ft-x-30ft-inground-rectangular", "14x30 ft Inground Pool", "inground-rectangular", "rectangular", "14 x 30 ft (3.5–6.0 ft)", 3.5, 6.0, 7.48052, 420),
    ("15ft-x-30ft-inground-rectangular", "15x30 ft Inground Pool (4.5 ft avg)", "inground-rectangular", "rectangular", "15 x 30 ft (3.5–5.5 ft)", 3.5, 5.5, 7.48052, 450),
    ("15ft-x-30ft-deep-inground", "15x30 ft Deep-End Inground Pool", "inground-rectangular", "rectangular", "15 x 30 ft (3.5–7.5 ft)", 3.5, 7.5, 7.48052, 450),
    ("16ft-x-32ft-sport-inground", "16x32 ft Sport Inground Pool (4.25 ft avg)", "inground-rectangular", "rectangular", "16 x 32 ft (3.5–5.0 ft)", 3.5, 5.0, 7.48052, 512),
    ("16ft-x-32ft-standard-inground", "16x32 ft Standard Inground Pool (5.0 ft avg)", "inground-rectangular", "rectangular", "16 x 32 ft (3.5–6.5 ft)", 3.5, 6.5, 7.48052, 512),
    ("16ft-x-32ft-diving-inground", "16x32 ft Diving-Well Inground Pool", "inground-rectangular", "rectangular", "16 x 32 ft (3.5–8.0 ft)", 3.5, 8.0, 7.48052, 512),
    ("16ft-x-34ft-inground-rectangular", "16x34 ft Inground Pool", "inground-rectangular", "rectangular", "16 x 34 ft (3.5–6.5 ft)", 3.5, 6.5, 7.48052, 544),
    ("16ft-x-36ft-inground-rectangular", "16x36 ft Inground Pool", "inground-rectangular", "rectangular", "16 x 36 ft (3.5–6.5 ft)", 3.5, 6.5, 7.48052, 576),
    ("18ft-x-36ft-standard-inground", "18x36 ft Standard Inground Pool", "inground-rectangular", "rectangular", "18 x 36 ft (3.5–7.0 ft)", 3.5, 7.0, 7.48052, 648),
    ("18ft-x-36ft-diving-inground", "18x36 ft Diving Inground Pool", "inground-rectangular", "rectangular", "18 x 36 ft (3.5–8.5 ft)", 3.5, 8.5, 7.48052, 648),
    ("18ft-x-38ft-inground-rectangular", "18x38 ft Inground Pool", "inground-rectangular", "rectangular", "18 x 38 ft (3.5–7.5 ft)", 3.5, 7.5, 7.48052, 684),
    ("20ft-x-40ft-standard-inground", "20x40 ft Estate Inground Pool", "inground-rectangular", "rectangular", "20 x 40 ft (3.5–7.5 ft)", 3.5, 7.5, 7.48052, 800),
    ("20ft-x-40ft-diving-inground", "20x40 ft Deep Diving Pool", "inground-rectangular", "rectangular", "20 x 40 ft (3.5–9.0 ft)", 3.5, 9.0, 7.48052, 800),
    ("10ft-x-40ft-lap-pool", "10x40 ft Backyard Lap Pool", "inground-rectangular", "rectangular", "10 x 40 ft (4.0–4.5 ft)", 4.0, 4.5, 7.48052, 400),
    ("12ft-x-45ft-lap-pool", "12x45 ft Long Lap Pool", "inground-rectangular", "rectangular", "12 x 45 ft (4.0–5.0 ft)", 4.0, 5.0, 7.48052, 540),
    ("12ft-x-50ft-exercise-lap-pool", "12x50 ft Exercise Lap Pool", "inground-rectangular", "rectangular", "12 x 50 ft (4.0–5.0 ft)", 4.0, 5.0, 7.48052, 600),
    ("22ft-x-44ft-custom-inground", "22x44 ft Custom Large Inground Pool", "inground-rectangular", "rectangular", "22 x 44 ft (3.5–8.5 ft)", 3.5, 8.5, 7.48052, 968),

    # Fiberglass, Kidney, L-Shape & Spas (23)
    ("12ft-x-25ft-fiberglass-pool", "12x25 ft Fiberglass Pool", "fiberglass", "rectangular", "12 x 25 ft (3.5–5.5 ft)", 3.5, 5.5, 7.48052, 300),
    ("14ft-x-30ft-fiberglass-pool", "14x30 ft Fiberglass Pool", "fiberglass", "rectangular", "14 x 30 ft (3.5–6.0 ft)", 3.5, 6.0, 7.48052, 420),
    ("15ft-x-34ft-fiberglass-pool", "15x34 ft Fiberglass Pool", "fiberglass", "rectangular", "15 x 34 ft (3.5–6.5 ft)", 3.5, 6.5, 7.48052, 510),
    ("16ft-x-35ft-fiberglass-pool", "16x35 ft Fiberglass Pool", "fiberglass", "rectangular", "16 x 35 ft (3.5–6.5 ft)", 3.5, 6.5, 7.48052, 560),
    ("16ft-x-40ft-fiberglass-pool", "16x40 ft Fiberglass Pool", "fiberglass", "rectangular", "16 x 40 ft (3.5–7.0 ft)", 3.5, 7.0, 7.48052, 640),
    ("14ft-x-28ft-kidney-pool", "14x28 ft Kidney-Shaped Pool", "kidney-freeform", "kidney", "14 x 28 ft (3.5–6.0 ft)", 3.5, 6.0, 6.73247, 392),
    ("16ft-x-32ft-kidney-pool", "16x32 ft Kidney-Shaped Pool", "kidney-freeform", "kidney", "16 x 32 ft (3.5–6.5 ft)", 3.5, 6.5, 6.73247, 512),
    ("18ft-x-36ft-kidney-pool", "18x36 ft Kidney-Shaped Pool", "kidney-freeform", "kidney", "18 x 36 ft (3.5–7.0 ft)", 3.5, 7.0, 6.73247, 648),
    ("15ft-x-30ft-freeform-lagoon", "15x30 ft Freeform Lagoon Pool", "kidney-freeform", "kidney", "15 x 30 ft (3.5–6.0 ft)", 3.5, 6.0, 6.73247, 450),
    ("20ft-x-40ft-freeform-lagoon", "20x40 ft Freeform Resort Pool", "kidney-freeform", "kidney", "20 x 40 ft (3.5–7.5 ft)", 3.5, 7.5, 6.73247, 800),
    ("16ft-x-32ft-roman-end-pool", "16x32 ft Roman-End Vinyl Pool", "inground-rectangular", "oval", "16 x 32 ft (3.5–7.0 ft)", 3.5, 7.0, 6.55, 512),
    ("18ft-x-36ft-roman-end-pool", "18x36 ft Roman-End Vinyl Pool", "inground-rectangular", "oval", "18 x 36 ft (3.5–7.5 ft)", 3.5, 7.5, 6.55, 648),
    ("16ft-x-36ft-lazy-l-pool", "16x36 ft Lazy-L Inground Pool", "l-shape", "l-shape", "16x36 main + 12x16 L-wing (3.5–7.5 ft)", 3.5, 7.5, 7.48052, 768),
    ("18ft-x-38ft-true-l-pool", "18x38 ft True-L Inground Pool", "l-shape", "l-shape", "18x38 main + 14x16 L-wing (3.5–8.0 ft)", 3.5, 8.0, 7.48052, 908),
    ("10000-gallon-inground-pool", "10,000-Gallon Standard Pool Benchmark", "benchmark", "rectangular", "Approx. 12 x 24 ft x 4.6 ft avg", 3.5, 5.7, 7.48052, 288),
    ("15000-gallon-inground-pool", "15,000-Gallon Standard Pool Benchmark", "benchmark", "rectangular", "Approx. 15 x 30 ft x 4.45 ft avg", 3.5, 5.4, 7.48052, 450),
    ("20000-gallon-inground-pool", "20,000-Gallon Standard Pool Benchmark", "benchmark", "rectangular", "Approx. 16 x 34 ft x 4.9 ft avg", 3.5, 6.3, 7.48052, 544),
    ("25000-gallon-inground-pool", "25,000-Gallon Large Pool Benchmark", "benchmark", "rectangular", "Approx. 18 x 38 ft x 4.9 ft avg", 3.5, 6.3, 7.48052, 684),
    ("30000-gallon-inground-pool", "30,000-Gallon Estate Pool Benchmark", "benchmark", "rectangular", "Approx. 20 x 40 ft x 5.0 ft avg", 3.5, 6.5, 7.48052, 800),
    ("350-gallon-portable-hot-tub", "350-Gallon 4-Person Hot Tub", "spa", "rectangular", "7 x 7 ft spa shell", 3.0, 3.0, 7.48052, 15.6),
    ("450-gallon-6-person-hot-tub", "450-Gallon 6-Person Hot Tub", "spa", "rectangular", "7.5 x 7.5 ft spa shell", 3.2, 3.2, 7.48052, 18.8),
    ("1200-gallon-swim-spa", "1,200-Gallon 12 ft Swim Spa", "spa", "rectangular", "7.5 x 12 ft x 4.2 ft swim spa", 4.2, 4.2, 7.48052, 38.2),
    ("2000-gallon-16ft-swim-spa", "2,000-Gallon 16 ft Dual-Zone Swim Spa", "spa", "rectangular", "7.5 x 16 ft x 4.4 ft swim spa", 4.4, 4.4, 7.48052, 60.8),
]

assert len(SPECS) == 85, f"Expected 85 sizes, got {len(SPECS)}"

rows = []
seen = set()
for slug, label, ptype, shape, dim, sh, dp, mult, area in SPECS:
    assert slug not in seen, f"Duplicate slug: {slug}"
    seen.add(slug)
    avg = round((sh + dp) / 2.0, 2)
    gal = round(area * avg * mult)
    # Snap benchmark slugs cleanly
    if slug.startswith("10000-"): gal = 10000
    elif slug.startswith("15000-"): gal = 15000
    elif slug.startswith("20000-"): gal = 20000
    elif slug.startswith("25000-"): gal = 25000
    elif slug.startswith("30000-"): gal = 30000
    elif slug.startswith("350-gallon"): gal = 350
    elif slug.startswith("450-gallon"): gal = 450
    elif slug.startswith("1200-gallon"): gal = 1200
    elif slug.startswith("2000-gallon"): gal = 2000

    h8 = round(gal / (8.5 * 60), 1)
    h14 = round(gal / (14.5 * 60), 1)
    loads = max(1, round(gal / 6500.0, 1))
    cya_lbs = round((gal / 10000.0) * 3.3, 1)  # ~40 ppm stabilizer
    salt_bags = max(1, round((gal / 10000.0) * 6.5))  # ~3200 ppm salt in 40lb bags
    rows.append({
        "slug": slug,
        "label": label,
        "type": ptype,
        "shape": shape,
        "dimensionsLabel": dim,
        "shallowFt": sh,
        "deepFt": dp,
        "avgDepthFt": avg,
        "gallons": gal,
        "fillHours8Gpm": h8,
        "fillHours14Gpm": h14,
        "tankerLoads6500": loads,
        "cyaLbsStartup": cya_lbs,
        "saltBags40Lb": salt_bags,
    })

OUT.write_text(json.dumps(rows, indent=2))
print(f"Wrote {len(rows)} pool sizes to {OUT}")
