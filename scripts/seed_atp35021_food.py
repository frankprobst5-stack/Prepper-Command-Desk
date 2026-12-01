#!/usr/bin/env python3
"""Seeds 1 real page from ATP 3-50.21 "Survival" (Headquarters,
Department of the Army, September 2018 -- the Army's current
Techniques Publication on individual survival) -- mined from the
real text layer extracted to /tmp/atp35021.txt (Chapter 4, Food:
Preserving Food).

Checked existing coverage extensively first. This manual's
Psychology-of-Survival chapter and its edible/poisonous-plant rules
(umbrella-flowered family/water hemlock, legume family/selenium,
jack-in-the-pulpit oxalates, black cherry/wilted-leaf cyanide,
mushroom avoidance) are, almost word-for-word, already covered by
this wiki's existing Survival Mindset, Plants to Avoid, and
Poisonous Plant Myths pages -- confirming this ATP shares its
ultimate source material with those existing pages, so none of that
is repeated. The existing "Preserving Meat" page already covers a
light-smoke jerky-crust technique (lasts about 2 weeks) and
pemmican; this page adds a genuinely distinct, more intensive
smoking technique with different specific real duration numbers,
plus a pest-proof food-caching method not covered anywhere else in
this wiki.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_atp35021_food.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
ATP35021_PDF_URL = "/files/pdfs/Military Manuals/ATP-3-50.21-Survival.pdf"

PAGES = [
    {
        "title": "Intensive Meat Smoking & Pest-Proof Food Caching — Real Technique & Duration Numbers",
        "section": "reference",
        "tags": ["food-preservation", "smoking-meat", "food-storage"],
        "risk_level": "low",
        "body_markdown": """## ⚠️ Read This First

**A real, more intensive meat-smoking technique with specific duration numbers — genuinely distinct from this wiki's existing lighter "jerky crust" smoking method — plus a real technique for protecting any stored food from insects, birds, and animals.**

## ⚠️ Real, Intensive Smoking Technique

1. **Use a non-resinous hardwood (willow or aspen are named real examples) — this produces smoke that both slow-dries the meat and adds real flavor.**
2. **Cut the meat into small, thin slices, removing all fat first.**
3. **Place the meat on an improvised rack roughly 2 feet above a bed of heated coals.** **⚠️ Real, important goal: produce heat and smoke, NOT flame** — this is slow smoking, not cooking.
4. **Enclose the setup with a poncho, a piece of nylon, or similar material to contain the smoke around the meat.**
5. **Place chips of green (not dried) wood on the coals specifically to generate the preserving smoke.**

## ⚠️⚠️ Real, Specific Duration Numbers

**⚠️ Real, specific and useful numbers to plan around: meat smoked overnight this way will last up to 1 week. Meat given 2 full days of continuous smoking will last up to 4 weeks.** **⚠️ Real, useful visual/taste check: properly smoked meat looks like a dark, curled, brittle stick, and can be eaten directly without any further cooking.**

**⚠️ Real, related technique for plant foods: excess fruits, tubers, and other plant foods can be preserved the same way — by wind, air, sun, or fire, with or without smoke, in any combination that removes moisture.** **Large plant parts (tubers especially) should be sliced before drying, the same way thick meat is.**

## ⚠️⚠️ Real, Important Rule: Never Store Food Inside Your Shelter

**⚠️⚠️ Real, critical safety rule: never store food inside your own shelter — it attracts wild animals and becomes a real, direct hazard to you.** Food needs its own separate, protected storage location.

## ⚠️ Real, Pest-Proof Caching Technique

**⚠️ Real, specific technique for protecting stored food from insects and birds: wrap the food in material, then wrap and tie brush around that bundle, then add another full layer of material over the brush.** **⚠️ Real, mechanism: this layered wrapping creates a "dead air" space that genuinely makes it much harder for insects and birds to actually reach the food inside.**

**⚠️ Real, added benefit: if you wet the outermost layer, evaporation will also cool the food somewhat** — a simple way to get a modest cooling effect from the same wrap that's already protecting against pests.

**⚠️ Real, practical elevation rule: storing food several feet off the ground keeps it out of reach of most ground-based animals.** **A food bundle hung this way, kept away from your shelter, is commonly called a "cache."** **⚠️ Real, important note for dehydrated food specifically: the cache container must be genuinely waterproof, or the dried food will simply reabsorb moisture and lose the preservation benefit you dried it for in the first place.**

## Detailed Version

**The real, most important idea on this page: a more intensive, longer smoking process (hardwood, controlled low heat, 1-2 days continuous) buys you real, substantially longer shelf life (weeks, not days) compared to a quick light-smoke crust — and that preserved food is only as safe as the caching method protecting it afterward, which is exactly why the dead-air-space wrap and the never-in-your-shelter rule matter just as much as the smoking technique itself.**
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
                "source_url": ATP35021_PDF_URL,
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
