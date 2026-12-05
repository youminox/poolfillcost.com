#!/usr/bin/env python3
"""Generates src/data/keyword_map.json with exactly 813 anti-cannibalized entries:
13 Pillar Hubs + 500 Informational SEO Articles + 300 Exclusive Transactional Amazon Pages."""
from __future__ import annotations
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "src/data"

CATEGORIES = json.loads((DATA / "categories.json").read_text())
CITIES = json.loads((DATA / "cities.json").read_text())
POOL_SIZES = json.loads((DATA / "pool-sizes.json").read_text())
PRODUCTS = json.loads((DATA / "amazon-products.json").read_text())
PROD_IDS = {p["id"] for p in PRODUCTS}

PRODS_BY_CAT: dict[str, list[str]] = {}
for p in PRODUCTS:
    PRODS_BY_CAT.setdefault(p["category"], []).append(p["id"])

entries = []
seen_slugs = set()
seen_keywords = set()
seen_titles = set()


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def pick_prods(cat: str, extra: list[str] | None = None, count: int = 4) -> list[str]:
    out = [x for x in (extra or []) if x in PROD_IDS]
    for pid in PRODS_BY_CAT.get(cat, []):
        if pid not in out:
            out.append(pid)
    defaults = [
        "restmo-brass-water-flow-meter",
        "orbit-bhyve-xd-smart-timer",
        "taylor-k2006c-fas-dpd-kit",
        "pleatco-purestart-hose-prefilter",
        "flexzilla-3-4-garden-hose-50ft",
        "sun2solar-12mil-rect-16x32",
    ]
    for d in defaults:
        if d not in out:
            out.append(d)
    return out[:max(count, 4)]


def add_entry(
    slug: str,
    pillar: str,
    is_pillar: bool,
    is_transactional: bool,
    primary_kw: str,
    intent: str,
    title: str,
    angle: str,
    prod_ids: list[str],
    city_slug: str | None = None,
    size_slug: str | None = None,
):
    s = slugify(slug)
    kw = " ".join(primary_kw.lower().split())
    t = title.strip()
    if len(t) > 72:
        t = t[:71].rstrip(" -:|")
    assert s not in seen_slugs, f"Duplicate slug: {s}"
    assert kw not in seen_keywords, f"Duplicate primaryKeyword: {kw}"
    assert t.lower() not in seen_titles, f"Duplicate targetTitle: {t}"
    seen_slugs.add(s)
    seen_keywords.add(kw)
    seen_titles.add(t.lower())

    needed = 4 if is_transactional else 2
    valid_prods = pick_prods(pillar, prod_ids, count=needed)
    path = f"/{pillar}/" if is_pillar else f"/{pillar}/{s}/"
    entries.append({
        "slug": s,
        "pillar": pillar,
        "path": path,
        "isPillar": is_pillar,
        "isTransactional": is_transactional,
        "primaryKeyword": kw,
        "intent": intent,
        "targetTitle": t,
        "angleBrief": angle,
        "citySlug": city_slug,
        "sizeSlug": size_slug,
        "suggestedProductIds": valid_prods[:6],
        "relatedPaths": [],
    })


# ==============================================================================
# 0. 13 PILLAR HUBS
# ==============================================================================
HUB_META = {
    "pool-fill-cost-by-city": ("pool fill cost by us city guide", "Pool Fill Cost by US City: 2026 Water & Sewer Rate Benchmarks", ["restmo-brass-water-flow-meter", "orbit-bhyve-xd-smart-timer", "flume-2-smart-water-monitor"]),
    "pool-volume-and-fill-time-by-size": ("pool volume gallons and hose fill time by size", "Pool Volume in Gallons & Garden Hose Fill Time by Pool Size", ["restmo-brass-water-flow-meter", "flexzilla-3-4-garden-hose-50ft", "linktap-g2s-wireless-timer"]),
    "water-truck-delivery-vs-garden-hose": ("water truck delivery vs garden hose pool fill cost", "Bulk Water Truck Delivery vs. Garden Hose Pool Fill Guide", ["taylor-k2006c-fas-dpd-kit", "jacks-magic-purple-stuff", "pleatco-purestart-hose-prefilter"]),
    "garden-hose-flow-rate-and-well-water-guides": ("garden hose gpm flow rate and well water pool fill", "Garden Hose GPM Flow Rates & Private Well Pool Fill Guides", ["flexzilla-3-4-garden-hose-50ft", "pleatco-purestart-hose-prefilter", "restmo-brass-water-flow-meter"]),
    "pool-evaporation-and-refill-cost-guides": ("pool evaporation water loss and refill cost", "Pool Evaporation Water Loss, Leak Checks & Refill Cost Guides", ["sun2solar-12mil-rect-16x32", "pool-sentry-m3000-leveler", "flume-2-smart-water-monitor"]),
    "seasonal-pool-maintenance-costs": ("seasonal pool maintenance cost per month us", "Seasonal US Pool Maintenance Costs: Water, Pump kWh & Upkeep", ["sun2solar-12mil-rect-16x32", "little-giant-apcp-1700-pump", "taylor-k2006c-fas-dpd-kit"]),
    "fresh-fill-water-chemistry-and-startup": ("fresh fill pool water chemistry startup guide", "Fresh-Fill Pool Water Chemistry & Day-1 Startup Guide", ["taylor-k2006c-fas-dpd-kit", "puri-tech-stabilizer-cya-7lb", "jacks-magic-purple-stuff"]),
    "utility-sewer-credits-and-drought-rules": ("pool fill sewer credit utility rules us", "US Utility Pool-Fill Sewer Credits, CCF Math & Drought Rules", ["restmo-brass-water-flow-meter", "little-giant-apcp-1700-pump", "backwash-discharge-hose-1-5in-50ft"]),
    "water-flow-meters-and-smart-monitors": ("best water flow meters for filling a pool amazon", "Best Hose Water Flow Meters & Smart Pool Monitors (Amazon US)", ["restmo-brass-water-flow-meter", "restmo-wifi-smart-water-meter", "flume-2-smart-water-monitor", "rainpoint-wifi-flow-meter"]),
    "smart-hose-timers-and-auto-shutoff-valves": ("best smart hose timers auto shutoff pool fill", "Best Smart Hose Timers & Auto-Shutoff Valves for Pools (Amazon)", ["orbit-bhyve-xd-smart-timer", "linktap-g2s-wireless-timer", "rachio-smart-hose-timer-kit", "pool-sentry-m3000-leveler"]),
    "pool-water-test-kits-and-digital-testers": ("best pool water test kits digital testers amazon", "Best Pool Water Test Kits & Digital Photometers (Amazon US)", ["taylor-k2006c-fas-dpd-kit", "lamotte-colorq-2x-pro-7", "taylor-k1766-salt-test-kit", "apera-ph20-waterproof-tester"]),
    "hose-pre-filters-hoses-and-draining-pumps": ("best pool fill hose pre filter high flow hose drain pump", "Best Hose Pre-Filters, High-Flow Hoses & Drain Pumps (Amazon)", ["pleatco-purestart-hose-prefilter", "flexzilla-3-4-garden-hose-50ft", "little-giant-apcp-1700-pump", "superior-pump-91330-heavy"]),
    "solar-covers-startup-chemicals-and-maintenance-gear": ("best solar pool covers startup chemicals maintenance gear", "Best Solar Covers, Metal Sequestering & Startup Gear (Amazon)", ["sun2solar-12mil-rect-16x32", "vingli-aluminum-solar-reel", "jacks-magic-purple-stuff", "betta-se-plus-solar-skimmer"]),
}

for cat in CATEGORIES:
    cslug = cat["slug"]
    kw, title, prods = HUB_META[cslug]
    add_entry(
        slug=cslug,
        pillar=cslug,
        is_pillar=True,
        is_transactional=bool(cat["isTransactional"]),
        primary_kw=kw,
        intent="pillar-hub",
        title=title,
        angle=f"Comprehensive pillar hub introducing {cat['name']} with US benchmarks, calculator links, and curated cluster navigation.",
        prod_ids=prods,
    )

# ==============================================================================
# 1. 120 CITY POOL FILL COST GUIDES (/pool-fill-cost-by-city/)
# ==============================================================================
for c in CITIES:
    city, st = c["city"], c["state"]
    sl = f"cost-to-fill-a-pool-in-{c['slug']}"
    kw = f"cost to fill a pool in {city.lower()} {st.lower()}"
    title = f"Cost to Fill a Pool in {city}, {st}: Water & Sewer Rates"
    angle = (
        f"Exact water ({c['waterRatePer1000Gal']}/1,000 gal) and sewer ({c['sewerRatePer1000Gal']}/1,000 gal) "
        f"math for 15k & 20k-gallon pools in {city}, {st}, {c['billingUnit']} billing, sewer credit rules, and tanker truck comparison."
    )
    add_entry(
        slug=sl,
        pillar="pool-fill-cost-by-city",
        is_pillar=False,
        is_transactional=False,
        primary_kw=kw,
        intent="city-fill-cost",
        title=title,
        angle=angle,
        prod_ids=["restmo-brass-water-flow-meter", "orbit-bhyve-xd-smart-timer", "flume-2-smart-water-monitor"],
        city_slug=c["slug"],
    )

# ==============================================================================
# 2. 85 POOL VOLUME & FILL TIME BY SIZE (/pool-volume-and-fill-time-by-size/)
# ==============================================================================
for sz in POOL_SIZES:
    sl = f"how-many-gallons-and-fill-time-{sz['slug']}"
    kw = f"how many gallons in a {sz['label'].lower()}"
    title = f"{sz['label']}: Exact Gallons, Fill Time & Cost"
    angle = (
        f"Volume calculation ({sz['gallons']:,} US gal) for {sz['dimensionsLabel']}, garden hose fill hours at 8.5 vs 14.5 GPM, "
        f"water utility bill range, tanker loads ({sz['tankerLoads6500']}), and CYA/salt startup dosages."
    )
    add_entry(
        slug=sl,
        pillar="pool-volume-and-fill-time-by-size",
        is_pillar=False,
        is_transactional=False,
        primary_kw=kw,
        intent="size-volume-time",
        title=title,
        angle=angle,
        prod_ids=["restmo-brass-water-flow-meter", "flexzilla-3-4-garden-hose-50ft", "taylor-k2006c-fas-dpd-kit"],
        size_slug=sz["slug"],
    )

# ==============================================================================
# 3. 50 WATER TRUCK VS GARDEN HOSE GUIDES (/water-truck-delivery-vs-garden-hose/)
# ==============================================================================
TRUCK_TOPICS = [
    ("water-truck-vs-garden-hose-cost-comparison", "water truck vs garden hose pool fill cost", "Bulk Water Truck vs. Garden Hose: Real Cost & Time Breakdown"),
    ("bulk-pool-water-delivery-cost-per-gallon", "bulk pool water delivery cost per gallon", "Bulk Pool Water Delivery Cost Per Gallon & Load in the US"),
    ("how-many-gallons-does-a-pool-water-truck-hold", "how many gallons in a pool water truck", "How Many Gallons Does a Pool Water Delivery Truck Hold?"),
    ("when-is-a-water-truck-worth-it-for-filling-a-pool", "when is a water truck worth it pool fill", "When Paying for a Water Delivery Truck Beats a Garden Hose"),
    ("hybrid-pool-fill-one-water-truck-plus-garden-hose", "one water truck load plus garden hose pool fill", "The Hybrid Strategy: 1 Bulk Water Truck Load + Garden Hose"),
    ("vinyl-liner-replacement-water-truck-vs-hose", "vinyl liner pool replacement water truck vs hose", "New Vinyl Liner Fills: Why Installers Recommend 1 Water Truck"),
    ("new-plaster-gunite-pool-startup-truck-vs-hose", "new plaster pool fill water truck vs garden hose", "New Gunite & Plaster Startup: Continuous Hose vs. Water Truck"),
    ("fiberglass-pool-installation-water-truck-requirement", "fiberglass pool fill while backfilling water truck", "Fiberglass Pool Backfill Timing: Water Truck vs. Dual Hoses"),
    ("private-well-vs-water-truck-for-15000-gallon-pool", "private well vs water truck 15000 gallon pool", "Filling a 15,000-Gal Pool: Private Well vs. Bulk Water Truck"),
    ("private-well-vs-water-truck-for-24000-gallon-pool", "private well vs water truck 24000 gallon pool", "24,000-Gallon Estate Pools: Why Wells Need Bulk Water Trucks"),
    ("is-bulk-delivered-pool-water-potable-and-clean", "is bulk pool water delivery potable spring water", "Is Delivered Pool Truck Water Safe, Potable, and Pre-Chlorinated?"),
    ("water-truck-delivery-hose-reach-and-driveway-access", "pool water truck hose reach driveway weight", "Water Truck Driveway Weight, Turning Radius & 300-Ft Hose Reach"),
    ("how-long-does-it-take-water-truck-to-fill-a-pool", "how long water truck takes to unload pool", "How Fast Does a 6,500-Gallon Pool Water Truck Unload?"),
    ("water-truck-pricing-by-mileage-and-fuel-surcharge", "pool water delivery mileage fee fuel surcharge", "Understanding Water Truck Distance Fees, Fuel & Overtime Charges"),
    ("buying-spring-water-vs-municipal-hydrant-truck-water", "spring water truck vs municipal hydrant pool water", "Spring Water Tankers vs. Hydrant-Filled Pool Water Trucks"),
    ("does-delivered-truck-water-have-high-calcium-or-metals", "bulk truck water calcium hardness metals test", "Testing Delivered Truck Water for Metals, Hardness & Chloramines"),
    ("drought-ban-workarounds-legal-bulk-water-delivery", "bulk water delivery during city drought watering ban", "Using Out-of-District Water Trucks During City Drought Restrictions"),
    ("how-many-water-trucks-to-fill-10000-gallon-pool", "how many water trucks for 10000 gallon pool", "How Many Water Trucks Fill a 10,000-Gallon Pool? (Cost Guide)"),
    ("how-many-water-trucks-to-fill-15000-gallon-pool", "how many water trucks for 15000 gallon pool", "How Many Water Trucks Fill a 15,000-Gallon Pool? (Cost Guide)"),
    ("how-many-water-trucks-to-fill-20000-gallon-pool", "how many water trucks for 20000 gallon pool", "How Many Water Trucks Fill a 20,000-Gallon Pool? (Cost Guide)"),
    ("how-many-water-trucks-to-fill-25000-gallon-pool", "how many water trucks for 25000 gallon pool", "How Many Water Trucks Fill a 25,000-Gallon Pool? (Cost Guide)"),
    ("how-many-water-trucks-to-fill-30000-gallon-pool", "how many water trucks for 30000 gallon pool", "How Many Water Trucks Fill a 30,000-Gallon Pool? (Cost Guide)"),
    ("water-truck-cost-northeast-rural-well-homes", "pool water delivery cost northeast pa nj ct ny", "Bulk Pool Water Delivery Costs in PA, NJ, NY & New England"),
    ("water-truck-cost-texas-and-southwest-suburbs", "pool water delivery cost texas arizona suburbs", "Bulk Pool Water Delivery Pricing in Texas, Arizona & Sunbelt"),
    ("water-truck-cost-florida-and-southeast", "pool water delivery cost florida georgia carolinas", "Pool Water Truck Delivery Rates in Florida, Georgia & Carolinas"),
    ("water-truck-cost-midwest-lake-and-rural-counties", "pool water delivery cost ohio michigan illinois indiana", "Bulk Pool Water Truck Costs Across the Midwest (OH, MI, IL, IN)"),
    ("water-truck-cost-california-drought-regions", "pool water delivery cost california inland empire", "California Pool Water Delivery Costs & Drought Permits"),
    ("questions-to-ask-before-booking-pool-water-truck", "questions to ask pool water delivery company", "9 Questions to Ask Before Booking a Bulk Pool Water Truck"),
    ("should-you-pre-chlorinate-before-water-truck-arrives", "add chlorine before or after water truck delivery", "Should You Add Chlorine Before or After the Water Truck Arrives?"),
    ("above-ground-pool-bulk-water-delivery-risks", "water truck pressure above ground pool liner", "Can You Fill an Above-Ground Pool Directly With a Water Truck?"),
    ("how-water-truck-operators-diffuse-high-pressure-flow", "pool water truck diffuser hose vinyl safety", "How Tanker Drivers Diffuse 200+ GPM Flow to Protect Liners"),
    ("water-truck-vs-fire-hydrant-meter-rental-cost", "renting fire hydrant meter to fill pool cost", "Renting a City Hydrant Meter vs. Hiring a Pool Water Truck"),
    ("splitting-a-water-truck-load-with-a-neighbor", "split bulk water truck load with neighbor pool", "Splitting a 7,000-Gallon Water Truck Load With a Neighbor"),
    ("weekend-and-rush-fees-for-summer-water-deliveries", "pool water delivery weekend holiday rush fee", "Avoiding Peak-May Memorial Day Rush Fees on Pool Water Trucks"),
    ("water-truck-for-partial-cya-drain-and-refill", "water truck partial refill high cya dilution", "Using 1 Bulk Water Truck Load for a 50% CYA Dilution Refill"),
    ("comparing-potable-stainless-vs-coated-water-tankers", "stainless steel potable water truck for pool", "Stainless Steel Potable Tankers vs. Non-Potable Construction Trucks"),
    ("preparing-pool-floor-and-skimmer-before-truck-arrives", "pool fill checklist before water truck arrives", "Pre-Arrival Checklist Before Your Bulk Pool Water Truck Pulls In"),
    ("what-happens-if-water-truck-comes-up-1500-gallons-short", "water truck short fill top off garden hose", "What to Do If 2 Water Trucks Leave Your Pool 1,500 Gallons Short"),
    ("water-truck-delivery-for-saltwater-pool-conversion", "water truck refill before saltwater pool conversion", "Draining & Refilling via Water Truck for a Saltwater Conversion"),
    ("water-truck-vs-2-inch-trash-pump-from-neighbor-well", "neighbor hose vs water truck pool fill etiquette", "Borrowing a Neighbor's Spigot vs. Ordering a Water Truck"),
    ("septic-field-protection-heavy-water-truck-parking", "pool water truck septic drain field weight safety", "Protecting Septic Drain Fields & Pavers From 55,000-lb Water Trucks"),
    ("can-you-swim-right-after-potable-water-truck-fill", "how soon can you swim after water truck fill", "How Soon Can You Swim After a Potable Water Truck Fill?"),
    ("warm-vs-cold-water-truck-delivery-early-season", "water truck water temperature vs cold well water", "Delivered Water Temperature vs. 52°F Deep Well Water in May"),
    ("calculating-break-even-tier-rate-for-water-trucks", "city water tier rate break even vs water truck", "Exact Break-Even Rate Where a Water Truck Beats Tier-4 City Water"),
    ("water-truck-delivery-for-intex-and-frame-pools", "water truck fill intex ultra xtr frame pool", "Water Truck vs. Dual Garden Hoses on Large 26ft & 32ft Frame Pools"),
    ("verifying-gallons-delivered-by-a-water-truck", "verify gallons delivered pool water truck meter", "How to Verify You Received All 6,500 Gallons From a Water Truck"),
    ("emergency-water-truck-after-pool-repair-or-acid-wash", "emergency water truck after acid wash plaster", "Timing a Same-Day Water Truck Right After a Pool Acid Wash"),
    ("can-hoa-block-pool-water-delivery-trucks", "hoa rules pool water truck delivery parking", "HOA Rules, Street Permits & Parking for Pool Water Delivery Trucks"),
    ("does-home-insurance-cover-accidental-pool-overflow-or-well-burnout", "homeowners insurance well pump burnout pool fill", "Does Homeowners Insurance Cover a Well Pump Burned Filling a Pool?"),
    ("annual-water-truck-contract-for-rural-pool-top-offs", "rural bulk water delivery summer top off plan", "Rural Summer Top-Off Water Deliveries When Wells Run Dry"),
]
for sl, kw, title in TRUCK_TOPICS:
    add_entry(sl, "water-truck-delivery-vs-garden-hose", False, False, kw, "truck-vs-hose", title, f"Analytical cost, speed, and risk guide covering {kw}.", ["taylor-k2006c-fas-dpd-kit", "jacks-magic-purple-stuff", "pleatco-purestart-hose-prefilter"])

