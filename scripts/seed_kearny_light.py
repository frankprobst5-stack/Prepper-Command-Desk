#!/usr/bin/env python3
"""Seeds 2 real pages from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 11 (Light) -- mined from the
layout-preserved text extraction at /tmp/nwss_layout.txt.

Checked existing coverage first: no improvised/expedient lamp,
candle-safety, or battery-bulb lighting content exists anywhere in
the wiki. Both pages are genuinely novel.

SCOPING NOTE: the chapter's 2 expedient lamp designs (wire-
stiffened-wick and floating-wick) are illustrated with diagrams
showing exact notch-cutting and bent-nail construction details --
not safely reconstructable step-by-step from text. However, unlike
the KFM (whose accuracy depends on an exact-dimension calibration
table), a lamp built slightly differently from the source's exact
joinery is still a safely functioning lamp AS LONG AS the critical
safety principles are followed -- which are stated as clear,
unambiguous prose, not diagram-dependent: never use kerosene,
diesel, or gasoline (only cooking oil/fat), keep the wick no larger
than 1/16 inch, and never fill the jar more than half full. This
page describes the real design concept and these non-negotiable
safety rules, without claiming to give exact joinery steps.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_light.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Shelter Darkness — Why Even Minimal Light Matters & Real Battery-Bulb Tricks",
        "section": "reference",
        "tags": ["fallout-shelter", "shelter-lighting", "survival-psychology"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Real, documented lesson: total darkness in an occupied shelter is a genuine psychological hazard, not just an inconvenience — and a few simple real techniques provide meaningful light for days to weeks.**

## ⚠️ Real, Documented Case: Why Minimal Light Matters

**⚠️ Real, specific incident worth knowing: in a real multi-day shelter occupancy test, a stable woman who had never previously feared the dark experienced sudden, severe claustrophobia at 2 AM on the third night of total darkness — waking everyone, saying in a controlled but tense voice, "I have to get out of here. I can't orient myself."** She recovered once she reached the entry trench. **Real, important conclusion drawn from this: in a crisis, being completely unable to see at all is especially damaging to morale and composure — even a faint light that only shows the shapes of nearby people and things can turn an unbearable situation into an endurable one.**

## ⚠️ Real, Important Warning

**⚠️ Never bring gasoline or kerosene lamps into a shelter — they produce genuinely dangerous gases (headaches, even death) and, if knocked over by blast winds reaching the shelter, the results would be disastrous.** Any open flame in a shelter should be positioned near the air-exhaust opening to avoid buildup of carbon monoxide and other headache-causing gases; if the shelter must be sealed completely for any reason (such as keeping out smoke from a nearby fire), extinguish every candle and flame first.

## Real, Practical Technique: Car Battery + Small Bulb

**⚠️ Real, specific and surprisingly long-lasting technique: a small 12-volt instrument-panel bulb from a car, run off a car battery, provides enough continuous low-level light for 10-15 nights without draining the battery so much that it can no longer start the car.** **Real electrical tips that make this work safely:**

- **Always match the bulb's voltage to the battery's voltage.**
- **Use thin, high-resistance wire (such as bell wire) with a car battery** — this limits current draw so the small bulb doesn't simply blow out or drain the battery too fast.
- **Connect the battery only after the rest of the light circuit is fully assembled** — not before.
- **Use reflective material (aluminum foil, a mirror, a white board) to concentrate the weak light exactly where it's needed**, rather than letting it scatter uselessly.

**⚠️ Real, practical priority note: building this kind of lighting system is work best done BEFORE a crisis — during an actual crisis, this should rank well below more urgent shelter-building priorities.**

## Real Candle Handling

**⚠️ Real, non-obvious fact: a fully occupied shelter can become humid enough that matches not kept in a moisture-proof container fail to light after just a single day.** Bring all available candles, and keep matches in something like a sealed Mason jar specifically to prevent this failure.

## Detailed Version

**The real, unifying idea on this page: light in a shelter is a genuine psychological necessity, not a luxury — and the cheapest, safest, most available real sources (a car's own 12-volt bulb and battery, ordinary candles kept dry) are more than adequate if the simple precautions above (correct wiring, moisture-proof match storage, keeping actual fuel lamps out entirely) are followed.**
""",
    },
    {
        "title": "The Expedient Oil Lamp — A Real, Self-Extinguishing Safe Shelter Light",
        "section": "reference",
        "tags": ["improvised-lamp", "fallout-shelter", "shelter-lighting"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**A real, Oak Ridge National Laboratory-developed lamp design, inspired by oil lamps used historically by Eskimos and ancient Greeks — genuinely safe enough to use inside an occupied shelter, unlike kerosene or gasoline lamps. This page covers the real design concept and its non-negotiable safety rules — exact joinery (notches, bent-nail supports) is diagram-based in the source and not reproduced here.**

## ⚠️⚠️ The Real, Absolute Safety Rule

**⚠️ DO NOT USE KEROSENE, DIESEL FUEL, OR GASOLINE. Use ONLY fats or cooking oils of the kinds found in a kitchen.** This single rule is what makes the entire design safe — violating it turns a safe shelter lamp into a real fire/toxic-fume hazard.

## Real Design Concept

**A clean glass jar (labels removed) holds the fuel, filled no more than HALF full of cooking oil or fat.** **⚠️ Real, critical detail: the wick must be thin cotton string or twisted cotton thread, no larger than about 1/16 inch in diameter** — this specific thinness is what keeps the flame small and genuinely safe. The wick is held upright with its burning end just above the oil's surface, using either a stiff wire support or a small floating support (the source describes 2 real working variants: a "wire-stiffened-wick" version and a "floating-wick" version). **A loop is added for hanging the lamp**, and aluminum foil is wrapped around roughly two-thirds of the jar and under its bottom to act as a reflector, concentrating the small flame's light where it's actually needed.

## ⚠️ Why This Design Is Genuinely Safe

- **⚠️ Real, documented safety fact: even if a burning lamp of this design is knocked over onto dry paper, the flame is small enough (given the thin wick and kitchen-oil fuel) that it will simply go out rather than start a fire.**
- **Because the flame sits inside the jar, it's unlikely to ignite a careless person's clothing or be blown out by a breeze** moving through the shelter.
- **⚠️ Real, impressive fuel efficiency: with the smallest practical wick and flame, this lamp burns only about 1 ounce of cooking oil or fat in 8 hours.**
- **Even with a flame smaller than a birthday candle, there's enough light to read by** — attach foil to three sides and the bottom, suspend the lamp between yourself and your book at just the right height, and it provides workable reading light. **Real, morale-related detail: during the long, anxious wait for fallout to decay, shelter occupants genuinely appreciate someone being able to read aloud to them.**
- **Real, useful side benefit: the foil-backed glittering light attracts mosquitoes and other insects, which then fall into the oil** — a free pest trap in an unscreened shelter.

## Real Practical Notes

**Two of these lamps can be made in under an hour once materials are gathered — there's no real reason to wait for a crisis to build them.** **⚠️ Real, important storage caution: oil exposed to air deteriorates over time, so don't store a lamp already filled with oil, or keep an oil-soaked wick, for months at a stretch** — assemble the dry parts in advance, but fill with fresh oil close to when it's actually needed.

## Detailed Version

**The real, most important idea on this page: this lamp's safety comes from the combination of 2 specific, non-negotiable choices — kitchen fat/oil instead of a flammable fuel, and a wick thin enough to keep the flame genuinely small — not from the jar or the reflector, which are just there for function and light-direction.** Any build that keeps those 2 real safety choices intact, even if the exact joinery differs from the source's illustrated version, should retain the same real safety properties.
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
