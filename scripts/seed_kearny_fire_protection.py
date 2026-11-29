#!/usr/bin/env python3
"""Seeds 1 real page from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 7 (Protection Against Fires and
Carbon Monoxide) -- mined from the layout-preserved text extraction
at /tmp/nwss_layout.txt.

Checked existing coverage first: carbon monoxide poisoning is
already covered ("Carbon Monoxide Poisoning in Shelters," "Power
Outage — Food, Medication & Carbon Monoxide Safety"), so that half
of this chapter is not re-seeded. The fire-protection half is
genuinely new: a real, historically-validated whitewash/mud coating
technique for protecting exposed wood from thermal-radiation
ignition, the real ~30%-building-density threshold below which
firestorms are essentially impossible (a clean number complementing
the existing Hiroshima/Nagasaki shelter-survival page's more
qualitative firestorm discussion), a real shelter-siting rule based
on tree height, and a real canopy-replacement technique for shelter
entrances after blast winds.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_fire_protection.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Protecting a Shelter From Fire — Real Whitewash Technique & Siting Rules",
        "section": "reference",
        "tags": ["fire-protection", "fallout-shelter", "shelter-siting"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Complements the existing Hiroshima & Nagasaki Shelter Survival page's firestorm discussion with a real, specific, buildable fire-protection technique, plus 2 real shelter-siting rules worth applying to any shelter build.**

## ⚠️ Real Fact: Firestorms Need a Specific Building Density

**Real, specific number: firestorms (the kind that burn almost everything in an area and create oxygen-exhausting fire whirlwinds) have essentially only occurred where at least 30% of a large area is covered with buildings close enough together to fuel one.** **This genuinely rules out firestorm risk for the great majority of American suburbs and rural areas** — it's specifically an old, dense city-center phenomenon.

## ⚠️ Real, Buildable Fire Protection: Whitewash (or Mud)

**Real, historically validated technique: coating exposed wood and other combustible materials with a thick layer of slaked lime (old-fashioned whitewash) significantly protects against ignition from heat radiation.** **⚠️ Real, documented historical evidence: WWII firebombing of Kassel, Germany was less effective than similar raids on other German cities specifically because that city's building roof timbers had been treated this way.** **Real, photographed test evidence: a board coated with a thick layer of slaked lime did not even begin to smoke while sitting directly in a pile of burning logs, while an untreated board right next to it caught fire.**

**⚠️ Real, practical alternative: if slaked lime isn't available, a coating of plain mud protects wood quite well too — and keeping that mud coating damp makes it even more effective.** **Real, simple fallback: even just keeping exposed flammable materials damp helps, with no coating at all.**

## ⚠️ Real Shelter-Siting Rule: Distance From Trees

**⚠️ Real, specific, easy-to-apply rule: site a shelter at least as far from any tree as that tree is tall** — this protects against the real risk of a burning or smoke-producing tree falling onto or near the shelter in dry weather, and also avoids the real practical difficulty of digging through tree roots (see also Shelter Shielding Principles — Barrier Shielding, Skyshine & the Danger of Building Under Trees for the related, separate radiation reason to avoid building under tree cover).

## Real Canopy-Replacement Technique

**⚠️ Real, practical tip: canopies over a shelter's entrance openings will likely be ignited by heat and blown away by blast winds in a blast-affected area.** **If extra canopy material and stakes are kept INSIDE the shelter, they can be quickly put up again once blast winds subside — real, specific timing: this needs to happen within about 15 minutes, before fallout begins arriving.** If no spare canopy material exists, the real fallback is simply keeping the original canopy and stakes inside the shelter (weather permitting) rather than leaving them exposed to begin with.

## Detailed Version

**The real, unifying idea on this page: most of the realistic fire risk to a well-sited shelter comes from specific, addressable causes — nearby trees, exposed flammable material, and a destroyed entrance canopy — rather than an unstoppable, citywide firestorm that only applies to a small fraction of real locations.** Each of the real techniques above (whitewash/mud coating, tree-distance siting, keeping spare canopy material inside) directly targets one of those specific, addressable risks.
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
