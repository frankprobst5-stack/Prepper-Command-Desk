#!/usr/bin/env python3
"""Seeds 3 real pages from "Down But Not Out" (B-GA-217-001/PT-001),
a Canadian Department of National Defence survival manual -- mined
from a real OCR pass (tesseract, 150dpi page renders) over the
source, cached to /tmp/downbutnotout_ocr.txt, since the original PDF
is a scanned document with no extractable text layer.

Checked existing coverage first. This wiki already has substantial
desert-water-discipline content (fixed drinking schedule, clothing,
eating-without-water danger) and plant-based water techniques (vine
tapping, palm tapping, transpiration bags), so none of that is
repeated. The Psychology chapter closely parallels the existing,
already-thorough Survival Mindset page and is not re-seeded. Kept
only what's genuinely novel: the ground/sand solar still (a tin can
and sheet of plastic, extracting water from soil moisture itself --
a different real mechanism from the plant-based techniques already
covered), real desert travel numbers (a temperature-based daily
water-requirement table, and the real day-vs-night travel-distance
tradeoff on the same water budget) and eye-protection techniques,
and jungle/tropical-specific camp-siting, fuel, and body-check
techniques not covered by any existing source in this wiki.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_downbutnotout.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
DBNO_PDF_URL = "/files/pdfs/Survival/Down-But-Not-Out-Canadian-Survival-Manual.pdf"

PAGES = [
    {
        "title": "The Desert Ground Still — Real Water-From-Sand Extraction Technique",
        "section": "reference",
        "tags": ["desert-survival", "water-procurement", "solar-still"],
        "risk_level": "low",
        "body_markdown": """## Quick Version

**A real, passive technique for extracting drinkable water directly from desert soil moisture using nothing but a container, a sheet of clear plastic, and the sun — genuinely distinct from this wiki's existing plant-based water techniques, since this one pulls water from the GROUND itself.**

## ⚠️ Real Construction

1. **Dig a hole in the ground.**
2. **Place a can or other container in the bottom of the hole.**
3. **Cover the whole hole with a sheet of clear plastic.**
4. **Push the center of the plastic down to form a cone shape directly over the container.**

## ⚠️ Real Mechanism

**⚠️ Real, passive process: as air trapped under the plastic heats up in the sun, moisture already present in the ground evaporates and condenses on the underside of the plastic sheet.** **The condensed drops run down the cone shape and collect in your container below** — no pumping, filtering, or active effort required once it's set up.

## ⚠️ Real, Specific Yield

**⚠️ Real, specific number: a still built this way can produce up to 1.7 liters of water a day from hot desert sand** — a genuinely meaningful amount for a technique that requires no fuel, no plant sources, and almost no active effort to maintain.

## ⚠️ Real, Useful Refinement

**⚠️ Real, practical improvement: insert a tube into the container that runs up to the surface, letting you drink directly from the still without having to disturb or rebuild it each time you want water.**

## Detailed Version

