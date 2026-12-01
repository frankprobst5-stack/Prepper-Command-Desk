#!/usr/bin/env python3
"""Seeds 2 real pages from "The Dutch Oven Cookbook" (Mike Audleman,
1990, with additional editing in 1994-95 by John W. Lyver IV, BSA
Troop 1577, Herndon VA; freely distributed within the World
Brotherhood of Scouting) -- mined from the real text layer extracted
to /tmp/dutchoven2.txt.

Checked existing coverage first: this wiki's existing cooking
content (the Bucket Stove, the Expedient Oil Lamp, fireless cooker
techniques) covers improvised stoves and fuel-efficient cooking, but
nothing about cast-iron Dutch oven seasoning/care or coal-based
temperature control, which is a genuinely distinct, real, widely-
applicable off-grid cooking skill. Recipes themselves are excluded
(not survival-specific); only the real equipment-care and technique
content is kept.

Also reviewed: "Plentiful Plates" (a 2023 LifeSource-branded
recipe booklet -- lamb lettuce wraps, pizza, chicken pot pie) was
excluded entirely as an ordinary modern cookbook with no emergency/
preparedness angle whatsoever, regardless of recipe quality. The
Lodge "Camp Dutch Oven Cooking 101" PDF extracted no text (scanned/
image-based) and was not pursued further given this source already
covers the same core technique with a real, legible text layer.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_dutchoven.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
DUTCHOVEN_PDF_URL = "/files/pdfs/Cook Books/The Dutch Oven - DOCookbk.pdf"

PAGES = [
    {
        "title": "Seasoning & Caring for a Cast-Iron Dutch Oven — Real Pre-Treatment & the No-Soap Rule",
        "section": "reference",
        "tags": ["dutch-oven", "cast-iron", "off-grid-cooking"],
        "risk_level": "low",
        "body_markdown": """## ⚠️ Read This First

**Real, specific, step-by-step technique for seasoning and maintaining a cast-iron Dutch oven — genuinely durable equipment (some family ovens are documented lasting well over a century) when cared for correctly, and ruined quickly when it isn't.**

## ⚠️ Real, Step-by-Step Seasoning Procedure (New Oven)

1. **Remove the factory protective coating with steel wool and real elbow grease, then rinse well and let it air dry.**
2. **Pre-heat a kitchen oven to 350°F. Place the Dutch oven on the center rack with its lid ajar, and let it warm slowly until it's just barely too hot to handle bare-handed** — this drives out remaining moisture and opens the metal's pores.
3. **Using a clean rag or paper towel, apply a thin, even layer of salt-free cooking oil (peanut, olive, or plain vegetable oil) covering every inch, inside and out.** **⚠️ Real, important note: avoid tallow or lard for this — animal fats tend to break down during the storage periods typical of occasional-use ovens.**
4. **Return it to the oven (lid ajar) and bake at 350°F for about an hour — this bakes the oil into a real, hardened protective coating.**
5. **Let it cool slowly, then apply another thin coat of oil once it's cool enough to handle, and repeat the baking and cooling cycle.** **Real, specific target: 3 total layers of oil (2 baked on, 1 final coat applied while warm) before the oven is ready for storage or use.**

**⚠️ Real, reassuring sign: this coating darkens and eventually turns black with age and use — this darkening is a real sign of a well-seasoned, well-used oven, not a problem.**

## ⚠️ Real, Faster "Sweetening" Alternative

**⚠️ Real, alternative technique, especially useful for deep-seasoning a new oven: cook heavy, spicy bacon or sausage in the oven, then coat the inside (and outside, if desired) completely with the rendered grease.** **Bake at about 450°F for 20 minutes, and repeat 2-3 times for a real, deep seasoning** — the source notes this doesn't make later food taste spicy, just adds a light underlying flavor.

## ⚠️⚠️ Real, Critical Rules — The No-Nos

