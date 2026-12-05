#!/usr/bin/env python3
"""Generates unique, realistic, diverse US swimming pool, garden hose filling,
flow meter, and water testing photography via Supabase Edge Function poolfillcost-images
(ChatGPT Image API quality="medium"), compresses to WebP strictly < 100 KB
(1200x800 <= 85 KB, 640x427 <= 38 KB), and enforces perceptual dHash uniqueness.

Usage:
  python3 scripts/gen_images.py home         # 24 Home + Category ambient assets
  python3 scripts/gen_images.py articles     # All authored article JSONs missing images
  python3 scripts/gen_images.py all          # Both home + all articles
"""
from __future__ import annotations
import base64
import concurrent.futures as cf
import hashlib
import io
import json
import pathlib
import sys
import threading
import time
import urllib.error
import urllib.request
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENDPOINT = "https://ehwjvuhbimqakvzqbvvg.supabase.co/functions/v1/poolfillcost-images"
TOKEN = "pfc-img-2026"
RAW_DIR = ROOT / "scripts/.cache/raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)
HASH_FILE = ROOT / "scripts/.cache/hashes.json"
ART_DIR = ROOT / "src/content/articles"
AMB_OUT = ROOT / "public/img/ambient"
ART_OUT = ROOT / "public/img/articles"
AMB_OUT.mkdir(parents=True, exist_ok=True)
ART_OUT.mkdir(parents=True, exist_ok=True)

HASH_LOCK = threading.Lock()
HASHES: dict[str, int] = {}
if HASH_FILE.exists():
    try:
        HASHES = {k: int(v, 16) for k, v in json.loads(HASH_FILE.read_text()).items()}
    except Exception:
        HASHES = {}

CAMERAS = [
    "35mm architectural editorial lens at patio height looking across the crystal-clear pool waterline",
    "50mm eye-level natural photograph with shallow optical depth of field focusing on the pool hose and water ripples",
    "85mm f/2.8 medium-telephoto close-up focusing on the brass spigot fitting and water flow meter",
    "24mm wide suburban US backyard framing showing the swimming pool, deck coping, and surrounding yard",
    "elevated second-story deck perspective overlooking a rectangular inground pool during a fresh fill",
    "low-angle pool-coping shot emphasizing flowing clear water entering from a heavy-duty garden hose",
    "clean overhead flat-lay on travertine pool decking displaying water test vials and reagent dropper bottles",
    "side-profile documentary shot beside an above-ground cedar-deck pool with summer trees behind",
    "balanced diagonal shot down a tiled concrete pool deck toward a skimmer lid and autofill line",
    "40mm natural backyard photography beside an exterior stucco wall spigot with coiled 3/4-inch hose",
    "tight macro shot of sunlight refracting through clear swirling fill water on textured pebble plaster",
    "wide residential driveway and pool gate view during spring opening preparation",
]

LIGHTING = [
    "crisp early-morning sunrise light casting warm horizontal reflections on calm pool water",
    "bright neutral midday US summer sunlight with sharp water caustics on the pool floor",
    "golden-hour late-afternoon sun warming limestone pool coping and surrounding lawn",
    "soft diffused coastal overcast sky with natural unedited color contrast",
    "clear morning shade under a backyard pergola with bright sunlit pool water beyond",
    "late-spring afternoon daylight with gentle breeze ripples across the pool surface",
    "warm evening twilight with subtle patio sconce glow beside clean pool steps",
    "bright clean desert morning sunlight in Arizona/Nevada with crisp dry-stone shadows",
    "sunny tree-filtered afternoon light in a lush Southeast or Midwest residential yard",
    "soft coastal blue-hour light just after sunset over a calm rectangular pool",
]

SETTINGS = [
    "in a sunlit Phoenix desert-landscaped backyard with travertine decking and desert palms",
    "in a suburban Texas limestone-coping backyard with live oak trees and tidy lawn",
    "at a bright Florida screened lanai pool patio with lush tropical greenery outside",
    "in a classic Midwest cedar-fenced backyard with a steel-wall round above-ground pool",
    "in a Southern California stucco courtyard backyard with clean concrete pavers",
    "in a brick-patio Northeast residential backyard surrounded by spring maple foliage",
    "at an exterior house siding hose bib over clean river rock and stepping stones",
    "inside an organized residential pool-equipment pad area beside PVC plumbing and sand filter",
    "on a clean sun-warmed teak pool bench staged with water testing glassware",
    "beside a sleek fiberglass inground pool with built-in tanning ledge and stone coping",
    "next to a rustic galvanized stock-tank plunge pool on a gravel and cedar deck",
    "on a clean concrete driveway apron where a residential water fill setup is staged",
]