# ==============================================================================
# 4. 55 GARDEN HOSE FLOW RATE & WELL WATER GUIDES
# ==============================================================================
HOSE_WELL_TOPICS = [
    ("how-to-measure-garden-hose-gpm-with-5-gallon-bucket", "how to measure garden hose gpm bucket test", "How to Measure Your Exact Garden Hose GPM in 30 Seconds"),
    ("5-8-vs-3-4-garden-hose-pool-fill-time-difference", "5/8 vs 3/4 garden hose gpm pool fill speed", "5/8\" vs. 3/4\" Garden Hose: How Much Faster Does It Fill a Pool?"),
    ("does-100-foot-garden-hose-reduce-pool-fill-gpm", "100 foot hose pressure drop gpm pool fill", "Does a 100-Foot Garden Hose Slow Down Your Pool Fill? (Flow Math)"),
    ("running-two-garden-hoses-at-once-to-fill-pool", "fill pool with two garden hoses gpm gain", "Filling a Pool With Two Garden Hoses: Real GPM Gain vs. Pressure Drop"),
    ("using-a-y-splitter-vs-two-separate-house-spigots", "y splitter vs two spigots pool fill flow rate", "Single Spigot Y-Splitter vs. Two Separate Outdoor Faucets"),
    ("how-to-fill-a-pool-from-a-private-well-safely", "how to fill swimming pool from private well", "How to Fill a Swimming Pool From a Private Well Without Burning the Pump"),
    ("well-pump-duty-cycle-schedule-for-filling-a-pool", "well pump cycle time filling pool rest schedule", "Safe Well Pump Run & Recovery Schedule for Multi-Day Pool Fills"),
    ("how-much-electricity-does-a-well-pump-use-filling-pool", "electricity cost well pump fill 20000 gallon pool", "How Much Electricity Does a Well Pump Use to Fill a Pool?"),
    ("preventing-brown-iron-stains-when-filling-from-well", "well water iron turns pool brown green", "Stopping Well-Water Iron From Turning Your New Pool Brown or Green"),
    ("copper-stains-from-well-or-old-copper-pipes", "copper water pool fill teal green hair", "Copper in Fill Water: Avoiding Teal Water & Blonde Hair Stains"),
    ("manganese-and-tannins-in-rural-well-pool-fills", "manganese black stains well water pool fill", "Handling Manganese & Dark Tannins in Rural Well Pool Fills"),
    ("can-you-bypass-home-water-softener-to-fill-pool", "fill pool with softened water vs hard well water", "Should You Fill a Pool With a Home Water Softener or Bypass It?"),
    ("why-you-should-never-drop-a-bare-hose-end-on-vinyl", "submerge garden hose pool vinyl liner damage", "Why Dropping a Bare Brass Hose End Ruins Vinyl & New Plaster"),
    ("backflow-preventer-codes-when-filling-a-swimming-pool", "garden hose vacuum breaker pool fill code", "Why Plumbing Codes Require a Vacuum Breaker When Filling a Pool"),
    ("water-hammer-risk-when-shutting-off-high-flow-hoses", "water hammer smart hose timer pool fill", "Preventing Pipe Water Hammer From High-Flow Pool Fill Timers"),
    ("what-psi-is-normal-for-us-residential-hose-bibs", "normal outdoor spigot psi residential gpm", "Normal US Home Spigot PSI (40–75 PSI) and Expected Pool GPM"),
    ("how-a-bad-pressure-reducing-valve-slows-pool-fills", "home prv valve slowing garden hose pool fill", "Is Your Home Pressure Reducing Valve (PRV) Choking Pool Fill Speed?"),
    ("filling-a-pool-using-indoor-laundry-hot-cold-spigot", "fill pool from laundry hookup faster gpm", "Can You Tap a Laundry Valve or Tankless Heater to Speed Up Fills?"),
    ("frost-free-sillcock-vs-standard-bib-flow-restrictions", "frost free hose bib gpm restriction", "Why Frost-Free Anti-Siphon Sillcocks Restrict GPM Slightly"),
    ("does-garden-hose-water-temperature-affect-vinyl-wrinkles", "cold well water vinyl liner wrinkles", "How 50°F Well Water vs. 75°F Tap Water Affects Vinyl Liner Fit"),
    ("how-long-to-fill-pool-at-5-gpm", "how long to fill pool at 5 gpm", "Pool Fill Time Chart at 5 GPM (Low Pressure or Long Thin Hose)"),
    ("how-long-to-fill-pool-at-8-gpm", "how long to fill pool at 8 gpm", "Pool Fill Time Chart at 8 GPM (Standard 5/8\" Residential Hose)"),
    ("how-long-to-fill-pool-at-10-gpm", "how long to fill pool at 10 gpm", "Pool Fill Time Chart at 10 GPM (Strong Municipal 5/8\" Setup)"),
    ("how-long-to-fill-pool-at-12-gpm", "how long to fill pool at 12 gpm", "Pool Fill Time Chart at 12 GPM (Short 3/4\" Hose or Dual 5/8\")"),
    ("how-long-to-fill-pool-at-15-gpm", "how long to fill pool at 15 gpm", "Pool Fill Time Chart at 15 GPM (High-Flow 3/4\" Contractor Hose)"),
    ("how-long-to-fill-pool-at-20-gpm", "how long to fill pool at 20 gpm", "Pool Fill Time Chart at 20 GPM (Dual-Spigot High-Flow Setup)"),
    ("overnight-pool-filling-safety-preventing-flooding", "leaving garden hose in pool overnight overflow", "Safe Overnight Pool Filling: Avoiding $800 Yard & Foundation Floods"),
    ("how-many-gallons-lost-when-a-pool-hose-overflows", "pool hose left on overnight gallons wasted", "Forgot the Hose Overnight? Gallons Wasted & Yard Drainage Recovery"),
    ("does-pre-filter-slow-down-garden-hose-flow-rate", "pool hose pre filter gpm pressure drop", "How Much Does an Inline Carbon/KDF Pre-Filter Slow Hose GPM?"),
    ("how-often-to-flush-or-replace-hose-pre-filters", "when to replace pool hose pre filter cartridge", "When to Flush or Swap a Hose Pre-Filter Mid-Fill (20,000+ Gal)"),
    ("using-two-pre-filters-in-parallel-for-well-fills", "parallel hose pre filters double flow rate", "Running Two Hose Pre-Filters in Parallel for Fast Iron Removal"),
    ("testing-well-water-for-hydrogen-sulfide-rotten-egg-odor", "well water sulfur smell pool fill treatment", "Handling Sulfur ('Rotten Egg') Well Water During a Pool Fill"),
    ("low-yield-artesian-well-deep-well-tank-protection", "low yield well cistern pool fill strategy", "Filling a Pool From a Low-Yield Well (<5 GPM Recovery Rate)"),
    ("submersible-well-pump-vs-shallow-jet-pump-pool-fills", "submersible vs jet well pump continuous pool fill", "Submersible vs. Jet Well Pumps: Which Handles Multi-Hour Fills?"),
    ("how-to-fill-pool-from-rainwater-harvesting-cistern", "fill swimming pool from rainwater cistern cost", "Filling or Topping Off a Pool From a Rainwater Harvesting Cistern"),
    ("pvc-temporary-fill-line-from-main-irrigation-manifold", "irrigation manifold pool fill line gpm", "Tapping a 1-Inch Irrigation Manifold to Fill a Pool at 25+ GPM"),
    ("checking-irrigation-backflow-preventer-for-autofill-lines", "pool autofill pvb backflow preventer check", "Inspecting Pool Autofill Backflow Valves & Pressure Vacuum Breakers"),
    ("using-hot-water-heater-to-warm-a-small-frame-pool", "fill intex pool with hot water heater cost", "Filling a Kiddie or Frame Pool With Home Hot Water: Gas/Elec Cost"),
    ("how-to-keep-hose-end-clean-off-muddy-lawn-during-fill", "keep pool fill hose out of dirt mud", "Simple Ways to Keep Fill Hoses Clean & Prevent Dirt Rings"),
    ("kink-free-hose-routing-around-brick-walls-and-coping", "prevent garden hose kinking over pool coping", "Preventing Flow-Killing Hose Kinks Over Sharp Pool Coping"),
    ("does-city-water-pressure-drop-during-peak-morning-hours", "best time of day to fill pool highest water pressure", "Best Time of Day to Fill a Pool for Maximum Municipal Water Pressure"),
    ("lead-free-drinking-water-safe-hoses-for-kids-pools", "lead free drinking water hose for swimming pool", "Why Drinking-Water-Safe Hoses Matter When Filling Family Pools"),
    ("chlorine-demand-of-municipal-chloramines-vs-free-chlorine", "city water chloramines vs pool startup chlorine", "City Chloramines in Fill Water: Extra Startup Shock Math"),
    ("high-alkalinity-well-water-acid-demand-guide", "high alkalinity well water fill ph rise", "High-Alkalinity Well Water: Why pH Keeps Climbing After Refilling"),
    ("low-calcium-soft-well-water-plaster-etching", "soft low calcium well water plaster damage", "Soft Fill Water Danger: How Low Calcium Etches Plaster & Grout"),
    ("high-calcium-hard-arizona-texas-fill-water", "hard fill water high calcium scaling pool", "Hard Fill Water (350+ ppm CH): Preventing Scale From Day One"),
    ("nitrates-and-phosphates-in-agricultural-well-water", "agricultural well water nitrates phosphates algae", "Agricultural Well Water: Screening Nitrates & Phosphates Early"),
    ("sediment-sand-in-well-water-protecting-pool-filter", "well sand sediment in fresh filled pool", "Trapping Well Sand & Silt Before It Clogs Your New Cartridge Filter"),
    ("how-to-calibrate-a-digital-hose-flow-meter", "calibrate garden hose digital water flow meter", "Calibrating Your Digital Hose Flow Meter With a 5-Gallon Bucket"),
    ("quick-connect-fittings-and-gpm-flow-restriction-test", "do quick connect hose fittings reduce flow rate", "Do Brass Quick-Connect Hose Fittings Reduce Pool Fill GPM?"),
    ("filling-pool-with-rv-tank-or-ibc-tote-worth-it", "ibc tote water hauling vs water truck pool", "Hauling Water in Pickup IBC Totes vs. Hiring a Water Truck"),
    ("filling-through-skimmer-vs-directly-over-pool-wall", "fill pool through skimmer or over coping", "Should You Place the Fill Hose Inside the Skimmer or Deep End?"),
    ("protecting-outdoor-spigot-pipe-from-hose-weight", "heavy brass meter timer snapping outdoor spigot", "Supporting Brass Flow Meters & Timers So They Don't Snap Spigots"),
    ("using-inline-pressure-regulator-on-soaker-or-autofill", "autofill valve water pressure regulator 40 psi", "Why Pool Autofill Valves Need a 40–60 PSI Pressure Regulator"),
    ("step-by-step-first-fill-checklist-for-new-homeowners", "first time filling swimming pool homeowner checklist", "First-Time Pool Owner's Complete Hose-Fill Setup Checklist"),
]
for sl, kw, title in HOSE_WELL_TOPICS:
    add_entry(sl, "garden-hose-flow-rate-and-well-water-guides", False, False, kw, "hose-and-well", title, f"Practical hydraulic and water-source guide covering {kw}.", ["flexzilla-3-4-garden-hose-50ft", "pleatco-purestart-hose-prefilter", "restmo-brass-water-flow-meter"])