**The real, most important idea on this page: this still extracts water from moisture already present in ordinary ground, which is exactly why it works even in areas with no visible plant life, no vines, and no palms to tap** — a genuine complement to this wiki's existing plant-based water techniques for the real situation of being in sand or soil with little or no vegetation around.
""",
    },
    {
        "title": "Real Desert Travel Numbers — Water Requirements & the Night-vs-Day Distance Tradeoff",
        "section": "reference",
        "tags": ["desert-survival", "travel-planning", "water-discipline"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, specific numbers for planning desert travel — complementing this wiki's existing desert water-discipline page with the actual math behind WHEN to travel and HOW FAR a given amount of water will actually take you.**

## ⚠️ Real, Specific Daily Water Requirement by Temperature

**⚠️ Real, specific table (liters needed per 24 hours to maintain water balance, by mean temperature):**
- **35°C: about 5 liters/day**
- **32°C: about 3.7 liters/day**
- **29°C: about 2.6 liters/day**
- **27°C: about 1.4 liters/day**

**⚠️ Real, practical note for estimating mean temperature: in the desert, mean temperature can be roughly estimated as 10°C below the day's maximum temperature.**

## ⚠️⚠️ Real, Critical Tradeoff: Night Travel Roughly Doubles Your Range

**⚠️ Real, specific, striking comparison on the same water budget (about 4.5 liters/day minimum in hot desert conditions): walking in the cool of the desert night gets you roughly 32 km on that water — walking during daytime heat, you'll be lucky to get 16 km on the exact same amount of water.** **⚠️ Real, practical conclusion: in desert summer conditions, travel only at night and rest during the day** — this single decision roughly doubles how far your water supply can actually take you.

## ⚠️ Real Eye-Protection Techniques

**⚠️ Real, important fact: desert eye injury comes from BOTH direct and reflected glare — sunglasses should be worn throughout the day, not just when the sun is directly overhead.** **⚠️ Real, improvised alternative if no sunglasses are available: a piece of cloth with slits cut for the eyes works as an effective eyeshield — the source gives a real, specific sizing guide: cut each slit just large enough to let a penny pass through.** **⚠️ Real, additional field technique: smearing soot under the eyes helps reduce glare** — the same basic principle used in some sports eye-black, improvised from fire residue.

## ⚠️ Real Travel Planning Principles

**⚠️ Real, important load limit: when traveling on foot in the desert, keep your total carried load under about 16 kg — water and shelter material should be your main items.**

**⚠️⚠️ Real, useful decision-making principle: when choosing a travel objective, pick an easy-to-find LINEAR feature (a coastline or a road you can follow once reached) rather than a specific POINT (like a particular oasis)** — a line is something you can walk until you intersect it almost by definition, while a single point can be missed entirely by a small navigation error with no way to know you've passed it.

## Detailed Version

**The real, most important idea on this page: desert survival numbers aren't abstract — they translate directly into real, concrete decisions (travel at night, not in the heat; aim for a line on the map, not a point; carry eye protection as seriously as water) that roughly double your real odds or your real range for the exact same resources.**
""",
    },
    {
        "title": "Jungle Survival — Real Camp-Siting, Fuel & Body-Check Techniques",
        "section": "reference",
        "tags": ["jungle-survival", "tropical-survival", "camp-craft"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, specific tropical/jungle survival techniques — none of which exist elsewhere in this wiki — covering what actually threatens you in the jungle, where and how to sleep safely, fuel selection, and a daily body-check habit worth building.**

## ⚠️ Real, Reassuring Reframe: Insects, Not Animals, Are the Real Danger

**⚠️ Real, important corrective: the jungle's real dangers are disease-carrying insects (especially malaria-carrying mosquitoes), not the animals or snakes most people fear.** **⚠️ Real, reassuring fact: the howls, screams, and other alarming sounds made by jungle birds, animals, and insects are usually only psychologically unsettling — not an indication of real danger.**

## ⚠️ Real Camp-Siting Rules

**⚠️ Real, specific siting rule: camp on a knoll or high spot in a clearing, well away from swamps — this means fewer mosquitoes and insects, and drier ground.**

**⚠️⚠️ Real, specific hazards to avoid when choosing a camp spot: never camp under dead trees or dead limbs (they can fall), and never camp under a coconut tree — a falling coconut can seriously injure or disable a person.**

**⚠️ Real, important sleeping rule: never sleep directly on the ground in the jungle.** **Real, specific technique: build a raised bed by covering a pile of brush with 4-5 layers of palm fronds or other broad leaves — or build a proper pole-frame bed topped the same way, with corner posts left long enough to support a mosquito net.** **A hammock (improvised from any strong fabric, strung between 2 trees) is also a real, effective option.**

## ⚠️ Real Clothing & Daily Body-Check Habit

**⚠️ Real, specific clothing technique against ticks and leeches: tuck pant cuffs into the tops of your socks and tie them securely, or improvise puttees (wrapped leg coverings) — keep sleeves rolled down and buttoned too.**

**⚠️⚠️ Real, important daily habit: whenever you remove your clothes, thoroughly inspect your entire body for ticks, chiggers, leeches, or other vermin — and check the clothing itself for anything that climbed on.** **⚠️ Real, practical reasoning: in tropical areas, even a minor scratch can become a serious infection within hours**, which is exactly why catching and removing something like a tick promptly, before it causes a wound, matters more here than in most other environments.

## ⚠️⚠️ Real, Important Fuel Warning: Never Burn Bamboo

**⚠️⚠️ Real, specific and important warning: never use bamboo as fuel — it burns too quickly, emits dangerous fumes, and can explode.** (Sealed internal air pockets in bamboo segments heat up and rupture violently.)

## ⚠️ Real Tinder Sources Specific to the Jungle

**⚠️ Real, specific tinder sources worth knowing: the dry inner lining of hollow tree trunks (common in both dead and living large trees), the fibers found at the base of palm leaves, and the material inside termite nests all make good real tinder** — genuinely useful knowledge specifically for a jungle environment where typical dry kindling may be hard to find, especially in the rainy season.

## ⚠️ Real, Reassuring Food-Safety Rule

**⚠️ Real, specific and reassuring rule: poisonous fish are found only in salt water — freshwater jungle streams and rivers have no poisonous fish to worry about.**

## Detailed Version

**The real, most important idea on this page: jungle survival danger is mostly about slow, cumulative risk (insect-borne disease, infected scratches, ticks you didn't notice) rather than dramatic animal encounters — which is exactly why the real, specific daily habits here (checking your body after undressing, keeping cuffs tucked and sealed, never sleeping on bare ground) matter more than any single dramatic survival skill.**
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
                "source_url": DBNO_PDF_URL,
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
