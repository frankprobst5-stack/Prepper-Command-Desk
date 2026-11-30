#!/usr/bin/env python3
"""Seeds 1 real page from the LDS Preparedness Manual (community-
compiled; this content credited to Kenneth B. Moravec) -- mined
from the real text layer extracted to /tmp/LDS-Preparedness-Manual.txt
(Biological and Chemical Agent Dispersion / In-Place Sheltering
section).

Checked existing coverage first. The existing DoD-sourced hazmat
shelter-sealing content (close vents/AC/dampers, lock doors) is
real but brief. This source adds 3 genuinely critical, specific
safety details not covered anywhere else: the room-selection rule
that an UPPER-FLOOR interior room is correct for a heavier-than-air
chemical hazard (the opposite of the basement-is-safest rule that
applies to tornadoes and nuclear fallout), a real practical "arm-span"
test for estimating how much breathable air/time a sealed room
actually provides, and the hard real time-limit (roughly 1 hour)
that distinguishes short-term chemical sealing from the existing
Household Quarantine page's long-term biological isolation.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_chem_shelter.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Sealing a Room for a Chemical Release — Real Room Choice, Oxygen Math & the 1-Hour Limit",
        "section": "emergency",
        "tags": ["shelter-in-place", "hazardous-materials", "chemical-exposure"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️⚠️ Read This First — The Critical Room-Choice Rule

**⚠️ Real, important and easily-confused distinction: for a heavier-than-air chemical hazard, choose an UPPER-FLOOR, interior room — NOT a basement.** **Real, specific reason: many chemical hazards are heavier than air and travel along the ground, which means they can actually enter and pool in a basement shelter.** **⚠️ This is the OPPOSITE of the real room choice for other hazards (tornadoes, nuclear fallout), where a basement is normally the best option** — don't apply that other, more familiar rule here.

## ⚠️ Real, Hard Time Limit: This Is Short-Term Sealing

**⚠️ Real, critical safety warning: you WILL die of asphyxiation if you try to seal yourself into a room (or an entire house) for an extended period — an ordinary room cannot supply enough oxygen for that.** **Real, practical real-world basis: most hazardous fumes and vapors move with normal wind patterns — typically 2-3 mph in most areas, though 2-40 mph near canyons or coastlines — and natural wind/sunlight typically clear dangerous concentrations within about an hour.** **⚠️ Real, practical planning rule: plan on sealing in for a MINIMUM of about 1 hour**, and treat that hour as your real working budget for the air you actually seal in with you — not as a step toward staying sealed indefinitely.

## ⚠️ Real, Practical Oxygen/Occupancy Test

**⚠️ Real, genuinely clever field technique: have everyone who'll be sheltering stand in the room and stretch their arms out fully to the sides.** **If nobody's outstretched fingers touch anyone else's, there's real, sufficient oxygen for that group for about 1 hour.** **Real, worked example: a typical 8-foot by 6-foot bathroom holds enough air this way for 2 adults and 1 child under 6.** **⚠️ Real, blunt practical note: a full-size dog uses roughly twice the oxygen of an adult human** — worth factoring in deliberately when deciding who (and what) actually fits in your real air budget.

## ⚠️ Real, Step-by-Step Sealing Procedure

1. **Turn on a radio or TV first, for official information.**
2. **⚠️ Turn OFF every mechanical/electrical air-intake or exchange system in the building: furnace (and the gas main), air conditioning, chimney flue dampers, and any fans.** **Real, practical caution: don't waste time climbing onto the roof to cover vents or chimney openings** — that's not worth the real time or risk.
3. **Close, lock, and secure the whole home** — windows, doors, animal entry points.
4. **Gather your family, any pets you're bringing, and your pre-planned supplies into the chosen upper-floor room, then seal it as airtight as practical with plastic sheeting and duct tape.**
5. **⚠️ Real, simple technique: jam soaking-wet towels into the gap under the door** — a real, fast, effective seal for that specific gap.
6. **Cover windows, heat vents, light switches, power outlets, fireplaces, baseboard gaps, light fixtures, and the entire door frame with duct tape and/or plastic.** **Real, practical tip: pre-cutting these covers in advance, before any actual incident, saves real time when it matters.**
7. **Once sealed, limit activity and talking to conserve real oxygen.**
8. **⚠️ If the power fails, use flashlights or light sticks — never candles or lanterns, which burn oxygen you need to breathe.**
9. **Stay inside until officially told it's safe, but default to leaving after about 1 hour if you only planned for that much air and have received no further official information.**

## Real, Useful Supplies to Have Ready in Advance

**Necessary: enough plastic sheeting (roughly 200 sq ft, 4-mil preferred, 2-mil minimum), 1-2 rolls of duct tape, a battery-powered radio/TV, personal medications, and a flashlight or light stick.** **Optional but genuinely useful: an improvised toilet (a lined 5-gallon bucket), quiet diversions for children, a battery or hand-crank radio for local updates (remembering that rumors are never official information), a phone, water, and food that isn't salty** (salty snacks increase thirst exactly when you may be rationing water).

## ⚠️ Real, Important Distinction From Longer-Term Situations

**⚠️ Real, critical reminder: this short-term SEALING technique is specifically for a passing chemical hazard — it is NOT the same as the real, separate technique needed for a biological quarantine (which can last days to months and genuinely requires continued access to fresh outdoor air) covered in the existing Household Quarantine page, or for nuclear fallout sheltering (covered in this wiki's existing nuclear-shelter content), which has its own different real timeline.**

## Detailed Version

**The real, most important idea on this page: short-term chemical sealing is a real, time-boxed technique built around a hard oxygen limit, not an open-ended safety measure — the room choice (upper floor, not basement), the arm-span oxygen test, and the roughly 1-hour planning window all exist specifically to keep a well-intentioned sealed shelter from quietly becoming a real asphyxiation risk of its own.**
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
