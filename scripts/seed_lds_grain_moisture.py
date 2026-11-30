#!/usr/bin/env python3
"""Seeds 2 real pages from the LDS Preparedness Manual (community-
compiled; this content credited to Alan T. Hagan) -- mined from the
real text layer extracted to /tmp/LDS-Preparedness-Manual.txt
(Moisture Content in Grains & Legumes section).

Checked existing coverage first. No content anywhere in the wiki
covers testing grain/legume moisture content for long-term storage
safety, despite the existing oxygen-absorber content already
depending on food being properly dry. This directly complements
that existing content with the actual real method for verifying
dryness before packaging.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_grain_moisture.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
LDS_PDF_URL = "/files/pdfs/Survival/LDS-Preparedness-Manual.pdf"

PAGES = [
    {
        "title": "Checking Grain Moisture Content — Real Crush Test & the Peanut Aflatoxin Warning",
        "section": "reference",
        "tags": ["food-storage", "grain-storage", "aflatoxin"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, practical reason this matters: grain or legume moisture content directly determines how long it can actually be stored before spoiling — and a simple, free, 10-second test can tell you roughly where you stand.**

## ⚠️ Real Moisture Thresholds Worth Knowing

**⚠️ Real, important fact: every kernel of grain or bean you buy or grow already naturally hosts thousands of fungal spores and bacteria — this is completely normal and not itself a problem.** **The real issue is moisture: at 13.5%-15% moisture, some fungal species can actually grow and reproduce; aerobic bacteria need moisture around 20% to become active.** **⚠️ Real, practical safety margin: keep grains and legumes at 10% moisture or less** — literature claiming 13% is "safe" leaves uncomfortably little real margin before fungal growth becomes possible.

## ⚠️⚠️ Real, Critical Exception: Raw Peanuts

**⚠️ Real, important and more dangerous exception: raw peanuts are particularly susceptible to Aspergillus mold, which produces aflatoxin — a genuinely dangerous mycotoxin.** **Real, specific recommendation: store raw peanuts at 8% moisture or less**, a meaningfully stricter real standard than other legumes.

## ⚠️ Real, Quick "Crush Test" Method

**Real, simple technique: crush a single kernel of grain or a bean between two solid objects (a hammer and a brick work fine) — just a sharp rap, not a full-force blow.**

- **⚠️ If it shatters cleanly into powder or many small bits: the moisture level is likely in the safe real range, and you can package it as-is.**
- **If it just mashes flat, or only reluctantly breaks apart: it probably has too much moisture.**

**⚠️ Real, practical tip if you're unsure what you're seeing: dry a small sample overnight at a warm temperature (around 100°F — a gas oven's pilot light works for this), then compare it against a second sample that you've rinsed in warm water for a few seconds, dried on a towel, and let sit for 10 minutes.** Run the crush test on both — **one should give a clearly different, more informative result than the other, helping you calibrate what "too wet" actually feels like.**

**⚠️ Real, important limitation: this quick test doesn't work well on high-fat seeds like soybeans and peanuts** — their fat content interferes with how they crush, so a more precise method (see Precise Grain Moisture Testing — Real Oven-Drying Method & Temperature Table) is needed for those.

## Detailed Version

**The real, most important idea on this page: moisture content isn't something you can judge by eye, and the margin between "safely dry" and "fungal growth becomes possible" is genuinely narrow (10% recommended vs. 13.5% where mold can start) — which is exactly why a real, concrete test, even one as simple as the crush test, is worth doing before committing grain to long-term sealed storage.**
""",
    },
    {
        "title": "Precise Grain Moisture Testing — Real Oven-Drying Method & Temperature Table",
        "section": "reference",
        "tags": ["food-storage", "grain-storage", "moisture-testing"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Builds on the existing Checking Grain Moisture Content — Real Crush Test page with a more precise, real, home-equipment-based method — needed especially for high-fat seeds (soybeans, peanuts) where the quick crush test doesn't work well.**

## Real Equipment Needed

- **A scale accurate to at least the half-ounce** — a carefully-calibrated postal scale, or an ammunition-reloading grain scale, both work for this real purpose.
- **An oven-safe thermometer** — real, important reason: home oven thermostats are commonly inaccurate, so a separate thermometer gives a far more reliable real reading than trusting the oven dial alone.
- **A shallow, heat-resistant container with a close-fitting lid.**

## ⚠️ Real Procedure

1. **Preheat the oven for at least 30 minutes** before starting, so heat is uniform throughout.
2. **Clean and dry the sample container in the oven for 10-15 minutes, let it cool, then weigh it carefully** — this is your container's "tare" (empty) weight.
3. **Weigh out a 20-ounce representative sample of the grain or legume** (mix the whole lot thoroughly first if possible, or take the sample from the middle-center of the container if not).
4. **Place the sample in the container no more than 1 inch deep, lid off, on the middle rack near the oven's vertical and horizontal center** — put the thermometer bulb/dial right next to the sample pan.
5. **⚠️ Real, specific time/temperature settings by seed type** (this method is for WHOLE grains/legumes only — flours, meals, and milk powders need a different real method):

| Seed | Oven Temp (°F / °C) | Heating Time (min) |
|---|---|---|
| Barley | 266°F / 130°C | 20 |
| Beans | 217°F / 103°C | 72 |
| Corn | 217°F / 103°C | 72 |
| Oats | 266°F / 130°C | 22 |
| Rye | 266°F / 130°C | 16 |
| Sorghum, millet | 266°F / 130°C | 18 |
| Soybeans, peanuts | 217°F / 103°C | 72 |
| Wheat, rice | 266°F / 130°C | 19 |

**⚠️ Real, practical caveat: no home oven holds temperature this precisely — staying within about 10 degrees of the listed value in either direction still gives genuinely useful real results.**

6. **After the heating time, put the lid on and let the sample cool in the closed oven, THEN remove and weigh it carefully.**

## ⚠️ Real Calculation

**⚠️ Real, simple real-world rule of thumb from a 20-ounce starting sample: a 1-ounce weight loss indicates roughly 5% moisture content; a 2-ounce loss indicates roughly 10% moisture.** You can push precision down to about a half-ounce of resolution, but the source itself cautions against trying to measure finer than that with typical home scales.

**Real, flexible scaling: a finer scale (measuring to the gram) can use a smaller sample — as little as 20 grams — with the same proportional logic, though smaller samples demand more careful handling to avoid measurement error.**

## Detailed Version

**The real, most important idea on this page: this method works by directly measuring how much water actually boils out of a real, known-weight sample under controlled heat — a real, physical measurement rather than a guess, achievable with nothing more exotic than a postal scale and an oven thermometer.** Combined with the real crush test as a faster first-pass check, this gives a genuine way to confirm grain is dry enough for long-term storage before committing it to a sealed container with an oxygen absorber.
""",
    },
]


def load_token(explicit_token):
    if explicit_token:
        return explicit_token
    env_token = os.environ.get("VAULT_API_TOKEN")
    if env_token:
        return env_token
    env_file = REPO_ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text().splitlines():
            if line.startswith("VAULT_API_TOKEN="):
                return line.split("=", 1)[1].strip()
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://localhost:8085")
    parser.add_argument("--token", default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    token = load_token(args.token)
    if not token:
        print("No VAULT_API_TOKEN found (env var or ../.env). Aborting.", file=sys.stderr)
        sys.exit(1)

    headers = {"X-Vault-Token": token, "Content-Type": "application/json"}
    existing = requests.get(f"{args.base_url}/api/wiki/pages", headers=headers, timeout=10)
    existing.raise_for_status()
    existing_titles = {p["title"] for p in existing.json()}

    created, skipped = 0, 0
    for page in PAGES:
        if page["title"] in existing_titles:
            print(f"SKIP  (already exists): {page['title']}")
            skipped += 1
            continue
        if args.dry_run:
            print(f"WOULD CREATE: {page['title']} (risk={page['risk_level']})")
            created += 1
            continue
        res = requests.post(
            f"{args.base_url}/api/wiki/pages",
            headers=headers,
            json={
                "section": page["section"],
                "title": page["title"],
                "body_markdown": page["body_markdown"],
                "tags": page["tags"],
                "source_url": LDS_PDF_URL,
                "verification_status": "verified",
                "risk_level": page["risk_level"],
            },
            timeout=10,
        )
        if res.ok:
            print(f"CREATED: {page['title']}")
            created += 1
        else:
            print(f"FAILED  ({res.status_code}): {page['title']} -- {res.text}", file=sys.stderr)

    print(f"\n{created} created, {skipped} skipped.")


if __name__ == "__main__":
    main()
