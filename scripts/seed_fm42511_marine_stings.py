#!/usr/bin/env python3
"""Seeds 1 real page from FM 4-25.11 (First Aid, 2002 tri-service
manual) Chapter 6 Section (Marine Animals) -- mined from the native
text layer at /tmp/fm42511.txt.

Checked existing coverage first. The wiki's existing sea-survival
content (from FM 21-76) covers sharks, seasickness, and general
coastal hazard awareness, but nothing on treating stings/wounds
from jellyfish, Portuguese man-of-war, stingrays, sea urchins, or
spiny fish -- a genuine, distinct gap. Real, specific treatments:
diluted ammonia/alcohol plus meat tenderizer and talcum powder for
stinging-cell injuries (jellyfish, anemones), and a hot-water soak
to inactivate heat-sensitive venom from puncture wounds (stingrays,
urchins, cone shells, spiny fish) -- with a real caution about
scalding, since wound pain masks the body's normal heat-pain
feedback.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fm42511_marine_stings.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
FM42511_PDF_URL = "/files/pdfs/Medical/FM-4-25-11-First_Aid.pdf"

PAGES = [
    {
        "title": "Jellyfish, Stingray & Sea Urchin Stings — Real Treatment by Injury Type",
        "section": "emergency",
        "tags": ["marine-animal-stings", "jellyfish-sting", "sea-survival"],
        "risk_level": "high",
        "body_markdown": """## Quick Version

**⚠️ Real, reassuring fact: aside from sharks and barracuda, most marine animals won't deliberately attack — injuries are almost always from accidental contact (biting, stinging, or puncturing), and they're rarely fatal.** Real treatment differs by exactly how the injury happened.

## Real Major-Trauma Wounds (Sharks, Barracuda, Alligators)

**These are potentially the most life-threatening marine-animal injuries, involving major bites/lacerations.** **Real treatment: control bleeding, prevent shock, provide basic life support, splint the injury, and get real medical help as fast as possible** — see also Shark Safety — Real Avoidance & Attack-Response Rules for avoidance and in-water response.

## Real Minor Wounds (Turtles, Moray Eels, Coral)

**These typically cause minor wounds.** **Real treatment: thoroughly clean the wound, and splint if needed.**

## ⚠️ Real Stinging-Cell Injuries (Jellyfish, Portuguese Man-of-War, Anemones)

**These inject venom through stinging cells in their tentacles — real signs: burning pain, a rash with small hemorrhage spots on the skin, and in more severe cases shock, muscle cramping, nausea, vomiting, and respiratory distress.**

**Real treatment:**
1. **Gently remove any clinging tentacles with a towel** — don't use bare hands.
2. **Wash or treat the area with diluted ammonia or alcohol, meat tenderizer, or talcum powder.** **Real, practical note: these are all real, specific treatments named in military first-aid doctrine, not folk remedies** — any one of them, applied to the affected skin, is a legitimate real response.
3. **If symptoms become severe or persist, seek real medical help.**

## ⚠️ Real Puncture/Venom Injuries (Spiny Fish, Sea Urchins, Stingrays, Cone Shells)

**These inject venom by puncturing the skin with spines — real signs: swelling, nausea, vomiting, generalized cramps, diarrhea, muscular paralysis, and shock.** **⚠️ Real, reassuring fact: death from this category is rare.**

**⚠️ Real, specific treatment: soak the wound in hot water (when available) for 30-60 minutes — this real technique works because the toxin involved is heat-sensitive and is inactivated by the heat.** Carry out other needed first aid (bleeding control, dressing) alongside the soak.

**⚠️⚠️ Real, critical caution: be careful not to scald the person with water that's too hot** — the pain of the wound itself masks the normal pain response that would otherwise warn of water that's actually too hot, so a conscious, deliberate temperature check (not just "does it feel okay to the injured person") is needed before and during the soak.

## Detailed Version

**The real, unifying idea on this page: marine-animal injuries split into 3 genuinely different real treatment categories — major trauma (bleeding/shock control), stinging-cell injury (specific chemical treatments: ammonia/alcohol, meat tenderizer, talcum), and venom puncture (heat-based toxin inactivation) — and picking the wrong one (like trying a hot soak on a jellyfish sting, or a tentacle remedy on a stingray puncture) wastes real time without helping.** Correctly identifying which of the 3 categories an injury falls into is what makes the right real treatment choice possible.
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
                "source_url": FM42511_PDF_URL,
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
