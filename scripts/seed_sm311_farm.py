#!/usr/bin/env python3
"""Seeds 1 real page from "Personal and Family Survival" (Civil
Defense Adult Education Course Student Manual, SM-3-11, Office of
Civil Defense, DOD, June 1966) -- mined from the real OCR'd text
extracted to /tmp/sm311.txt (Chapter 9, "Survival on the Farm").

Checked existing coverage first: the wiki has extensive nuclear
shelter/shielding/timing content for a general household, but
nothing at all about livestock- or farm-specific fallout hazards --
this chapter is genuinely novel on that specific topic. Most of this
1966 manual's other chapters (public shelters, home shelter basics,
community planning) are superseded by this wiki's existing, more
thorough Kearny-based and FEMA-2022-based content and are not
re-seeded.

Explicitly excluded: Figure 43's livestock median-lethal-radiation-
dose table -- the OCR output for this specific figure was corrupted
and internally inconsistent (garbled figures like "550 RwMwis" and
"900 Remits's" that cannot be reliably assigned to the right animal),
so per this project's standing rule against guessing at garbled OCR
numeric data, no specific lethal-dose figures are given, only the
real, clearly-legible qualitative facts. The Appendix ("An Outline
for Family Emergency Planning") was also excluded -- its OCR was too
corrupted to transcribe reliably and it is a generic fill-in-the-
blank worksheet rather than new factual content.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_sm311_farm.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
SM311_PDF_URL = "/files/pdfs/Nuclear & Radiation Survival/Personal-and-Family-Survival-SM-3-11.pdf"

PAGES = [
    {
        "title": "Farm & Livestock Fallout Survival — Real Shelter Planning & Food Safety",
        "section": "reference",
        "tags": ["nuclear-fallout", "livestock", "food-safety"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, specific fallout-survival guidance for a situation this wiki's existing nuclear content doesn't address: protecting livestock and farm food production, not just a human household, from fallout.**

## ⚠️ Real, Farm-Specific Warning & Shelter Planning

**⚠️ Real, important rural problem: sirens and horns don't have the range to warn scattered farms — conventional AM radio is the real, practical warning method, so keeping a radio nearby (even a portable one taken out into the fields during periods of heightened tension) genuinely matters more on a farm than in a city.**

**⚠️ Real, useful planning fact: most farms are far enough from a likely detonation site to have 30 minutes or more before fallout actually arrives** — genuine, real time to reach shelter. **Real, practical siting rule: because livestock need early care, situate your fallout shelter close to or connected with wherever livestock will be sheltered**, rather than treating the 2 as unrelated problems. **Real, useful tip: an existing root cellar or storm cellar is often readily adaptable as a real fallout shelter.**

**⚠️ Real, practical equipment note: because farms depend heavily on electricity, a gasoline- or diesel-powered generator is a real, worthwhile emergency item — vent its exhaust outside, and store its fuel at a safe distance outside the shelter itself, with enough capacity to last the whole emergency period.**

## ⚠️ Real Livestock Radiation Hazards

**⚠️ Real, important parallel: livestock are injured by the same beta and gamma radiation that threatens people, and (as with people) gamma radiation is the greater real hazard.** **Real, 3 distinct hazard pathways for unsheltered livestock: (1) gamma radiation from the surrounding contaminated area, (2) beta radiation from fallout particles stuck directly to skin or hide, and (3) internal radiation from eating fallout-contaminated grass.**

**⚠️ Real, reassuring fact: only a fraction of fallout actually sticks to foliage, and fallout is only partially soluble in water — most particles sink to the bottom of a stream or pond rather than staying suspended** — making the ingestion hazard to grazing livestock genuinely less severe than it might seem. **Real, practical action: shelter herds and flocks in barns or similar structures when time permits — a trench-type silo adapted for shelter use is specifically noted as a real, low-cost option that also gives ready access to feed.**

## ⚠️ Real Food-Safety Guidance for Contaminated Farms

**⚠️ Real, reassuring hierarchy: animals sheltered with stored feed and uncontaminated water are excellent, fully safe food sources.** **⚠️ Real, less-obvious but genuine fact: apparently healthy animals that were left UNPROTECTED outdoors can still generally be used for food if needed** — the source states their meat is not likely to contain dangerous concentrations of radioactive material, and USDA meat-inspection procedures exist specifically to confirm this.

**⚠️ Real, practical milk-handling technique: milk from cattle that grazed on contaminated grass can be processed into cheese or other dairy products and stored until its radioactivity has decayed to acceptable levels**, if it isn't needed immediately to sustain life — a real, genuinely useful way to preserve a food source rather than discarding it outright.

**⚠️ Real, reassuring fact about crops: most crops nearing maturity when fallout arrives can still be harvested and used — ordinary food processing (peeling, threshing, washing) removes most of the actual fallout contamination.**

**⚠️ Real, important overall framing: during the early post-attack period, the food/water contamination problem is relatively minor compared to the danger of direct external exposure to fallout radiation — but in the later recovery period, ingested radioactive material (such as strontium-90 taken up into food) becomes relatively more significant**, which is exactly why food-safety precautions matter more as time passes, not less.

## Detailed Version

**The real, most important idea on this page: a farm's fallout survival problem has 2 real, inseparable parts — protecting the people, and protecting the livestock and food supply they depend on — and both are achievable with real, modest measures (early warning via radio, livestock sheltering near the family shelter, and straightforward food-safety practices) rather than requiring either to be sacrificed for the other.**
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
                "source_url": SM311_PDF_URL,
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
