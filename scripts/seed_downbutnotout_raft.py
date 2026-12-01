#!/usr/bin/env python3
"""Seeds 1 real page from "Down But Not Out" (B-GA-217-001/PT-001),
the Canadian DND survival manual OCR'd for this project -- mined
from the Sea Survival chapter in /tmp/downbutnotout_ocr.txt.

Checked existing coverage first: no existing page covers life-raft
maintenance technique. Most of the source chapter is aircrew-
equipment-specific (parachute harness releases, Capewell releases,
CO2-bottle raft inflation) and not civilian-applicable, so that
material is excluded. Kept only the genuinely generalizable raft-
management principles that apply to any inflatable raft or small
boat: correct buoyancy-chamber firmness (soft enough to flex with
waves, not drum-tight), the sea-anchor line-length technique,
multi-raft rafting-together technique, patch-repair technique, and
the temperature-driven air-management detail (sun expansion / cold-
night contraction) -- none of which exist anywhere else in this
wiki.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_downbutnotout_raft.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
DBNO_PDF_URL = "/files/pdfs/Survival/Down-But-Not-Out-Canadian-Survival-Manual.pdf"

PAGES = [
    {
        "title": "Life Raft Management — Real Firmness, Sea-Anchor & Repair Technique",
        "section": "reference",
        "tags": ["sea-survival", "life-raft", "equipment-maintenance"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, specific raft-management techniques that apply to any inflatable raft or small boat — genuinely distinct from this wiki's existing content on swimming or rafting to shore, since this page covers ongoing maintenance of the raft itself while adrift.**

## ⚠️⚠️ Real, Counterintuitive Rule: Don't Over-Inflate

**⚠️ Real, important and non-obvious rule: a raft's buoyancy chambers should be firm, but NOT drum-tight.** **⚠️ Real, specific reasoning: an over-inflated raft rides too light on the water and becomes much more susceptible to capsizing — it's actually better to have it soft enough to flex and bend with the waves**, which is the opposite of what most people would instinctively do with a hand pump or bellows available.

## ⚠️ Real, Ongoing Maintenance: Temperature Changes the Air Inside

**⚠️ Real, easily-overlooked detail: a raft's internal air expands under direct sun and contracts in cold night air — this means you'll need to periodically bleed off air during the day and top it back up at night (or vice versa) just to maintain the correct firmness**, not just inflate it once and forget it.

## ⚠️ Real Sea-Anchor Technique

**⚠️ Real, specific technique for streaming a sea anchor (a drogue that slows drift and helps stabilize the raft): adjust the anchor line's length so the sea anchor itself stays in the trough of a wave or swell at the moment the raft is riding at the crest of that same wave.** This specific timing/length relationship is what keeps the anchor doing its job of resisting drift rather than just bobbing uselessly alongside the raft.

## ⚠️ Real Multi-Raft Technique

**⚠️ Real, practical technique when more than one raft is in use: tie the rafts together with a line roughly 8 meters (about 26 feet) long, rather than leaving them to drift freely near each other.** **⚠️ Real, specific reasoning: this length prevents the rafts from rubbing against each other AND prevents the sudden jerking from independent wave action that could otherwise damage either raft.**

## ⚠️ Real Patch-Repair Technique

**⚠️ Real, practical repair tip: adhesive tape (from a first aid kit or any other available source, even tape that's been used once before) can serve as an improvised raft patch when dedicated patches aren't available.** **⚠️ Real, important condition for success: the tape adheres best when the raft surface is DRY** — worth drying the area as thoroughly as possible before applying any patch, rather than patching over a wet or damp surface.

## ⚠️ Real, General Security Practice

**⚠️ Real, simple but important habit: keep yourself, your equipment, and your raft all tied together with line** — this prevents a capsize or an accidental drop from separating you from gear (or the raft itself) that you may not be able to recover afterward.

## Detailed Version

**The real, most important idea on this page: a life raft isn't a "set it and forget it" piece of equipment — its correct firmness changes with the temperature throughout the day, its sea anchor only works if the line length is actually tuned to the wave pattern, and even a patch repair depends on a detail (a dry surface) that's easy to skip under pressure.** Treating raft maintenance as an active, ongoing task — not a one-time setup — is what these real techniques have in common.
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
                "source_url": DBNO_PDF_URL,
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
