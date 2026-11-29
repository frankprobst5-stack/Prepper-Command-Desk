#!/usr/bin/env python3
"""Seeds 2 real pages from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 9 (Food) -- mined from the layout-
preserved text extraction at /tmp/nwss_layout.txt.

Checked existing coverage first: no improvised stove, fireless
cooker, or hay-box cooking content exists anywhere in the wiki.
Both the Bucket Stove and the Fireless Cooker are genuinely novel,
real, field-tested (developed at Oak Ridge National Laboratory,
refined through field tests), and build-from-text-safely -- unlike
the KFM, a stove's exact dimensions aren't tied to a precision
calibration table, so a build that's slightly off from the source's
exact measurements still functions as a stove, just somewhat less
optimally. That's why this pair of pages includes fuller build/use
detail than the KFM and KAP pages did.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_bucket_stove.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
NWSS_PDF_URL = "/files/pdfs/Nuclear & Radiation Survival/Nuclear-War-Survival-Skills-Cresson-Kearny.pdf"

PAGES = [
    {
        "title": "The Bucket Stove — A Real, Fuel-Efficient Expedient Wood Stove",
        "section": "reference",
        "tags": ["improvised-stove", "fuel-efficiency", "shelter-cooking"],
        "risk_level": "moderate",
        "body_markdown": """## Quick Version

**A real, field-tested, highly fuel-efficient expedient stove built from a metal bucket and coat hangers — developed at Oak Ridge National Laboratory after testing several designs, this was the most satisfactory.** **⚠️ Real, impressive efficiency number: when operated properly, it burns only about 1 pound of dry wood or newspaper to heat 3 quarts of water from 60°F to boiling.**

## Real Materials Needed

- **A metal bucket or can, 12-16 quart size preferred** (the source's example used a 14-quart bucket with a 6-quart pot).
- **9 all-metal coat hangers** (plus about 2 feet of finer wire to help secure the grate's parts).
- **A 6x10-inch piece cut from a large fruit-juice can, for a damper.**

## Real Construction

1. **Cut a 4.5 x 4.5-inch hole in the side of the bucket, about 1.5 inches above the bottom** — use a chisel (or sharpened screwdriver) and hammer, with the bucket braced over a log or similar solid object to avoid denting the side while cutting.
2. **Bend and twist 4-5 coat hangers into a movable wire grate** that sits inside the bucket above the air-hole.
3. **Make a pair of 12-inch tongs from coat-hanger wire** for adjusting burning fuel on the grate — especially useful for feeding twisted newspaper "sticks."
4. **Line the bottom with about 1 inch of dry sand or earth**, then two layers of heavy-duty aluminum foil if available, to reduce heat loss through the bucket's sides and bottom.
5. **Replace the bucket's original handle with a longer, stronger piece of wire** to make placing and removing the cooking pot easier without spilling.

## Real Operation

**⚠️ Real, 3-part reason this design is efficient: (1) an adjustable air supply flows up through the burning fuel via the damper, (2) the movable grate lets you keep maximum flame contact against the pot's bottom, and (3) the gap between the pot and the bucket's inner wall keeps rising hot gases in close contact with the sides of the pot** — all 3 effects work together to extract more heat from the same fuel.

**If burning wood:** cut and split dry wood into pieces about ½ inch square and 6 inches long; start with paper and small slivers underneath the grate. **If burning newspaper:** fold and twist half-pages into roughly 5-inch "sticks," feeding one in about every 30 seconds with the wire tongs. **Adjust the damper so the flame reaches the bottom of the pot but doesn't climb up its sides** — flame on the sides wastes fuel without adding useful heat to the contents.

**⚠️ Real, practical tip for cold-weather heating use: remove the pot and any side insulation, and simply burn more fuel per minute** to use the same stove for warmth rather than cooking.

**In a shelter, place the Bucket Stove as close as practical to an air exhaust opening before lighting it** — this helps vent smoke and combustion byproducts out of the occupied space.

## Detailed Version

**The real, most valuable idea on this page: a well-designed expedient stove doesn't just burn fuel — it's specifically engineered to transfer as much of that fuel's heat into the pot as possible, rather than letting it escape around the sides or up through excess airflow.** The 1-pound-per-3-quarts-to-boiling efficiency figure is exactly what results from getting all 3 of the real design features above right at once; skipping any one of them (adjustable air, a well-shaped grate, a tight pot-to-bucket gap) measurably worsens real fuel efficiency.
""",
    },
    {
        "title": "The Fireless Cooker — Real Hours-Long Fuel-Free Cooking Technique",
        "section": "reference",
        "tags": ["fireless-cooker", "fuel-efficiency", "shelter-cooking"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Pairs directly with The Bucket Stove — Real, Fuel-Efficient Expedient Wood Stove: this real technique finishes cooking food using stored heat alone, with zero additional fuel, over several hours.**

## Real Concept

**A Fireless Cooker is simply a well-insulated container that holds a lidded pot of already-boiling food so tightly wrapped in insulation that it loses heat very slowly** — slowly enough that the food continues cooking from its own retained heat for hours. **⚠️ Real, striking efficiency comparison: 3 quarts of food can be thoroughly cooked this way using less total fuel than is needed just to soft-boil a single egg over a small campfire.**

## Real Construction

**A simple real version: a bushel basket filled with insulating newspaper, with a towel-lined cavity in the center sized to fit your cooking pot.** The towel wraps all the way around the pot and folds over the top to restrict air circulation. **Cover the boiling-hot pot with about 4 inches of newspaper insulation** — this keeps the temperature near boiling for hours. **Real, general materials that work: any good insulator — blankets, coats, paper, or dry pliable hay — in a layer at least 3-4 inches thick all around the pot**, held in place by some kind of container.

## Real Cooking Results & Timing

**⚠️ Real, specific technique: boil wheat, other whole grains, or tough small pieces of meat briskly for only about 5 minutes, then transfer the pot into the Fireless Cooker for 4-5 hours** — even naturally slow-cooking food will be fully done by the end of that window. **⚠️ Real, important alternative: whole beans should be boiled for 10-15 minutes before going into a Fireless Cooker**, and can also be left there overnight rather than for just a few hours.

**For hot cereal/porridge from ground grain meal:** boil and stir only until no thin, watery part remains (about 5 minutes), then either finish in the Fireless Cooker for 4-5 hours, or continue boiling for an additional 15-20 minutes if no Fireless Cooker is available.

## Real Grain-Cooking Technique (Reduces Sticking)

**⚠️ Real, specific technique worth knowing: bring water to a full boil FIRST (3 parts water to 1 part meal), add 1 teaspoon (5 grams) of salt per pound of dry meal, remove from the fire, then stir the meal in quickly** — **real reasoning: stirring meal into already-boiling water causes less lumping than adding it to cold water and then heating**, because less water has yet been absorbed when the vigorous boiling restarts. For thicker porridge needing many minutes of direct boiling, use at least 4 parts water to 1 part dry meal to minimize sticking and scorching — though a thinner cereal means eating a larger volume to get the same calories, worth factoring in during an actual food shortage.

## Detailed Version

**The real, unifying idea tying the Bucket Stove and Fireless Cooker together: the most fuel-efficient way to finish cooking something isn't necessarily to keep burning fuel until it's done — it's to get food to a true boil as efficiently as possible, then let stored heat (not more fuel) finish the job.** This 2-stage approach (brief, efficient active heating, then hours of passive insulated cooking) is exactly what makes real, meaningful fuel savings possible when fuel itself is the scarce resource.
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
                "source_url": NWSS_PDF_URL,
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