# ==============================================================================
# 5. 50 POOL EVAPORATION & REFILL COST GUIDES
# ==============================================================================
EVAP_TOPICS = [
    ("how-much-water-does-a-pool-lose-to-evaporation-per-day", "how much water pool loses evaporation per day", "How Much Water Does a Pool Lose to Evaporation Per Day?"),
    ("weekly-pool-evaporation-cost-by-us-climate-zone", "weekly pool evaporation refill cost us", "Weekly Pool Evaporation Water Cost Across US Climate Zones"),
    ("how-to-do-the-pool-bucket-test-evaporation-vs-leak", "pool bucket test evaporation vs leak guide", "The 24-Hour Pool Bucket Test: Evaporation vs. Structural Leak"),
    ("how-much-does-a-1-4-inch-daily-evaporation-drop-cost", "quarter inch pool evaporation gallons per day", "How Many Gallons Is 1/4 Inch of Daily Pool Evaporation?"),
    ("how-much-does-a-1-2-inch-daily-evaporation-drop-cost", "half inch pool evaporation gallons per day", "1/2 Inch Daily Drop: Extreme Desert Evaporation Math & Costs"),
    ("do-solar-pool-covers-really-stop-evaporation", "how much water does a solar cover save", "How Much Water & Money Does a 12-Mil Solar Cover Actually Save?"),
    ("8-mil-vs-12-mil-vs-16-mil-solar-cover-evaporation-savings", "8 mil vs 12 mil vs 16 mil solar cover", "8-Mil vs. 12-Mil vs. 16-Mil Solar Covers: Lifespan & ROI"),
    ("clear-vs-blue-vs-silver-solar-blankets-water-retention", "clear vs blue solar pool cover evaporation", "Clear vs. Blue vs. Aluminized Solar Covers: Heat & Water Savings"),
    ("liquid-solar-covers-vs-bubble-blankets-evaporation-test", "liquid solar cover vs bubble cover evaporation", "Liquid Solar Blankets vs. Bubble Covers: Real Evaporation Savings"),
    ("solar-sun-rings-evaporation-savings-freeform-pools", "solar sun rings evaporation savings review", "Solar Sun Rings on Freeform Pools: Realistic Water-Saving Math"),
    ("how-wind-speed-triples-backyard-pool-evaporation", "wind speed pool evaporation increase", "Why a 12 MPH Backyard Breeze Triples Pool Evaporation Loss"),
    ("heated-pool-nighttime-evaporation-heat-loss-cost", "heated pool evaporation overnight gas bill", "Heated Pools & Cool Nights: Double Cost of Water + Gas Heat Loss"),
    ("waterfalls-spillovers-and-deck-jets-evaporation-penalty", "pool waterfall fountain evaporation water loss", "How Waterfalls, Bubblers & Spillovers Spike Weekly Refill Bills"),
    ("automatic-pool-autofill-pros-cons-hidden-leak-risk", "automatic pool water leveler hiding leak", "Pool Autofill Valves: Convenience vs. Hidden $600 Water Leak Bills"),
    ("how-much-water-does-sand-filter-backwashing-waste", "how many gallons wasted backwashing pool filter", "How Much Water Does Backwashing a Sand or DE Filter Waste?"),
    ("cartridge-vs-sand-vs-de-filter-annual-water-loss", "cartridge vs sand filter water savings", "Cartridge vs. Sand vs. DE Filters: Annual Refill Water Comparison"),
    ("splash-out-water-loss-kids-pool-parties-cost", "pool splash out water loss per week", "Splash-Out & Wet-Body Carryout: Hidden Summer Refill Gallons"),
    ("winter-evaporation-and-mesh-vs-solid-safety-covers", "winter pool evaporation under mesh cover", "Winter Water Loss: Solid vs. Mesh Safety Covers in Freezing States"),
    ("rain-dilution-vs-evaporation-chemical-loss-math", "evaporation concentrates cya calcium pool", "Why Evaporation Leaves Salt, Calcium & CYA Behind (Scaling Math)"),
    ("partial-drain-and-refill-vs-reverse-osmosis-pool-water", "pool reverse osmosis vs drain and refill cost", "Pool Water Reverse Osmosis ($600–$1,200) vs. Drain & Refill Cost"),
    ("how-many-inches-should-pool-water-sit-on-skimmer", "ideal pool water level skimmer height", "Exact Skimmer Water Level Target to Prevent Pump Cavitation"),
    ("what-happens-when-evaporation-drops-water-below-skimmer", "pool water drops below skimmer pump damage", "What Happens If Evaporation Drops Water Below the Skimmer Throat?"),
    ("phoenix-and-las-vegas-annual-pool-evaporation-gallons", "phoenix las vegas annual pool evaporation gallons", "Phoenix & Las Vegas Pools: Losing 25,000+ Gallons a Year to Sky"),
    ("florida-rainy-season-vs-dry-winter-evaporation-balance", "florida pool evaporation rainy season vs winter", "Florida Pools: Why Dry Windy Winters Evaporate More Than Humid July"),
    ("california-san-diego-bay-area-coastal-evaporation-rates", "california coastal vs inland pool evaporation", "Coastal vs. Inland California Pool Evaporation & Tier-3 Refill Costs"),
    ("texas-dfw-austin-august-100f-evaporation-math", "texas august 100 degree pool evaporation", "Texas 100°F August Evaporation: Weekly Gallons & Solar Cover Payback"),
    ("colorado-altitude-dry-air-pool-evaporation-guide", "high altitude denver pool evaporation rate", "High-Altitude Dry Air: Why Denver Pools Lose Water Fast in Summer"),
    ("how-to-install-a-deck-mounted-pool-sentry-autofill", "how to set up pool sentry water leveler", "Setting Up a Deck-Mounted Float Leveler Safely Without Overflow"),
    ("smart-ultrasonic-autofill-vs-mechanical-float-valves", "levelsmart wireless autofill vs float valve", "Smart Ultrasonic Autofills vs. Mechanical Float Valves Compared"),
    ("why-a-solar-cover-reel-pays-for-itself-in-one-summer", "solar pool cover reel roi water savings", "Why Adding a Solar Cover Reel Doubles Real-World Water Savings"),
    ("vacuuming-to-waste-how-many-gallons-you-lose-per-minute", "vacuum to waste pool gallons lost per minute", "Vacuuming to Waste: How Many Gallons Your Main Pump Dumps Per Minute"),
    ("skimmer-weir-door-repair-stopping-false-evaporation-air", "broken skimmer weir door sucking air", "When a Stuck Skimmer Weir Door Mimics Low Water Level"),
    ("using-skimmer-socks-to-cut-filter-backwash-water-waste", "skimmer socks reduce backwashing save water", "How $10 Skimmer Socks Save Hundreds of Backwash Gallons a Season"),
    ("detecting-hydrostatic-valve-and-main-drain-leaks", "pool main drain hydrostatic valve leak test", "Hydrostatic Valve & Main Drain Leaks: Dye Test & Refill Impact"),
    ("how-to-dye-test-skimmers-and-return-fittings", "pool skimmer leak dye test kit guide", "Step-by-Step Dye Test for Skimmer Cracks & Return Fitting Leaks"),
    ("how-much-water-does-a-15x30-pool-lose-every-month", "15x30 pool monthly evaporation gallons cost", "Monthly Evaporation Loss & Refill Cost for a 15x30 ft Pool"),
    ("how-much-water-does-an-18x36-pool-lose-every-month", "18x36 pool monthly evaporation gallons cost", "Monthly Evaporation Loss & Refill Cost for an 18x36 ft Pool"),
    ("how-much-water-does-a-24ft-round-pool-lose-monthly", "24ft round pool monthly evaporation gallons", "Monthly Evaporation & Refill Cost for a 24 ft Round Pool"),
    ("saltwater-pool-evaporation-do-you-lose-salt", "does salt evaporate from saltwater pool", "Does Salt Evaporate? Why Top-Offs Don't Need Extra Salt Bags"),
    ("liquid-chlorine-evaporation-vs-uv-degradation", "sunlight chlorine burn off vs water evaporation", "UV Chlorine Burn-Off vs. Water Evaporation: Double Cover Benefits"),
    ("windbreak-hedges-and-fences-to-cut-pool-evaporation", "backyard windbreak fence cut pool evaporation", "How Privacy Fences & Hedges Cut Backyard Pool Evaporation by 30%"),
    ("automatic-safety-cover-water-and-heating-savings", "automatic vinyl safety cover water savings", "Automatic Track Safety Covers: Evaporation & Chemical Savings Math"),
    ("checking-multiport-valve-spider-gasket-for-waste-line-leaks", "multiport valve spider gasket leaking to waste", "The Silent $200/Month Leak: Worn Multiport Valve Waste Gaskets"),
    ("how-to-track-monthly-pool-top-offs-with-hose-meter", "track pool top off water with hose flow meter", "Logging Weekly Pool Top-Offs With a $30 Flow Meter to Catch Leaks"),
    ("pool-autofill-overrun-timer-prevents-1000-utility-bill", "limit pool autofill run time smart valve", "Pairing an Autofill With a Smart Shutoff Timer to Cap Max Daily Flow"),
    ("evaporation-vs-splash-out-in-above-ground-frame-pools", "above ground pool water loss evaporation splash", "Evaporation vs. Splash-Out in 15–18 ft Above-Ground Frame Pools"),
    ("hot-tub-and-swim-spa-evaporation-loss-costs", "hot tub swim spa evaporation water loss", "Hot Tub & Swim Spa Evaporation: Why 102°F Water Drops Fast"),
    ("closing-water-level-math-lowering-below-skimmer-for-winter", "lower pool water below skimmer winterizing gallons", "Winterizing Water Drop Math: How Many Gallons to Drain Before Freeze"),
    ("reclaiming-rainwater-from-pool-deck-or-cover-safely", "pumping rain off winter cover into pool", "Should You Pump Clean Winter Cover Rainwater Back Into the Pool?"),
    ("annual-evaporation-bill-for-unheated-vs-heated-pools", "heated vs unheated pool annual evaporation bill", "Unheated vs. 84°F Heated Pool: Annual Evaporation Bill Compared"),
]
for sl, kw, title in EVAP_TOPICS:
    add_entry(sl, "pool-evaporation-and-refill-cost-guides", False, False, kw, "evaporation-refill", title, f"Data-driven evaporation and leak-control guide covering {kw}.", ["sun2solar-12mil-rect-16x32", "pool-sentry-m3000-leveler", "flume-2-smart-water-monitor"])

# ==============================================================================
# 6. 55 SEASONAL POOL MAINTENANCE COSTS GUIDES
# ==============================================================================
SEASONAL_TOPICS = [
    ("average-annual-cost-to-maintain-an-inground-pool-us", "average annual cost to maintain inground pool us", "Average Annual Cost to Maintain an Inground Pool in the US (2026)"),
    ("average-annual-cost-to-maintain-above-ground-pool", "annual cost to maintain above ground pool", "How Much Does an Above-Ground Pool Cost Per Summer Season?"),
    ("monthly-pool-maintenance-budget-4-month-vs-12-month-season", "monthly pool maintenance cost summer vs year round", "Monthly Pool Budget: 4-Month Northeast vs. 12-Month Sunbelt"),
    ("variable-speed-vs-single-speed-pool-pump-electricity-cost", "variable speed vs single speed pool pump kwh cost", "Variable-Speed vs. Single-Speed Pool Pump: Monthly kWh Savings"),
    ("saltwater-vs-chlorine-pool-5-year-total-ownership-cost", "saltwater vs chlorine pool 5 year cost comparison", "Saltwater vs. Liquid Chlorine vs. Tabs: 5-Year US Ownership Cost"),
    ("diy-pool-maintenance-vs-hiring-weekly-pool-service", "diy pool maintenance vs weekly pool service cost", "DIY Pool Care vs. $180–$260/Month Pool Service: Annual Savings"),
    ("spring-pool-opening-cost-chemicals-water-and-labor", "spring pool opening cost diy vs pro", "Spring Pool Opening Cost Breakdown: Refill Water, Shock & Startup"),
    ("fall-pool-closing-and-winterizing-cost-breakdown", "fall pool closing winterizing cost us", "Fall Pool Closing & Winterizing Costs: DIY Kit vs. Pool Pro"),
    ("how-much-electricity-does-a-pool-heater-or-heat-pump-use", "pool gas heater vs heat pump monthly cost", "Gas Heater vs. Electric Heat Pump: Monthly Swim-Season Cost"),
    ("annual-water-cost-for-pool-refills-and-backwashing", "annual water bill increase from swimming pool", "How Much Does a Swimming Pool Add to Your Annual Water Bill?"),
    ("gunite-plaster-pool-10-year-maintenance-and-resurface-budget", "gunite plaster pool 10 year maintenance cost", "Gunite & Plaster Pools: Annual Upkeep + Resurfacing Reserve Budget"),
    ("vinyl-liner-pool-10-year-maintenance-and-liner-cost", "vinyl liner pool annual cost liner replacement", "Vinyl Liner Pools: Annual Upkeep + 10-Year Liner & Water Replacement"),
    ("fiberglass-pool-10-year-maintenance-cost-advantage", "fiberglass pool annual maintenance cost", "Fiberglass Pools: Why Chemical, Water & Electricity Costs Run Lower"),
    ("cost-to-maintain-a-10000-gallon-pool-per-season", "cost to maintain 10000 gallon pool", "Monthly & Seasonal Cost to Maintain a 10,000-Gallon Pool"),
    ("cost-to-maintain-a-15000-gallon-pool-per-season", "cost to maintain 15000 gallon pool", "Monthly & Seasonal Cost to Maintain a 15,000-Gallon Pool"),
    ("cost-to-maintain-a-20000-gallon-pool-per-season", "cost to maintain 20000 gallon pool", "Monthly & Seasonal Cost to Maintain a 20,000-Gallon Pool"),
    ("cost-to-maintain-a-25000-gallon-pool-per-season", "cost to maintain 25000 gallon pool", "Monthly & Seasonal Cost to Maintain a 25,000-Gallon Pool"),
    ("cost-to-maintain-a-30000-gallon-pool-per-season", "cost to maintain 30000 gallon pool", "Monthly & Seasonal Cost to Maintain a 30,000-Gallon Pool"),
    ("cost-to-run-a-15ft-or-18ft-round-intex-pool-all-summer", "cost to run intex pool all summer electric water", "Total Summer Cost to Fill & Run a 15ft or 18ft Intex Frame Pool"),
    ("how-often-should-you-drain-and-refill-a-swimming-pool", "how often drain and refill swimming pool years", "How Often Should You Drain & Refill Your Pool? (3–7 Year CYA/TDS Math)"),
    ("partial-drain-for-high-cya-cost-vs-extra-chlorine-cost", "high cya chlorine cost vs partial drain refill", "High CYA Cost Trap: Paying $180 Refill vs. $450 Extra Chlorine"),
    ("calcium-hardness-buildup-when-to-dilute-hard-water-pools", "high calcium hardness drain and refill cost", "Calcium Scaling in Sunbelt Pools: When Partial Refilling Saves Equipment"),
    ("green-swamp-pool-slam-chemical-cost-vs-drain-and-refill", "green algae pool slam cost vs drain and refill", "Green Swamp Pool: $220 Chemical SLAM vs. Drain-and-Refill Cost"),
    ("liquid-chlorine-vs-trichlor-tabs-cost-per-ppm-added", "liquid chlorine vs trichlor tablets cost per ppm", "Liquid Chlorine vs. Trichlor Tablets: True Cost Per 10 ppm Free Chlorine"),
    ("salt-cell-replacement-cost-amortized-per-season", "saltwater chlorinator cell replacement cost per year", "Hidden Salt Pool Expense: Amortizing a $900 Salt Cell Across Seasons"),
    ("pool-filter-cartridge-replacement-and-cleaning-costs", "pool filter cartridge replacement cost per year", "Annual Pool Filter Costs: Cartridge Replacement vs. Sand & DE Media"),
    ("how-much-does-a-pool-robovac-save-in-pump-electricity", "robotic pool cleaner vs pressure cleaner kwh cost", "Robotic Pool Cleaner vs. Booster Pump Cleaner: Annual kWh Savings"),
    ("pool-pump-runtime-hours-calculator-formula-for-summer", "how many hours run pool pump per day cost", "How Many Hours to Run Your Pool Pump Daily Without Wasting kWh"),
    ("off-peak-time-of-use-pool-pump-scheduling-savings", "run pool pump off peak hours electricity savings", "Cutting Pool Pump Electricity 45% With Off-Peak TOU Scheduling"),
    ("cost-to-maintain-a-pool-in-phoenix-and-arizona", "cost to maintain a pool in phoenix arizona", "Annual Pool Maintenance & Evaporation Water Cost in Phoenix, AZ"),
    ("cost-to-maintain-a-pool-in-miami-orlando-and-tampa", "cost to maintain a pool in florida year round", "Year-Round Pool Maintenance & Refill Budget in Florida"),
    ("cost-to-maintain-a-pool-in-dallas-houston-and-austin", "cost to maintain a pool in texas per year", "Annual Pool Ownership & Water Budget in Texas (DFW, Houston, Austin)"),
    ("cost-to-maintain-a-pool-in-california-la-san-diego", "cost to maintain a pool in southern california", "California Pool Maintenance Costs: High Tier Water & Electric Rates"),
    ("cost-to-maintain-a-pool-in-northeast-ny-nj-pa-ma", "cost to maintain a pool in northeast summer season", "4-Month Summer Pool Budget in NY, NJ, PA & Massachusetts"),
    ("cost-to-maintain-a-pool-in-midwest-il-oh-mi-mn", "cost to maintain a pool in midwest summer", "Midwest Pool Ownership Budget: Opening, Closing & Water Costs"),
    ("seasonal-hot-tub-and-swim-spa-water-change-cost", "hot tub water change cost per year electricity", "Hot Tub & Swim Spa Quarterly Drain-and-Refill Costs + Heating"),
    ("stock-tank-pool-summer-maintenance-and-water-budget", "stock tank pool summer maintenance cost", "8ft & 10ft Stock Tank Pool: Water Swap vs. Mini-Pump Filter Budget"),
    ("plunge-pool-and-spool-annual-operating-cost", "backyard plunge pool annual maintenance cost", "Backyard Plunge Pools & Spools: Why Operating Costs Drop 60%"),
    ("mineral-cartridge-and-uv-ozone-sanitizers-real-cost", "uv ozone mineral pool sanitizer annual cost", "UV, Ozone & Mineral Systems: Do They Lower Chlorine Costs Enough?"),
    ("winter-algaecide-and-chemical-kit-vs-opening-green", "winterizing chemical kit vs spring algae cleanup", "Does a $60 Winterizing Kit Save $250 in Spring Opening Chemicals?"),
    ("pool-heater-bypass-valve-pump-efficiency-savings", "pool heater bypass valve flow electricity savings", "Adding a Heater Bypass Valve to Lower Pump RPM & Save Electricity"),
    ("how-much-does-acid-washing-a-plaster-pool-cost", "acid wash plaster pool cost plus water refill", "Acid Washing a Plaster Pool: Service Cost + Full Refill Water Bill"),
    ("pool-homeowners-insurance-premium-increase-us", "does a swimming pool increase homeowners insurance cost", "How a Backyard Pool Affects US Homeowners Insurance Premiums"),
    ("solar-pool-heating-panels-vs-electric-heat-pump-roi", "solar pool heater panels vs heat pump roi", "Rooftop Solar Pool Heating vs. Heat Pump: 5-Year Cost Breakdown"),
    ("automated-orp-ph-dosing-controllers-for-home-pools", "automated ph chlorine feeder home pool cost", "Automated pH & Liquid Chlorine Feeders: Cost vs. Weekly Hassle"),
    ("smart-pool-monitors-waterguru-sutro-annual-cartridge-cost", "waterguru vs sutro annual subscription reagent cost", "Smart Pool Monitors: Hardware + Annual Cartridge Costs vs. Drop Kits"),
    ("how-much-to-budget-for-pool-test-kit-reagent-refills", "annual pool test kit reagent replacement cost", "Annual Cost of Taylor FAS-DPD Reagents vs. Retail Pool Store Trips"),
    ("hidden-cost-of-free-pool-store-water-testing-upsells", "pool store free water testing chemical upsells", "The Hidden $400/Season Cost of 'Free' Pool Store Chemical Upsells"),
    ("borates-in-pool-water-cost-vs-ph-and-chlorine-savings", "adding borates to pool cost vs ph acid savings", "Adding 50 ppm Borates: Upfront Cost vs. Season-Long pH Stability"),
    ("enzyme-and-phosphate-remover-budgets-needed-or-optional", "do pools need enzymes and phosphate removers cost", "Enzymes & Phosphate Removers: When They Pay Off vs. Wasted Spend"),
    ("converting-from-baquacil-biguanide-to-chlorine-cost", "convert baquacil to chlorine drain refill cost", "Converting Baquacil to Chlorine: Full Drain-and-Refill Cost Math"),
    ("converting-chlorine-pool-to-saltwater-first-year-budget", "convert chlorine pool to saltwater cost", "Chlorine-to-Saltwater Conversion: Generator, Salt Bags & Water Math"),
    ("draining-and-replacing-an-above-ground-pool-liner-cost", "above ground pool liner replacement plus water cost", "Replacing an Above-Ground Liner: Vinyl + New Fill Water Budget"),
    ("first-year-new-pool-owner-equipment-and-water-budget", "first year pool ownership total cost checklist", "First-Year New Pool Owner Budget: Test Kits, Gear, Water & Chems"),
    ("selling-a-home-with-a-pool-pre-listing-water-prep-cost", "pre listing pool cleanup water balance cost", "Pre-Listing Pool Refresh Cost Before a Home Inspection"),
]
for sl, kw, title in SEASONAL_TOPICS:
    add_entry(sl, "seasonal-pool-maintenance-costs", False, False, kw, "seasonal-maintenance", title, f"Complete US pool cost analysis covering {kw}.", ["sun2solar-12mil-rect-16x32", "taylor-k2006c-fas-dpd-kit", "little-giant-apcp-1700-pump"])

