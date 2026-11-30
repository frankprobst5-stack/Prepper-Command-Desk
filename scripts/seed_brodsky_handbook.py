#!/usr/bin/env python3
"""Seeds 2 real pages from Dr. Allen Brodsky's "Handbook for Survival:
Saving Lives During Radiation Releases and Other Disasters" (2014;
Brodsky is a credentialed health physicist, Sc.D., CHP, CIH) --
mined from the real text layer extracted to /tmp/handbookforsurvival.txt.

Checked existing coverage extensively first. This wiki already has
deep nuclear-shielding coverage (half-value-layer concept, skyshine,
siting), the 7:10 decay rule, flash-blindness warnings, and a
water-heater emergency-water page, so none of that is repeated.
Genuinely new, novel content kept: Exhibit 7's specific density/
thickness table comparing 7 distinct common materials (wood, paper,
water, earth, sand, brick, concrete block) for a 1/5th gamma
reduction -- a more granular materials comparison than the existing
earth/concrete-only half-value-layer figures -- plus the specific
duck-and-cover timing (at least 2 minutes) and the newspaper-as-burn-
shield detail from the source's "Exhibit 2" card, and a concrete
real risk-calibration worked example (a 30-minute errand at 10 R/hr
delivers only 5 R, the peacetime annual occupational limit).

Explicitly excluded after review: Appendix B's food/water
contamination-testing method (requires purchasing uranyl acetate
powder and building a radioactive comparison standard at home --
clearly outside civilian/home scope and arguably unsafe to
encourage); Appendix C (2013-2014 Iran-nuclear-program geopolitical
commentary, dated speculative opinion, same category as this
project's other excluded "Money"/"Surviving the City" content);
Exhibits 9-13 (specific dosimeter/Geiger-counter products and 2014
prices, now a decade stale); the radiation-unit (R/rad/Gy/Sv)
glossary section, which duplicates unit explanations already
implicit in this wiki's existing dose-threshold pages.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_brodsky_handbook.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
BRODSKY_PDF_URL = "/files/pdfs/Nuclear & Radiation Survival/handbookforsurvival.pdf"

PAGES = [
    {
        "title": "Comparing Shielding Materials — Real Thickness Table for a 5x Radiation Reduction",
        "section": "reference",
        "tags": ["radiation-shielding", "fallout-shelter", "health-physics"],
        "risk_level": "high",
        "body_markdown": """## Quick Version

**A real, specific table — from a credentialed health physicist (Dr. Allen Brodsky, Sc.D., CHP, CIH) — comparing exactly how thick 7 common materials need to be to cut gamma radiation to 1/5th its original intensity. Complements this wiki's existing half-value-layer shielding content with a more granular, materials-by-materials comparison.**

## ⚠️ Real, Specific Thickness Table (for a 1/5th Reduction)

| Material | Density (lb/ft³) | Thickness for 1/5th reduction |
|---|---|---|
| Wood (birch, oak, maple) | 40 | 17.5 inches |
| Paper (compacted in books) | 56 | 12 inches |
| Water (or human tissue) | 62.4 | 11 inches |
| Earth (loose) | 75 | 9.3 inches |
| Sand (dry) | 100 | 7 inches |
| Brick (common) | 110 | 6.4 inches |
| Concrete block (solid) | 140 | 5.0 inches |

**⚠️ Real, useful takeaway: solid concrete block is the most effective of these common materials** — the least thickness needed for the same 1/5th reduction, directly because it's the densest. **⚠️ Real, genuinely surprising entry: a compacted stack of ordinary books (paper) requires only 12 inches for the same 1/5th reduction** — competitive with loose earth, and something many households already have in quantity.

## ⚠️ Real, Useful Stacking Math

**⚠️ Real, worked example: 3 concrete-block-thicknesses stacked together (3 × 5.0 inches = 15 inches total) reduces radiation to 1/5 × 1/5 × 1/5 = 1/125th of the outdoor intensity** — each additional thickness multiplies, rather than adds to, the reduction. **Real, useful planning rule of thumb: a weight of about 300 pounds behind each square foot of wall/roof area gives a reduction to about 1/5,000th of incoming radiation** — a real, quick way to estimate overall protection from a shelter's total mass per square foot, regardless of which specific material it's made from.

## Real, Practical Note for Being Away From Home (Work, Errands)

**⚠️ Real, practical rule: if away from home, plan to get into the interior of the nearest sturdy building within a few minutes, rather than staying near windows** — the same real principle (mass + distance from the outside) applies anywhere, not just at a prepared home shelter.

## Detailed Version

**The real, most important idea on this page: shielding effectiveness is a straightforward function of mass per unit area, not of any single "special" material** — which is exactly why ordinary household materials (stacked books, bagged sand, earth) can genuinely substitute for purpose-built shielding when you understand the real thickness each one needs for an equivalent reduction. This table lets you directly compare materials you may actually already have on hand, rather than only knowing the earth/concrete figures already covered elsewhere in this wiki.
""",
    },
    {
        "title": "Duck-and-Cover Timing & the Newspaper Burn Trick — Real Immediate Actions",
        "section": "emergency",
        "tags": ["nuclear-detonation", "flash-blindness", "burn-prevention"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️⚠️ Read This First

**Real, specific, immediately actionable details for the first couple of minutes after seeing a nuclear flash or hearing a blast — from a credentialed health physicist's "pocket card" distributed to first responders nationwide. Complements this wiki's existing flash-blindness and blast-wave-timing pages with 2 genuinely new, concrete details.**

## ⚠️⚠️ Real, Specific Duration: At Least 2 Minutes

**⚠️ Real, specific and actionable rule: drop and cover immediately on seeing a bright flash or hearing a blast, and — specifically for a suspected nuclear detonation — stay down for AT LEAST 2 minutes.** **⚠️ Real, important technique: keep your eyes closed for the duration of any sustained bright flash**, not just avoiding an initial glance — a flash from a nuclear detonation can persist for a real, meaningful duration, not just an instant.

## ⚠️ Real, Simple Burn-Protection Trick: Cover With Anything, Even Paper

**⚠️ Real, genuinely surprising and useful fact: even covering exposed skin with something as simple as a sheet of newspaper measurably reduces burns from the thermal flash** — if you are outside the immediate area of destruction. This matters because many real situations won't offer better cover in the available seconds — a newspaper, a jacket, or any object placed between yourself and the fireball's line of sight is a real, better-than-nothing action.

## ⚠️ Real, Useful Risk-Calibration Example

**⚠️ Real, specific example worth knowing to avoid both panic and complacency: at a fallout dose rate of 10 R/hour, a family member could go outside for a 30-minute errand (to get food or supplies) and receive only about 5 R total** — the same dose considered an acceptable ANNUAL occupational limit for a radiation worker in peacetime. **Real, important framing: a dose like this would cause no acute illness, and at worst only a small, real increase in long-term cancer risk decades later** — a genuinely useful real benchmark for weighing a necessary short errand against its real radiation cost, rather than treating any detectable radiation as an automatic emergency.

## Detailed Version

**The real, most important idea on this page: the first 2 minutes after a flash are a distinct, specific, physically real window with its own specific actions — stay down with eyes closed for that duration, use anything at hand (even paper) as burn protection, and understand that a real, measured errand into a 10 R/hr area afterward is a calculated, survivable risk rather than a death sentence.** This real risk-calibration habit — knowing what a given dose rate and duration actually costs you — is exactly what turns "radiation" from a vague terror into a real, manageable hazard you can make informed decisions about.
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
                "source_url": BRODSKY_PDF_URL,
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
