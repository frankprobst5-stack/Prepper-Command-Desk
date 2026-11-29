#!/usr/bin/env python3
"""Seeds 1 real page from the OCR'd FM 21-76 (US Army Survival
Manual, 1992/1999) Chapter 23, Chemical Environments section --
mined from the OCR output cached at /tmp/fm2176.txt.

Checked existing coverage first: the SF Medical Handbook's "Nerve
Agent & Organophosphate Pesticide Poisoning" page already covers
symptom recognition and atropine treatment AFTER exposure. This
page covers a genuinely different, earlier-stage angle this wiki
didn't have: detecting and avoiding chemical contamination in the
first place (sensory clues, water/food contamination signs,
real protection sequence, and shelter-siting changes needed in a
contaminated area) -- not a duplicate of the treatment content.

SCOPING NOTE: the chapter's Biological Environments section was
reviewed and not seeded -- its practical content is thin (biological
agents are undetectable by the senses; recommended action is
mostly "be proficient in military protective-mask procedures," which
doesn't translate to real civilian action) compared to the chemical
section's concrete, actionable sensory/environmental detection clues.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fm2176_chemical_detection.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Detecting & Avoiding Chemical Contamination — Real Sensory Clues",
        "section": "reference",
        "tags": ["chemical-hazard", "contamination-detection", "hazmat"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**This page covers detecting and avoiding chemical contamination BEFORE exposure.** For recognizing and treating organophosphate/nerve-agent symptoms after exposure has already happened, see Nerve Agent & Organophosphate Pesticide Poisoning — Real Signs & Atropine Treatment.

## ⚠️ Real Sensory Warning Signs

**General indicators something is wrong: tearing eyes, difficulty breathing, choking, itching, coughing, dizziness** — in yourself or in people/animals around you. **⚠️ Real, important fact: most chemical agents are actually odorless** — so absence of smell is not reassurance. Where there IS a smell, specific odors are real, worth-memorizing clues:
- **Smell of newly cut grass or hay** → possible choking agent.
- **Smell of almonds** → possible blood agent (e.g., cyanide-type).
- **Smell of garlic, mustard, or geranium** → possible blister agent.

**Visual clues:** most liquid/solid chemical agents have some color; a vapor cloud may briefly appear as mist or thin fog right after a release. **⚠️ Real, specific sign: oily patches on leaves, surfaces, or standing water can indicate liquid mustard-type agent contamination.** **Sound clue: a muffled (rather than sharp) explosion can indicate a chemical munition rather than a conventional one.**

**⚠️ Real, broader environmental warning signs: dead animals, sick people, or people/animals behaving abnormally** nearby are a real reason to suspect contamination even without a specific smell or visual cue. **A strange taste in food, water, or anything you put in your mouth is itself an urgent warning sign.**

## Real Protection Sequence (In Order)

1. **Use protective equipment if you have it** (mask, protective clothing/gloves).
2. **Give yourself quick, correct self-aid immediately if contaminated** — don't wait.
3. **Avoid any area where agents are suspected** — this is your single most effective real protection, since avoidance beats any equipment.
4. **Decontaminate your body and equipment as soon as possible afterward.**

**⚠️ Real, practical movement advice if caught in a contaminated area: travel crosswind or upwind** to minimize time spent in the downwind hazard path, rather than straight away from the source (which may keep you downwind longer).

## Real Shelter Modifications in a Contaminated Area

**If you must shelter rather than leave:** build in a clearing, away from vegetation (which can hold contamination); **remove the topsoil where you'll be sheltering to decontaminate that specific spot**; keep the entrance closed and angled roughly 90° from the prevailing wind; **⚠️ never burn contaminated wood — the smoke carries the contamination and becomes toxic to breathe.** Take real care entering the shelter so you don't track contamination in with you.

## ⚠️ Real Water & Food Contamination Signs

**⚠️ Real, specific signs a water source is contaminated: foreign odors (garlic, mustard, geranium, bitter almonds — the same clue list as above), oily surface spots, or dead fish/animals in or near the water.** **If any of these are present, do not use that water source.** Sealed containers (factory-sealed bottles, cans) are your real safest water and food source regardless — **but decontaminate the outside of any sealed container before opening it**, or you'll contaminate the contents while opening them. **Always boil or otherwise purify water on top of these precautions, to also handle ordinary bacterial contamination.**

**Real food caution: avoid plants grown in a known-contaminated area, and avoid any animal that appears sick** — use gloves and protective clothing when handling either.

## Detailed Version

**The real, unifying idea across this entire page: avoidance is always the most effective real protection, and detection is what makes avoidance possible** — equipment and decontamination are real, necessary backups for when avoidance fails, not substitutes for it. Learning the specific sensory clues above (the smell list, oily residue, dead animals, muffled explosions) is what actually buys the warning time that makes real avoidance possible in the first place.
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