# ==============================================================================
# 7. 50 FRESH-FILL WATER CHEMISTRY & STARTUP GUIDES
# ==============================================================================
STARTUP_TOPICS = [
    ("fresh-fill-pool-startup-order-of-chemicals", "fresh fill pool chemical startup order", "Fresh-Fill Pool Chemical Startup: Exact Order to Add Everything"),
    ("how-much-stabilizer-cya-to-add-to-fresh-filled-pool", "how much cya stabilizer to add to new pool", "How Much CYA Stabilizer to Add to a Freshly Filled Pool (By Gallons)"),
    ("how-much-salt-to-add-to-new-saltwater-pool-fill", "how many bags of salt for fresh filled pool", "Salt Bag Chart: Exact 40-lb Bags Needed for a Fresh Pool Fill"),
    ("npc-28-day-startup-guide-for-new-plaster-pools", "new plaster pool 28 day startup chemistry", "New Plaster & Pebble Pool 28-Day Startup Water Chemistry Guide"),
    ("when-to-turn-on-saltwater-generator-after-fresh-fill", "when turn on salt cell after filling new pool", "Why You Must Wait 24 Hours (or 28 Days on Plaster) Before Salt Startup"),
    ("adding-chlorine-to-fresh-fill-tap-water-first-day", "first chlorine shock dose freshly filled pool", "Day-1 Chlorine Dose for Fresh Tap Water (Before & After CYA)"),
    ("testing-tap-water-ph-ta-calcium-before-filling-pool", "test fill hose tap water before filling pool", "Why You Should Test Your Garden Hose Tap Water Before Filling"),
    ("adjusting-total-alkalinity-first-on-fresh-filled-pool", "raise or lower alkalinity first fresh pool fill", "Total Alkalinity First: Preventing Wild pH Bounce on Fresh Fills"),
    ("how-to-lower-high-ta-and-ph-in-hard-municipal-fills", "lower high alkalinity muriatic acid aeration", "Lowering High Alkalinity (160+ ppm) in Hard Municipal Fill Water"),
    ("how-to-raise-calcium-hardness-in-soft-fill-water", "raise calcium hardness fresh plaster fiberglass fill", "Raising Calcium Hardness in Soft Tap Water to Protect Plaster"),
    ("dosing-metal-sequestrant-when-filling-from-well", "when to add metal sequestrant well water pool", "Exact Timing for Metal Sequestering Agents on Well-Water Fills"),
    ("why-fresh-well-water-turns-green-right-after-shock", "fresh well water pool turned green after shock", "Why Fresh Well Water Turns Clear Green Right After Your First Shock"),
    ("why-fresh-well-water-turns-brown-orange-from-iron", "well water pool turned brown orange iron", "Rusty Brown Fresh Fill? Oxidized Iron Removal & Filter Recovery"),
    ("using-flocculant-vs-clarifier-on-cloudy-fresh-fills", "cloudy freshly filled pool flocculant vs clarifier", "Cloudy Water Right After Filling: Calcium Dust vs. Fine Silt"),
    ("liquid-stabilizer-vs-granular-cya-sock-method", "liquid cya vs granular cyanuric acid sock", "Liquid Stabilizer vs. Granular CYA in a Skimmer Sock (Cost & Speed)"),
    ("startup-chemistry-for-above-ground-vinyl-liner-pools", "above ground vinyl pool startup chemicals", "Fresh-Fill Startup Chemistry for Above-Ground & Frame Pools"),
    ("startup-chemistry-for-fiberglass-pools-calcium-needs", "fiberglass pool fresh fill calcium hardness level", "Fiberglass Fresh-Fill Chemistry: Why 200+ ppm Calcium Still Matters"),
    ("startup-chemistry-for-vinyl-inground-pools-lsi-balance", "inground vinyl pool startup ph calcium", "Inground Vinyl Liner Startup Targets: pH, Alkalinity & Chlorine"),
    ("lsi-langelier-saturation-index-on-fresh-fill-water", "pool lsi saturation index fresh fill water", "Using the Langelier Saturation Index (LSI) on Fresh Fill Water"),
    ("municipal-chloramine-water-and-combined-chlorine-readings", "city water chloramines combined chlorine startup", "Why Fresh City Water Reads 1.5 ppm Combined Chlorine Immediately"),
    ("how-to-neutralize-excess-chlorine-before-draining-pool", "neutralize pool chlorine sodium thiosulfate drain", "Neutralizing Chlorine With Sodium Thiosulfate Before Draining"),
    ("testing-salt-ppm-with-drop-kit-vs-salt-cell-display", "taylor k1766 vs salt cell ppm reading difference", "Why Your Salt Cell Display Disagrees With Your K-1766 Drop Test"),
    ("how-long-to-run-pump-after-adding-fresh-fill-chemicals", "how long run pool pump after startup chemicals", "Pump Circulation Hours During the First 72 Hours of Pool Startup"),
    ("can-you-add-salt-and-stabilizer-at-the-same-time", "add pool salt and cya stabilizer same day", "Can You Add Pool Salt, CYA, and Calcium on the Same Day?"),
    ("brushing-new-plaster-twice-daily-dust-control-math", "brushing new plaster pool startup schedule", "Brushing Plaster Dust During Startup: Why It Prevents Permanent Scale"),
    ("startup-chemical-cost-for-10000-gallon-pool", "fresh fill startup chemical cost 10000 gallons", "Exact Startup Chemical Shopping List & Cost for 10,000 Gallons"),
    ("startup-chemical-cost-for-15000-gallon-pool", "fresh fill startup chemical cost 15000 gallons", "Exact Startup Chemical Shopping List & Cost for 15,000 Gallons"),
    ("startup-chemical-cost-for-20000-gallon-pool", "fresh fill startup chemical cost 20000 gallons", "Exact Startup Chemical Shopping List & Cost for 20,000 Gallons"),
    ("startup-chemical-cost-for-25000-gallon-pool", "fresh fill startup chemical cost 25000 gallons", "Exact Startup Chemical Shopping List & Cost for 25,000 Gallons"),
    ("what-happens-if-you-swim-before-balancing-fresh-water", "swim in freshly filled pool before chemicals", "Can Kids Swim Right After Filling With Tap Water Before Balancing?"),
    ("fixing-high-ph-bounce-during-first-month-of-new-plaster", "new plaster high ph bounce muriatic acid", "Managing Daily pH Rise During Month 1 of a New Plaster Cure"),
    ("using-muriatic-acid-vs-dry-acid-in-saltwater-pools", "muriatic acid vs dry acid sodium bisulfate salt pool", "Muriatic Acid vs. Dry Acid: Why Salt Cells Prefer Muriatic Acid"),
    ("baking-soda-vs-soda-ash-for-raising-ta-vs-ph", "baking soda vs soda ash pool fresh fill", "Baking Soda vs. Soda Ash on Fresh Fills: Never Confuse Them"),
    ("startup-water-chemistry-for-350-to-500-gallon-hot-tubs", "fresh fill hot tub startup chemicals guide", "Fresh-Fill Startup Chemistry for 350–500 Gallon Hot Tubs & Spas"),
    ("shocking-a-fresh-fill-with-bleach-vs-cal-hypo-vs-dichlor", "liquid bleach vs cal hypo vs dichlor fresh fill", "Liquid Chlorine vs. Cal-Hypo vs. Dichlor for Fresh Pool Startup"),
    ("why-hard-fill-water-should-avoid-cal-hypo-shock", "hard calcium water avoid cal hypo shock", "Why High-Calcium Fill Water Should Avoid Cal-Hypo Shock"),
    ("phosphate-levels-in-fresh-city-water-orthophosphates", "municipal water phosphates pool startup algae", "Why Some City Tap Water Comes With 1,000+ ppb Phosphates Built In"),
    ("how-to-dissolve-pool-salt-without-staining-pool-floor", "pour pool salt without staining plaster vinyl", "Adding 40-lb Salt Bags Without Etching Plaster or Bleaching Vinyl"),
    ("using-fas-dpd-vs-oto-yellow-drops-during-startup", "fas dpd vs oto yellow chlorine test startup", "Why Cheap OTO Yellow Drop Kits Fail During Fresh-Fill Startups"),
    ("how-to-store-startup-liquid-chlorine-and-muriatic-acid", "store liquid chlorine muriatic acid pool safety", "Safe Garage vs. Shed Storage for Liquid Chlorine & Muriatic Acid"),
    ("de-filter-startup-powder-coating-amount-on-fresh-fill", "how much de powder after fresh fill clean filter", "Exact DE Powder Dosage When Starting Up a Clean Fresh-Filled Pool"),
    ("winter-refill-startup-when-pool-water-is-below-55f", "cold water pool startup chemistry below 55f", "Cold-Water Startup Chemistry (<55°F): Why Salt Cells Won't Run"),
    ("iron-staining-test-vitamin-c-tablet-diagnostic", "vitamin c test iron stain fresh pool fill", "The 10-Second Vitamin C Tablet Test for Fresh-Fill Pool Stains"),
    ("how-much-acid-needed-for-1-ppm-ta-drop-or-0-2-ph", "muriatic acid dosing math per 10000 gallons", "Exact Muriatic Acid Dosing Chart Per 10,000 Gallons"),
    ("how-long-after-adding-cya-should-you-retest-levels", "when to retest cya stabilizer after adding", "Why CYA Takes 48 Hours to Read Accurately on a Test Kit"),
    ("preventing-calcium-cloudiness-when-adding-soda-ash", "pool turned milky white after adding soda ash", "Avoid Milky Calcium Clouding When Raising Fresh-Fill pH"),
    ("startup-checklist-after-partial-50-percent-drain-and-refill", "rebalancing pool after 50 percent drain refill", "Chemical Rebalancing Math After a 50% Partial Drain & Refill"),
    ("checking-pool-heater-copper-exchanger-after-low-ph-fill", "low ph tap water corroding pool heater copper", "How Unbalanced Low-pH Fill Water Damages Copper Pool Heaters"),
    ("fresh-fill-chemistry-differences-arizona-vs-pacific-northwest", "arizona hard tap water vs seattle soft water pool", "Hard Southwest Tap Water vs. Soft Northwest Tap Water Startups"),
    ("printable-7-day-fresh-pool-fill-startup-log", "7 day pool fill chemical startup schedule", "Day-1 to Day-7 Fresh Pool Fill Startup Schedule & Target Ranges"),
]
for sl, kw, title in STARTUP_TOPICS:
    add_entry(sl, "fresh-fill-water-chemistry-and-startup", False, False, kw, "fresh-fill-chemistry", title, f"Accurate chemical startup guide covering {kw}.", ["taylor-k2006c-fas-dpd-kit", "puri-tech-stabilizer-cya-7lb", "jacks-magic-purple-stuff"])

