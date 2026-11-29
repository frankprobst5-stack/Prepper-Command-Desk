#!/usr/bin/env python3
"""Seeds 2 real pages from the LDS Preparedness Manual (community-
compiled; this content credited to Steve Dunlop) -- mined from the
real text layer extracted to /tmp/LDS-Preparedness-Manual.txt.

Checked existing coverage first: no backup-power generator content
exists anywhere in the wiki -- sizing, selection, or (most
critically) the real "suicide wiring" backfeed danger, which can
kill a utility lineman working to restore power to the area and is
illegal in many jurisdictions.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_generators.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Backup Generator Sizing — Real Wattage Math & Load Chart",
        "section": "reference",
        "tags": ["backup-power", "generator-sizing", "power-outage"],
        "risk_level": "moderate",
        "body_markdown": """## Quick Version

**Real, basic formula: Watts = Amps × Volts.** Most household plug-in appliances run on 120 volts; larger appliances (big heating/cooling units, well pumps) often run on 240 volts — check the nameplate to know which applies to a given item before sizing a generator around it.

## Real Generator Types & Typical Wattage

| Type | Wattage | Typical Price Range |
|---|---|---|
| Small portable (camping-style) | Under 2 kW | $400-$600 |
| Midsize portable | 3-5 kW | $400-$2,000 |
| Large trailer-mount, tractor-PTO driven | 15-60 kW | $2,000-$5,000 |
| Large trailer-mount, construction/industrial | 10+ kW | $4,000-$12,000 |
| Large permanent standby install | 5-40+ kW | varies |

**⚠️ Real, practical tip: if you already own a farm tractor, a tractor-PTO-driven generator is a real, cost-effective option — tractors are better suited to continuous stationary operation than a car or truck engine would be.**

**Real features that higher-priced units typically add:** better-quality engines (pressure lubrication, cast iron cylinders, oil filters, electronic ignition — mainly for longevity), a larger fuel tank for longer unattended runs, low-oil automatic shutdown, electric start, a built-in 12V battery charger, quieter operation, ground fault circuit interrupters (GFCI) for safety, and wheels (even "small" generators are genuinely heavy).

## ⚠️ Real Load Chart — What Different Generator Sizes Can Run

| Generator Size | Real Loads Typically Supported |
|---|---|
| 1,000W or less | Lights, radio, battery chargers, clocks, fax, computer |
| 1,500W | Above, plus a small manual-defrost freezer or refrigerator |
| 3,500W (240V) | Same as 1,500W, plus a ½ HP well pump (if 240V) |
| 3,500W (120V) | Most refrigerators/freezers, washer, gas dryer, sump pump, ½ HP furnace blower, ½ HP well pump (120V), nearly any standard 120V plug-in appliance |
| 5,000W (240V) | Same as 3,500W, plus most well pumps up to 2 HP |
| 15,000W (240V) | Nearly all household loads including electric water heaters, dryers, well pumps, ranges, and many central AC units |

**⚠️ Real, important caution: electric heating systems need individual evaluation — many larger systems draw more power than even a large (15,000W) generator can supply.**

## ⚠️ Real Sizing Warning

**⚠️ Real, critical safety point: if a generator is too small for its actual load, voltage will drop — this can damage the generator, the connected load, or both.** **Circuit breakers and thermal protectors may trip in time to prevent damage, but should not be relied on as your primary protection** — size correctly from the start rather than counting on a breaker to save you.

## Detailed Version

**The real, most useful idea on this page: generator sizing is a real, calculable exercise (Watts = Amps × Volts, added up across everything you intend to run simultaneously, including each motor's real starting-current surge), not a guess** — the load chart above gives a real starting point, but adding up your household's actual critical loads against it is what prevents either overspending on a too-large unit or, more dangerously, undersizing one into real equipment damage.
""",
    },
    {
        "title": "Generator Safety — The Real 'Suicide Wiring' Danger & Why You Need a Transfer Switch",
        "section": "emergency",
        "tags": ["backup-power", "generator-safety", "electrical-safety"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️⚠️ Read This First

**⚠️ Real, critical, commonly-overlooked danger: connecting a generator to your home's wiring by ANY method other than a proper transfer switch is called "suicide wiring" for a real reason — it can kill you, and it can kill a utility lineman working on the power lines outside your home.**

## ⚠️ Why "Suicide Wiring" Is Genuinely Lethal

**⚠️ Real, specific mechanism: without a transfer switch to isolate your generator from the utility company's lines, your generator's power can "back-feed" out through your home's wiring and onto the grid itself.** **A utility worker who believes a downed or de-energized line is safe to handle can be electrocuted by power YOUR generator is pushing back onto that line** — this is a real, documented way bystander generator use has killed line workers during outages. **Real, additional consequences: this wiring method can also burn up your generator or your house, and it's illegal in many jurisdictions** — not just dangerous, but a real legal violation in many places.

## ⚠️ Real, Simple Fix

**Plan ahead. Buy a real transfer switch, and have it properly installed** — this is the one real piece of equipment that makes connecting a generator to your home's circuits safe, by physically isolating your home's wiring from the utility grid while the generator is running. **Consider the transfer switch part of the real cost of owning a generator for home backup use, not an optional accessory.**

## Real General Generator Safety Rules

1. **Follow the specific safety instructions that come with your generator** — manufacturers vary, and a licensed electrician or dealer can confirm authoritative rules for your specific unit.
2. **⚠️ Keep the generator outside — running one indoors or in an enclosed space risks fatal carbon monoxide poisoning.** A protected outdoor location (like a garage with the door open) helps in bad weather while still keeping exhaust outside.
3. **Follow the generator's specific grounding instructions** — requirements vary by manufacturer.
4. **⚠️ Never touch a wet power cord or plug while the generator is running — this is a real, serious shock risk.** Shut off the engine first before handling connections in wet conditions.
5. **Never refuel a hot engine.** If refueling at night, use a light source that won't ignite fuel vapors (a chemical light stick works well for this).
6. **Don't overload extension cords.**
7. **Use a transfer switch** (worth repeating — this is the single most important real safety measure on this list).
8. **Store gasoline outside, in a proper safety container** — never in significant quantity inside a house or garage, since there's no genuinely safe way to store gasoline indoors.

## Real, General Power-Outage Safety (Beyond the Generator Itself)

**⚠️ Real, sobering fact: more accidents — especially fires — happen DURING power outages than when power is available.** Real reasons to actively guard against during any outage:
- **Never leave candles, oil lamps, or gasoline lanterns burning unattended.**
- **⚠️ Real, important reminder: smoke and carbon monoxide detectors don't work without power** — battery-backup models are the real exception worth having.
- **Keep fire extinguishers within reach.**
- **Have some water already drawn into buckets or pans**, in case the water supply is also affected.

## Detailed Version

**The real, most important idea on this page: a generator introduces a genuinely new category of risk beyond simply "will it run my stuff" — improper connection can kill someone outside your own household entirely (a lineman who has no way of knowing your generator is backfeeding power), which is exactly why the transfer-switch requirement isn't a nice-to-have, it's the one piece of this setup that keeps your own emergency power from becoming someone else's fatal accident.**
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
