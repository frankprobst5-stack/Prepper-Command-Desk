#!/usr/bin/env python3
"""Seeds 1 real page from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 14 (Expedient Shelter Furnishings)
-- mined from the layout-preserved text extraction at
/tmp/nwss_layout.txt.

Checked existing coverage first: no shelter-furnishing, bedsheet-
hammock, or shelter-dimension-precision content exists anywhere in
the wiki.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_furnishings.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Shelter Furnishings — Why Exact Dimensions Matter & the Bedsheet-Hammock Trick",
        "section": "reference",
        "tags": ["fallout-shelter", "shelter-furnishings", "shelter-comfort"],
        "risk_level": "moderate",
        "body_markdown": """## Quick Version

**⚠️ Real, validated baseline: modern Americans have tolerated living and sleeping for 2 full weeks on a bare concrete floor, with only 8 square feet of space per person** (real civil-defense occupancy tests), with just thin cardboard to ease the hardship. **But real, practical furnishings meaningfully improve health, cleanliness, and morale — and people who are reasonably comfortable are more likely to actually stay inside long enough to avoid dangerous fallout exposure, rather than leaving early out of sheer discomfort.**

## ⚠️ Real, Important Lesson: Small Dimensions Can Matter a Lot

**⚠️ Real, documented cautionary example: in a real field test, airborne infantrymen built two 24-man shelters in under 24 hours, but didn't bother following the specified furnishing dimensions exactly.** **Real, specific consequence: they built the benches too high and the overhead bunks too close to the ceiling, forcing occupants to sit hunched over for hours** — even able-bodied young men would have developed serious back pain and strongly wanted to leave early if actually forced to endure this for days.

**⚠️ Real, separate and more dangerous example: another shelter built with an air-exhaust opening of only 4 square inches per person (following a different, inadequate spec) would become dangerously overheated in warm weather even with a good ventilating pump running** — a much larger exhaust opening is genuinely needed. **The real, unifying lesson: specific shelter dimensions that look unimportant (an exhaust vent's size, a bunk's exact clearance from the ceiling) can be the real difference between tolerable and dangerous, or between tolerable and actually unbearable** — worth following real specified figures rather than guessing when building any part of a shelter design, not just the electrically-precise devices like the KFM.

## Real, Practical Furnishing Ideas

- **Simple furniture works:** one real family brought 4 folding chairs and 2 pieces of plywood (used as narrow bunks, supported by small wooden boxes) and slept/sat in shifts for 72 hours.
- **⚠️ Real wall-covering trade-off worth knowing: covering earth walls with plastic (cut from trash bags) keeps the walls from drying out and crumbling onto people, and stops dirt falling in sleepers' faces — bedsheets make a shelter brighter, but are flammable and a real fire hazard**, so plastic is the generally safer choice.
- **Covering a damp earth floor with plastic, then adding a rug or carpet strips over that, makes a real, meaningful comfort improvement** over bare ground.

## ⚠️ Real, Clever Space-Multiplying Trick: The Bedsheet-Hammock

**⚠️ Real, field-demonstrated technique: ordinary bedsheets (or any sufficiently strong, similarly-sized cloth) can be tied into stable, boat-shaped hammocks and hung securely from a shelter's roof poles** — genuinely more space-efficient than benches or bunks alone. **Real, documented result: using a mix of hammocks, plywood bunks, and floor space, one real 6-person family slept everyone in the same small shelter at once**, rather than needing to rotate in shifts. **In shelters with at least 6-foot ceilings, hammocks can even be stacked one above another**, similar to double-deck bunks, multiplying real usable sleeping capacity in a small footprint.

## Detailed Version

**The real, unifying idea on this page: comfort in a shelter isn't a luxury concern — it's directly tied to whether occupants actually stay inside long enough to get the fallout protection they built the shelter for in the first place.** Both the dimension-precision lesson and the bedsheet-hammock trick serve that same real goal: getting the small, specific details right (exhaust size, bunk clearance, a smart use of ordinary bedsheets) is what turns a technically-adequate shelter into one people can actually tolerate staying in.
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