# ==============================================================================
# 8. 35 UTILITY SEWER CREDITS & DROUGHT RULES GUIDES
# ==============================================================================
UTILITY_TOPICS = [
    ("how-to-apply-for-a-pool-fill-sewer-credit-in-us-cities", "how to get pool fill sewer credit water bill", "How to Get a Pool-Fill Sewer Credit on Your US Water Bill"),
    ("what-is-a-ccf-or-hcf-on-a-us-water-bill", "what is ccf hcf gallons on water bill", "What Is a CCF / HCF on Your Water Bill? (748-Gallon Conversion)"),
    ("ccf-vs-1000-gallons-converting-city-water-rates", "convert ccf rate to cost per 1000 gallons", "Converting $/CCF Water Rates to $/1,000 Gallons for Pool Math"),
    ("winter-quarter-averaging-explained-for-pool-owners", "winter quarter averaging sewer bill pool fill", "Winter Sewer Averaging Explained: Best Months to Fill Your Pool"),
    ("installing-a-second-irrigation-or-pool-deduct-submeter", "second water meter deduct meter pool fill cost", "Installing a Deduct Submeter for Pool Fills: Cost vs. Payback"),
    ("why-photo-proof-of-hose-flow-meter-wins-sewer-adjustments", "hose flow meter proof for city sewer rebate", "Why Timestamped Hose Flow Meter Photos Win Sewer Adjustments"),
    ("tiered-water-billing-how-splitting-fills-across-cycles-saves", "split pool fill across two water billing cycles", "Splitting a 20,000-Gal Fill Across Two Billing Cycles to Dodge Tier 4"),
    ("minimum-gallon-threshold-for-city-pool-sewer-credits", "minimum gallons required for pool sewer adjustment", "Why Most Cities Require 5,000+ Gallons for a Sewer Adjustment"),
    ("california-stage-2-and-stage-3-drought-pool-fill-rules", "california drought stage 2 3 pool filling rules", "California Drought Stages: When Pool Filling & Draining Are Restricted"),
    ("arizona-and-nevada-drought-excessive-use-surcharges", "las vegas phoenix drought surcharge pool fill", "Las Vegas & Phoenix Drought Surcharges on High-Volume Pool Fills"),
    ("texas-stage-2-watering-restrictions-pool-exemptions", "texas stage 2 drought rules swimming pool fill", "Texas Stage 2 Watering Rules: Pool Top-Off & Liner Exemptions"),
    ("florida-water-management-district-pool-fill-rules", "florida sfwmd swfwmd pool filling restrictions", "Florida Water Management Rules: Filling Pools on Restricted Days"),
    ("is-it-legal-to-drain-chlorinated-pool-water-to-the-street", "legal to drain pool water to street storm drain", "Is It Legal to Drain Chlorinated Pool Water Into a Storm Drain?"),
    ("draining-a-saltwater-pool-city-sewer-vs-storm-drain-rules", "where to drain saltwater pool legally city rules", "Where Can You Legally Drain a Saltwater Pool? (Sanitary vs. Storm)"),
    ("sanitary-cleanout-vs-lawn-discharge-when-lowering-pool", "drain pool into sanitary sewer cleanout or lawn", "Using Your Home Sewer Cleanout vs. Lawn When Draining Pool Water"),
    ("how-to-avoid-hoa-fines-for-street-pool-draining", "hoa fine draining pool water into street", "Avoiding HOA & Municipal Fines When Draining a Pool for Repairs"),
    ("how-to-read-your-outdoor-water-meter-before-and-after-fill", "read water meter cubic feet gallons before filling pool", "How to Read Your Curb Water Meter Before & After Filling a Pool"),
    ("smart-ami-water-meter-alerts-preventing-false-leak-shutoffs", "ami smart water meter leak alert during pool fill", "Smart AMI Water Meters: Notifying Your Utility Before 24h Pool Fills"),
    ("utility-rebates-for-variable-speed-pool-pumps-and-covers", "utility rebate variable speed pool pump solar cover", "US Utility Rebates for Variable-Speed Pool Pumps & Solar Covers"),
    ("property-tax-and-water-district-surcharges-in-municipal-bills", "hidden fixed fees vs volumetric rate water bill", "Fixed Base Fees vs. Volumetric Water Tiers: True Marginal Fill Cost"),
    ("sewer-credit-rules-for-partial-cya-drains-vs-full-fills", "sewer credit partial drain and refill pool", "Do Cities Grant Sewer Credits for 50% Partial CYA Drain-and-Refills?"),
    ("how-often-utilities-allow-a-pool-fill-sewer-rebate", "once a year vs every 3 years pool sewer credit", "Annual vs. Once-Every-3-Years Sewer Credit Limits by City Type"),
    ("municipal-permit-requirements-before-emptying-inground-pool", "permit required to drain inground pool city", "Cities That Require a Free Drain Permit Before Emptying a Pool"),
    ("hydrostatic-pop-up-risk-high-water-table-drain-rules", "pool popping out of ground high water table drain", "High Water Table Warning: Never Fully Drain Without Hydrostatic Check"),
    ("calculating-sewer-credit-dollars-before-you-call-utility", "calculate pool fill sewer credit savings amount", "How to Calculate Your Exact Sewer Credit Savings Before Calling"),
    ("documenting-vinyl-liner-leak-for-emergency-water-leak-credit", "water leak adjustment form torn pool liner", "Can You Claim a Utility Leak Adjustment for a Torn Pool Liner?"),
    ("seasonal-deduct-meter-installation-cost-and-permit-steps", "irrigation deduct meter installation cost permit", "Is a $450 Deduct Submeter Worth It for Pool Owners? (Payback Math)"),
    ("apartment-and-hoa-shared-pool-commercial-water-tier-rates", "hoa community pool commercial water rate fill cost", "HOA & Community Pools: Commercial Water Tiers & Fill Costs"),
    ("well-permitting-and-groundwater-pumping-limits-for-pools", "groundwater drought rules private well pool fill", "Private Well Groundwater Advisories During Severe Summer Droughts"),
    ("how-to-spot-a-billing-tier-jump-after-filling-a-pool", "high water bill tier jump month after pool fill", "Reading the Month-After Water Bill to Confirm Your Tier & Credit"),
    ("negotiating-a-one-time-courtesy-tier-waiver-after-repair", "utility courtesy waiver high tier water bill pool", "Requesting a Courtesy Tier Waiver After a Structural Pool Repair"),
    ("why-sewer-rates-exceed-water-rates-in-most-us-cities", "why sewer rate higher than water rate us bills", "Why Wastewater Rates Exceed Fresh Water Rates Across the US"),
    ("comparing-stormwater-fees-vs-metered-sewer-fees", "stormwater fee vs metered sewer fee water bill", "Metered Sewer Charges vs. Flat Stormwater Fees on Pool Bills"),
    ("fire-hydrant-filling-illegal-without-utility-meter-permit", "illegal to fill pool from fire hydrant fine", "Why Tapping a Street Hydrant Without a Utility Permit Draws $1,000+ Fines"),
    ("pool-fill-water-conservation-tips-that-satisfy-city-rules", "water conservation checklist pool owners us", "7 Water-Saving Habits That Cut Pool Refills & Satisfy City Rules"),
]
for sl, kw, title in UTILITY_TOPICS:
    add_entry(sl, "utility-sewer-credits-and-drought-rules", False, False, kw, "utility-sewer-credits", title, f"US water utility billing and compliance guide covering {kw}.", ["restmo-brass-water-flow-meter", "little-giant-apcp-1700-pump", "backwash-discharge-hose-1-5in-50ft"])

# ==============================================================================
# 9–13. 300 EXCLUSIVE TRANSACTIONAL AMAZON PAGES (60 + 60 + 65 + 60 + 55)
# ==============================================================================
# Helper to expand SKU reviews, VS battles, and curated roundups cleanly with 0 overlap.

# Category 9: water-flow-meters-and-smart-monitors (60)
c9_prods = PRODS_BY_CAT["water-flow-meters-and-smart-monitors"]  # 18 products
for pid in c9_prods:
    p = next(x for x in PRODUCTS if x["id"] == pid)
    add_entry(
        slug=f"{pid}-review-for-pool-filling",
        pillar="water-flow-meters-and-smart-monitors",
        is_pillar=False,
        is_transactional=True,
        primary_kw=f"{p['title'].split('(')[0].strip().lower()} pool fill review",
        intent="amazon-sku-review",
        title=f"{p['brand']} {pid.replace('-', ' ').title()[:34]}: Pool Fill Review",
        angle=f"Amazon US product review evaluating {p['title']} for pool fill gallon accuracy, GPM flow restriction, and sewer credit logging.",
        prod_ids=[pid],
    )

C9_VS = [
    ("restmo-brass-vs-restmo-wifi-water-flow-meter", "restmo brass vs restmo wifi water flow meter", "RESTMO Brass LCD vs. RESTMO Wi-Fi Flow Meter: Which Should You Buy?", ["restmo-brass-water-flow-meter", "restmo-wifi-smart-water-meter"]),
    ("restmo-vs-rainpoint-brass-water-flow-meter", "restmo vs rainpoint water flow meter comparison", "RESTMO vs. RainPoint Brass Flow Meter: Accuracy & Thread Durability", ["restmo-brass-water-flow-meter", "rainpoint-brass-lcd-flow-meter"]),
    ("restmo-wifi-vs-rainpoint-wifi-flow-meter", "restmo wifi vs rainpoint wifi flow meter", "RESTMO Wi-Fi vs. RainPoint Wi-Fi Flow Meter for Pool Fills", ["restmo-wifi-smart-water-meter", "rainpoint-wifi-flow-meter"]),
    ("restmo-brass-vs-orbit-hose-end-water-meter", "restmo brass vs orbit hose end water meter", "RESTMO Brass vs. Orbit 56040 Hose Meter: Brass vs. Polymer", ["restmo-brass-water-flow-meter", "orbit-hose-end-water-meter"]),
    ("restmo-vs-diivoo-digital-water-flow-meter", "restmo vs diivoo digital water flow meter", "RESTMO vs. Diivoo Brass Flow Meter: Display & GPM Comparison", ["restmo-brass-water-flow-meter", "diivoo-digital-flow-meter"]),
    ("flume-2-vs-moen-flo-smart-water-monitor", "flume 2 vs moen flo for pool leak detection", "Flume 2 vs. Moen Flo: Best Smart Monitor for Catching Pool Leaks", ["flume-2-smart-water-monitor", "moen-flo-smart-water-shutoff"]),
    ("flume-2-vs-phyn-plus-smart-water-monitor", "flume 2 vs phyn plus pool autofill leak", "Flume 2 vs. Phyn Plus: No-Plumbing Strap vs. Inline Ultrasonic", ["flume-2-smart-water-monitor", "phyn-plus-smart-water-assistant"]),
    ("flume-2-vs-restmo-flow-meter-for-pool-fills", "flume 2 vs hose flow meter pool fill tracking", "Flume 2 Meter Strap vs. Hose-End Flow Meter for Pool Fills", ["flume-2-smart-water-monitor", "restmo-brass-water-flow-meter"]),
    ("gpi-tm075-vs-fill-rite-digital-turbine-meter", "gpi tm075 vs fill rite water flow meter", "GPI TM075 vs. Fill-Rite Digital Turbine Meter for High-Flow Fills", ["gpi-tm075-digital-turbine-meter", "fill-rite-digital-inline-meter"]),
    ("gpi-tm075-vs-restmo-brass-flow-meter", "gpi tm075 vs restmo hose flow meter", "GPI TM075 Turbine vs. RESTMO Hose Meter: 20 GPM Dual-Hose Test", ["gpi-tm075-digital-turbine-meter", "restmo-brass-water-flow-meter"]),
    ("gardena-aquacount-vs-save-a-drop-water-meter", "gardena aquacount vs save a drop water meter", "Gardena AquaCount vs. Save A Drop Meter for Pool Top-Offs", ["gardena-aquacount-water-meter", "save-a-drop-water-meter"]),
    ("orbit-hose-meter-vs-save-a-drop-p0550", "orbit 56040 vs save a drop p0550 water meter", "Orbit 56040 vs. Save A Drop P0550: Entry-Level Gallon Meters", ["orbit-hose-end-water-meter", "save-a-drop-water-meter"]),
    ("restmo-o-flow-vs-restmo-standard-brass-meter", "restmo o flow vs standard restmo brass meter", "RESTMO O-Flow Flip Screen vs. Standard RESTMO Brass Meter", ["restmo-o-flow-digital-meter", "restmo-brass-water-flow-meter"]),
    ("moen-flo-vs-phyn-plus-2nd-gen-pool-homes", "moen flo vs phyn plus 2nd gen pool home", "Moen Flo vs. Phyn Plus 2nd Gen for Homes With Swimming Pools", ["moen-flo-smart-water-shutoff", "phyn-plus-smart-water-assistant"]),
    ("rainpoint-wifi-vs-flume-2-evaporation-tracking", "rainpoint wifi meter vs flume 2 pool top off", "RainPoint Wi-Fi Hose Meter vs. Flume 2 for Evaporation Tracking", ["rainpoint-wifi-flow-meter", "flume-2-smart-water-monitor"]),
]
for sl, kw, title, pids in C9_VS:
    add_entry(sl, "water-flow-meters-and-smart-monitors", False, True, kw, "amazon-vs", title, f"Head-to-head Amazon comparison for {kw}.", pids)

C9_ROUNDUPS = [
    ("best-brass-water-flow-meters-for-filling-a-pool", "best brass water flow meter for filling pool", "Best Brass Water Flow Meters for Filling a Pool (Amazon US)"),
    ("best-wifi-smart-water-flow-meters-with-phone-app", "best wifi smart water flow meter garden hose", "Best Wi-Fi Smart Water Flow Meters With App Tracking"),
    ("best-flow-meters-for-claiming-city-sewer-credits", "best water flow meter for utility sewer credit", "Best Hose Flow Meters for Proving City Pool Sewer Credits"),
    ("best-flow-meters-for-dual-spigot-20-gpm-pool-fills", "best high flow water meter 20 gpm dual hose", "Best High-Flow Turbine Meters for 20+ GPM Dual-Hose Fills"),
    ("best-whole-home-smart-water-monitors-for-pool-leaks", "best smart water monitor for catching pool leaks", "Best Smart Home Water Monitors for Catching Pool Autofill Leaks"),
    ("best-budget-gallon-meters-for-above-ground-pools", "best budget water gallon meter under 30 pool", "Best Budget Hose Gallon Meters for Above-Ground & Frame Pools"),
    ("best-hose-flow-meters-for-private-well-pool-fills", "best water flow meter for well water pool fill", "Best Flow Meters for Tracking Private Well Pool Fill Gallons"),
    ("best-spigot-pressure-gauges-to-diagnose-slow-gpm", "best outdoor spigot water pressure test gauge", "Best Spigot Pressure Test Gauges to Diagnose Slow Pool Fill GPM"),
    ("best-full-port-brass-y-splitters-for-pool-hoses", "best full port brass y splitter garden hose", "Best Full-Port Brass Y-Splitters That Don't Choke Pool GPM"),
    ("best-leak-free-brass-quick-connects-for-flow-meters", "best brass quick connect fittings for flow meter", "Best No-Leak Brass Quick-Connect Fittings for Hose Flow Meters"),
    ("best-water-meters-for-measuring-hot-tub-fill-gallons", "best water meter for filling hot tub spa", "Best Compact Water Meters for Hot Tub & Swim Spa Refills"),
    ("best-gallon-meters-for-dosing-salt-and-cya-accurately", "best water meter to calculate pool salt cya", "Best Flow Meters for Pinpoint Salt & CYA Dosing on Startup"),
    ("best-heavy-duty-meters-for-checking-water-truck-gallons", "best inline meter to verify water truck delivery", "Best Heavy-Duty Inline Meters to Verify Water Truck Volumes"),
    ("best-digital-flow-meters-with-backlit-or-flip-screens", "best digital hose meter flip screen tight faucet", "Best Digital Hose Flow Meters for Tight Wall Spigots"),
    ("best-ultrasonic-shutoff-valves-for-pool-autofill-safety", "best ultrasonic water shutoff for pool autofill", "Best Ultrasonic Water Shutoffs to Guard Against Autofill Floods"),
    ("best-hose-flow-meters-for-saltwater-pool-fills", "best water flow meter for saltwater pool fill", "Best Hose Flow Meters for Saltwater Pool Initial Fills"),
    ("best-multi-mode-gpm-totalizers-for-garden-hoses", "best gpm totalizer meter for garden hose", "Best Multi-Mode GPM & Totalizer Meters for Backyard Pools"),
    ("best-water-monitors-that-separate-evaporation-from-leaks", "best water monitor pool evaporation vs leak", "Best Water Monitors for Separating Evaporation From Hidden Leaks"),
    ("best-brass-swivel-meters-for-high-pressure-city-taps", "best brass swivel water meter high psi faucet", "Best Brass-Swivel Flow Meters Built for 70+ PSI City Spigots"),
    ("best-complete-pool-fill-metering-kits-on-amazon", "best pool fill meter and shutoff kit amazon", "Best Complete Pool Fill Metering & Valve Kits on Amazon"),
    ("best-frost-resistant-outdoor-flow-meters-for-spring-opens", "best weatherproof water flow meter spring opening", "Best Weatherproof Outdoor Flow Meters for Early Spring Openings"),
    ("best-commercial-grade-3-4-inch-npt-pool-pad-meters", "best 3 4 npt inline water meter pool equipment", "Best 3/4\" NPT Inline Water Meters for Pool Equipment Pads"),
    ("best-battery-life-digital-hose-meters-for-multi-day-fills", "best long battery digital hose water meter", "Best Long-Battery Flow Meters for 48-Hour Continuous Pool Fills"),
    ("best-no-clog-turbine-meters-for-sediment-well-water", "best turbine flow meter for well water sediment", "Best Flow Meters That Resist Sediment in Well Water Fills"),
    ("best-smart-meters-compatible-with-alexa-and-google-home", "best smart water flow meter alexa google home", "Best Smart Hose Flow Meters With Voice & Phone Alerts"),
    ("best-inline-meters-for-stock-tank-and-plunge-pools", "best water meter for stock tank plunge pool", "Best Compact Flow Meters for Stock Tank & Plunge Pool Fills"),
    ("best-water-flow-meters-with-3-4-ght-standard-us-threads", "best 3 4 ght brass thread water flow meter", "Best 3/4\" GHT Standard US-Thread Flow Meters (Zero Leaks)"),
]
for sl, kw, title in C9_ROUNDUPS:
    add_entry(sl, "water-flow-meters-and-smart-monitors", False, True, kw, "amazon-roundup", title, f"Curated Amazon US buying guide for {kw}.", PRODS_BY_CAT["water-flow-meters-and-smart-monitors"][:5])

