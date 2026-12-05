#!/usr/bin/env python3
"""Comprehensive SEO, Image (<100KB), Legal Identity, and Amazon Associates Quality Audit for PoolFillCost.com."""
from __future__ import annotations
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ART_DIR = ROOT / "src/content/articles"
DATA_DIR = ROOT / "src/data"
AMB_DIR = ROOT / "public/img/ambient"
ART_IMG_DIR = ROOT / "public/img/articles"
HASH_FILE = ROOT / "scripts/.cache/hashes.json"

if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from validate_article import validate_one  # noqa: E402


def main():
    check_images = "--with-images" in sys.argv
    errors: list[str] = []
    km = json.loads((DATA_DIR / "keyword_map.json").read_text())

    if len(km) != 813:
        errors.append(f"keyword_map.json count {len(km)} != 813")

    pillars = 0
    seo_guides = 0
    transactional = 0
    cities_seen = set()
    sizes_seen = set()
    seo_titles = {}
    meta_descs = {}
    primary_kws = {}

    for e in km:
        sl = e["slug"]
        errs = validate_one(sl)
        if errs:
            errors.extend(errs)
            continue

        a = json.loads((ART_DIR / f"{sl}.json").read_text())
        if a.get("isPillar"):
            pillars += 1
        elif a.get("isTransactional"):
            transactional += 1
        else:
            seo_guides += 1

        if e.get("citySlug"):
            cities_seen.add(e["citySlug"])
        if e.get("sizeSlug"):
            sizes_seen.add(e["sizeSlug"])

        st = a["seoTitle"].strip().lower()
        md = a["metaDescription"].strip().lower()
        pk = a["primaryKeyword"].strip().lower()

        if st in seo_titles:
            errors.append(f"Duplicate seoTitle: {sl} and {seo_titles[st]} -> {a['seoTitle']!r}")
        seo_titles[st] = sl

        if md in meta_descs:
            errors.append(f"Duplicate metaDescription: {sl} and {meta_descs[md]}")
        meta_descs[md] = sl

        if pk in primary_kws:
            errors.append(f"Duplicate primaryKeyword: {sl} and {primary_kws[pk]}")
        primary_kws[pk] = sl

    if pillars != 13:
        errors.append(f"Expected 13 pillars, got {pillars}")
    if seo_guides != 500:
        errors.append(f"Expected 500 non-transactional SEO guides, got {seo_guides}")
    if transactional != 300:
        errors.append(f"Expected 300 transactional Amazon guides, got {transactional}")
    if len(cities_seen) != 120:
        errors.append(f"Expected 120 unique city guides, got {len(cities_seen)}")
    if len(sizes_seen) != 85:
        errors.append(f"Expected 85 unique pool-size guides, got {len(sizes_seen)}")

    if check_images:
        amb_files = sorted(AMB_DIR.glob("*.webp"))
        if len(amb_files) < 20:
            errors.append(f"Expected >=20 ambient WebP images, found {len(amb_files)}")
        for f in amb_files:
            if f.stat().st_size >= 102_400:
                errors.append(f"Ambient image {f.name} >= 100KB ({f.stat().st_size} bytes)")

        for e in km:
            sl = e["slug"]
            m_img = ART_IMG_DIR / f"{sl}.webp"
            s_img = ART_IMG_DIR / f"{sl}-640.webp"
            if not m_img.exists() or not s_img.exists():
                errors.append(f"Missing article image pair for {sl}")
                continue
            if m_img.stat().st_size >= 102_400:
                errors.append(f"Article image {m_img.name} >= 100KB ({m_img.stat().st_size} bytes)")
            if s_img.stat().st_size >= 102_400:
                errors.append(f"Article 640w image {s_img.name} >= 100KB ({s_img.stat().st_size} bytes)")

        if not HASH_FILE.exists():
            errors.append("Missing scripts/.cache/hashes.json")

    combined_legal = "\n".join(
        (ROOT / rel).read_text()
        for rel in ("src/components/Footer.tsx", "src/components/SimplePage.tsx", "src/lib/content.ts")
        if (ROOT / rel).exists()
    )
    for token in ("CARLOS LINGAN BORJA", "Lima, Peru", "info@charlielingan.com"):
        if token not in combined_legal:
            errors.append(f"Missing legal token {token!r} in Footer/SimplePage/content")

    amz_lib = (ROOT / "src/lib/amazon.ts").read_text()
    if "poolfillcost.com-20" not in amz_lib or "poolfillcost.com-21" not in amz_lib:
        errors.append("Missing poolfillcost.com-20 or poolfillcost.com-21 Amazon affiliate tags")

    ads_txt = (ROOT / "public/ads.txt").read_text().strip()
    if ads_txt != "google.com, pub-1070738569472471, DIRECT, f08c47fec0942fa0":
        errors.append("public/ads.txt mismatch")

    gsc_file = (ROOT / "public/google07464c8c60a81e7a.html").read_text().strip()
    if gsc_file != "google-site-verification: google07464c8c60a81e7a.html":
        errors.append("public/google07464c8c60a81e7a.html mismatch")

    if errors:
        print(f"SEO QUALITY CHECK FAILED ({len(errors)} errors):")
        for er in errors[:35]:
            print(" -", er)
        sys.exit(1)

    print(
        f"SEO QUALITY CHECK PASSED: {len(km)} entries "
        f"({pillars} pillars + {seo_guides} SEO + {transactional} transactional), "
        f"{len(cities_seen)} cities, {len(sizes_seen)} pool sizes, legal + ads.txt + GSC + Amazon tags verified"
        + (" + all images < 100KB verified!" if check_images else ".")
    )


if __name__ == "__main__":
    main()
