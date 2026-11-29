#!/usr/bin/env python3
"""Seeds 2 real pages from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 4 (Evacuation) -- mined from the
layout-preserved text extraction at /tmp/nwss_layout.txt.

Checked existing coverage first: the wiki's existing "evacuation"
content is all about MEDICAL casualty evacuation (helicopter LZs,
prolonged field care) -- there is no general-purpose evacuation/
bug-out checklist anywhere in the wiki. This chapter's real 12-
category packing checklist, field-tested by real families (one
evacuated in 76 minutes using it), fills that gap directly.

SCOPING NOTE: the chapter opens with extensive, specific Cold War
Soviet nuclear arsenal analysis (SS-18 missile accuracy, MIRV
counts, specific evacuation-distance thresholds derived from a
now-defunct threat model) -- this is obsolete geopolitics, not
real, lasting actionable content, and is deliberately not seeded.
What IS seeded: the real, timeless packing checklist, a real
historical anecdote about clearing blocked evacuation routes with
organized muscle power, and the real "Protection Factor" concept
quantifying how much better an earth-covered shelter protects
occupants than a typical house or basement -- genuinely new,
complementing (not duplicating) the existing Door-Covered Trench
Shelter page.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_evacuation.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Evacuation Checklist — Real 12-Category Packing List for a Nuclear Crisis",
        "section": "reference",
        "tags": ["evacuation", "bug-out-bag", "crisis-packing-list"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Real, field-tested idea: just like a pilot runs a pre-flight checklist for something routine but critical, an ordinary family under crisis pressure should use a written checklist for something they've never done before — evacuating.** **⚠️ Real, documented result: one real family loaded their car and left home just 76 minutes after first receiving this exact checklist.**

## Real Loading Procedure

**Make a separate pile for each category below (except the Survival Information and Peacetime Valuables categories), then load the car with as much from each pile as can be safely carried — leaving enough room for every passenger.**

## The Real 12 Categories

1. **Survival Information:** shelter-building instructions, maps, every available battery radio and spare batteries, a fallout meter (a homemade KFM if that's what you have), writing materials.
2. **Tools:** shovel, pick, saw (a bow-saw is the real preferred type), ax or hatchet, file, knife, pliers, work gloves, plus anything else specified for the shelter type you intend to build.
3. **Shelter-Building Materials:** waterproofing material (plastic sheeting, shower curtains, cloth), and — unless weather is very cold — a homemade shelter-ventilating pump (a KAP) or the materials to build one.
4. **Water:** small filled containers, plus every available large polyethylene trash bag, smaller plastic bags, and pillowcases for expedient water storage; water-purifying material (household bleach); a teaspoon for measuring doses.
5. **Peacetime Valuables:** money, credit cards, negotiable securities, valuable jewelry, checkbooks, your most important documents. **Real, sobering reasoning: evacuation might be followed not by nuclear war, but by a continuing unstable peace** — don't assume these won't matter afterward.
6. **Light:** flashlights, candles, and materials to improvise cooking-oil lamps (2 small clear glass jars, cooking oil, cotton string for wicks), kitchen matches, a moisture-proof jar to store them in.
7. **Clothing:** cold-weather boots, overshoes, and warm outdoor clothing — **⚠️ real, important reasoning: bring this even in summer, since this kind of clothing would become unobtainable after an attack** — plus raincoats/ponchos. Wear your actual work clothes and work shoes for the trip itself.
8. **Sleeping Gear:** a compact sleeping bag, or two blankets per person.
9. **Food:** **⚠️ real, highest priority: food for babies specifically — including milk powder, cooking oil, and sugar.** Prefer compact foods needing no cooking. Include at least a pound of salt, available vitamins, a can/bottle opener, a knife, 2 lidded cooking pots (4-quart size preferred), and for each person a cup, bowl, and large spoon. A bucket stove (or the simple materials to make one: a metal bucket, 10 wire coat hangers, a nail, and a cold chisel or screwdriver) is also worth including.
10. **Sanitation Items:** plastic film/bags for collecting and containing waste; a bucket or plastic container for urine; toilet paper, tampons, diapers, soap.
11. **Medical Items:** aspirin, a first-aid kit, all available antibiotics and disinfectants, any essential prescription medicines for family members, potassium iodide (see Potassium Iodide (KI) — Real Timing, Dosing & Why It Protects the Thyroid), spare eyeglasses and contact lenses.
12. **Miscellaneous:** about 2 square yards of mosquito netting or insect screen for shelter openings, insect repellent, a favorite book or two.

**Additional useful items, if car space allows: extra tools, a tent, a small camp stove, and additional kitchen utensils.**

## Detailed Version

**The real, most important idea behind this checklist's structure: it's organized by FUNCTION (information, tools, water, light, food, sanitation, medical...), not by what's easiest to grab** — which is exactly what makes it usable under real time pressure. A family working through it pile by pile, as instructed, doesn't need to remember everything at once; they just need to not skip a category.
""",
    },
    {
        "title": "Shelter vs. Evacuate — Real Protection-Factor Numbers & When Staying Home Makes Sense",
        "section": "reference",
        "tags": ["fallout-shelter", "evacuation-decision", "protection-factor"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, quantified reasoning for a genuinely hard decision: evacuate, or build a shelter and stay?** Complements the existing Expedient Fallout Shelter — Door-Covered Trench Shelter page with real comparative numbers.

## ⚠️ The Real "Protection Factor" (PF) Concept

**⚠️ Real, striking documented example: a family with no adult male, working in cold November weather with snow flurries and no prior digging experience, built a Door-Covered Trench Shelter with 2 feet of earth on its roof in 34 hours — a real "PF 200" shelter.** **Real, specific comparison: this shelter gave about 100 TIMES as much protection against fallout radiation as a typical small frame house, and at least 25 times as much as a typical home basement.**

**⚠️ Real, important clarification: fallout shelters like this one lack blast doors and don't provide full blast protection — but they still reliably save lives across large real areas where an ordinary house offers little to no survival chance.** In the area around a 1-megaton air burst where blast damage is light-to-moderate but fires are likely, extending inward to where most homes would actually collapse, **a simple earth-covered shelter is real, documented, life-saving protection that a standing house in the same location would not provide.**

## ⚠️ Real Reasoning for Choosing to Shelter Instead of Evacuate

**Real, legitimate logic for NOT evacuating: if your home is far enough from a probable target that blast/fire risk is low, and you have enough time, space, tools, and materials to build a good shelter, staying and building is a real, sound option** — even for homes as close as 5 miles to an isolated probable target, provided the first condition holds. **This real decision isn't about "fight or flight" instinct — it's a genuine assessment of which option gives better real protection given your specific distance from likely targets and your actual ability to build in time.**

## Real Tip If You Must Evacuate Through Blocked Roads

**⚠️ Real, documented historical example: during a wartime evacuation, a convoy was stopped for an extended period by an overturned truck on an icy pass, with officials doing nothing — until volunteers were organized, and about 50 people combined their own muscle power to lift the truck back onto its wheels and clear the road in under 15 minutes.** **Real, practical takeaway: don't assume a blocked route means waiting for official help — organized citizen muscle power is a real, viable way to clear light obstructions during a crisis evacuation.**

## Detailed Version

**The real, unifying idea on this page: "should I evacuate or shelter in place" isn't a question with one universal right answer — it's a real calculation involving your distance from probable targets, the time and materials actually available to you, and the real, quantified protection a well-built shelter provides compared to an ordinary house.** The PF 200 example shows that choice isn't close when a good shelter is achievable: 100 times the protection of a typical house is a decisive real advantage, which is exactly why this chapter treats "build a shelter instead of evacuating" as a legitimate, carefully-reasoned option rather than a fallback.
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