# Category 10: smart-hose-timers-and-auto-shutoff-valves (60)
c10_prods = PRODS_BY_CAT["smart-hose-timers-and-auto-shutoff-valves"]  # 18 products
for pid in c10_prods:
    p = next(x for x in PRODUCTS if x["id"] == pid)
    add_entry(
        slug=f"{pid}-review-for-pool-filling",
        pillar="smart-hose-timers-and-auto-shutoff-valves",
        is_pillar=False,
        is_transactional=True,
        primary_kw=f"{p['title'].split('(')[0].strip().lower()} pool review",
        intent="amazon-sku-review",
        title=f"{p['brand']} {pid.replace('-', ' ').title()[:34]}: Pool Timer Review",
        angle=f"Amazon US technical review of {p['title']} for overflow prevention, well cycling, and automatic water leveling.",
        prod_ids=[pid],
    )

C10_VS = [
    ("orbit-bhyve-xd-vs-rachio-smart-hose-timer", "orbit bhyve xd vs rachio smart hose timer", "Orbit B-hyve XD vs. Rachio Smart Hose Timer for Pool Fills", ["orbit-bhyve-xd-smart-timer", "rachio-smart-hose-timer-kit"]),
    ("linktap-g2s-vs-orbit-bhyve-xd-pool-fill", "linktap g2s vs orbit bhyve xd pool timer", "LinkTap G2S vs. Orbit B-hyve XD: Gallon Cutoff vs. Timed Shutoff", ["linktap-g2s-wireless-timer", "orbit-bhyve-xd-smart-timer"]),
    ("linktap-g2s-vs-rachio-smart-hose-timer", "linktap g2s vs rachio smart hose timer", "LinkTap G2S vs. Rachio Smart Hose Timer: Flow Accuracy Compared", ["linktap-g2s-wireless-timer", "rachio-smart-hose-timer-kit"]),
    ("pool-sentry-m3000-vs-levelsmart-wireless-autofill", "pool sentry m3000 vs levelsmart wireless autofill", "Pool Sentry M-3000 vs. LevelSmart Wireless Autofill Compared", ["pool-sentry-m3000-leveler", "kona-labs-levelsmart-autofill"]),
    ("pool-sentry-m3000-vs-fill-o-matic-3000", "pool sentry m3000 vs fill o matic 3000", "Pool Sentry M-3000 vs. Fill-O-Matic 3000 Automatic Pool Levelers", ["pool-sentry-m3000-leveler", "fill-o-matic-pool-leveler"]),
    ("hudson-valve-vs-traditional-brass-float-valve", "hudson valve vs traditional float valve pool autofill", "Hudson Diaphragm Valve vs. Traditional Float Arm Pool Autofills", ["hudson-valve-pool-autofill", "pool-sentry-m3000-leveler"]),
    ("rain-bird-1zehtmr-vs-melnor-hydrologic-timer", "rain bird 1zehtmr vs melnor hydrologic timer", "Rain Bird 1ZEHTMR vs. Melnor HydroLogic for Well-Cycle Fills", ["rain-bird-1zehtmr-timer", "melnor-hydrologic-4zone-timer"]),
    ("orbit-bhyve-2zone-vs-diivoo-wifi-2zone-timer", "orbit bhyve 2 zone vs diivoo wifi 2 zone", "Orbit B-hyve 2-Zone vs. Diivoo Wi-Fi 2-Zone Hose Timer", ["orbit-bhyve-2zone-timer", "diivoo-wifi-dual-hose-timer"]),
    ("orbit-bhyve-xd-vs-diivoo-wifi-hose-timer", "orbit bhyve xd vs diivoo wifi hose timer", "Orbit B-hyve XD vs. Diivoo Wi-Fi Timer: App & Brass Build", ["orbit-bhyve-xd-smart-timer", "diivoo-wifi-dual-hose-timer"]),
    ("hunter-btt-bluetooth-vs-orbit-bhyve-xd", "hunter btt bluetooth vs orbit bhyve xd", "Hunter BTT Bluetooth vs. Orbit B-hyve XD Wi-Fi Pool Timer", ["hunter-btt-bluetooth-timer", "orbit-bhyve-xd-smart-timer"]),
    ("eve-aqua-thread-vs-rachio-smart-hose-timer", "eve aqua vs rachio smart hose timer", "Eve Aqua (Matter/Thread) vs. Rachio Smart Hose Timer", ["eve-aqua-thread-water-controller", "rachio-smart-hose-timer-kit"]),
    ("gardena-smart-water-control-vs-linktap-g2s", "gardena smart water control vs linktap g2s", "Gardena Smart Water Control vs. LinkTap G2S Wireless Valve", ["gardena-smart-water-control", "linktap-g2s-wireless-timer"]),
    ("orbit-mechanical-timer-vs-digital-hose-timer", "mechanical hose timer vs digital timer pool top off", "Zero-Battery Mechanical Shutoff vs. Digital Timer for Top-Offs", ["orbit-mechanical-shutoff-timer", "rain-bird-1zehtmr-timer"]),
    ("linktap-q1-4zone-vs-orbit-bhyve-2zone", "linktap q1 4 zone vs orbit bhyve 2 zone", "LinkTap Q1 4-Zone vs. Orbit B-hyve 2-Zone Smart Controller", ["linktap-q1-4zone-smart-timer", "orbit-bhyve-2zone-timer"]),
    ("rainpoint-2zone-wifi-vs-diivoo-2zone-wifi", "rainpoint 2 zone wifi vs diivoo 2 zone wifi", "RainPoint 2-Zone Wi-Fi vs. Diivoo 2-Zone Brass Smart Timer", ["rainpoint-2zone-wifi-valve", "diivoo-wifi-dual-hose-timer"]),
]
for sl, kw, title, pids in C10_VS:
    add_entry(sl, "smart-hose-timers-and-auto-shutoff-valves", False, True, kw, "amazon-vs", title, f"Amazon US comparison of {kw} for safe pool filling.", pids)

C10_ROUNDUPS = [
    ("best-smart-hose-timers-for-filling-a-pool-safely", "best smart hose timer for filling swimming pool", "Best Smart Hose Timers to Fill a Pool Without Overflowing"),
    ("best-auto-shutoff-valves-that-stop-by-gallon-count", "best hose valve automatic shutoff by gallons", "Best Auto-Shutoff Water Valves That Close at Exact Gallons"),
    ("best-automatic-pool-water-levelers-for-inground-pools", "best automatic pool water leveler inground", "Best Automatic Pool Water Levelers for Inground Pools"),
    ("best-automatic-pool-fillers-for-above-ground-pools", "best automatic pool filler above ground pool", "Best Clamp-On Pool Water Levelers for Above-Ground Pools"),
    ("best-hose-timers-for-private-well-duty-rest-cycles", "best hose timer for well pump rest cycle pool", "Best Interval Hose Timers for Safe Private-Well Pool Fills"),
    ("best-wifi-hose-timers-for-vacation-evaporation-top-offs", "best wifi hose timer vacation pool top off", "Best Wi-Fi Hose Timers for Remote Vacation Pool Top-Offs"),
    ("best-mechanical-no-battery-timers-for-quick-top-offs", "best mechanical hose shutoff timer no batteries", "Best Zero-Battery Mechanical Shutoff Timers for 1-Inch Top-Offs"),
    ("best-2-zone-smart-timers-for-pool-and-lawn-on-1-spigot", "best 2 zone smart hose timer pool and yard", "Best 2-Zone Smart Timers for Sharing 1 Spigot With Your Pool"),
    ("best-brass-inlet-hose-timers-that-wont-crack-at-70-psi", "best brass swivel hose timer high water pressure", "Best Brass-Swivel Hose Timers Built for High City Water PSI"),
    ("best-high-flow-timers-that-preserve-3-4-inch-gpm", "best high flow hose timer minimum pressure loss", "Best High-Flow Hose Timers That Won't Choke 3/4\" Fill Speed"),
    ("best-wireless-autofill-systems-with-no-deck-hoses", "best wireless pool autofill no hose on deck", "Best Wireless Skimmer-Mounted Autofills (No Hose Across Deck)"),
    ("best-replacement-float-valves-for-inground-autofill-pots", "best replacement valve pool autofill canister", "Best Replacement Diaphragm Valves for Pool Autofill Canisters"),
    ("best-hose-vacuum-breakers-for-submerged-pool-fills", "best brass hose bib vacuum breaker pool fill", "Best Brass Backflow Preventers for Code-Safe Pool Filling"),
    ("best-bluetooth-tap-timers-when-wifi-doesnt-reach-yard", "best bluetooth hose timer no wifi required", "Best Bluetooth Hose Timers When Home Wi-Fi Misses Your Spigot"),
    ("best-apple-home-and-matter-water-valves-for-pools", "best apple homekit matter smart hose timer", "Best Apple Home & Matter Smart Hose Valves for Pool Owners"),
    ("best-smart-timers-with-burst-hose-and-fall-off-alerts", "best water timer with leak and burst alert", "Best Smart Water Timers With Leak, Freeze & Fall-Off Alerts"),
    ("best-dual-spigot-timer-kits-for-20000-gallon-fills", "best dual timer setup for 20000 gallon pool", "Best Dual-Spigot Smart Timer Setups for 20,000+ Gal Pools"),
    ("best-timers-for-automated-50-gallon-daily-evap-top-offs", "best daily timer for 50 gallon pool evaporation", "Best Automated Daily Timers for Desert Summer Evaporation"),
    ("best-budget-digital-faucet-timers-under-50-on-amazon", "best budget digital hose timer under 50", "Best Budget Digital Hose Timers for Pool Top-Offs on Amazon"),
    ("best-heavy-duty-diaphragm-valves-for-hot-arizona-decks", "best uv resistant pool autofill valve desert", "Best UV-Resistant Pool Levelers for Arizona & Nevada Summers"),
    ("best-hot-tub-and-swim-spa-auto-shutoff-timers", "best hose shutoff timer for filling hot tub", "Best Auto-Shutoff Timers for Filling 350–2,000 Gal Spas"),
    ("best-4-zone-smart-controllers-for-pool-house-yards", "best 4 zone smart hose timer pool patio", "Best 4-Zone Smart Hose Controllers for Large Pool Backyards"),
    ("best-timers-with-long-6-to-24-hour-single-run-limits", "best hose timer 12 hour 24 hour run limit", "Best Hose Timers Supporting 12-to-24-Hour Continuous Fill Runs"),
    ("best-anti-siphon-plus-smart-timer-combo-for-pools", "best anti siphon backflow plus smart timer pool", "Best Smart Timer + Vacuum Breaker Combos for Pool Fills"),
    ("best-manual-override-smart-valves-for-easy-poolside-use", "best smart hose valve easy manual button", "Best Smart Hose Valves With Instant One-Touch Manual Override"),
    ("best-pool-autofill-accessories-for-plaster-startup-cures", "best autofill for 28 day plaster startup", "Best Autofill Setups for Keeping New Plaster Submerged 24/7"),
    ("best-water-levelers-for-fiberglass-pools-without-autofill", "best portable pool leveler fiberglass pool", "Best Portable Pool Water Levelers for Fiberglass Pools"),
]
for sl, kw, title in C10_ROUNDUPS:
    add_entry(sl, "smart-hose-timers-and-auto-shutoff-valves", False, True, kw, "amazon-roundup", title, f"Amazon US buying guide for {kw}.", PRODS_BY_CAT["smart-hose-timers-and-auto-shutoff-valves"][:5])

# Category 11: pool-water-test-kits-and-digital-testers (65)
c11_prods = PRODS_BY_CAT["pool-water-test-kits-and-digital-testers"]  # 18 products
for pid in c11_prods:
    p = next(x for x in PRODUCTS if x["id"] == pid)
    add_entry(
        slug=f"{pid}-review-for-pool-startups",
        pillar="pool-water-test-kits-and-digital-testers",
        is_pillar=False,
        is_transactional=True,
        primary_kw=f"{p['title'].split('(')[0].strip().lower()} review",
        intent="amazon-sku-review",
        title=f"{p['brand']} {pid.replace('-', ' ').title()[:34]}: Test Kit Review",
        angle=f"Amazon US review evaluating {p['title']} for fresh-fill chemistry testing, reagent life, and accuracy.",
        prod_ids=[pid],
    )

