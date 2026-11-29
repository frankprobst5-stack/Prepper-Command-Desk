#!/usr/bin/env python3
"""Seeds 2 real pages from the OCR'd FM 21-76 (US Army Survival
Manual, 1992/1999) Chapter 14 (Tropical Survival), Water Procurement
section -- mined from the OCR output cached at /tmp/fm2176.txt.

Checked the existing wiki first: it has extensive content on water
CROSSINGS, water DISINFECTION (Making Water Safe in an Emergency,
Finding & Disinfecting Water in Cold Environments), and a snow/ice
water generator -- but genuinely nothing on FINDING water in the
wild in the first place via natural indicators (animals, insects,
birds) or extracting it directly from plants (vines, roots, palms,
condensation). This is a real, significant, and previously
unnoticed gap, not a duplicate of anything already seeded.

Most of these techniques generalize well beyond the source's
tropical framing -- following game trails and bee flight lines to
water, or building a transpiration bag, works in many climates, not
just rain forest. The region-specific plant examples (buri/coconut/
nipa palms, Australian desert oak/bloodwood/water tree roots) are
kept as real, named examples rather than generalized away, since
knowing the actual plants involved is what makes the technique
checkable against a field guide.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fm2176_water_plants.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
FM2176_PDF_URL = "/files/pdfs/Military Manuals/FM-21-76-US-Army-Survival-Manual.pdf"

PAGES = [
    {
        "title": "Finding Water in the Wild — Real Animal, Insect & Bird Indicators",
        "section": "reference",
        "tags": ["water-procurement", "foraging", "survival-navigation"],
        "risk_level": "moderate",
        "body_markdown": """## Quick Version

**Nature itself gives real, learnable clues to where water is — animals, insects, and birds all need it regularly, and their behavior reflects that.**

## Real Animal Clues

**Grazing animals (deer and similar) are usually never far from water, and typically drink at dawn and dusk** — converging game trails often lead toward a water source. **⚠️ Real, important limitation: carnivores are NOT reliable water indicators** — they get much of their moisture from the animals they eat and can go without drinking for long stretches.

**Human tracks often lead to a well, borehole, or soak** — these are sometimes covered with scrub or rocks specifically to reduce evaporation. **Real courtesy/practical rule: replace the cover after you use it.**

## Real Bird Clues

**Grain-eating birds (finches, pigeons, and similar) are rarely far from water and drink at dawn/dusk — real, useful flight-pattern clue: when they fly straight and low, they're heading TO water; returning from water (now full), they fly tree to tree, resting often.** **⚠️ Real, important limitation: don't rely on water birds (ducks, etc.) as a water indicator** — they can fly very long distances without stopping, so their presence doesn't mean water is nearby. **Birds of prey (hawks, eagles) get their liquid from their prey and are not a water indicator either.**

## Real Insect Clues

**Bees rarely range more than 6km from their hive, and that hive almost always has a water source within that range** — seeing bees is a real, meaningful clue. **⚠️ Real, specific technique: a column of ants marching up a tree is heading to a small reservoir of water trapped in that tree** — these trapped reservoirs can exist even in otherwise arid areas. **Most flies stay within about 100 meters of water** — the iridescent green European mason fly is specifically called out as an easy-to-recognize, reliable example of this.

## Detailed Version

**The real, unifying principle: an animal's water dependence (how often and predictably it must drink) is what makes it a reliable indicator or not** — grazing animals, grain-eating birds, bees, and ants all drink on a predictable, frequent schedule, which is exactly why they're useful clues. Carnivores, water birds, and birds of prey are each unreliable for a different real reason (getting moisture from prey, or simply ranging too far), which is worth remembering so you don't waste time following the wrong animal.
""",
    },
    {
        "title": "Getting Water From Plants — Real Vine, Root, Palm & Condensation-Bag Techniques",
        "section": "reference",
        "tags": ["water-procurement", "foraging", "transpiration-bag"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Real, important general caution: water obtained directly from plants by these methods should still be treated as needing purification before drinking** when at all possible — see Making Water Safe in an Emergency.

## Real Vine Tapping

**Vines with rough bark and shoots about 5cm thick can be a real, useful water source** — but **⚠️ not all vines are safe, and this specifically takes learning by experience which ones in your area are drinkable.** **Real, critical safety test: cut the vine and look at the sap — poisonous vines yield a sticky, milky sap; safe, water-bearing vines give a clear fluid.** **⚠️ Real, important technique: some vines irritate skin on contact, so let the liquid drip directly into your mouth (or ideally into a container) rather than putting your mouth against the vine itself.**

## Real Root Digging (Named Example: Australian Desert Trees)

**The water tree, desert oak, and bloodwood (specific Australian species) have roots near the surface that hold real moisture.** **Real technique: pry the roots out of the ground, cut into 30cm lengths, remove the bark, then either suck the moisture out directly or shave the root to a pulp and squeeze it over your mouth.**

## Real Palm Tapping (Named Example: Buri, Coconut & Nipa Palms)

**These palms contain a real, sugary fluid that's good to drink.** **Real technique: bend a flowering stalk downward and cut off its tip** — **re-slicing a thin layer off the cut end every 12 hours renews the flow, yielding up to 1 liter per day** from a single stalk. **Real, practical note: nipa palm shoots grow from the base, so you can work at ground level; other palm species may require climbing to reach a flowering stalk.** **⚠️ Real caution: coconut milk from RIPE nuts can contain a strong laxative — drinking too much can cause you to lose more fluid than you gained from drinking it in the first place.**

## ⚠️ Real Water From Condensation (Transpiration Bag)

**When digging for roots is too much effort, let a living plant do the work: tie a clear plastic bag around a leafy green branch.** **Real mechanism: water inside the leaves evaporates (transpires) and condenses on the inside of the bag** — this is a genuinely low-effort, passive way to collect real drinking water over several hours. **Real variant: placing freshly cut vegetation inside a plastic bag (rather than tying it around a living branch) produces the same condensation effect** — this is the same basic principle behind a solar still.

## Detailed Version

**The real, unifying idea across every technique on this page: plants are constantly moving water through themselves (sap flow, root uptake, leaf transpiration), and each of these 4 methods simply intercepts that movement at a different point** — tapping a vine or palm catches moving sap directly; digging a root catches stored moisture; the condensation bag catches water the plant is actively releasing into the air. Recognizing which interception point is easiest given what's actually growing nearby is the real, practical skill this page is teaching.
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
                "source_url": FM2176_PDF_URL,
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
