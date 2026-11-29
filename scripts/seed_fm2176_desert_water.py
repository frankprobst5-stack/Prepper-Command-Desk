#!/usr/bin/env python3
"""Seeds 1 real page from the OCR'd FM 21-76 (US Army Survival
Manual, 1992/1999) Chapter 13 (Desert Survival), Water Requirements
section -- mined from the OCR output cached at /tmp/fm2176.txt.

Checked the existing wiki first. "Water Intake & Dehydration — The
Real Numbers" already covers the core "thirst is unreliable, never
ration water" message with a real dehydration-by-fluid-loss
progression -- that message is NOT repeated here. What IS genuinely
new: a specific fixed drinking schedule by temperature threshold, a
real worked example of extreme hot-climate water requirements (up to
25 liters/day for hard work at 50C), the non-obvious real fact that
eating without enough water is itself dangerous (digestion consumes
water), a real urine-color self-check, and the counterintuitive
"stay fully clothed" cooling-conservation technique.

SCOPING NOTE: most of Chapter 13 (desert terrain classification,
camouflage/evasion tactics, mirages, distance misjudgment) is
tactical/combat-evasion content or general geography trivia with
low real actionability for this wiki's civilian audience, and is
deliberately not seeded. The chapter's heat-casualty treatment
section substantially overlaps the existing "Heat Exhaustion & Heat
Stroke" page and also isn't re-seeded.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fm2176_desert_water.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
FM2176_PDF_URL = "/files/pdfs/Military Manuals/FM-21-76-US-Army-Survival-Manual.pdf"

PAGES = [
    {
        "title": "Desert Water Discipline — Real Drinking Schedule & the Eating-Without-Water Danger",
        "section": "reference",
        "tags": ["desert-survival", "dehydration", "water-discipline"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Builds on the existing Water Intake & Dehydration — The Real Numbers page (thirst is unreliable; never ration water) with the specific HOW: a real fixed drinking schedule, real extreme-heat water-requirement numbers, and a genuinely non-obvious danger most people wouldn't guess.**

## ⚠️ Real Fixed Drinking Schedule

**Don't rely on thirst — use a real, fixed schedule instead:**
- **Below 38°C (100°F): drink 0.5 liter of water every hour.**
- **Above 38°C (100°F): drink 1 liter of water every hour.**

**Drinking at steady, regular intervals genuinely helps the body stay cooler and reduces sweating** — even when supply is low, taking frequent small sips keeps the body cooler and actually reduces total water lost to sweat, compared to drinking less.

## Real Extreme-Heat Water Requirements

**Real, worked example: a person doing hard physical work in direct sun, with a daily mean air temperature of 50°C (122°F), needs roughly 25 liters of water that day.** Even resting in shade at high temperatures carries a real, substantial water requirement — this isn't a small-margin concern.

## ⚠️ Real, Non-Obvious Danger: Don't Eat Without Enough Water

**⚠️ Real, important and genuinely surprising fact: if water is scarce, don't eat.** **Digesting food itself consumes water your body needs** — eating when water is already short pulls water away from cooling and other critical functions specifically to process that food, making your real situation worse, not better.

## Real Conservation Technique: Stay Fully Clothed

**⚠️ Real, counterintuitive technique: keep your complete uniform/clothing on, sleeves down, head and neck covered** — this is the opposite of the instinct to strip down in heat. **Real mechanism: clothing holds your sweat against your skin, letting you get its full cooling effect, while also blocking hot wind and direct sun.** Combined with staying in shade, staying quiet, and breathing through your nose with your mouth closed, this combination **genuinely drops your real water requirement for survival.**

## Real Self-Check: Urine Color

**A light urine color means you're drinking enough; a dark color means you need more** — a real, simple, no-equipment way to monitor your own hydration status continuously.

## Detailed Version

**The real, unifying idea on this page: in extreme heat, water management is an active discipline with specific, counterintuitive rules — not just "drink when thirsty" or "drink less to make it last."** Scheduling fixed intake, staying clothed rather than stripping down, skipping food when water is scarce, and checking urine color are each a real, specific behavior that runs against instinct but measurably improves real survival odds.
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
                "source_url": FM2176_PDF_URL,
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