C11_VS = [
    ("taylor-k2006c-vs-taylor-k2006-which-size-to-buy", "taylor k2006c vs k2006 size difference", "Taylor K-2006C vs. K-2006: Why 2 oz Bottles Pay Off on Startups", ["taylor-k2006c-fas-dpd-kit", "taylor-k2006-standard-kit"]),
    ("taylor-k2006-vs-taylor-k2005-fas-dpd-vs-dpd", "taylor k2006 vs k2005 fas dpd vs dpd", "Taylor K-2006 vs. K-2005: FAS-DPD Drop Count vs. Color Matching", ["taylor-k2006-standard-kit", "taylor-k2005-dpd-kit"]),
    ("taylor-k2006c-vs-lamotte-colorq-2x-pro-7", "taylor k2006c vs lamotte colorq 2x pro 7", "Taylor K-2006C vs. LaMotte ColorQ 2x PRO 7 Digital Photometer", ["taylor-k2006c-fas-dpd-kit", "lamotte-colorq-2x-pro-7"]),
    ("lamotte-colorq-pro-7-vs-pro-9-plus", "lamotte colorq pro 7 vs pro 9 iron copper", "LaMotte ColorQ 2x PRO 7 vs. PRO 9: Do You Need Iron & Copper?", ["lamotte-colorq-2x-pro-7", "lamotte-colorq-2x-pro-9"]),
    ("taylor-k1766-vs-apera-salt20-digital-salt-meter", "taylor k1766 vs aprera salt20 digital salinity", "Taylor K-1766 Salt Drop Kit vs. Apera Salt20 Digital Meter", ["taylor-k1766-salt-test-kit", "apera-salt20-digital-salinity"]),
    ("apera-ph20-vs-taylor-phenol-red-ph-test", "apera ph20 digital vs taylor phenol red ph", "Apera PH20 Digital pH Meter vs. Taylor Phenol Red Drop Test", ["apera-ph20-waterproof-tester", "taylor-k2006c-fas-dpd-kit"]),
    ("waterguru-sense2-vs-sutro-smart-pool-monitor", "waterguru sense 2 vs sutro smart monitor", "WaterGuru SENSE 2 vs. Sutro: Skimmer vs. Floating Smart Lab", ["waterguru-sense2-smart-monitor", "sutro-smart-water-monitor"]),
    ("waterguru-sense2-vs-taylor-k2006c-accuracy", "waterguru sense 2 vs taylor k2006 accuracy", "WaterGuru SENSE 2 vs. Taylor K-2006C: Automation vs. Lab Control", ["waterguru-sense2-smart-monitor", "taylor-k2006c-fas-dpd-kit"]),
    ("aquachek-trutest-digital-vs-aquachek-select-strips", "aquachek trutest digital vs visual test strips", "AquaChek TruTest Digital Reader vs. Visual 7-in-1 Strips", ["aquachek-trutest-digital-reader", "aquachek-select-7in1-strips"]),
    ("taylor-k1004-vs-taylor-k2006-for-above-ground", "taylor k1004 vs k2006 above ground pool", "Taylor K-1004 vs. K-2006: Which Drop Kit for Above-Ground Pools?", ["taylor-k1004-trouble-shooter", "taylor-k2006-standard-kit"]),
    ("taylor-speedstir-vs-manual-swirling-accuracy", "is taylor speedstir magnetic stirrer worth it", "Taylor SpeedStir Magnetic Mixer vs. Hand Swirling: Speed & Precision", ["taylor-speedstir-magnetic-mixer", "taylor-k2006c-fas-dpd-kit"]),
    ("lamotte-iron-copper-test-vs-colorq-pro-9", "lamotte metal strips vs colorq pro 9 well water", "LaMotte Iron/Copper Strips vs. ColorQ PRO 9 for Well Fills", ["lamotte-iron-copper-test-kit", "lamotte-colorq-2x-pro-9"]),
    ("aquachek-trutest-vs-lamotte-colorq-pro-7", "aquachek trutest vs lamotte colorq digital", "AquaChek TruTest Scanner vs. LaMotte ColorQ 2x PRO 7 Photometer", ["aquachek-trutest-digital-reader", "lamotte-colorq-2x-pro-7"]),
    ("sutro-monitor-vs-apera-ph20-plus-k2006", "sutro smart monitor vs manual digital testing", "Sutro Floating Monitor vs. Manual Taylor + Apera Digital Kit", ["sutro-smart-water-monitor", "apera-ph20-waterproof-tester"]),
    ("taylor-k2006-plus-k1766-vs-saltwater-strips", "taylor k2006 k1766 vs saltwater test strips", "Taylor K-2006 + K-1766 Combo vs. Saltwater Test Strips", ["taylor-k2006-standard-kit", "taylor-k1766-salt-test-kit"]),
    ("taylor-k1106-phosphate-kit-vs-strip-tests", "taylor k1106 phosphate kit vs strips accuracy", "Taylor K-1106 Orthophosphate Kit vs. Phosphate Test Strips", ["phosphate-test-kit-taylor", "taylor-k2006c-fas-dpd-kit"]),
]
for sl, kw, title, pids in C11_VS:
    add_entry(sl, "pool-water-test-kits-and-digital-testers", False, True, kw, "amazon-vs", title, f"Amazon US side-by-side comparison of {kw}.", pids)

C11_ROUNDUPS = [
    ("best-pool-water-test-kits-for-fresh-fill-startups", "best pool water test kit for fresh fill startup", "Best Pool Water Test Kits for Fresh-Fill Startups on Amazon"),
    ("best-digital-pool-water-testers-no-color-guessing", "best digital pool water tester no color matching", "Best Digital Pool Water Testers for Color-Blind & Precision Users"),
    ("best-saltwater-pool-test-kits-and-salinity-meters", "best saltwater pool test kit salinity meter", "Best Saltwater Pool Test Kits & Digital Salinity Meters"),
    ("best-fas-dpd-chlorine-test-kits-for-high-shock-levels", "best fas dpd chlorine test kit slam", "Best FAS-DPD Drop Test Kits for Accurate High-Shock Testing"),
    ("best-well-water-iron-and-copper-test-kits-for-pools", "best well water iron copper pool test kit", "Best Iron & Copper Test Kits Before Chlorinating a Well Fill"),
    ("best-smart-wifi-pool-chemistry-monitors-2026", "best smart wifi pool water monitor amazon", "Best Smart Wi-Fi Pool Water Monitors for Automated Tracking"),
    ("best-digital-ph-meters-for-new-plaster-pool-cures", "best digital ph meter for new plaster pool", "Best Waterproof Digital pH Meters for 28-Day Plaster Startups"),
    ("best-cya-cyanuric-acid-test-kits-for-drain-decisions", "best cya cyanuric acid pool test kit", "Best CYA Stabilizer Test Kits to Know When to Drain & Refill"),
    ("best-pool-test-strips-for-quick-mid-week-checks", "best pool test strips 7 way quick check", "Best 7-Way Pool Test Strips for Fast 15-Second Spot Checks"),
    ("best-calcium-hardness-test-kits-for-gunite-and-vinyl", "best calcium hardness pool test kit", "Best Calcium Hardness Drop Kits for Plaster & Fiberglass Pools"),
    ("best-taylor-reagent-refill-packs-for-spring-opening", "best taylor test kit reagent refill pack", "Best Fresh Taylor Reagent Refill Packs for Spring Pool Opening"),
    ("best-magnetic-stirrers-and-accessories-for-drop-kits", "best magnetic stirrer for pool drop test kit", "Best Magnetic Stirrers & SpeedStir Tools for Drop Titration"),
    ("best-hot-tub-and-bromine-water-test-kits-on-amazon", "best hot tub bromine water test kit amazon", "Best Hot Tub & Bromine Water Test Kits on Amazon US"),
    ("best-above-ground-and-intex-pool-test-kits-under-40", "best above ground pool test kit under 40", "Best Easy Test Kits for Above-Ground & Intex Frame Pools"),
    ("best-phosphate-test-kits-for-municipal-tap-fills", "best pool phosphate test kit municipal water", "Best Phosphate Test Kits for Screening Municipal Fill Water"),
    ("best-commercial-grade-photometers-for-estate-pools", "best digital pool photometer estate pool", "Best Digital Pool Water Photometers for Estate & Resort Pools"),
    ("best-alkalinity-and-acid-demand-kits-for-hard-water", "best pool alkalinity acid demand test kit", "Best Alkalinity & Acid-Demand Kits for Hard Sunbelt Tap Water"),
    ("best-skimmer-installed-pool-monitors-vs-drop-testing", "best skimmer pool chemistry sensor amazon", "Best Skimmer-Installed Pool Chemistry Sensors on Amazon"),
    ("best-water-testing-kits-for-stock-tank-and-plunge-pools", "best water test kit stock tank plunge pool", "Best Compact Water Test Kits for Stock Tank & Plunge Pools"),
    ("best-combo-kits-for-testing-both-tap-water-and-pool", "best test kit for tap hose water and pool", "Best Dual-Purpose Kits for Testing Raw Tap Water & Pool Balance"),
    ("best-calibrated-ph-and-salt-buffer-solutions-for-testers", "best ph salt calibration solution pool meter", "Best Calibration Buffer Solutions for Digital pH & Salt Testers"),
    ("best-portable-hard-case-pool-test-kits-for-techs", "best hard case pool test kit portable", "Best Hard-Case Pool Test Kits for Organized Backyard Storage"),
    ("best-chlorine-and-ph-testers-that-ignore-high-sanitizer", "best ph tester unaffected by high chlorine", "Best Digital & Drop pH Testers Accurate During High-Chlorine Shocks"),
    ("best-total-dissolved-solids-and-salt-combo-meters", "best tds and salt meter for pool water", "Best TDS & Salinity Meters to Judge Full Drain-and-Refill Timing"),
    ("best-easy-drop-count-kits-for-first-time-pool-owners", "best beginner drop test kit swimming pool", "Best Beginner-Friendly Drop Test Kits (Zero Guessing)"),
    ("best-reagent-kits-with-long-shelf-life-and-2oz-bottles", "best pool test kit 2 oz reagent bottles", "Best Pool Test Kits With Large 2-oz Reagent Bottles"),
    ("best-high-range-cya-dilution-tools-for-stabilized-pools", "best test kit measuring cya over 100 ppm", "Best Test Kits for Measuring High CYA (>100 ppm) Before Draining"),
    ("best-limescale-and-lsi-balancing-test-kits-for-plaster", "best lsi water balance test kit plaster pool", "Best Complete 6-Factor Test Kits for Calculating Pool Water LSI"),
    ("best-compact-travel-vial-kits-for-vacation-rentals", "best pool test kit vacation rental home", "Best Foolproof Pool Test Kits for Vacation Rental Owners"),
    ("best-high-accuracy-free-chlorine-testers-0-2-ppm", "best 0.2 ppm accuracy free chlorine test kit", "Best 0.2-ppm High-Resolution Free Chlorine Test Kits"),
    ("best-budget-dpd-drop-kits-vs-oto-starter-kits", "best affordable dpd drop pool test kit", "Best Affordable DPD Drop Kits That Beat Basic OTO Yellow Kits"),
]
for sl, kw, title in C11_ROUNDUPS:
    add_entry(sl, "pool-water-test-kits-and-digital-testers", False, True, kw, "amazon-roundup", title, f"Amazon US buyer roundup covering {kw}.", PRODS_BY_CAT["pool-water-test-kits-and-digital-testers"][:5])

# Category 12: hose-pre-filters-hoses-and-draining-pumps (60)
c12_prods = PRODS_BY_CAT["hose-pre-filters-hoses-and-draining-pumps"]  # 18 products
for pid in c12_prods:
    p = next(x for x in PRODUCTS if x["id"] == pid)
    add_entry(
        slug=f"{pid}-review-for-pool-owners",
        pillar="hose-pre-filters-hoses-and-draining-pumps",
        is_pillar=False,
        is_transactional=True,
        primary_kw=f"{p['title'].split('(')[0].strip().lower()} review",
        intent="amazon-sku-review",
        title=f"{p['brand']} {pid.replace('-', ' ').title()[:34]}: Gear Review",
        angle=f"Amazon US review evaluating {p['title']} for GPM flow, metal filtration, or draining speed.",
        prod_ids=[pid],
    )

C12_VS = [
    ("pleatco-purestart-vs-boogie-blue-plus-hose-filter", "pleatco purestart vs boogie blue plus filter", "Pleatco PureStart vs. Boogie Blue Plus: Best Pool Pre-Filter?", ["pleatco-purestart-hose-prefilter", "boogie-blue-plus-hose-filter"]),
    ("pleatco-purestart-vs-culator-metal-prefilter", "pleatco purestart vs culator metal prefilter", "Pleatco PureStart vs. CuLator Metal-Removing Hose Pre-Filter", ["pleatco-purestart-hose-prefilter", "culator-metal-eliminator-prefilter"]),
    ("boogie-blue-plus-vs-camco-tastepure-hose-filter", "boogie blue vs camco tastepure pool fill", "Boogie Blue Plus vs. Camco TastePURE 2-Pack for Pool Fills", ["boogie-blue-plus-hose-filter", "camco-tastepure-2pack-filter"]),
    ("flexzilla-3-4-vs-continental-rubber-3-4-hose", "flexzilla 3/4 vs continental rubber hose", "Flexzilla 3/4\" Polymer vs. Continental 3/4\" Rubber Hose", ["flexzilla-3-4-garden-hose-50ft", "continental-rubber-3-4-hose"]),
    ("flexzilla-3-4-vs-zero-g-pro-3-4-hose", "flexzilla 3/4 vs zero g pro 3/4 hose", "Flexzilla 3/4\" vs. Zero-G Pro 3/4\": Weight, Kinks & Flow", ["flexzilla-3-4-garden-hose-50ft", "zero-g-pro-3-4-hose"]),
    ("flexzilla-50ft-vs-100ft-3-4-hose-gpm-test", "flexzilla 50ft vs 100ft 3/4 hose gpm", "Flexzilla 50-Ft vs. 100-Ft 3/4\" Hose: Real GPM & Reach Trade-Off", ["flexzilla-3-4-garden-hose-50ft", "flexzilla-3-4-garden-hose-100ft"]),
    ("little-giant-apcp-1700-vs-wayne-wapc250-pump", "little giant apcp 1700 vs wayne wapc250", "Little Giant APCP-1700 vs. WAYNE WAPC250 Automatic Pool Pump", ["little-giant-apcp-1700-pump", "wayne-wapc250-cover-pump"]),
    ("superior-pump-91250-vs-91330-pool-drain", "superior pump 91250 vs 91330 pool draining", "Superior Pump 91250 (1/4 HP) vs. 91330 (1/3 HP) for Pool Drains", ["superior-pump-91250-utility", "superior-pump-91330-heavy"]),
    ("little-giant-apcp-1700-vs-aquastrong-cover-pump", "little giant apcp 1700 vs aquastrong pump", "Little Giant APCP-1700 vs. AQUASTRONG Bottom-Suction Drain Pump", ["little-giant-apcp-1700-pump", "aquastrong-smart-cover-pump"]),
    ("1-hp-drain-pump-vs-1-3-hp-pump-20000-gallon-drain", "1 hp vs 1/3 hp submersible pump pool drain time", "1 HP (3,700 GPH) vs. 1/3 HP Pump: Hours to Drain 20,000 Gal", ["sumpmarine-1hp-pool-drain-pump", "superior-pump-91330-heavy"]),
    ("camco-tastepure-vs-clear2o-inline-hose-filter", "camco tastepure vs clear2o hose filter", "Camco TastePURE vs. Clear2O Inline KDF Filter for Top-Offs", ["camco-tastepure-2pack-filter", "rv-inline-water-filter-kdf"]),
    ("continental-rubber-hose-vs-zero-g-pro-3-4", "continental rubber vs zero g pro 3/4 hose", "Continental Rubber vs. Zero-G Pro 3/4\" for Hot Sunbelt Decks", ["continental-rubber-3-4-hose", "zero-g-pro-3-4-hose"]),
    ("lay-flat-1-5-backwash-hose-vs-garden-hose-draining", "1.5 inch discharge hose vs garden hose drain speed", "1.5\" Lay-Flat Discharge Hose vs. Garden Hose Draining Speed", ["backwash-discharge-hose-1-5in-50ft", "superior-pump-91330-heavy"]),
    ("wayne-wapc250-vs-superior-pump-91330", "wayne wapc250 vs superior pump 91330", "WAYNE WAPC250 Automatic vs. Superior 91330 Manual Utility Pump", ["wayne-wapc250-cover-pump", "superior-pump-91330-heavy"]),
    ("culator-prefilter-vs-boogie-blue-for-iron-wells", "culator vs boogie blue iron well water", "CuLator vs. Boogie Blue Plus for Iron-Heavy Private Well Fills", ["culator-metal-eliminator-prefilter", "boogie-blue-plus-hose-filter"]),
]
for sl, kw, title, pids in C12_VS:
    add_entry(sl, "hose-pre-filters-hoses-and-draining-pumps", False, True, kw, "amazon-vs", title, f"Amazon US comparison of {kw}.", pids)

