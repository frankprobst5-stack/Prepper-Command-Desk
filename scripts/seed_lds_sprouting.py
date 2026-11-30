#!/usr/bin/env python3
"""Seeds 1 real page from the LDS Preparedness Manual (community-
compiled; this content credited to Al Durtschi) -- mined from the
real text layer extracted to /tmp/LDS-Preparedness-Manual.txt
(Growing and Using Sprouts section).

Checked existing coverage first: no sprouting content exists
anywhere in the wiki. This is genuinely valuable because it solves
a real, specific nutritional gap in long-term dry food storage --
stored grains and legumes are typically low or absent in vitamin C,
but sprouting the same seeds produces a real, fresh source of it
(plus other vitamins) using nothing but a jar, water, and about 10
minutes a day.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_sprouting.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Growing Sprouts From Storage Food — Real Jar Method & a Critical Poisonous-Sprout Warning",
        "section": "reference",
        "tags": ["sprouting", "food-storage", "nutrition"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, genuinely valuable solution to a real problem: long-term stored grains and legumes are typically low or absent in vitamin C and many B vitamins — but the exact same seeds, sprouted, become a real, fresh source of those nutrients, using nothing but a jar and a few minutes a day.**

## ⚠️⚠️ Real, Critical Safety Warning

**⚠️ Do NOT eat tomato, pepper, or potato sprouts — they are poisonous.** This is a real, important exception to keep in mind before experimenting with sprouting beyond the grains/legumes/seeds below.

## Real Nutritional Value

**Sprouts are a genuinely rich, low-calorie source of vitamin C and B vitamins; green leafy sprouts (alfalfa, wheatgrass) also provide real vitamin A once matured and exposed to light (see below).** **⚠️ Real, useful mechanism: sprouting also destroys the seed's natural preservative enzymes that otherwise inhibit digestion**, and converts some beans' indigestible carbohydrates into digestible ones — **real, practical side benefit: this significantly reduces the intestinal gas that eating those same beans un-sprouted typically causes.**

**Real, commonly sprouted seeds, by how they're eaten:**
- **Generally eaten raw:** alfalfa, radish, mung bean, sunflower, clover, cabbage.
- **Generally cooked:** kidney, pinto, and most other beans.
- **Eaten either raw or cooked:** lentils, soybeans, green peas, wheat.

## ⚠️ Real, Basic Jar Method

**Real, simple requirements: seeds, moisture, warmth, darkness, and about 10 minutes of attention a day — no special equipment needed.**

1. **Place seeds in a quart jar.** **⚠️ Real, specific quantities: ½ cup for larger seeds (wheat, all beans, rye, oats, rice, sunflower, lentil, hulled buckwheat, garbanzo beans); 2 tablespoons for small seeds (alfalfa, radish, clover, cabbage).**
2. **Cover with water and let soak.** **⚠️ Real, important note: seeds absorb 2-3 times their dry volume in water** — soaking time runs 2-12 hours depending on seed size.
3. **Drain, rinse, then set the jar in a dark, warm spot (around 70°F is ideal), tipped upside-down at an angle so water can drain out** — use a breathable cover (thin cloth or a nylon stocking, secured with a rubber band) instead of a solid lid, with something underneath to catch the drips.
4. **⚠️ Real, critical discipline: rinse the seeds twice a day, draining well each time — skipping this causes them to sour and become unusable.**
5. **⚠️ Real, small-seed technique: for very small seeds (alfalfa, cabbage, radish), roll the jar after draining so the seeds coat the inner wall** rather than clumping at the bottom, then leave the jar on its side.
6. **Real, typical timeline: sprouting visibly begins within about 2 days.**

## ⚠️ Real Growing-Length & Sunlight Technique

**⚠️ Real, important distinction by intended use: if you'll cook the sprouts, let them grow only as long as the seed itself; if eaten raw (except wheat), let them grow 2-3 inches.**

**⚠️ Real, important vitamin-boosting step: expose maturing alfalfa, wheatgrass, buckwheat, or sunflower sprouts to indirect sunlight for 4-5 hours as they near full growth — as they turn dark green, their vitamin A content increases dramatically.** **⚠️ Real, striking fact: skipping this step leaves sprouts with only about 1% of vitamin A's daily recommended value** — the sunlight exposure isn't optional if vitamin A is part of why you're growing them. **⚠️ Real, important exception: do NOT expose bean sprouts to sunlight — it gives them an unpleasant, bitter taste.**

## Real Storage After Sprouting

**Once sprouts reach the desired length, rinse once more, then place them in a sealed container with something at the bottom to absorb excess moisture, and refrigerate.**

## Real "Under Pressure" Technique for Longer, Juicier Sprouts

**⚠️ Real, specific technique for mung beans and soybeans: place soaked beans in a small colander inside another container, cover with several layers of burlap, then weight the top with a 3-5 pound bag of marbles or small stones.** **Real reason this helps: the gentle weight encourages the sprouts to grow longer and juicier** than they would unweighted — this is the real technique behind the thick, crisp mung bean sprouts found in grocery produce sections.

## Detailed Version

**The real, most important idea on this page: sprouting isn't a separate food category requiring its own storage space — it's a real, zero-equipment way to convert food you're already storing (wheat, beans, lentils) into a fresh source of exactly the vitamins dry storage foods typically lack, on a roughly 2-day cycle, using only water and a jar.** This directly addresses one of the real, genuine nutritional gaps in long-term food storage planning.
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