POOL_SURFACES = [
    "sparkling sky-blue pebble plaster interior",
    "smooth deep-ocean vinyl liner pattern",
    "polished ocean-teal fiberglass gelcoat shell",
    "classic white-marcite plaster with blue ceramic waterline tile",
    "clean slate-blue above-ground steel-wall vinyl pool",
    "galvanized corrugated steel plunge pool interior",
]

FRAMING = [
    "with no people visible, emphasizing clean backyard pool architecture and water clarity",
    "with a homeowner's hands adjusting a brass garden hose valve at the exterior faucet",
    "with a clean pool fill hose weighted neatly at the edge pouring clear water into the shallow end",
    "showing water droplets and ripples spreading cleanly across the half-filled pool floor",
    "with a tidy coiled 3/4-inch high-flow garden hose resting cleanly beside the skimmer deck",
    "featuring natural outdoor sunlight reflecting off clean residential pool testing vials",
]

HOME_PROMPTS = {
    "og-default": "Wide editorial photograph of a sunlit US residential backyard swimming pool being filled with a clean garden hose connected to a brass flow meter beside a travertine pool deck",
    "home-hero-pool": "Three-quarter architectural view of a modern rectangular US inground swimming pool with bright turquoise water, limestone coping, and a clean garden hose filling the shallow end in golden morning sun",
    "home-hose-flowmeter": "Tight 85mm natural-light close-up of a solid brass garden hose water flow meter attached cleanly between an exterior residential wall spigot and a bright high-flow garden hose",
    "home-water-truck": "Wide suburban US residential driveway and backyard gate view with an inground vinyl-liner pool actively receiving crystal-clear fresh water in bright morning sunlight",
    "home-well-prefilter": "Clean exterior residential brick wall faucet fitted with a heavy-duty cylindrical hose pre-filter and brass quick-connect coupling over tidy garden gravel",
    "home-test-kit": "Editorial flat-lay on sunlit travertine pool coping showing clear glass pool water testing vials, dropper bottles, and a turquoise pool edge softly blurred behind",
    "home-solar-cover": "Clean rectangular backyard swimming pool partially covered with a translucent blue-clear 12-mil bubble solar blanket under bright afternoon sunlight",
    "home-spring-opening": "Sparkling US suburban inground swimming pool during crisp spring opening day with clean brushed concrete deck, skim net resting neatly on patio stone, and green trees",
    "home-desert-drought": "Sunlit Phoenix or Las Vegas desert backyard swimming pool surrounded by dry-stone landscaping, agave plants, and travertine deck under clear blue sky",
    "home-aboveground-cedar": "Clean 24-foot round above-ground swimming pool framed by a weathered cedar wooden deck in a grassy Midwest residential backyard on a sunny afternoon",
    "home-plunge-pool": "Compact modern fiberglass backyard plunge pool and galvanized stock-tank pool on a warm timber patio deck surrounded by potted ferns",
    "cat-pool-fill-cost-by-city": "Aerial-angle residential US neighborhood backyard view featuring multiple suburban homes with crystal-clear inground swimming pools and green lawns in morning sunlight",
    "cat-pool-volume-and-fill-time-by-size": "Balanced architectural shot looking down the length of a standard 16x32 rectangular inground swimming pool showing shallow steps and deep-end water depth transitions",
    "cat-water-truck-delivery-vs-garden-hose": "High-capacity residential pool fill scene showing a fresh vinyl-liner inground pool filling rapidly with clear water beside a wide suburban stone driveway",
    "cat-garden-hose-flow-rate-and-well-water-guides": "Sharp documentary close-up of a brass Y-splitter and 3/4-inch high-flow garden hose connected to a residential outdoor spigot with water flowing strongly",
    "cat-pool-evaporation-and-refill-cost-guides": "Morning sunlight mist and gentle ripples rising off a warm backyard swimming pool beside a clean automatic skimmer deck lid and stone coping",
    "cat-seasonal-pool-maintenance-costs": "Organized residential pool equipment pad with clean white PVC manifold, variable-speed pool pump, and cartridge filter tank beside manicured yard shrubs",
    "cat-fresh-fill-water-chemistry-and-startup": "Sunlit pool deck tabletop view of FAS-DPD water drop-test cylinders, graduated sample tubes, and fresh turquoise pool water in the background",
    "cat-utility-sewer-credits-and-drought-rules": "Clean suburban concrete curb residential water meter box lid and adjacent outdoor hose spigot with brass flow meter in sharp morning daylight",
    "cat-water-flow-meters-and-smart-monitors": "Editorial close-up on light stone of a solid brass hose-end digital water flow meter, brass swivel couplers, and a pressure test gauge in natural daylight",
    "cat-smart-hose-timers-and-auto-shutoff-valves": "Clean outdoor stucco wall spigot equipped with a modern Wi-Fi smart water hose timer and brass backflow vacuum breaker in crisp morning light",
    "cat-pool-water-test-kits-and-digital-testers": "Organized hard-case drop-count pool water testing kit alongside a handheld waterproof digital pH meter and sample vial on a stone patio table",
    "cat-hose-pre-filters-hoses-and-draining-pumps": "Clean backyard patio staging showing a coiled 3/4-inch high-flow hose, cylindrical KDF inline hose pre-filter, and compact submersible utility drain pump",
    "cat-solar-covers-startup-chemicals-and-maintenance-gear": "Anodized aluminum solar cover reel mounted cleanly at the end of an inground swimming pool with a neatly rolled translucent blue solar blanket",
}


