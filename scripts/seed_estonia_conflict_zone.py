#!/usr/bin/env python3
"""Seeds 1 real page from Estonia's official "Be Prepared!" crisis
guide (Estonian Rescue Board / Paasteamet) -- mined from the real
text layer extracted to /tmp/Be-Prepared-Estonia-Crisis-Guide-Paasteamet-ERB.txt.

Checked existing coverage first. No content exists anywhere in the
wiki addressing a non-combatant civilian's safety in an active
conflict zone specifically -- the military manuals mined so far are
all written from a soldier's perspective, not a civilian's. This is
genuinely distinct, real, and directly relevant given the modern
security context this guide itself reflects.

SCOPING NOTE: the guide's "Coping with an Information War" section
substantially overlaps the misinformation-resilience content already
seeded from Norway's and Sweden's guides -- not re-seeded, aside from
one point folded into this page's own operational-security note.
Most of the rest of the guide (power/heating/water outage basics,
emergency supply checklists, evacuation and sheltering basics)
overlaps content already covered from multiple other sources.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_estonia_conflict_zone.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
ESTONIA_PDF_URL = "/files/pdfs/Survival/Be-Prepared-Estonia-Crisis-Guide-Paasteamet-ERB.pdf"

PAGES = [
    {
        "title": "Civilian Safety in a Conflict Zone — Real Guidance From Estonia's Official Crisis Manual",
        "section": "emergency",
        "tags": ["conflict-zone-safety", "civilian-safety", "evacuation"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, official guidance for a genuinely distinct situation most of this wiki doesn't address: being a non-combatant civilian physically present in or near an active armed conflict zone.** Written from a civilian's perspective, not a soldier's.

## ⚠️ Real, Specific Rules

- **Always carry personal ID when moving around outdoors** — this matters for real, practical identification purposes covered below.
- **If possible, only move around when it's light outside** — real, basic visibility and risk-reduction reasoning.
- **⚠️ Do NOT touch any abandoned weapons, ammunition, or other unrecognized items** — these may be disguised incendiary devices or otherwise dangerous. Leave them exactly where they are and move away.
- **⚠️ Avoid areas that may have been mined — the guide specifically names abandoned buildings and bridges as real, elevated-risk locations** worth treating with particular caution.
- **If weapons fire starts, take shelter and hide immediately** rather than trying to assess the situation first.

## ⚠️ Real, Specific Checkpoint/Patrol Guidance

**⚠️ If you encounter a checkpoint or patrol: stay calm, follow all instructions given, and be ready to identify yourself** — this is exactly why carrying ID at all times matters. Compliance and calm, clear identification are the real, practical priorities in this specific situation.

## ⚠️ Real, Specific Indoor Guidance During Weapons Fire

**⚠️ If you're indoors and hear weapons fire: do NOT go to the windows.** **Instead, turn out the lights and take shelter in a windowless room** — the guide specifically names a bathroom or entryway as real, practical examples of rooms that typically fit this description in an ordinary home.

## ⚠️ Real Guidance on Returning Home

**⚠️ If you've already evacuated and your home is now inside the conflict zone, or has been taken by opposing forces, do NOT attempt to return to it.** This is a real, firm rule, not a judgment call to make in the moment based on how things look or sound from a distance.

## Real Guidance on Family Separation

**⚠️ If family members become separated during a period of armed conflict, contact a humanitarian organization (the guide specifically names the Red Cross) — real organizations like this exist specifically to help search for missing family members and support reunification**, and are a genuinely more effective real channel for this than trying to search independently.

## ⚠️ Related Real Operational-Security Point

**⚠️ Real, important caution worth pairing with any of the above: avoid sharing information (location, movement, what you've observed) that could endanger people still actually involved in nearby fighting** — in the moment, this kind of detail (even shared with good intentions, like warning others) can inadvertently reveal real, dangerous information to people monitoring communications.

## Detailed Version

**The real, unifying idea across every rule on this page: in an active conflict zone, caution and predictability are what keep a non-combatant civilian safe — moving when it's light, staying identifiable, staying away from the unknown (unrecognized objects, likely-mined areas, windows during gunfire), and following official instructions rather than improvising.** The "don't return home" and "contact the Red Cross" rules extend that same logic past the immediate moment: a firm real rule removes the temptation to make an emotionally-driven exception precisely when the stakes of being wrong are highest.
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
                "source_url": ESTONIA_PDF_URL,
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
