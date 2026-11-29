#!/usr/bin/env python3
"""Seeds 2 real pages from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 17 (Permanent Family Fallout
Shelters) and Chapter 18 (Trans-Pacific Fallout) -- mined from the
layout-preserved text extraction at /tmp/nwss_layout.txt. This
completes the full-chapter review of this source.

Checked existing coverage first. Chapter 17's PF 40 (the real U.S.
minimum public-shelter standard) and PF 1000 (achievable with a
6-inch concrete roof + 30 inches of earth) figures add 2 new real
benchmarks to the protection-factor framework already partly
covered (the existing Shelter vs. Evacuate page covers a real
PF 200 example) -- most of this chapter's remaining content is
permanent concrete-shelter construction specifics tied to diagrams
(Figs. 17.1/17.2) and is not reproduced.

Chapter 18 (Trans-Pacific Fallout) contains real, still-relevant,
historically-confirmed content often missed even by people who
otherwise prepare for nuclear risk: a nuclear detonation or
accident ANYWHERE in the world can deposit dangerous fallout
on the United States days later via prevailing winds, independent
of whether the US itself is a combatant. Reframed to be country-
agnostic rather than tied to the source's 1980s USSR/China-specific
framing, since the underlying atmospheric-transport phenomenon it
documents is general and still applies regardless of which
countries currently hold nuclear weapons.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_final.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Shelter Protection Factor Targets — Real PF 40 Minimum vs. PF 1000 Achievable",
        "section": "reference",
        "tags": ["fallout-shelter", "protection-factor", "shelter-design"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Adds 2 more real benchmarks to the Protection Factor (PF) framework already introduced in Shelter vs. Evacuate — Real Protection-Factor Numbers (which covers a real PF 200 example) — giving a fuller picture of what's minimally adequate versus what's easily achievable.**

## ⚠️ Real, Official Minimum: PF 40

**⚠️ Real, specific fact: a Protection Factor of 40 (PF 40) is the actual minimum standard for public fallout shelters throughout the United States.** **Real, important nuance: in almost all fallout areas, a PF 40 shelter would prevent occupants from receiving a fatal or incapacitating radiation dose** — but **⚠️ in areas of heavy fallout specifically, PF 40 occupants could still receive a dose large enough to meaningfully raise their cancer risk years later.** **Real, important related point: the larger the dose received while sheltering, the smaller the additional dose a person can safely absorb after leaving before becoming incapacitated — PF 40 spends more of that real margin than a higher PF design would.**

## ⚠️ Real, Easily-Achievable Target: PF 1000

**⚠️ Real, striking fact: a shelter with a 6-inch-thick concrete roof covered by 30 inches of earth — genuinely attainable, affordable construction — can reach a Protection Factor of about 1000.** **Real, concrete meaning of that number: an occupant of a PF 1000 shelter receives only 1/1000th the radiation dose they would receive standing in an open field for the same time period.**

**⚠️ Real, direct conclusion worth acting on: since a far higher protection factor is this easy and affordable to reach, building to only the PF 40 minimum when PF 1000 is readily available is a real, unnecessary gamble** — especially for a PERMANENT shelter, where the extra concrete/earth is a one-time cost rather than an ongoing burden.

## Detailed Version

**The real, unifying idea tying all 3 of this wiki's PF examples together (PF 40 minimum, PF 200 from a real field-tested expedient trench shelter, PF 1000 from a modest permanent concrete design): protection factor scales dramatically with modest additional material, and the "minimum legal standard" is nowhere near the practical ceiling of what's affordable to build.** Treating PF 40 as a floor to clear by a wide margin, rather than a target to just barely meet, is the real, actionable takeaway from comparing these 3 real numbers side by side.
""",
    },
    {
        "title": "Fallout Doesn't Need Your Country at War — Real Historical Evidence of Global Transport",
        "section": "reference",
        "tags": ["nuclear-fallout", "myth-busting", "potassium-iodide"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**A real, often-missed lesson, even among people who otherwise prepare for nuclear risk: your own country does NOT need to be involved in a nuclear war, or even experience a domestic reactor accident, for you to receive dangerous fallout.**

## ⚠️ Real, Historically Confirmed Evidence

**⚠️ Real, documented case: a single above-ground nuclear test explosion overseas (in the few-hundred-kiloton range) produced a fallout cloud that, carried by prevailing winds, reached as far as the central United States within just 3 days of the detonation.** **Real, specific detail: this single test released roughly 15 million curies of iodine-131 — in the same general range as the total iodine-131 released during the Chernobyl nuclear power plant disaster.**

**⚠️ Real, important mechanism: prevailing high-altitude winds circle the globe west to east, meaning a nuclear detonation or serious reactor accident ANYWHERE along that wind path can deposit real fallout on a country that had nothing to do with the event, days later.** This isn't speculative — it's a documented, measured, historical occurrence.

## ⚠️ Real, Practical Consequence: Potassium Iodide Timing Gets Harder

**⚠️ Real, important complication for the existing Potassium Iodide (KI) page's advice to take KI 1 hour to 1 day BEFORE radioactive iodine exposure: if the fallout is arriving via days-long global wind transport from a distant event, the people affected won't have the kind of immediate, local warning that makes "take it before exposure" straightforward to act on.** **Real, practical takeaway: this is exactly why having KI already on hand — not sourced after the fact — matters even for people who don't live near an obvious nuclear target or reactor, and even in an otherwise "uninvolved" country.**

## Detailed Version

**The real, most important idea on this page: nuclear fallout risk is not a binary "my country is at war" or "there's a reactor near me" question — it's a real, global atmospheric-transport risk that can originate from any nuclear detonation or serious accident anywhere, delivered by ordinary prevailing winds over the course of days.** This doesn't change any of the real protective measures already covered elsewhere in this wiki (shelter, time/distance/shielding, KI, water safety) — it just means the honest, documented reason to have them ready isn't limited to "if my country gets attacked."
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
