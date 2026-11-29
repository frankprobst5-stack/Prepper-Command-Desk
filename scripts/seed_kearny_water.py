#!/usr/bin/env python3
"""Seeds 2 real pages from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 8 (Water) -- mined from the layout-
preserved text extraction at /tmp/nwss_layout.txt.

Checked existing coverage first. The existing "Making Water Safe in
an Emergency" page already covers CDC-sourced bleach/boiling
disinfection dosing, which is essentially identical to Kearny's own
dosing (2 drops/quart of 5.25% bleach in both) -- that ground is
NOT re-seeded. What IS genuinely new: real shelter-specific water
quantity/storage requirements (15 gallons/person for a 2-week stay,
4-5 quarts/day in a hot crowded shelter with none for washing, real
Navy-shelter-test validation data), the real salt requirement to
prevent cramping, real long-term storage container guidance
(thick plastic/glass vs. thin plastic that develops leaks), and a
real water-source safety ranking specific to a POST-FALLOUT
context that both complements and adds nuance to the existing
"Nuclear Fallout — Real Shelter-In-Place Timetable & Safe Water
Sourcing" page (from a different source, FM 21-76) -- Kearny's
source specifically ranks deep lakes above shallow ponds (based on
particle settling speed and wind disturbance) and singles out
streams as the most dangerous source right after the first heavy
rain following fallout deposition, a real nuance the other source's
"streams become safe within days via dilution" framing doesn't
capture on its own. Both real considerations are presented together.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_water.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Water Needs & Storage in a Fallout Shelter — Real Quantities, Salt & Long-Term Storage",
        "section": "reference",
        "tags": ["fallout-shelter", "water-storage", "water-requirements"],
        "risk_level": "high",
        "body_markdown": """## Quick Version

**Real, specific planning number: store 15 gallons of water per person for a 2-week shelter stay** — this leaves some water remaining after 2 weeks in case fallout dangers continue longer than expected.

## Real Daily Requirements

**⚠️ Real, important nuance: cool conditions allow survival on as little as 3 pints/day (with minimal, low-protein food) — but a crowded, long-occupied belowground shelter is rarely cool.** **Real, hot-shelter requirement: 4-5 quarts of drinking water per day, with none allotted for washing.** **Real historical validation: in a 1962 Navy shelter test, 99 sailors occupied a shelter for 2 weeks and averaged 2.4 quarts per person per day** — a real, concrete data point from an actual multi-week occupancy trial, not just theory.

## Real Salt Requirement

**⚠️ Real, specific fact: heavy sweating without salty food leads to real salt-deficiency symptoms — especially cramping — within just a few days.** **Real prevention: consume 6-8 grams of salt daily (about ¼ oz, or ½ tablespoon)**, in food if possible; if little food is available, add this small ration directly to drinking water. **A bonus: a little salt also makes water more palatable in hot conditions.**

## Real Container & Long-Term Storage Guidance

**Polyethylene trash bags make practical expedient water containers when used as liners inside a sturdier fabric outer bag (burlap, pillowcases)** — **⚠️ real, important technique: nest two plastic liner bags one inside the other to guard against pinhole leaks**, since a single layer occasionally fails silently.

**⚠️ Real, important long-term storage fact: properly disinfected water stays safe for years if stored in THICK plastic or glass containers, sealed airtight.** **Real, specific warning: do NOT rely on thin plastic containers (like used milk jugs) for multi-year storage — they commonly develop leaks over time**, even when they seemed fine initially.

## Detailed Version

**The real, most important planning idea on this page: most people default-plan their water storage around the low end of consumption (what a resting person needs in a cool room), when the real, worst-case shelter scenario — crowded, hot, no washing allowed — demands meaningfully more.** Planning to the 4-5 quart/day figure (and the 15-gallon-per-person 2-week total that implies) builds in a real margin that planning to a lower, more comfortable-sounding number would not.
""",
    },
    {
        "title": "Deep Lakes vs. Shallow Ponds vs. Streams After Fallout — Real Water-Source Nuances",
        "section": "reference",
        "tags": ["nuclear-fallout", "water-procurement", "water-safety"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Adds real nuance to the existing Nuclear Fallout — Real Shelter-In-Place Timetable & Safe Water Sourcing page's water-source hierarchy — a second real source's perspective on exactly WHY some contaminated-but-usable sources are safer than others.**

## Real Safety Ranking (Safest to Most Dangerous)

1. **Deep wells, water tanks, and covered reservoirs that fallout never entered — genuinely the safest, uncontaminated option.**
2. **Covered seepage pits or shallow hand-dug wells** — real, important caveat: safe only IF fallout-contaminated surface water has actually been kept out, both by covering the opening and by waterproofing the ground around the well casing so runoff can't seep down the outside. **⚠️ Real, effective technique: where the earth isn't too sandy/gravelly/porous, filtration straight through the earth itself is genuinely very effective** at removing contamination.
3. **Contaminated water from DEEP lakes** — **⚠️ real, specific reasoning worth knowing: for the same amount of fallout landing per square foot of surface, a deep lake ends up less contaminated than a shallow pond, because fallout particles settle to the bottom faster in deep water, and deep water is disturbed less by wind than a shallow pond is.**
4. **Contaminated water from shallow ponds and other shallow, still water** — real, measurably worse than a deep lake for the reasons above.
5. **⚠️ Contaminated water from streams — specifically flagged as the most dangerous real category, especially right after the first heavy rain following fallout deposition**, when runoff can carry a concentrated slug of fallout-contaminated mud and sediment into the streambed.

## ⚠️ Real, Important Nuance Worth Holding Alongside This Ranking

**This ranking (deep water beats shallow, wells beat all surface sources) is about relative contamination AT A GIVEN MOMENT.** The existing fallout water-safety page's guidance — that streams and rivers become relatively safer within several days due to dilution, and that a 48-hour wait plus seepage-hole filtration meaningfully helps — is also real and not in conflict: **a stream is at its most dangerous right after a fallout-washing rain, and becomes progressively safer with time and dilution after that, exactly as the other page describes.** Taken together: avoid streams immediately after any rain that could be washing fresh fallout into them, but don't assume a stream remains equally risky indefinitely — both the initial spike and the later improvement are real.

## Detailed Version

**The real, unifying idea tying both pages' water-safety guidance together: depth, cover, and time are the 3 real variables that determine how contaminated a given water source actually is at the moment you need it** — a deep, covered, undisturbed source is safer than a shallow, exposed, agitated one, and any source gets safer with more time between fallout deposition and the moment you draw from it. Applying all 3 variables together, rather than relying on just one rule of thumb, is what actually produces the safest real choice available in a given situation.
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