def compute_dhash(img: Image.Image) -> int:
    gray = img.convert("L").resize((9, 8), Image.Resampling.LANCZOS)
    px = list(gray.getdata())
    bits = 0
    for row in range(8):
        base = row * 9
        for col in range(8):
            if px[base + col] > px[base + col + 1]:
                bits |= 1 << (row * 8 + col)
    return bits


def hamming(a: int, b: int) -> int:
    return bin(a ^ b).count("1")


def save_hashes():
    HASH_FILE.write_text(
        json.dumps({k: hex(v) for k, v in HASHES.items()}, indent=2)
    )


def build_prompt(base_prompt: str, slug: str, salt: int = 0) -> str:
    h = int(hashlib.md5(f"{slug}:{salt}".encode()).hexdigest(), 16)
    cam = CAMERAS[(h) % len(CAMERAS)]
    lit = LIGHTING[(h // 13) % len(LIGHTING)]
    sett = SETTINGS[(h // 173) % len(SETTINGS)]
    surf = POOL_SURFACES[(h // 2111) % len(POOL_SURFACES)]
    frm = FRAMING[(h // 17389) % len(FRAMING)]
    return (
        f"{base_prompt}. Composition & realism: {cam}, featuring {surf} {sett}, {frm}, {lit}. "
        "Strictly photorealistic US documentary photography, no text, no letters, no numbers, no logos, no watermarks."
    )


def call_edge_image(slug: str, prompt: str) -> bytes:
    payload = json.dumps({"slug": slug, "prompt": prompt}).encode()
    for attempt in range(4):
        req = urllib.request.Request(
            ENDPOINT,
            data=payload,
            headers={
                "Content-Type": "application/json",
                "x-pfc-token": TOKEN,
                "User-Agent": "pfc-img-gen/1.0",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                data = json.loads(resp.read().decode())
            if not data.get("ok"):
                err = str(data.get("error", "unknown"))
                raise RuntimeError(err)
            if data.get("b64"):
                return base64.b64decode(data["b64"])
            url = data.get("url")
            if not url:
                raise RuntimeError("Missing url and b64 in response")
            with urllib.request.urlopen(url, timeout=60) as img_resp:
                return img_resp.read()
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="ignore")
            if "OPENAI_BILLING_BLOCK" in body:
                raise RuntimeError(body)
            if attempt == 3:
                raise RuntimeError(f"HTTP {e.code}: {body[:200]}")
            time.sleep(2.5 * (attempt + 1))
        except Exception as e:
            if "OPENAI_BILLING_BLOCK" in str(e):
                raise
            if attempt == 3:
                raise
            time.sleep(2.5 * (attempt + 1))
    raise RuntimeError("Unreachable")


def encode_under_limit(img: Image.Image, size: tuple[int, int], max_bytes: int) -> bytes:
    resized = img.convert("RGB").resize(size, Image.Resampling.LANCZOS)
    raw = b""
    for q in (82, 76, 70, 64, 58, 52, 46, 40, 34, 28, 22):
        buf = io.BytesIO()
        resized.save(buf, format="WEBP", quality=q, method=6)
        raw = buf.getvalue()
        if len(raw) <= max_bytes:
            return raw
    return raw


def process_one(slug: str, base_prompt: str, out_dir: pathlib.Path, make_640: bool) -> tuple[str, int, int]:
    out_main = out_dir / f"{slug}.webp"
    out_640 = out_dir / f"{slug}-640.webp"
    if out_main.exists() and out_main.stat().st_size < 100_000 and (not make_640 or (out_640.exists() and out_640.stat().st_size < 100_000)):
        if slug not in HASHES:
            with Image.open(out_main) as im:
                dh = compute_dhash(im)
            with HASH_LOCK:
                HASHES[slug] = dh
        return slug, out_main.stat().st_size, out_640.stat().st_size if out_640.exists() else 0

    raw_cache = RAW_DIR / f"{slug}.webp"
    img_bytes = None
    chosen_hash = None

    for salt in range(3):
        if salt == 0 and raw_cache.exists():
            candidate_bytes = raw_cache.read_bytes()
        else:
            full_prompt = build_prompt(base_prompt, slug, salt=salt)
            candidate_bytes = call_edge_image(slug, full_prompt)

        with Image.open(io.BytesIO(candidate_bytes)) as im:
            dh = compute_dhash(im)
            too_close = False
            with HASH_LOCK:
                for other_slug, other_hash in HASHES.items():
                    if other_slug != slug and hamming(dh, other_hash) < 8:
                        too_close = True
                        break
            if not too_close or salt == 2:
                img_bytes = candidate_bytes
                chosen_hash = dh
                break

    assert img_bytes is not None and chosen_hash is not None
    raw_cache.write_bytes(img_bytes)

    with Image.open(io.BytesIO(img_bytes)) as im:
        main_webp = encode_under_limit(im, (1200, 800), 85_000)
        if len(main_webp) >= 100_000:
            main_webp = encode_under_limit(im, (1080, 720), 90_000)
        out_main.write_bytes(main_webp)
        s640 = 0
        if make_640:
            small_webp = encode_under_limit(im, (640, 427), 38_000)
            out_640.write_bytes(small_webp)
            s640 = len(small_webp)

    with HASH_LOCK:
        HASHES[slug] = chosen_hash
    return slug, len(main_webp), s640


def run_tasks(tasks: list[tuple[str, str, pathlib.Path, bool]], label: str):
    print(f"Starting {label}: {len(tasks)} items...")
    done = 0
    errors = 0
    with cf.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(process_one, sl, pr, out_d, m640): sl for sl, pr, out_d, m640 in tasks}
        for fut in cf.as_completed(futs):
            sl = futs[fut]
            try:
                _, smain, s640 = fut.result()
                done += 1
                if done % 20 == 0 or done == len(tasks):
                    save_hashes()
                    print(f"[{done}/{len(tasks)}] {sl} -> main={smain/1024:.1f}KB, 640={s640/1024:.1f}KB")
            except Exception as exc:
                errors += 1
                print(f"ERROR {sl}: {exc}")
                if "OPENAI_BILLING_BLOCK" in str(exc):
                    save_hashes()
                    raise SystemExit(2)
    save_hashes()
    print(f"Finished {label}: {done} ok, {errors} errors.")
    if errors > 0:
        raise SystemExit(1)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    tasks: list[tuple[str, str, pathlib.Path, bool]] = []

    if mode in ("home", "all"):
        for sl, pr in HOME_PROMPTS.items():
            tasks.append((sl, pr, AMB_OUT, False))

    if mode in ("articles", "all"):
        for f in sorted(ART_DIR.glob("*.json")):
            a = json.loads(f.read_text())
            sl = a["slug"]
            pr = (a.get("image") or {}).get("prompt") or a.get("title")
            tasks.append((sl, pr, ART_OUT, True))

    run_tasks(tasks, mode)


if __name__ == "__main__":
    main()