C12_ROUNDUPS = [
    ("best-garden-hose-pre-filters-for-filling-a-pool", "best garden hose pre filter for filling pool", "Best Garden Hose Pre-Filters for Fresh Pool Fills on Amazon"),
    ("best-well-water-iron-and-metal-hose-filters", "best well water hose filter iron removal pool", "Best Hose Filters for Removing Well-Water Iron & Copper"),
    ("best-3-4-inch-high-flow-garden-hoses-for-fast-fills", "best 3 4 inch high flow hose for filling pool", "Best 3/4\" High-Flow Hoses That Cut Pool Fill Time by 40%"),
    ("best-submersible-pumps-for-draining-a-swimming-pool", "best submersible pump for draining pool fast", "Best Submersible Utility Pumps for Fast Pool Drain-and-Refills"),
    ("best-automatic-pool-cover-pumps-for-rain-and-partial-drains", "best automatic pool cover pump amazon", "Best Automatic Pool Cover & Partial-Drain Pumps on Amazon"),
    ("best-drinking-water-safe-hoses-for-family-pools", "best drinking water safe hose for swimming pool", "Best Lead-Free Drinking-Water-Safe Hoses for Family Pools"),
    ("best-100-foot-high-flow-hoses-for-long-backyard-runs", "best 100 ft 3 4 inch hose minimum flow loss", "Best 100-Foot 3/4\" Hoses for Long Spigot-to-Pool Runs"),
    ("best-1-5-inch-lay-flat-discharge-hoses-for-drain-pumps", "best 1.5 inch lay flat pool backwash drain hose", "Best Reinforced 1.5\" Lay-Flat Discharge Hoses for Pool Pumps"),
    ("best-bottom-suction-pumps-to-drain-a-pool-completely", "best bottom suction submersible pump pool drain", "Best Bottom-Suction Pumps for Draining Pools Down to 1/8 Inch"),
    ("best-high-capacity-kdf-filters-for-city-chloramines", "best kdf carbon hose filter chloramines pool", "Best KDF/Carbon Hose Filters for Stripping City Chloramines"),
    ("best-heavy-duty-brass-shutoff-valves-at-pool-end", "best brass hose end shutoff valve full flow", "Best Full-Flow Brass Shutoff Valves for the Pool End of Your Hose"),
    ("best-weighted-hose-diffusers-for-vinyl-and-plaster", "best weighted pool fill hose holder diffuser", "Best Weighted Fill Hose Diffusers to Protect Vinyl & Plaster"),
    ("best-budget-pre-filters-for-hot-tubs-and-stock-tanks", "best budget inline hose filter for hot tub", "Best Budget Hose Pre-Filters for Hot Tubs & Stock Tanks"),
    ("best-sun-resistant-rubber-hoses-for-110f-backyards", "best rubber garden hose extreme heat pool", "Best EPDM Rubber 3/4\" Hoses for Hot Arizona & Texas Decks"),
    ("best-lightweight-woven-3-4-hoses-for-easy-storage", "best lightweight 3 4 inch hose easy storage", "Best Lightweight Woven 3/4\" High-Flow Hoses for Easy Storage"),
    ("best-high-horsepower-1hp-pumps-for-25000-gal-drains", "best 1 hp pool drain pump 25000 gallon", "Best 1 HP High-Output Pumps for Draining 25,000+ Gal Pools"),
    ("best-hose-protectors-and-swivels-to-prevent-spigot-kinks", "best hose kink protector swivel for pool fill", "Best Hose Protectors & Swivels to Stop Faucet-End Kinks"),
    ("best-sediment-filters-for-rusty-galvanized-home-pipes", "best hose sediment filter rusty pipes pool", "Best 20-Micron Sediment Hose Filters for Older Home Plumbing"),
    ("best-pumps-with-check-valves-for-deep-end-drains", "best pool drain pump with check valve", "Best Drain Pumps With Built-In Check Valves (Zero Backflow)"),
    ("best-parallel-filter-and-splitter-gear-for-dual-hoses", "best dual hose filter splitter pool fill gear", "Best Dual-Hose Pre-Filter & Full-Port Splitter Gear Kits"),
    ("best-winter-freeze-protected-cover-pumps-for-fall", "best freeze protected pool cover pump", "Best Freeze-Protected Automatic Cover Pumps for Late Fall"),
    ("best-compact-1-4-hp-utility-pumps-for-above-ground-pools", "best 1 4 hp drain pump above ground pool", "Best Compact 1/4 HP Utility Pumps for Above-Ground Pools"),
    ("best-inline-hose-filters-for-high-calcium-hard-water", "best hose pre filter hard water calcium scale", "Best Hose Pre-Filters for Reducing Hard-Water Calcium Dust"),
    ("best-25ft-cord-cover-pumps-for-distant-gfci-outlets", "best pool pump with 25 ft power cord", "Best Submersible Pool Pumps With 25-Ft Heavy-Duty GFCI Cords"),
    ("best-complete-well-water-pool-fill-filtration-bundles", "best well water pool fill filter setup amazon", "Best Complete Well-Water Pool Fill Filtration Bundles on Amazon"),
    ("best-no-memory-hybrid-polymer-hoses-for-spring-cold", "best flexible hose cold spring pool opening", "Best Cold-Flexible Hybrid Polymer Hoses for Spring Openings"),
    ("best-drain-pumps-for-lowering-cya-before-fresh-refills", "best pump to lower pool water for cya dilution", "Best Utility Pumps for Controlled 30%–50% CYA Dilution Drains"),
]
for sl, kw, title in C12_ROUNDUPS:
    add_entry(sl, "hose-pre-filters-hoses-and-draining-pumps", False, True, kw, "amazon-roundup", title, f"Amazon US buying guide for {kw}.", PRODS_BY_CAT["hose-pre-filters-hoses-and-draining-pumps"][:5])

# Category 13: solar-covers-startup-chemicals-and-maintenance-gear (55)
c13_prods = PRODS_BY_CAT["solar-covers-startup-chemicals-and-maintenance-gear"]  # 18 products
for pid in c13_prods:
    p = next(x for x in PRODUCTS if x["id"] == pid)
    add_entry(
        slug=f"{pid}-review-for-pool-upkeep",
        pillar="solar-covers-startup-chemicals-and-maintenance-gear",
        is_pillar=False,
        is_transactional=True,
        primary_kw=f"{p['title'].split('(')[0].strip().lower()} review",
        intent="amazon-sku-review",
        title=f"{p['brand']} {pid.replace('-', ' ').title()[:34]}: Pool Gear Review",
        angle=f"Amazon US review evaluating {p['title']} for evaporation control, startup protection, or maintenance savings.",
        prod_ids=[pid],
    )

C13_VS = [
    ("sun2solar-12mil-vs-16mil-solar-pool-cover", "sun2solar 12 mil vs 16 mil solar cover", "Sun2Solar 12-Mil vs. 16-Mil Solar Pool Cover: Worth the Upgrade?", ["sun2solar-12mil-rect-16x32", "sun2solar-16mil-heavy-cover"]),
    ("vingli-solar-reel-vs-rockys-above-ground-reel", "vingli vs rockys pool solar cover reel", "VINGLI Inground Reel vs. Rocky's Above-Ground Solar Cover Reel", ["vingli-aluminum-solar-reel", "rockys-above-ground-solar-reel"]),
    ("jacks-magic-purple-stuff-vs-pink-stuff", "jacks magic purple stuff vs pink stuff", "Jack's Magic Purple Stuff vs. Pink Stuff: Salt vs. Chlorine Fills", ["jacks-magic-purple-stuff", "jacks-magic-pink-stuff"]),
    ("jacks-magic-purple-vs-natural-chemistry-metal-free", "jacks magic purple vs metal free pool", "Jack's Magic Purple Stuff vs. Natural Chemistry Metal Free", ["jacks-magic-purple-stuff", "natural-chemistry-metal-free"]),
    ("puri-tech-granular-cya-vs-liquid-stabilizer", "puri tech granular cya vs liquid stabilizer", "Puri Tech Granular CYA vs. Liquid Pool Stabilizer on Fresh Fills", ["puri-tech-stabilizer-cya-7lb", "clorox-pool-liquid-stabilizer"]),
    ("sun2solar-bubble-cover-vs-solar-sun-rings", "sun2solar bubble cover vs solar sun rings", "Sun2Solar Bubble Blanket vs. Solar Sun Rings for Evaporation", ["sun2solar-12mil-rect-16x32", "solar-sun-rings-uv-cover"]),
    ("sun2solar-cover-vs-heatsavr-liquid-blanket", "sun2solar cover vs heatsavr liquid solar cover", "Sun2Solar 12-Mil Blanket vs. Heatsavr Liquid Solar Cover", ["sun2solar-12mil-rect-16x32", "heatsavr-liquid-solar-blanket"]),
    ("solar-sun-rings-vs-heatsavr-liquid-evaporation", "solar sun rings vs heatsavr liquid cover", "Solar Sun Rings vs. Heatsavr Liquid Shield on Freeform Pools", ["solar-sun-rings-uv-cover", "heatsavr-liquid-solar-blanket"]),
    ("betta-se-plus-vs-manual-leaf-rake-skimming", "betta se plus solar skimmer vs manual skimming", "Betta SE Plus Solar Skimmer vs. Manual Deep-Bag Leaf Raking", ["betta-se-plus-solar-skimmer", "poolmaster-deep-leaf-rake"]),
    ("skimmer-socks-vs-filter-backwashing-water-savings", "skimmer socks vs backwashing pool water savings", "Fine Skimmer Socks vs. Frequent Filter Backwashing (Water Math)", ["skim-pro-skimmer-socks-50pk", "jacks-magic-pink-stuff"]),
    ("jacks-magic-pink-stuff-vs-metal-free-plaster", "jacks magic pink stuff vs metal free", "Jack's Magic Pink Stuff vs. Metal Free for New Plaster Startups", ["jacks-magic-pink-stuff", "natural-chemistry-metal-free"]),
    ("sun2solar-12mil-rect-vs-24ft-round-fit", "sun2solar rectangular vs round solar cover trimming", "Trimming Rectangular vs. Round 12-Mil Solar Covers for Custom Pools", ["sun2solar-12mil-rect-16x32", "sun2solar-12mil-round-24ft"]),
    ("ambient-weather-ws14-vs-manual-thermometer", "ambient weather ws14 vs floating thermometer", "Ambient Weather WS-14 Wireless Probe vs. Standard Float Gauge", ["pool-thermometer-solar-digital", "sun2solar-12mil-rect-16x32"]),
]
for sl, kw, title, pids in C13_VS:
    add_entry(sl, "solar-covers-startup-chemicals-and-maintenance-gear", False, True, kw, "amazon-vs", title, f"Amazon US comparison of {kw}.", pids)

C13_ROUNDUPS = [
    ("best-solar-pool-covers-to-cut-water-evaporation", "best solar pool cover to stop evaporation", "Best Solar Pool Covers That Slash Summer Water Evaporation"),
    ("best-solar-cover-reels-for-inground-and-above-ground", "best solar pool cover reel aluminum amazon", "Best Aluminum Solar Cover Reels for Easy 1-Person Rolling"),
    ("best-metal-sequestering-agents-for-well-water-fills", "best metal sequestrant for well water pool fill", "Best Metal Sequestering Agents for Well-Water Pool Fills"),
    ("best-cyanuric-acid-chlorine-stabilizers-for-fresh-fills", "best pool chlorine stabilizer cya amazon", "Best Cyanuric Acid (CYA) Stabilizers for Fresh Pool Startups"),
    ("best-solar-powered-robotic-pool-skimmers-2026", "best solar powered robotic pool skimmer amazon", "Best Solar Robotic Surface Skimmers to Cut Pump Runtime"),
    ("best-liquid-solar-covers-for-waterfalls-and-freeforms", "best liquid solar pool cover evaporation", "Best Liquid Solar Blankets for Waterfalls & Freeform Pools"),
    ("best-calcium-hardness-increasers-for-soft-fill-water", "best pool calcium hardness increaser amazon", "Best Calcium Hardness Increasers for Soft-Water Pool Fills"),
    ("best-total-alkalinity-buffers-for-fresh-pool-water", "best pool alkalinity increaser fresh fill", "Best Sodium Bicarbonate Alkalinity Buffers for Fresh Fills"),
    ("best-skimmer-socks-to-reduce-filter-backwashing", "best pool skimmer socks fine mesh amazon", "Best Fine-Mesh Skimmer Socks That Cut Backwash Water Waste"),
    ("best-16-mil-heavy-duty-covers-for-windy-desert-pools", "best 16 mil solar pool cover desert wind", "Best Heavy 16-Mil Solar Blankets for Windy Desert States"),
    ("best-24ft-and-18ft-round-solar-covers-for-above-ground", "best round solar cover above ground pool", "Best 18ft & 24ft Round Solar Covers for Above-Ground Pools"),
    ("best-floating-solar-rings-for-kidney-shaped-pools", "best floating solar rings kidney shaped pool", "Best Modular Solar Discs for Kidney & Freeform Pools"),
    ("best-phosphate-free-stain-preventers-for-new-fills", "best phosphate free metal remover pool", "Best Phosphate-Free Metal Stain Preventers for New Fills"),
    ("best-wireless-pool-thermometers-for-tracking-heat-loss", "best wireless floating pool thermometer amazon", "Best Wireless Floating Pool Thermometers to Track Heat Loss"),
    ("best-deep-bag-leaf-rakes-for-spring-pool-openings", "best deep bag leaf rake pool opening", "Best Mar-Proof Deep-Bag Leaf Rakes for Spring Openings"),
    ("best-liquid-stabilizers-for-instant-day-1-chlorine-hold", "best liquid cya stabilizer instant dissolve", "Best Instant Liquid CYA Stabilizers for Day-1 Chlorine Protection"),
    ("best-saltwater-pool-startup-metal-and-cya-bundles", "best saltwater pool fresh fill startup bundle", "Best Saltwater Fresh-Fill Startup Chemical Gear on Amazon"),
    ("best-above-ground-solar-reels-that-pivot-off-top-rails", "best pivot solar reel above ground pool", "Best Pivot-Mount Solar Cover Reels for Above-Ground Decks"),
    ("best-clear-solar-blankets-for-maximum-pool-heating", "best clear solar pool cover heat retention", "Best Clear Thermal Solar Blankets for Maximum Pool Warmth"),
    ("best-16x32-and-18x36-rectangular-inground-solar-covers", "best 16x32 18x36 rectangular solar pool cover", "Best 16x32 & 18x36 Rectangular Solar Covers for Inground Pools"),
    ("best-iron-stain-prevention-gear-for-new-plaster-fills", "best new plaster iron stain prevention kit", "Best Iron & Scale Control Gear for New Plaster Pool Fills"),
    ("best-wind-resistant-pool-cover-straps-and-reel-kits", "best pool solar cover strap kit reel attachment", "Best Solar Cover Attachment & Reel Straps for Breezy Yards"),
    ("best-all-season-evaporation-saving-bundles-on-amazon", "best pool evaporation saving kit amazon", "Best Pool Evaporation-Control Gear Bundles on Amazon US"),
    ("best-complete-spring-opening-startup-kits-under-150", "best spring pool opening gear checklist amazon", "Best Essential Spring Opening & Startup Gear Under $150"),
]
for sl, kw, title in C13_ROUNDUPS:
    add_entry(sl, "solar-covers-startup-chemicals-and-maintenance-gear", False, True, kw, "amazon-roundup", title, f"Amazon US buying guide for {kw}.", PRODS_BY_CAT["solar-covers-startup-chemicals-and-maintenance-gear"][:5])

# Populate circular Hub & Spoke relatedPaths
by_pillar: dict[str, list[dict]] = {}
for e in entries:
    by_pillar.setdefault(e["pillar"], []).append(e)

CORE_TOOLS = [
    "/pool-volume-and-fill-cost-calculator/",
    "/garden-hose-vs-water-truck-calculator/",
    "/seasonal-pool-maintenance-cost-calculator/",
]

for p_slug, group in by_pillar.items():
    hub = next(x for x in group if x["isPillar"])
    spokes = [x for x in group if not x["isPillar"]]
    hub["relatedPaths"] = [s["path"] for s in spokes[:6]]
    for idx, sp in enumerate(spokes):
        rels = [hub["path"]]
        for offset in (1, 2, -1):
            nb = spokes[(idx + offset) % len(spokes)]
            if nb["path"] != sp["path"] and nb["path"] not in rels:
                rels.append(nb["path"])
        tool = CORE_TOOLS[idx % len(CORE_TOOLS)]
        if tool not in rels:
            rels.append(tool)
        sp["relatedPaths"] = rels[:5]

# Verify exact totals
pillars = sum(1 for e in entries if e["isPillar"])
info = sum(1 for e in entries if not e["isPillar"] and not e["isTransactional"])
trans = sum(1 for e in entries if not e["isPillar"] and e["isTransactional"])
print(f"Total: {len(entries)} | Pillars: {pillars} | Informational SEO: {info} | Transactional Amazon: {trans}")
assert pillars == 13, f"Expected 13 pillars, got {pillars}"
assert info == 500, f"Expected 500 informational articles, got {info}"
assert trans == 300, f"Expected 300 transactional pages, got {trans}"
assert len(entries) == 813, f"Expected 813 total entries, got {len(entries)}"

OUT = DATA / "keyword_map.json"
OUT.write_text(json.dumps(entries, indent=2))
print(f"Successfully wrote {len(entries)} anti-cannibalized entries to {OUT}")
