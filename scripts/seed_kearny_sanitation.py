#!/usr/bin/env python3
"""Seeds 1 real page from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 12 (Shelter Sanitation and
Preventive Medicine) -- mined from the layout-preserved text
extraction at /tmp/nwss_layout.txt.

Checked existing coverage first: the wiki's existing field-latrine
content (from the Navy Manual of Preventive Medicine) covers OUTDOOR
survival latrines, built freely in open ground -- a genuinely
different situation from managing waste inside a SEALED shelter
during active fallout, where going outside at all carries a real,
quantifiable radiation exposure cost. This chapter's content is
specific to that constraint and is not covered anywhere else.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_sanitation.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Shelter Waste Disposal During Active Fallout — Real Methods & the Safe-Exposure Math",
        "section": "reference",
        "tags": ["fallout-shelter", "shelter-sanitation", "waste-disposal"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Managing waste inside a sealed shelter during active fallout is genuinely different from outdoor field-latrine sanitation — going outside at all has a real, quantifiable radiation cost, which is exactly what this page's methods are designed around.**

## ⚠️ Real, Reassuring Safety Math: A Quick Trip Outside Is Not Dangerous

**⚠️ Real, worked example worth remembering: even in an area of heavy fallout reading 400 R/hr outside — enough to deliver a potentially fatal dose if someone stayed exposed in the open for about an hour — a person who steps out for just 10 seconds to dump a waste bucket receives only about 1 R.** **Under real wartime conditions, an additional 1 R dose is of little concern.** **⚠️ Real, practical precaution for the trip itself: tie cloth or plastic over your shoes before going out, and remove these coverings in the entry before stepping back into the shelter room** — this keeps "hot" fallout particles from being tracked inside and avoids even the small chance of a minor beta burn.

## Real Waste Containers, in Increasing Order of Effectiveness

- **A garbage can with a lid, or a bucket covered with plastic — the baseline option.** **⚠️ Real, important limitation: this won't hold the pressurized gas produced by rotting excrement**, so it needs regular emptying.
- **Urinate only in a bucket (urine contains few harmful organisms and can be safely dumped outside); defecate into a separate piece of plastic.** **Real, specific technique: use two thicknesses of thin plastic (the kind used to cover drycleaned clothes), gathered around the excrement like a bag and tied loosely near the top with string or cloth — NOT air-tight.** **⚠️ Real, clever reasoning: as the contents rot, gas escapes slowly through the loosely-tied opening rather than building dangerous pressure, while flies are still drawn to the smell but can't actually get inside to contaminate their feet or lay eggs** — a real, low-tech way to reduce the fly hazard that comes with any kind of waste storage.
- **⚠️ Real, most effective option: a hose-vented 5-gallon can or bucket, lined with a heavy plastic bag and tightly covered with plastic when not in use.** **Real, specific construction: cut a hole near the top of the can (a chisel or sharpened screwdriver works) for a vent hose long enough to reach outside the shelter, taped to seal around the hole; secure the hose's outer end about 6 inches above ground level.** This real design vents gas directly outside rather than letting it build up in the shelter at all.

## Real Fly Control

**⚠️ Real, effective technique: sprinkling a small amount of modern fly bait (the source names Golden Malrin and similar farm-supply products) on top of a tied-plastic waste bag can kill literally thousands of flies** that are drawn to the smell — genuinely worth including in pre-crisis supplies specifically for this purpose.

## Real Waste-Pit Siting (If Containers Aren't Enough for Weeks of Occupancy)

**⚠️ Real, specific siting rule: dig the pit about 3 feet from the shelter, on the downwind side** (usually the same end as the shelter's air exhaust). **Surround it with a ring of mounded, packed earth about 6 inches high** to keep heavy-rain runoff from flowing into the pit.

## Detailed Version

**The real, most important idea on this page: every technique here is built around minimizing exposure time rather than avoiding exposure entirely — because the real math shows a brief, deliberate trip outside is genuinely low-risk, while the bigger real danger is the buildup of gas, odor, and disease inside a sealed, occupied space over days or weeks.** Choosing the most effective available container (ideally hose-vented), handling urine and solid waste separately, and accepting brief, protected trips outside when truly necessary together solve a real problem that outdoor field-latrine guidance alone doesn't address.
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
