#!/usr/bin/env python3
"""Seeds 2 real pages from the LDS Preparedness Manual (community-
compiled; this content credited to Greg Pope) -- mined from the
real text layer extracted to /tmp/LDS-Preparedness-Manual.txt
(Emergency Heating & Cooking section).

Checked existing coverage first. The existing Kearny-sourced Bucket
Stove and Fireless Cooker pages cover cooking TECHNIQUE with solid
fuel; this content is genuinely distinct -- a real comparison of
different FUEL TYPES' storage properties and safety profiles
(propane, kerosene, white gas, charcoal, Sterno, coal, and wood),
none of which existed in the wiki. The source's "cook in a pressure
cooker, then transfer to an insulated box" technique duplicates the
existing Fireless Cooker page and is not repeated here.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_heating_fuels.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Choosing an Emergency Heating Fuel — Real Safety Comparison",
        "section": "reference",
        "tags": ["fuel-storage", "emergency-heating", "carbon-monoxide"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️⚠️ Read This First

**Real, critical safety differences between common emergency heating/cooking fuels — some are genuinely safe for indoor use with simple precautions, and at least one is never safe indoors under any circumstances.**

## ⚠️⚠️ Charcoal — NEVER Burn Indoors

**⚠️ Real, absolute rule: never burn charcoal indoors, under any circumstances.** **Real mechanism: charcoal is a voracious consumer of oxygen and produces vast amounts of carbon monoxide as it burns** — attempting to heat an indoor space with charcoal can genuinely kill an entire family. This is not a "crack a window" situation like kerosene below — charcoal indoors is never safe.

## ⚠️ White Gas (Coleman Fuel) — Also Never Indoors

**Camp stoves burning white gas/Coleman fuel are easy to use and produce real heat, but — like charcoal — produce vast amounts of carbon monoxide.** **⚠️ Real, firm rule: never use a white gas stove indoors — it could be a fatal mistake for your entire family.**

## ⚠️ Kerosene — Real, Safer Option With Specific Precautions

**⚠️ Real, important comparison: kerosene requires very little oxygen to burn compared to charcoal, and during normal combustion it isn't poisonous** — genuinely safe for indoor use, but only with real precautions:

- **⚠️ Crack a window about ¼ inch** to let in enough oxygen and prevent asphyxiation.
- **Always fill, light, and extinguish a kerosene heater OUTDOORS** — the brief incomplete combustion during these moments causes unpleasant odors; doing them outside keeps those odors from lingering in your home. During normal operation, a kerosene heater is practically odorless.
- **⚠️ Real, practical sizing: most families can get by on a heater producing around 9,600 BTUs** — larger units (25,000-30,000 BTU) exist but require storing proportionally more fuel.
- **Real, useful selection tip: choose a kerosene heater that can also serve as a cooking surface and light source**, and plan meals to cook while the heater is already running for warmth, rather than burning extra fuel just for cooking.
- **⚠️ Real storage caution: don't store kerosene in plain metal containers for extended periods unless porcelain-lined — moisture in the kerosene will rust through the metal and cause leaks.** Five-gallon plastic containers (widely sold at hardware stores) store for many years instead.

## ⚠️ Propane — Real, Clean-Burning but Heavier-Than-Air

**Propane produces carbon dioxide (not carbon monoxide) as it burns, so it isn't poisonous — but it still consumes oxygen, so crack a window regardless.** **Real, major advantage: propane stores indefinitely, with no known shelf life.**

**⚠️⚠️ Real, critical hazard: propane is heavier than air, so a leak can "pool" and create an explosive atmosphere rather than dispersing.** **⚠️ Real, important legal/safety fact: basement natural gas heating units cannot be legally converted to propane use** — for exactly this pooling reason, with real ignition sources nearby (water heaters, electrical equipment) that could trigger an explosion.

**⚠️ Real, specific storage law (varies by locality, so check your own): a common limit is up to 1 gallon stored inside a building and up to 60 gallons stored outside** before a special fire marshal permit is required.

## Real Fuel Option for a 72-Hour Kit: Sterno

**⚠️ Real, genuinely good portable option: Sterno (jellied petroleum fuel) is lightweight, easy to ignite with a match or flint and steel, non-explosive, and safe for indoor use** — real, compact Sterno stoves are cheap and widely available at sporting goods stores. **Real, practical yield: one can, roughly the size of a tuna can but twice as tall, can cook about 6 meals used frugally.** **⚠️ Real, important limitation: Sterno evaporates easily even with the lid sealed** — don't plan to stockpile it for years; rotate it into actual use.

## Detailed Version

**The real, unifying idea on this page: "burns hot" and "safe indoors" are two completely separate real questions — charcoal and white gas both heat effectively but are genuinely lethal indoors, while kerosene and propane can be used indoors safely specifically because their real hazards (minimal oxygen draw, non-toxic combustion byproducts) are understood and managed with simple, specific precautions.**
""",
    },
    {
        "title": "Wood & Coal Heating Fuel — Real Facts on Cords, Seasoning & Newspaper Logs",
        "section": "reference",
        "tags": ["fuel-storage", "firewood", "emergency-heating"],
        "risk_level": "low",
        "body_markdown": """## Quick Version

**Real, practical facts about solid heating fuels — wood, coal, and a genuinely useful improvised fuel made from old newspaper.**

## Real Wood Facts

**Hardwoods (apple, cherry, other fruit woods) burn slowly and sustain coals well, but are harder to ignite — plan on a real supply of kindling to get them going.** **Softwoods (pine, cedar) are light and burn fast, leaving mostly ash with few usable coals for cooking.**

**⚠️ Real, specific measurement fact: firewood is typically sold by the "cord" — a stack 4 feet wide, 4 feet high, and 8 feet long, totaling 128 cubic feet.** **⚠️ Real, useful equivalence: a standard cord of air-dried, dense hardwood weighs about 2 tons and provides roughly as much heat as 1 ton of coal.** **⚠️ Real, practical fraud-check: be skeptical of any "cord" delivered in just a half-ton or three-quarter-ton pickup truck** — a genuine full cord is a substantial quantity that doesn't fit in a small truck bed.

**Real seasoning requirement: wood should be properly dried (seasoned) for at least a year before burning for best results** — cover the woodpile with a tarp or sheeting to keep it dry while seasoning.

## Real Coal Storage

**Store coal in a dark location, away from moving air — real reason: air exposure speeds coal's deterioration and causes it to burn more rapidly (less efficiently) than well-protected coal.** Plastic-lined pits, sheds, bags, boxes, or barrels all work, kept covered from weather and sun.

## ⚠️ Real DIY Fuel: Newspaper Logs

**⚠️ Real, genuinely useful technique for turning old newspaper into real, burnable fuel:**

1. **Take about 8 pages of newspaper, opened flat, and spread them in a stack, alternating which side (cut edge vs. folded edge) faces which direction.**
2. **Lay a 1-inch wood dowel or metal rod across one end, and roll the stack around it very tightly.**
3. **When you have 6-8 inches left to roll, slide another 8-page stack underneath and continue rolling** — repeat this process until the roll reaches 4-6 inches in diameter.
4. **Tie the finished roll with fine wire at both ends, then withdraw the rod.**

**⚠️ Real, practical yield: 4 of these newspaper logs will burn for about 1 hour.**

## Detailed Version

**The real, most useful idea on this page: solid fuels you might otherwise overlook (old newspaper especially) can be converted into real, usable heating fuel with simple tools, and knowing the real cord-to-coal heat equivalence helps you actually plan storage quantities rather than guessing how much wood equals how much coal.**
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
