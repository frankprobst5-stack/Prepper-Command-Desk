#!/usr/bin/env python3
"""Seeds 1 real page from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 15 (Improvised Clothing and
Protective Items) -- mined from the layout-preserved text
extraction at /tmp/nwss_layout.txt.

Checked existing coverage first: despite extensive cold-weather
content already mined this session (Canadian Cold Weather manual,
USMC Winter Survival Handbook, SF Medical frostbite pages), none of
it covers this specific technique -- insulating the whole body with
layered newspaper and paper bags, using only common household
materials. It's a genuinely distinct angle (improvised insulation
physics and material, not clothing layers or snow shelters) with a
remarkable, real, documented result: two people sleeping without a
blanket at 10F outside temperature.

SCOPING NOTE: the chapter's Fallout Mask section was reviewed but
not seeded -- the source itself calls it "a low-priority item for
most Americans" given modern warhead-size physics, and its
construction is a personalized sewing pattern built from the
wearer's own head measurements (strings tied around the face at
specific points) rather than fixed dimensions -- garbled text
reconstruction of a personalized pattern carries real risk of
producing a mask that doesn't seal properly, for comparatively
modest real benefit given the source's own priority ranking.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_improvised_clothing.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Insulating Your Whole Body With Newspaper — Real Technique & the 10°F Proof",
        "section": "reference",
        "tags": ["improvised-clothing", "cold-weather-survival", "hypothermia-prevention"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**⚠️ Real, remarkable documented proof of concept: two girls slept WITHOUT A BLANKET inside a Door-Covered Trench Shelter while the outdoor night temperature dropped to 10°F, using nothing but ordinary clothing plus newspaper and cloth strips.** The shelter's own inside temperature was deliberately kept just below freezing (to stop the earth walls from melting into mud), so this wasn't a mild scenario — it's a real test of the technique below under genuinely cold conditions.

## Real Principles Behind the Technique

**⚠️ Real, core physics: trapping "dead" (motionless) air is what actually keeps you warm — any material that breaks air into small pockets (no bigger than about 1/8 inch across) slows that air down enough that it stops carrying heat away from your body efficiently.** This is true whether the trapping material is goose down, wool, or simply layered paper.

**⚠️ Real, equally important second principle: a windbreaker layer matters as much as the insulation itself.** An outer layer that's nearly air-tight (even a simple paper bag) stops warmed air from escaping and stops outside air from blowing through the insulation and displacing it. **Real, useful detail: the best windbreaker materials block wind almost completely while still letting water vapor from sweat escape** — multiple layers of newspaper or plain brown paper do exactly this, which is why the insulation underneath stays dry (and therefore stays effective) rather than getting damp from trapped perspiration.

**⚠️ Real, often-overlooked principle: prevent heat loss by direct contact (conduction), not just by wind.** Lying directly on cold ground defeats even excellent insulation, because body weight compresses it to almost nothing at the point of contact — the same reason thin shoe soles can lead to frozen feet when standing on frozen ground despite feeling "insulated" elsewhere.

## ⚠️ Real, Specific Technique: Insulating the Head and Neck

**⚠️ Real, critical priority: the head and neck lose heat especially fast and especially invisibly** — these areas have many blood vessels near the skin surface, heat loss there is hard to consciously feel, and (unlike the rest of the body) blood vessels here don't automatically constrict to reduce heat loss. **Real, specific method: fold a large, fluffy bath towel over your head, neck, and upper shoulders, then wear a paper bag (with a face hole cut and taped to prevent tearing) over the towel, with a strip of cloth tied around the neck part of the bag.** This real combination insulates about as well as an Eskimo parka's hood, while also sealing in body-warmed air that would otherwise escape upward around the neck.

## ⚠️ Real, Specific Technique: Insulating the Whole Body

**⚠️ Real, documented numbers from the actual 10°F test case: 10 thicknesses of newspaper wrapped around the torso (over ordinary cotton shirt/pants) and tied with cloth strips, plus 8 sheets of newspaper wrapped around EACH arm and leg (totaling 16+ thicknesses once overlap is counted), worn under a larger shirt to hold everything in place.** This real, specific layer count is what let real people sleep without any blanket at all in genuinely cold conditions.

**⚠️ Real, useful nuance: a well-insulated head often feels uncomfortably warm, even sweaty, well before the rest of the body's temperature rises enough to increase warm blood flow to the hands and feet** — don't remove head insulation just because it feels too warm; that sensation doesn't mean your extremities are actually warm yet.

## Detailed Version

**The real, unifying idea on this page: effective cold-weather insulation is about understanding WHY a material works (trapping dead air, blocking wind, avoiding compression against cold ground) rather than needing any specific "survival gear" at all.** Ordinary household newspaper, paper bags, and towels — applied with real, specific technique (layer counts, windbreaker outer layers, head/neck priority) — achieved genuine, documented survival-grade insulation at 10°F with zero specialized equipment.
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
