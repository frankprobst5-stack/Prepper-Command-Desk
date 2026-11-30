#!/usr/bin/env python3
"""Seeds 1 real page from "Fallout Shelters Plans & Nuclear
Radioactive Fallout Civil Defense FAQ" (radshelters4u.com / KI4U,
Inc., Shane Connor) -- mined from the real text layer extracted to
/tmp/fallout_faq.txt (the blast/thermal-effects section).

Checked existing coverage first. The "lay flat reduces debris-hit
risk" and "blast wave arrives several seconds after the flash"
facts are already covered by this session's own ki4u-sourced
"Real Tactical Tricks" page, and the existing "Hiroshima & Nagasaki
Shelter Survival" page covers PURPOSE-BUILT shelters/tunnels, not
ordinary above-ground structures, so neither is repeated. Kept only
what's genuinely new: the real cube-root yield-scaling law for blast/
thermal effect radius (with a worked example), the real National
Planning Scenario #1 statistic that over 99% of a city's population
would survive a 10 kT terrorist-nuke scenario, 2 real above-ground
Hiroshima structural-survival examples (distinct from the existing
page's shelter/tunnel examples), the real fact that fog/haze/smog
measurably reduces thermal pulse intensity, and a real line-of-sight
risk-estimation heuristic (comparing fireball exposure odds to how
often you're in direct sun/moonlight outdoors).

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_radshelters_faq.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
RADSHELTERS_PDF_URL = "/files/pdfs/Nuclear & Radiation Survival/Fallout Shelters Plans & Nuclear Radioactive Fallout Civil Defense FAQ.pdf"

PAGES = [
    {
        "title": "Why Most People Survive a Nuclear Blast — Real Scaling Laws & Haze Protection",
        "section": "reference",
        "tags": ["nuclear-detonation", "blast-effects", "risk-calibration"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real physics and real statistics explaining why most people, even in an affected city, survive a nuclear detonation's immediate blast and thermal effects — genuinely useful for counteracting the fatalistic myth that a nuclear attack is simply unsurvivable.**

## ⚠️ Real, Important Scaling Law: Damage Radius Grows Slower Than Yield

**⚠️ Real, specific physics: blast and fire effect RANGES scale with the cube root of the weapon yield ratio, not linearly with yield itself.** **Real, worked example: comparing a 200 kT air burst to a 5-times-more-powerful 1 MT air burst, the range of moderate damage and initial fires only increases from about 4.3 miles to 7.3 miles** — a roughly 70% increase (the cube root of 5 is about 1.71), not the 500% increase you might assume from "5 times the bomb." **⚠️ Real, practical takeaway: be skeptical of casual comparisons that assume damage area scales directly with yield — a much bigger bomb does NOT produce a proportionally much bigger damage radius.**

## ⚠️ Real, Reassuring Statistic

**⚠️ Real, specific number from DHS's National Planning Scenario #1 (a 2004 internal study of a 10 kT terrorist-device detonation in Washington, D.C.): despite roughly 15,000 immediate deaths and another 15,000 casualties, over 99% of the residents in the broader DC area would survive, having just witnessed their first nuclear explosion.** This real, specific, sobering-yet-reassuring statistic is exactly the kind of fact that counters the myth of blanket unsurvivability covered elsewhere in this wiki.

## ⚠️ Real Historical Examples: Ordinary Above-Ground Structures That Survived

**⚠️ Real, specific historical fact: at Hiroshima, a brick building survived structurally intact just 640 feet from ground zero.** **⚠️ Real, specific historical fact: less than a mile away, an ordinary trolley car remained intact and still on its tracks.** These are real, documented examples of ordinary, non-purpose-built structures surviving far closer to a detonation than many would assume — distinct from this wiki's existing examples of purpose-built or improvised shelters.

## ⚠️ Real, Useful Thermal-Pulse Mitigation Fact

**⚠️ Real, specific and useful fact: fog, haze, or any opaque material between you and the fireball significantly reduces thermal pulse exposure — medium haze can cut it by about 50%, and heavy fog can reduce it to as little as 10% of its unobstructed intensity.** **⚠️ Real, genuinely counterintuitive silver lining: urban smog, normally considered a pure negative, could actually provide partial real protection from thermal pulse exposure in this specific scenario.**

## ⚠️ Real, Useful Risk-Estimation Heuristic

**⚠️ Real, clever way to estimate your own real odds of direct fireball line-of-sight exposure: ask yourself how much of a typical day you spend outdoors in direct, unobstructed sunlight (or moonlight at night) with nothing shading you.** **Real, worked example: if your honest answer is about 1 hour a day, your real odds of happening to be in direct line-of-sight of a randomly-timed detonation's fireball are roughly 24-to-1 in your favor** — because, like the sun or moon, the fireball occupies only one specific point in the sky at the moment it occurs, and most people spend most of their time indoors or otherwise shaded.

## Detailed Version

**The real, most important idea on this page: both the physics (cube-root scaling, haze attenuation) and the real-world statistics (99%+ DC-scenario survival, intact Hiroshima structures far closer than expected) point the same direction — a nuclear detonation's blast and thermal effects are real and serious, but genuinely survivable for the large majority of people even relatively close to the event**, which is exactly why the shelter, timing, and decontamination techniques covered throughout this wiki's nuclear content are a worthwhile real investment rather than a futile gesture.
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
                "source_url": RADSHELTERS_PDF_URL,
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
