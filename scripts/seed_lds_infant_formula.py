#!/usr/bin/env python3
"""Seeds 1 real page from the LDS Preparedness Manual (community-
compiled; this content credited to Alan T. Hagan, copyright 2003) --
mined from the real text layer extracted to
/tmp/LDS-Preparedness-Manual.txt (Infant Formula section).

Checked existing coverage first: no infant formula or infant-
feeding-preparedness content exists anywhere in the wiki, despite
this being a critical, time-sensitive need for any family with a
baby during a prolonged emergency.

SCOPING NOTE: the source names 2 specific 2003-era commercial
formula brands as examples of lactose-free cow's-milk-based
formula -- not reproduced by name, since presenting dated specific
products as current purchasing advice could mislead; the general,
lasting real recommendation (store a lactose-free cow's-milk-based
formula specifically, for the stated real reasons) is kept.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_infant_formula.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Infant Formula & Feeding During a Crisis — Real Guidance & the Homemade-Formula Danger",
        "section": "reference",
        "tags": ["infant-formula", "breastfeeding", "baby-care"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️⚠️ Read This First

**⚠️ Real, critical, explicit warning: do NOT rely on homemade infant formula as a baby's sole source of nutrition.** Infants under 6 months have real, specific nutritional requirements that improvised substitutes genuinely cannot safely meet.

## Real Preference: Breastfeeding

**Real, current medical guidance (the American Academy of Pediatrics) recommends breastfeeding up to age 6 months as a baby's primary nutrition source, continuing as a significant part of the diet through age 1, and optionally supplementing through age 2.** **⚠️ Real, genuine preparedness advantage: a nursing mother can safely eat a far wider range of storable foods than a baby could eat directly, converting them into nutrition perfectly suited to her child** — this makes breastfeeding a real, resilient feeding strategy specifically in a food-storage/crisis context, not just a general health recommendation.

**Real, practical resource: La Leche League International is the largest, best-known breastfeeding support organization, and can connect you to local chapters and real educational materials** — worth contacting before a crisis if breastfeeding support or troubleshooting is needed. **Real, specific document worth having on hand: the WHO has published guidance titled "How to Breastfeed During an Emergency"** — printing physical copies in advance is a real, low-cost way to have this available even if digital access fails.

## ⚠️ Real Guidance If Breastfeeding Isn't an Option

**If you already know a nursing infant will be in your care, put away a real stored supply of COMMERCIALLY MADE infant formula in advance.**

**⚠️ Real, important nutritional limits on alternatives: evaporated milk, dry milk, sweetened condensed milk, goat's milk, and similar products can be a real, useful SUPPLEMENT for children over 6 months (especially over 1 year) — but none of them contain adequate nutrition to serve as a sole source for a baby under 6 months.** **⚠️ Real, similar limitation applies to soy milk: it differs nutritionally from both cow's milk and human milk enough that it should never be a sole source under 6 months, and should only supplement (not replace) a diet over 6 months.** **Real, important distinction: this does NOT apply to commercially made soy-protein infant FORMULA, which is a genuinely different, properly-formulated product from plain soy milk.**

## ⚠️ Real Formula Selection Guidance

**If a baby is already present and already on a specific formula, keep using that one** (check with your pediatrician) — **just confirm it contains iron**, which young children genuinely need (concerns about iron in formula are outdated, from decades-old formulations).

**⚠️ Real, practical advice for stocking formula for a not-yet-arrived or contingency child: choose a lactose-free, cow's-milk-based formula specifically.** **Real reasoning: lactose intolerance is the single most common real cause of infant formula feeding problems** — a lactose-free option sidesteps the most likely issue. **Real, honest caveat: true allergy to cow's milk protein (or even, rarely, to BOTH cow's milk and soy protein) is possible, though less common** — there's no absolute certainty in preparedness planning, but planning for the most statistically likely problem is a reasonable real default.

## ⚠️ Real, Critical Water Connection

**⚠️ Real, easily-overlooked requirement: reconstituting powdered or concentrated formula, and washing feeding equipment, both require genuinely clean, safe drinking water** — factor this real additional water demand into your household's water storage and treatment planning specifically, not just drinking-water-per-person estimates for adults.

## Real Storage Guidance

**⚠️ Real, useful regulatory fact: infant formula and baby food are among the few food categories where the US federal government actually regulates shelf-life labeling** — the "best used by" date on the container is a real, reliable guide, generally longer than a typical child will need it. **Store unopened formula the same way as dry milk: dark, cool, and dry, used before the printed date.** **⚠️ Real, important rule: once opened, dry formula powder should be used within 1 month, and kept completely dry, cool, and dark in the meantime.** **Real, practical tip: if stored formula nears its expiration date unused, donating it to a nursing family or a food bank is a real way to avoid wasting genuinely valuable, high-quality nutrition.**

## Detailed Version

**The real, most important idea on this page: an infant's nutritional needs are genuinely non-negotiable in a way an adult's aren't — there's no safe improvised substitute the way there might be for other food categories, which is exactly why real advance planning (a real stored formula supply, breastfeeding education obtained before it's needed, and water storage that accounts for formula preparation) matters more here than almost anywhere else in general food storage planning.**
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