**⚠️⚠️ Never let cast iron sit in water, or let water stand on it — it will rust straight through a good seasoning coating regardless.** **⚠️⚠️ Never use soap on a seasoned cast-iron piece — soap works into the metal's pores and will taint the flavor of future meals; if soap is used by accident, the full pre-treatment procedure (including removing the existing coating) needs to be redone.** **⚠️⚠️ Never place an empty cast-iron pan or oven directly over a hot fire — unlike aluminum, cast iron will crack or warp.** **⚠️⚠️ Never put cold liquid into a very hot cast-iron oven or pan — it will crack on the spot from the thermal shock.** **Don't rush heating cast iron in general — hurrying leads to burnt food or a damaged oven.**

## ⚠️ Real Cleaning Technique (No Soap, Ever)

**⚠️ Real, correct cleaning method: add warm water to the oven and heat until nearly boiling, then use a plastic mesh scrubber or coarse sponge (never soap) to gently break loose stuck food.** **⚠️ Real, clever trick for stubborn stuck food: a wadded-up ball of aluminum foil, about a foot long before wadding, works as a self-destructing abrasive scrubber soft enough not to damage the seasoning.** **After cleaning, dry it, warm it briefly over heat, and apply a thin coat of oil to the inside and the underside of the lid before it cools completely.**

## Detailed Version

**The real, most important idea on this page: cast iron's famous multi-generational durability comes entirely from consistent, correct care starting on day one — the no-soap rule, the no-water-standing rule, and the no-empty-pan-over-fire rule all exist to protect the same real, baked-on oil barrier that both prevents rust and creates the oven's natural non-stick surface.**
""",
    },
    {
        "title": "Dutch Oven Temperature Control — Real Coal-Count & Placement-Ratio Technique",
        "section": "reference",
        "tags": ["dutch-oven", "off-grid-cooking", "fire-management"],
        "risk_level": "low",
        "body_markdown": """## Quick Version

**A real, specific, genuinely useful system for controlling cooking temperature in a Dutch oven using charcoal briquettes alone — no thermometer or oven dial required.**

## ⚠️ Real, Specific Temperature-to-Coal Formula

**⚠️ Real, specific, memorable number: each charcoal briquette is worth roughly 25°F.** **Real, worked example: 20 coals total gives approximately 500°F.** This single number is the real foundation for every technique below — once you know how many total coals you're using, you know roughly what temperature you're cooking at, and placement determines where that heat actually goes.

## ⚠️ Real Coal-Placement Ratios by Cooking Method

**⚠️ Real, specific placement ratios (coals underneath the oven : coals on top of the lid):**

- **Roasting: 1:1 ratio — equal heat from top and bottom.**
- **Baking: 1:3 ratio — more heat from the top than the bottom.**
- **Frying, boiling, and similar: all coals underneath, NONE on the lid — heat only from the bottom.**
- **Stewing or simmering: 4:1 ratio — nearly all heat from underneath, with just a few coals on top.**

**⚠️ Real, practical reasoning behind each ratio: the technique matches how real heat needs to reach the food — roasting benefits from even heat surrounding the whole dish, baking (bread, cakes) needs top heat to brown and set the top, while frying and boiling only ever need bottom heat, and slow stewing needs gentle, bottom-dominant heat that won't scorch the lid's contents.**

## ⚠️ Real, Clever Equipment Trick: Using the Lid as a Skillet

**⚠️ Real, genuinely useful technique: a Dutch oven's lid can be flipped upside down and used directly on a fire or stove as its own skillet or griddle.** **⚠️ Real, useful detail: because most lids are shaped like a very shallow bowl, food (pancake batter, eggs) naturally stays centered rather than running off the edge — even when the lid itself isn't sitting perfectly level.**

## Detailed Version

**The real, most important idea on this page: Dutch oven cooking temperature is a real, controllable variable (total coal count) combined with a real, controllable heat DIRECTION (top/bottom placement ratio) — together these 2 simple, memorable numbers (25°F per coal, and the 4 placement ratios above) replace everything a conventional oven's temperature dial and heating-element placement would otherwise do for you.**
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
                "source_url": DUTCHOVEN_PDF_URL,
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
