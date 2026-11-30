#!/usr/bin/env python3
"""Seeds 1 real page from FEMA's "Planning Guidance for Response to
a Nuclear Detonation" (Third Edition, May 2022) -- mined from the
real text layer extracted to /tmp/fema2022nuclear.txt (Sections 1.1-1.3:
Blast, Prompt Thermal Effects, Eye Injuries).

Checked existing coverage first: the existing "Nuclear Explosion --
Real Flash-Blindness Warning & Decontamination Procedure" page
(sourced from the DoD guide) already covers "don't look at the
flash" and decontamination. This page is genuinely complementary,
not duplicative -- it adds the real, specific blast-wave ARRIVAL
TIMING (about 1 mile every 5 seconds beyond a few miles) that turns
"don't look at the flash" into a concrete physical action (get away
from windows in the next few seconds), plus the real distinction
between temporary flash blindness (minutes) and permanent retinal
burns (several miles, roughly double at night), neither of which
exist anywhere else in the wiki. Chapter 4 (Acute Medical Care) and
Chapter 7 (IPAWS/alerting) were also checked and found to be
planner/responder-level triage and alert-system-architecture content
out of this wiki's civilian-action scope, so nothing from those
chapters is seeded.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fema2022_flash.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
FEMA2022_PDF_URL = "/files/pdfs/Nuclear & Radiation Survival/Planning-Guidance-for-Response-to-Nuclear-Detonation-May-2022-FEMA.pdf"

PAGES = [
    {
        "title": "The Seconds Between the Flash and the Blast Wave — Real Timing to Take Cover",
        "section": "emergency",
        "tags": ["nuclear-detonation", "fema-guidance", "flash-blindness"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️⚠️ Read This First

**A real, critical, often-overlooked window: the flash of a nuclear detonation arrives before the blast wave — sometimes by several real seconds — giving you genuine, real time to act if you understand what's happening. This page is a complement to this wiki's existing flash-blindness warning page, adding the specific real timing that makes "take cover" an actual, executable action rather than just advice.**

## ⚠️⚠️ The Real Timing Fact

**⚠️ Real, specific number: beyond a few miles from a detonation, the blast wave travels at roughly 1 mile every 5 seconds** (it moves faster than sound closer to the detonation, then slows as it radiates outward). **⚠️ Real, critical implication: if you see the sudden, intense flash of a nuclear detonation, you may have several real seconds — and, farther away, tens of seconds — before the shockwave actually arrives.**

**⚠️⚠️ Real, immediate action for that window: get away from windows and take cover immediately** — this specific real gap between seeing the flash and the shockwave hitting is exactly when many flying-glass and debris injuries can genuinely be avoided.

## ⚠️ Real Distinction: Temporary Flash Blindness vs. Permanent Retinal Burns

**⚠️ Real, important distinction this wiki's existing flash-blindness page doesn't spell out — these are 2 different real injuries with different real causes and real consequences:**

- **Flash blindness ("dazzle") is TEMPORARY and can happen even WITHOUT looking directly at the fireball** — simply being exposed to the intense flash is enough. **⚠️ Real, specific range: flash blindness can occur over 10 miles away in daylight, and farther at night.** **Real, specific duration: in daylight it typically lasts several seconds; at night, when pupils are fully dilated, it can last 5-10 minutes**, often followed by a lingering darkened afterimage for several more minutes.
- **Retinal burns are PERMANENT and require the fireball to actually be in your direct line of sight at the instant of detonation** — this is the specific injury the existing "don't look at the flash" rule is meant to prevent. **Real, specific range: retinal burns can occur several miles from the blast, roughly double that range at night**, and can cause permanent scarring, loss of visual acuity, and blind spots.

**⚠️ Real, practical safety implication: flash blindness is a real risk to nearly everyone within many miles, whether or not they were looking at the explosion** — it's not just a consequence of ignoring the "don't look" rule. **⚠️ Real, practical hazard this creates: flash-blinded drivers are likely to cause traffic accidents and blocked roads far outside the actual damage zones**, which matters directly if you're driving when a detonation occurs.

## Detailed Version

**The real, most important idea on this page: "don't look at the flash" (already covered elsewhere in this wiki) and "take cover in the next few seconds" (covered here) are 2 real, separate, both-necessary actions for the same few seconds of a nuclear detonation** — one protects your eyes from a flash that can blind you even without looking directly at it, the other uses the real physical gap between light and shockwave to protect the rest of your body before the blast wave itself arrives.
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
                "source_url": FEMA2022_PDF_URL,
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
