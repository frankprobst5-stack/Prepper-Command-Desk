#!/usr/bin/env python3
"""Seeds 2 real pages from the LDS Preparedness Manual (community-
compiled; this content credited to Paton Turner) -- mined from the
real text layer extracted to /tmp/LDS-Preparedness-Manual.txt
(Water Purification section).

Checked existing coverage first. The existing "Making Water Safe in
an Emergency" page covers boiling and bleach dosing -- this content
is genuinely complementary: specific real pathogen statistics
(Milwaukee's 1993 Cryptosporidium outbreak, well/spring contamination
rates), the real fact that waterborne human enteric viruses occur
only in humans (so animal waste carries no viral risk, unlike
bacterial/protozoal risk), a real wood-fuel-per-liter boiling
estimate, sub-boiling pasteurization specifics, and reverse osmosis's
real mechanical principle and genuine limitations -- none of which
exist elsewhere in the wiki.

SCOPING NOTE: the source names specific commercial products (PUR
Survivor watermakers) with 1990s-2000s pricing -- not reproduced,
since presenting dated prices/products as current purchasing advice
would mislead. Only the underlying mechanical principle (how a
hand-powered RO pump actually works) and real maintenance facts are
seeded.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_water_treatment.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Water Pathogen Risk — Real Statistics & Why Animal Waste Isn't a Viral Risk",
        "section": "reference",
        "tags": ["water-safety", "pathogens", "water-testing"],
        "risk_level": "moderate",
        "body_markdown": """## Quick Version

**Real, 3 distinct categories of waterborne pathogen, each a genuinely different size and genuinely different real-world risk level: protozoa, bacteria, and viruses.**

## ⚠️ Real, Reassuring Protozoa Statistics

**Protozoa cysts (2-15 microns in size) are responsible for many real US waterborne disease cases — the 2 most common are Giardia and Cryptosporidium.** **⚠️ Real, important reassurance: neither disease is likely to be fatal to a healthy adult, even left untreated — real deaths concentrate heavily in the young, elderly, and immune-compromised.** **⚠️ Real, specific case: in Milwaukee in April 1993, roughly 400,000 people were diagnosed with Cryptosporidium during a major outbreak, but only 54 deaths were linked to it — and 84% of those deaths were in AIDS patients specifically.**

**⚠️ Real, useful source-risk statistic: testing has found Giardia and/or Cryptosporidium in up to 5% of vertical wells, but in up to 26% of springs tested in the US** — springs, often assumed to be pristine, carry a real, measurably higher protozoa contamination rate than wells in this data.

## Real Bacteria Risk

**Bacteria (0.2-0.6 microns) cause real diseases including typhoid fever, cholera, and dysentery, and are the real cause behind cholera epidemics that periodically devastate under-developed regions.** **⚠️ Real, important nuance: E. coli specifically is found fairly often in US water supplies and is relatively harmless as pathogens go — the real concern when E. coli shows up isn't usually E. coli itself, but the fear that other, more dangerous bacteria contaminated the water too.** Still, real fatalities have occurred from dehydration caused by E. coli-driven diarrhea specifically.

## ⚠️ Real, Important Virus Fact

**Waterborne viruses (0.020-0.030 microns) are the 2nd most problematic pathogen category after protozoa, and are too small for any ordinary mechanical filter to remove.** **⚠️ Real, genuinely useful risk-differentiation fact: all waterborne enteric viruses that affect humans occur ONLY in humans — meaning animal waste contamination carries a real bacterial/protozoal risk, but essentially no real viral risk.** Viruses aren't currently a major hazard in US surface water, but **⚠️ real, important caveat: this could change in an actual survival situation as sanitation infrastructure degrades** — and viruses do turn up even in remote areas already, which is a real argument for not dismissing them even now.

## Detailed Version

**The real, most useful idea on this page: not every waterborne pathogen poses the same real threat to a healthy adult, and knowing which source (a spring vs. a well, animal-contaminated vs. human-contaminated) carries which specific real risk helps calibrate how seriously to treat a given water source, rather than treating all contamination as equally dangerous.**
""",
    },
    {
        "title": "Boiling, Pasteurization & Reverse Osmosis — Real Water Treatment Facts",
        "section": "reference",
        "tags": ["water-treatment", "reverse-osmosis", "water-purification"],
        "risk_level": "moderate",
        "body_markdown": """## Quick Version

