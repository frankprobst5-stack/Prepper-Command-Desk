#!/usr/bin/env python3
"""Seeds 3 real pages from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 5 (Shelter, the Greatest Need) and
Chapter 6 (Ventilation and Cooling of Shelters) -- mined from the
layout-preserved text extraction at /tmp/nwss_layout.txt.

Checked existing coverage first: the wiki already has "Expedient
Fallout Shelter — Door-Covered Trench" (a specific shelter design)
and the FM 21-76-sourced "Nuclear Fallout Protection — Time,
Distance & Shielding" page (the general time/distance/shielding
framework, with a 1-meter-of-dirt worked example). What's seeded
here is genuinely different and complementary: the barrier-vs-
geometry shielding distinction, the real and non-obvious "skyshine"
hazard (scattered gamma radiation reaching into an open trench from
ALL directions, even where no fallout sits directly overhead), a
clean 99.9%-attenuation number for 3 feet of earth / 2 feet of
concrete, the specific real finding that a right-angle turn in a
shelter entry passage cuts incoming radiation by about 90%, the
counterintuitive real fact that building a shelter under trees is
WORSE for gamma exposure than open ground, and the critical, often-
overlooked danger of shelter heat/humidity buildup -- which the
Kearny Air Pump (KAP), a real, ORNL-tested, battery-free hand pump
moving up to several thousand cubic feet of air per minute, was
specifically invented to solve.

SCOPING NOTE: the actual step-by-step shelter and KAP build
instructions (exact trench dimensions, pole-laying patterns, KAP
construction) are given in the source's Appendices A and B with
extensive illustrations -- not safely reconstructable from text
alone, consistent with this project's standing rule. These pages
explain the real, generalizable PRINCIPLES (which don't depend on
exact dimensions to understand or apply) and point to the source
book for anyone building the actual structures.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_shelter_shielding.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Shelter Shielding Principles — Barrier Shielding, Skyshine & the Danger of Building Under Trees",
        "section": "reference",
        "tags": ["fallout-shelter", "radiation-shielding", "shelter-siting"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Complements the existing Nuclear Fallout Protection — Time, Distance & Shielding page with a more complete real picture: shielding alone isn't enough if you don't also understand "skyshine," and where you site a shelter matters more than most people would guess.**

## Real Barrier Shielding — a Clean, Complete Number

**⚠️ Real, specific fact: 3 feet of packed earth (or 2 feet of concrete) attenuates about 99.9% of gamma rays from fallout** — only about 1 ray in 1,000 penetrates that much shielding. This is a more complete real figure than a single half-value layer alone, because it reflects enough layers stacked together to matter in practice.

## ⚠️ Real, Often-Missed Danger: Skyshine

**A person sitting in an OPEN trench — even one that somehow kept all fallout particles off themselves and the ground within 3 feet of the trench edges — would NOT be safe, because of "skyshine."** **Real mechanism: gamma rays scatter off nitrogen, oxygen, and other atoms in the air itself**, arriving at the trench from every direction, not just from nearby fallout particles. **⚠️ Real, sobering fact: skyshine from heavy fallout on the surrounding ground alone could deliver a fatal dose to someone in an open trench**, even one that's reasonably deep. **The real fix: full protection requires barrier shielding overhead AND on all sides — not just avoiding direct fallout contact.**

## ⚠️ Real, Counterintuitive Siting Mistake: Don't Build Under Trees

**⚠️ Real, non-obvious fact: more gamma radiation reaches a shelter built under trees than one built on open ground, for the same amount of nearby fallout.** **Real mechanism: fallout particles landing on leaves and branches have a more direct, less-obstructed path of gamma rays down to a shelter below, while fallout particles on open ground get scattered or absorbed by rocks, clods of earth, and other ground-level obstructions before reaching a belowground shelter.** Shade and tree-root difficulty aside, **this is a real, independent reason to prefer open ground over a shaded, tree-covered site when choosing where to dig.**

## Detailed Version

**The real, unifying idea across all three facts on this page: radiation protection is rarely as simple as "get fallout particles away from me" — scattered radiation (skyshine) and indirect paths (through tree cover) both deliver real dose even when the obvious, direct hazard has been addressed.** This is exactly why a well-shielded structure (not just an open trench, however deep) and a thoughtfully chosen site (open ground, not under trees) both matter independently, on top of the basic time/distance/shielding framework already covered elsewhere in this wiki.
""",
    },
    {
        "title": "Shelter Entry Design — Why a Right-Angle Turn Cuts Radiation by 90%",
        "section": "reference",
        "tags": ["fallout-shelter", "geometry-shielding", "shelter-design"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**A real, simple, nearly-free design trick for any shelter entrance: bending the passageway at a right angle dramatically cuts the radiation that reaches the occupants — this is "geometry shielding," distinct from the barrier shielding (thick material) already covered elsewhere.**

## Real Mechanism: Distance and Turns

**The farther you are from a radiation source, the less reaches you — the same principle that makes a basement under a tall building safer than the floor directly below a contaminated roof.** **The same logic applies to a straight passageway: the longer it is, the less light or gamma radiation travels all the way down it to reach the far end.**

## ⚠️ The Real, Specific Number: A Right-Angle Turn Cuts Radiation ~90%

**⚠️ Real, field-tested fact: a single right-angle turn in a shelter's entry passage — whether the entry itself is vertical (like a hatch) or horizontal — reduces the radiation reaching the shelter room by about 90%.** Radiation (and light) traveling down a passage largely continues in a straight line; a sharp bend forces it to scatter and lose most of its intensity rather than reaching the living space directly. **This is a real, large, low-cost protective gain purely from the SHAPE of the entry, independent of how thick any of the surrounding earth or material is.**

## Real, Field-Tested Confidence: This Is Achievable

**⚠️ Real, documented evidence this is genuinely buildable by ordinary untrained people: two non-athletic college students built a complete 4-person shelter of this basic type in just over 35 hours, working with only hand tools; a family of six (including young children) built a 6-person version and occupied it within about 32.5 hours of first receiving the instructions.** These weren't experienced builders — they were ordinary volunteers working from written instructions alone.

## Detailed Version

**The real, most useful idea on this page: radiation protection isn't only about how much material you pile on top of a shelter — the SHAPE of the entrance matters almost as much, and costs nothing extra to get right.** A straight, short entry trench throws away a real, substantial amount of free protection that a simple right-angle bend would have provided; incorporating that bend into any shelter design (not just the Pole-Covered Trench Shelter this specific finding came from) is a real, broadly applicable improvement.
""",
    },
    {
        "title": "Shelter Ventilation — Why It's Life-or-Death & the Kearny Air Pump (KAP) Concept",
        "section": "emergency",
        "tags": ["fallout-shelter", "shelter-ventilation", "heat-illness"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**This page explains why shelter ventilation is genuinely as life-critical as radiation shielding, and what the KAP (Kearny Air Pump) is — not how to build one. The real build instructions require the illustrated patterns from the source book, linked to this page.**

## ⚠️ Real, Critical Danger: A Well-Shielded Shelter Can Still Kill You

**⚠️ Real, often-overlooked fact: a shelter with excellent radiation protection but inadequate ventilation can become deadly on its own, in warm or hot weather, within days or even hours — from heat and humidity alone, not radiation.** **Real mechanism: body heat and sweat from occupants in a crowded, long-occupied shelter gradually saturate the floors, walls, and ceiling's capacity to absorb that heat** — what felt refreshingly cool on day one can become dangerously hot by day two or three, specifically because the surrounding earth has nowhere left to put the absorbed heat. **Occupants who remain inside such a shelter without adequate forced air movement risk real heat collapse.**

## Real Solution: Forced-Air Ventilation

**The real fix is forcing an adequate volume of outdoor air through the shelter — passive airflow alone usually isn't enough once a shelter is fully occupied for days.** The source describes "Directional Fanning" as the simplest real method (manually fanning air in a consistent direction) and a purpose-built pump as the most effective.

## ⚠️ Real Concept: The Kearny Air Pump (KAP)

**The KAP is a real, simple, hand-pulled air pump — invented in 1962, extensively tested (including 1,000 hours of continuous operation at Oak Ridge National Laboratory with only minor wear) and later refined through field tests by Stanford Research Institute and other real research organizations.** **⚠️ Real, remarkable performance numbers: a 6-foot KAP can move up to 4,000 cubic feet of air per minute; even a smaller version, operated by one person pulling a cord, has moved around 300 cubic feet per minute through a real occupied shelter — enough air to push it through insect screens at both the entrance and exit.**

**⚠️ Real, documented outcome: a real family of six occupied a narrow trench shelter continuously for 77 hours while outdoor temperatures reached 93°F — remaining safe specifically because their homemade KAP kept adequate airflow moving through the shelter.** Without it, the source states plainly that the heat-humidity conditions would have driven them out.

**Real, practical bonus: the same airflow that cools and ventilates a shelter, pushed through insect screening at the entrances, also keeps biting insects (a real, separate nuisance/health hazard in an occupied shelter) from getting inside.**

## Detailed Version

**The real, most important idea on this page: don't treat shelter-building as "finished" once the radiation shielding is adequate — ventilation is a genuinely separate, equally life-critical requirement, especially in warm weather and with multiple occupants.** A shelter that would otherwise protect its occupants perfectly from fallout can still become lethal from heat alone if airflow is neglected, which is exactly the real, documented failure mode the KAP was built to prevent.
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
