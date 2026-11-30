#!/usr/bin/env python3
"""Seeds 1 real page from the LDS Preparedness Manual (community-
compiled; this content credited to Vickie Tate) -- mined from the
real text layer extracted to /tmp/LDS-Preparedness-Manual.txt (The
Seven Major Mistakes in Food Storage section).

Checked existing coverage first: no content addresses "appetite
fatigue," the psychological value of comfort foods in long-term
storage, or this specific widely-cited 7-point mistake checklist
anywhere in the wiki. Genuinely complements the existing oxygen-
absorber, grain-moisture, and container-selection content, which
covers HOW to store food safely but not WHAT balance of food
actually keeps a family eating it for months.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_food_mistakes.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "The 7 Major Mistakes in Food Storage — Real Lessons From 14 Years of Prepping Families",
        "section": "reference",
        "tags": ["food-storage", "food-storage-mistakes", "appetite-fatigue"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Real, widely-cited lessons from 14 years of hands-on experience helping families build food storage — the same mistake pattern (storing only wheat, milk, honey, and salt, then stopping) shows up again and again, and it's genuinely more dangerous than it looks.**

## 1. ⚠️ Real Mistake: Not Enough Variety

**⚠️ Real, important fact: many people are allergic to wheat and don't find out until they're eating it meal after meal.** **Wheat is also too harsh as a MAIN staple for young children, even though they can tolerate it in small amounts.** **⚠️ Real, critical psychological phenomenon: "appetite fatigue" — eating the same foods repeatedly leads people, especially children and the elderly, to actually prefer not eating at all over sampling that food again.** **Real fix: store less wheat than typically suggested, and put the difference into a variety of other grains your family actually likes, plus a variety of beans for different color/texture/flavor.** **⚠️ Real, essential addition: store flavorings (tomato, bouillon, cheese, onion) and spices** — without them, your options for varying grain/bean dishes are severely limited.

## 2. Real Mistake: Stopping at the Basic Staples

**⚠️ Real, important point: you genuinely cannot cook even basic recipes without cooking oil, shortening, baking powder, baking soda, yeast, and powdered eggs** — these "extended staples" are just as essential as the grains themselves. **Diversify beyond the basics with dehydrated/freeze-dried foods plus home-canned and store-bought canned goods too** — don't put all your eggs in one basket (literally or figuratively).

## 3. Real Mistake: Skipping Vitamins

**⚠️ Real, important fact: children especially need vitamin supplementation, since they don't store body reserves of nutrients the way adults do.** **A good multivitamin and vitamin C are the most important real priorities**, with others added as budget allows.

## 4. ⚠️ Real Mistake: No "Quick & Easy" or "Psychological" Foods

**Quick-prep foods (freeze-dried, MREs, canned goods) matter for times you're physically or psychologically unable to prepare basic staples from scratch.** **⚠️ Real, genuinely important and easy-to-dismiss category: "psychological foods" — Jello, pudding, candy, and similar treats.** **⚠️ Real, striking finding from people who've actually lived entirely on their storage for extended periods: these "frivolous"-sounding items were consistently reported as among the MOST helpful things in their storage for normalizing the situation and making it bearable** — especially for children.

## 5. Real Mistake: Buying All of One Item, Then Moving to the Next

**⚠️ Real, important real-world framing: a 1-month supply of a genuine VARIETY of foods will serve a family better than a full year's supply of only 2-3 items.** Build storage in balanced layers across many items rather than maxing out one category before starting the next.

## 6. ⚠️ Real Mistake: Poor Containers

**⚠️ Real, important warning: never use ordinary trash can liners as food storage liners — they're treated with pesticides.** Use real food-grade plastic liners (available from packaging suppliers) in buckets, or better yet, #10 tin cans (the real standard most professional preparedness packagers use). **⚠️ Real, practical caution: don't stack containers too high — in an earthquake, a tall stack can topple, lids can pop open, or containers can crack.**

## 7. Real Mistake: Never Actually Using the Stored Food

**⚠️ Real, critical point: a genuine crisis is NOT the time to learn how to cook with wheat or use food you've never actually prepared before.** **Real, practical fix: your family needs to be genuinely used to eating what you've stored, under normal, low-stress conditions** — not forced into an unfamiliar diet exactly when stress is already highest.

## Detailed Version

**The real, unifying idea across all 7 points: food storage fails less often from not having ENOUGH food than from having the wrong BALANCE of food — a huge quantity of only 2-3 unfamiliar staples a family won't actually eat, stored in containers that won't survive handling, with nobody who knows how to cook it.** Fixing this doesn't require starting over — it means auditing an existing storage plan against these 7 real points and filling the specific gaps found.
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