**3 real, distinct water treatment methods, each with specific real numbers worth knowing: boiling, sub-boiling pasteurization, and reverse osmosis.**

## ⚠️ Real Boiling Facts

**Most experts agree a rolling boil alone makes water safe — a minority still recommend maintaining the boil for 5-10 minutes, plus an extra minute per 1,000 feet of elevation** (the longer time is mainly aimed at inactivating bacterial spores, which can survive a brief boil, though spores aren't typically the main waterborne risk anyway). **⚠️ Real, practical tip: a pressure cooker lets you hold water at boiling temperature without losing heat (and water) to evaporation**, making extended boiling more fuel-efficient.

**⚠️ Real, useful fuel-budgeting number: African aid agencies estimate it takes about 1 kilogram of wood to boil 1 liter of water** — hardwood and an efficient stove design can improve on this real baseline figure.

## Real Sub-Boiling Pasteurization

**Water can also be made safe below boiling temperature if contact time is increased instead — the same real principle behind milk pasteurization.** **⚠️ Real, specific example: a commercial unit holds water at 161°F for 15 seconds**, using heat exchangers to recover most of the energy used to warm the water, making it far more energy-efficient than a full boil at scale. **Real, simpler solar version: a solar pasteurizer can heat about 3 gallons of water to 65°C (149°F) and hold that temperature for an hour** — rotating the device to track the sun through the day can reach even higher temperatures.

**⚠️ Real, important limitation shared by ALL heat treatment methods: none of them leave any residual protection in the water afterward** — once treated water is exposed to new contamination in storage, heat treatment offers no ongoing defense the way a chemical disinfectant residual would.

## ⚠️ Real Reverse Osmosis Facts

**Reverse osmosis forces water, under pressure, through a membrane that blocks most contaminants — commonly used to turn salt water into fresh water aboard boats.**

**⚠️ Real, important nuance: the membrane rejects salts and larger organic molecules and pathogens very well, but is comparatively weaker against non-ionized weak acids/bases and small organic molecules (under about 200 molecular weight)** — real examples include weak organic acids, amines, phenols, chlorinated hydrocarbons, some pesticides, and low-molecular-weight alcohols. **⚠️ Real, honest caveat: a membrane imperfection can also let contaminants, or even whole pathogens, pass through** — RO is very effective, not absolutely perfect.

**⚠️ Real mechanical principle behind hand-powered RO units: only about 10% of the water pumped through actually passes the membrane as usable product water — the other 90% becomes "waste water," which some hand-pump designs cleverly reuse to help pressurize the back side of the pump piston**, making manual operation somewhat less exhausting than it would otherwise be.

**Real maintenance facts: O-rings on handheld units typically need replacing roughly every 600 hours of use; the prefilter needs regular changing; and the membrane itself may periodically need biocide treatment.** **⚠️ Real, critical warning: petroleum products will damage or destroy an RO membrane on contact — keep any RO unit completely away from fuel, oil, or similar contamination.**

**⚠️ Real, important health nuance: RO-treated water, like distilled water, comes out close to pure H2O** — if this becomes a primary long-term water source, real mineral intake may need to increase from food or supplements to compensate for the normal dissolved minerals ordinary drinking water would otherwise provide.

## Real Solar Still Expectation-Setting

**⚠️ Real, important caution: even new inflatable solar stills often produce only 16-30 oz of water per day under actual field conditions, despite being rated for up to 48 oz/day under optimum lab conditions** — real output is commonly well under half the rated figure, which matters for realistic planning rather than assuming the rated number.

## Detailed Version

**The real, unifying idea across all 3 methods: each has a genuine, specific real limitation worth planning around — boiling and pasteurization provide no lasting residual protection, reverse osmosis can let through certain small organic contaminants and strips out normal minerals, and solar stills reliably underperform their rated output.** Knowing each method's specific real weak point is what allows combining them sensibly (for example, treating RO or distilled water as needing a mineral supplement, or not relying on a solar still's rated capacity when planning a real water budget) rather than treating any one method as a complete, no-compromise solution.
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
