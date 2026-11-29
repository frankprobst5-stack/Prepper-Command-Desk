#!/usr/bin/env python3
"""Seeds 1 real page from the LDS Preparedness Manual (community-
compiled; this content credited to Alan T. Hagan) -- mined from the
real text layer extracted to /tmp/LDS-Preparedness-Manual.txt.

Checked existing coverage first: the wiki's existing field-latrine
content (cat hole, straddle trench, deep pit, burn-barrel) covers
outdoor/wilderness sanitation -- this page covers a genuinely
distinct, home-specific angle: reusing your home's existing toilet
bowl with a bag-lining technique when sewage service fails but the
fixture itself is intact, plus real chemical options with an
important real safety caution not covered elsewhere.

SCOPING NOTE: the source's cat-hole and pit-latrine content
(options #3 and #4 in the original) substantially duplicates the
existing Field Latrines pages and is not re-seeded here.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_home_toilet.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Using Your Home Toilet When Sewage Service Fails — Real Bag-Lining Technique",
        "section": "reference",
        "tags": ["emergency-sanitation", "toilet-failure", "home-preparedness"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Covers a genuinely home-specific situation distinct from the existing outdoor field-latrine content: your toilet fixture is still intact, but sewage service (or water to flush it) has failed.**

## ⚠️ Real, 3 Core Priorities Regardless of Method

1. **Bury or store all human waste and garbage at least 100 feet away from any water well or open water source.**
2. **Keep flies, roaches, and animals away from both sewage and garbage.**
3. **⚠️ Wash or clean your hands any time you handle something dirty, and always before handling anything that will go into your mouth or someone else's** — this single habit is what actually prevents the real disease spread this whole page exists to avoid.

## ⚠️ Real Technique: Reusing Your Existing Toilet Bowl

**If the bowl and seat are intact and usable:**
1. **Scrub the bowl clean using a 1:10 bleach-to-water solution.** Drain and dry it afterward.
2. **Line the bowl with a plastic or paper bag, then line the INSIDE of that bag with a second, sturdy plastic bag** — lay the seat down over this to keep it open and usable as normal.
3. **Use the toilet normally.** **⚠️ After every use, sprinkle the waste with the same bleach/water solution, OR cover it with a layer of sawdust, wood shavings, lime, dry dirt, or grass clippings** — any of these real, simple materials work to control odor and reduce fly attraction.
4. **Real, practical tip: limiting how much liquid goes into the bag makes it easier to manage and change.**
5. **When the bag is full, or the smell becomes too much: tie the top tightly closed, remove it, and replace with a fresh bag.** Dispose of the sealed bag following your real local/regional waste guidance (buried per the 100-foot rule above, if no other disposal is available).

## ⚠️ Real Alternative Chemicals

**Besides household bleach, several real alternatives work:**
- **HTH (calcium hypochlorite)** — sold at swimming pool supply stores, used as a mixed solution per package directions. **⚠️⚠️ Real, critical warning: NEVER use calcium hypochlorite to disinfect drinking water — it kills the beneficial bacteria in the intestinal tract and causes diarrhea.** This is strictly a waste-treatment chemical, not a water-treatment one.
- **Portable RV toilet chemicals** (liquid or dry, from recreational-vehicle supply stores) — purpose-built for toilets not connected to a sewer line.
- **Powdered chlorinated lime** (from building supply stores) — can be used dry. **⚠️ Real, important distinction: make sure you get chlorinated lime specifically, not quicklime, which is highly alkaline and corrosive and not meant for this use.**
- **Household cleaning/disinfecting products** such as powdered laundry detergent, Lysol, Pine-Sol, or ammonia can also serve this real purpose.

## Real Alternative if the Bowl Itself Isn't Usable

**Use a sturdy 5-gallon bucket, wooden box, or similar container strong enough to sit on.** Use your actual toilet seat on top of it if available, or improvise one from layered heavy cardboard, two boards laid across the opening with a gap, or a cut plywood seat. **Line and manage it exactly the same way as the reused toilet bowl above.**

## Detailed Version

**The real, most useful idea on this page: when sewage service fails but your home and its fixtures are otherwise intact, the real solution is adapting what you already have (the bowl itself, a 5-gallon bucket) with a simple bag-and-disinfectant system — rather than immediately defaulting to an outdoor latrine, which the existing Field Latrines content already covers for when you genuinely don't have a usable indoor fixture at all.**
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
