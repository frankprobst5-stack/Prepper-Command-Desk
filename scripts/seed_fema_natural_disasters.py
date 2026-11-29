#!/usr/bin/env python3
"""Seeds 7 real pages from FEMA's "Are You Ready? An In-Depth Guide
to Citizen Preparedness" (P-2064, September 2020) -- mined from the
real text layer extracted to /tmp/FEMA-Citizen-Preparedness-Guide.txt.

Checked existing coverage first and found a genuine, significant
gap: despite 403 pages already in the wiki, none of the 7 most
common major natural disasters -- earthquake, tornado, tsunami,
volcano, landslide, hurricane, and wildfire -- were covered at all.
(Avalanche is the one major natural hazard already well covered,
from 4 existing pages.) This is current (2020), official, FEMA-
sourced guidance -- the authoritative, standard U.S. civilian
protective-action advice for each of these hazards.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fema_natural_disasters.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
FEMA_PDF_URL = "/files/pdfs/Survival/FEMA-Citizen-Preparedness-Guide.pdf"

PAGES = [
    {
        "title": "Earthquake — Real FEMA Guidance: Drop, Cover, and Hold On",
        "section": "emergency",
        "tags": ["earthquake", "natural-disaster", "fema-guidance"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, official, current FEMA protective-action guidance for earthquakes — the standard "Drop, Cover, and Hold On" response, plus real before/during/after specifics.**

## ⚠️ The Real Core Response: Drop, Cover, and Hold On

1. **DROP to your hands and knees immediately** — this minimizes injury from falls and limits your movement, since walking or running during shaking makes you vulnerable to moving, flying, or falling objects.
2. **COVER your head and neck with your arms.** **⚠️ Real, specific technique: if sturdy furniture is nearby and reachable WITHOUT crossing through debris, crawl under it** for body protection, still covering head and neck with your arms.
3. **HOLD ON and stay covered until the shaking fully stops.**

## Real Preparation (Before)

- **Secure household/workplace items that could fall** — bookshelves, light fixtures, mirrors, TVs, computers, refrigerators.
- **Have structures professionally reviewed and strengthened** where needed to reduce falling-debris risk.

## Real Guidance During Shaking

- **⚠️ Do NOT run outside.** If indoors, stay there until shaking stops. **If in bed, stay there and cover your head/neck with a pillow** instead of getting up.
- **If in a vehicle: stop in a clear area away from buildings, trees, overpasses, underpasses, and utility wires.** **⚠️ Near slopes, cliffs, or mountains: stay alert for falling rocks and landslides** triggered by the quake itself.
- **⚠️ In a high-rise building: expect fire alarms and sprinklers to activate. Do NOT use elevators.**

## Real Guidance After Shaking Stops

- **If in a damaged building with a safe path through the debris, leave for open space outside — but do NOT go back inside until an authority confirms it's safe.**
- **⚠️ Expect aftershocks to follow the main shock** — don't assume the event is fully over once the first shaking stops.
- **If trapped: send a text, or bang on a pipe/wall rather than shouting** (shouting can cause you to inhale dust); **cover your mouth for protection, and use a whistle instead of your voice** if you have one.
- **⚠️ If you're in a tsunami-prone coastal area, go inland or to higher ground immediately after the shaking stops** — don't wait for an official tsunami warning if you're already in a known-risk coastal zone, since the earthquake itself is the warning (see Tsunami — Real FEMA Guidance on Warning Signs & Evacuation).

## Detailed Version

**The real, most important idea on this page: during an earthquake, the single most dangerous instinct — running — is exactly the wrong real response, because moving through a shaking environment full of falling/flying debris is more dangerous than staying low and covered in place.** Drop, Cover, and Hold On works specifically because it minimizes movement and exposure during the only phase (active shaking) where most earthquake injuries actually happen.
""",
    },
    {
        "title": "Tornado — Real FEMA Guidance: Safe Rooms, Signs & What NOT to Do",
        "section": "emergency",
        "tags": ["tornado", "natural-disaster", "fema-guidance"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, official, current FEMA guidance on recognizing tornado danger and finding real protection — including a critical real warning about mobile/modular homes.**

## Real Warning Signs

**Know these real signs: a rotating, funnel-shaped cloud; an approaching cloud of debris; or a loud roar similar to a freight train.**

## ⚠️ Real Watch vs. Warning — Know the Difference

**⚠️ Real, important distinction: a "Watch" means conditions are possible; a "Warning" means an event is expected, imminent, or already happening.** **During a tornado WATCH: stay close to a safe room, shelter, or sturdy building.** **During a tornado WARNING: seek shelter immediately.**

## ⚠️ Real Shelter Priority Order

1. **Best: a safe room built to FEMA P-361 standards, or a storm shelter built to ICC 500 standards.**
2. **Next best: an identified Best Available Refuge Area (BARA), or a small, interior, windowless room on the lowest level of a sturdy building that isn't at flood risk.**

**⚠️ Real, specific identifier: any safe room that complies with FEMA guidelines displays a sign showing its entrance location** — worth knowing if you're in an unfamiliar public building during a warning.

## ⚠️⚠️ Real, Critical Warning: Mobile and Modular Homes Are NOT Safe

**⚠️ Real, firm rule: do not stay inside a mobile home or modular structure when tornadoes threaten — these structures are not considered safe shelter regardless of tie-downs or other precautions.** Get to a sturdier structure or identified shelter location instead.

## Real Cleanup Precautions (After)

- **Wear thick-soled shoes, long pants, and work gloves during cleanup.**
- **⚠️ Real, specific post-tornado hazards to actively guard against: injury from debris, contaminated water, carbon monoxide poisoning, and electrocution** — these cause real, documented injuries in the cleanup period, not just during the tornado itself.

## Detailed Version

**The real, most important idea on this page: the Watch/Warning distinction isn't just terminology — it tells you which real action to take right now (stay alert and close to shelter, versus get to shelter immediately).** Combined with the real, specific shelter-priority order and the firm mobile-home warning, this gives a clear, actionable real decision tree rather than a vague "find shelter" instruction.
""",
    },
    {
        "title": "Tsunami — Real FEMA Guidance on Warning Signs & Evacuation",
        "section": "emergency",
        "tags": ["tsunami", "natural-disaster", "fema-guidance"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, official, current FEMA guidance on recognizing tsunami danger and getting to real safety — critically, the natural warning signs matter as much as any official alert.**

## ⚠️ Real Natural Warning Signs — Don't Wait for an Official Alert

**⚠️ Real, critical signs of a possible tsunami: a nearby earthquake, a loud roar from the ocean, or unusual ocean behavior — specifically a sudden rise or wall of water, OR a sudden draining that exposes the ocean floor.** **⚠️ Real, most important point: if you feel a strong earthquake in a coastal area, that IS your tsunami warning — don't wait for a separate official alert before moving to higher ground.**

## Real Preparation

- **If you live near or visit a coastal area, learn your specific local tsunami risk** — some communities have disproportionately higher risk and maintain real evacuation-zone maps and routes.
- **Sign up for local tsunami alerts.**
- **⚠️ Real, specific evacuation target: pick shelters at least 100 feet above sea level, or at least 1 mile inland** — know and practice your actual routes from both home and work in advance.

## ⚠️ Real Action During a Warning

**Get as elevated or as far inland as possible immediately**, whether the warning comes from an official alert or from the natural signs above. **Once in a safe, elevated place, stay tuned for further alerts and guidance.**

## Real Action After

**⚠️ Only return home, or enter any flood-damaged building, once authorities confirm it's actually safe to do so** — tsunamis can arrive in multiple waves over an extended period, so the first wave passing is not confirmation that the danger has ended.

## Detailed Version

**The real, most important idea on this page: official tsunami warnings can lag behind the actual danger, especially for a nearby earthquake — which is exactly why the natural warning signs (the quake itself, the ocean's unusual behavior) are treated as equally authoritative triggers for immediate action, not just a backup to official alerts.** Knowing your real evacuation route and target elevation/distance in advance is what turns "get to higher ground" from a vague goal into an actual, executable plan under time pressure.
""",
    },
    {
        "title": "Volcano — Real FEMA Guidance on Evacuation, Ash & Respiratory Protection",
        "section": "emergency",
        "tags": ["volcano", "natural-disaster", "fema-guidance"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, official, current FEMA guidance on volcanic hazards — covering both the acute evacuation decision and the often-overlooked real dangers of volcanic ash itself.**

## Real Monitoring & Evacuation

- **Learn your community's warning systems and evacuation/shelter plans.** **Real, specific resource: the U.S. Geological Survey's Volcano Notification Service (VNS) provides real official notifications.**
- **⚠️ Follow evacuation orders immediately if given — evacuate the volcano area to avoid flying debris, hot gases, lateral blast, and lava flow.**
- **⚠️ Real, important geographic hazard: avoid areas downwind of the volcano and river valleys downstream of it** — wind carries ash, and gravity carries rubble/debris flows, along these specific real paths.

## ⚠️ Real Guidance If Sheltering From Ash

**If you can't evacuate and have adequate supplies, take temporary shelter where you are: cover ventilation openings, and seal doors and windows** against ash infiltration.

## ⚠️ Real, Often-Overlooked Danger: Volcanic Ash Itself

**⚠️ Real, specific vehicle hazard: avoid driving in heavy ash fall — ash can clog engines and stall vehicles, and it abrades moving parts including bearings, brakes, and transmissions.**

**⚠️ Real, specific personal protection if caught outside in ash fall:**
- **Wear goggles and eyeglasses instead of contact lenses** — ash can get trapped under contacts and cause real eye injury.
- **Wear long-sleeved shirts and pants** to reduce skin exposure (ash can irritate skin and any open wounds).
- **⚠️ Real, specific respiratory protection: keep several N95 respirators in your emergency kit specifically for this hazard, and fit-test each one to ensure a tight seal** — an unsealed mask doesn't provide the real protection an N95 is rated for.

## Detailed Version

**The real, most important idea on this page: the dramatic, acute volcanic hazards (lava, lateral blast, hot gases) are what trigger evacuation orders, but ongoing ash fall — often extending far beyond the immediate danger zone — creates its own separate, real, longer-lasting hazards to breathing, eyes, skin, and vehicles that require specific protective measures of their own, not just "wait for the eruption to be over."**
""",
    },
    {
        "title": "Landslide — Real FEMA Warning Signs & Why to Evacuate Even Without Visible Danger",
        "section": "emergency",
        "tags": ["landslide", "natural-disaster", "fema-guidance"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, official, current FEMA guidance on recognizing landslide risk before and during an event — including a critical real point about evacuating even when nothing looks obviously dangerous.**

## Real Warning Signs Worth Knowing

**⚠️ Real, specific signs a landslide may be developing: new cracks in the ground or in building foundations; soaked ground; soil visibly moving away from a foundation; changes in nearby stream water levels; tilting objects, indoors (like doors that no longer close right) or outdoors (like fences and utility poles); and unusual cracking or rumbling sounds.**

## ⚠️⚠️ Real, Critical Rule: Evacuate Even Without Visible Signs

**⚠️ Real, important and counterintuitive guidance: evacuate immediately once authorities tell you to — signs of a landslide may NOT be visible, but the real danger still exists regardless.** Don't wait to personally see or hear a warning sign before taking an official evacuation order seriously.

## Real Action During Landslide Conditions

**⚠️ Move away from the path of a landslide or debris flow — real, important limitation: once a mudslide or debris flow actually starts, you may not be able to escape it, so staying away from the outer edges in advance matters more than trying to outrun one once it begins.** **During active landslide-risk conditions, avoid rock ledges, the base of steep slopes, ravines, drainage channels, and narrow canyons** — these are the specific real terrain features debris flows concentrate into.

## Real Action After a Landslide

- **Stay away from the sliding area — more earth, rock, or debris may continue coming loose.**
- **⚠️ Real, important secondary hazard: watch for flooding after a landslide, mudflow, or debris flow — floods sometimes follow because the same event (heavy rain, for instance) that triggered the slide can also trigger flooding.**

## Real Prevention (If You Live in Risk Terrain)

- **Get regular professional reviews of new and existing construction in known landslide-risk areas.**
- **Avoid building on steep slopes, near cliff edges, or close to drainage ways and streams.**
- **Plant ground cover and build diversion walls to direct mudflow around structures.**
- **Sign up for emergency notifications** (the FEMA app is named as one real option) to get current-conditions information.

## Detailed Version

**The real, most important idea on this page: landslide risk is often invisible right up until the moment it isn't, which is exactly why an official evacuation order deserves full real compliance even when nothing around you looks obviously wrong** — by the time visible signs (cracking, tilting, rumbling) are unmistakable, the window to safely move away may already be closing.
""",
    },
    {
        "title": "Hurricane — Real FEMA Guidance on Shelter, Evacuation & Flood Risk",
        "section": "emergency",
        "tags": ["hurricane", "natural-disaster", "fema-guidance"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, official, current FEMA guidance on hurricane preparation and response — with particular attention to the real, often-underestimated flood risk that frequently matters more than the wind itself.**

## Real Pre-Season Preparation

- **Make plans for BOTH evacuation and sheltering in place before hurricane season begins** — know which applies to your situation before you're under time pressure.
- **Know your evacuation zone, evacuation route, and shelter locations in advance.**
- **Gather at least 3 days of supplies**, accounting for each person's specific needs (medication included) and any pets.
- **⚠️ Real, practical document tip: keep important documents in a safe place, or create password-protected digital copies** as a real backup.

## Real Home Preparation

- **Prepare for BOTH high winds and flooding** — these are 2 real, separate hazard categories needing different preparation: declutter drains/gutters, install plumbing check valves to prevent backups, consider hurricane shutters, trim/remove damaged tree limbs, and review insurance coverage.
- **Inspect roof, windows, and doors to confirm they function properly** ahead of time, not during an active warning.
- **⚠️ Real, important insurance fact: standard insurance policies do NOT cover flooding — flood insurance must be purchased separately** if you want real coverage for this specific, common hurricane-related damage.

## ⚠️ Real Shelter Priority for High Winds

**Best real protection: a safe room or an ICC 500 storm shelter.** **Next best: a small, interior, windowless room on the lowest level of a sturdy building that isn't subject to flooding.**

## ⚠️ Real Evacuation Rules

**⚠️ If told to evacuate, do so immediately — do not drive around barricades**, which are placed specifically to keep people out of genuinely dangerous areas (washed-out roads, downed lines, flood zones).

## ⚠️⚠️ Real, Critical Flooding Rule

**⚠️ If trapped in a building by rising flood water, go to the highest level of the building.** **Real, critical warning: do NOT climb into a closed attic** — you can become trapped there by rising water with no way out, turning a survivable situation into a fatal one.

## Detailed Version

**The real, most important idea on this page: hurricanes are genuinely 2 separate hazards bundled together — high wind and flooding — and preparing for only one (the more dramatic, obviously "hurricane" wind threat) while neglecting the other (flood insurance, flood-safe sheltering, the closed-attic trap) is a real, common, and dangerous gap in otherwise reasonable preparation.**
""",
    },
    {
        "title": "Wildfire — Real FEMA Defensible-Space Zones",
        "section": "reference",
        "tags": ["wildfire", "natural-disaster", "fema-guidance"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, official, current FEMA guidance on creating defensible space around a home — a structured, distance-based system for reducing wildfire risk to a specific property, not just general "clear brush" advice.**

## ⚠️ Real, Specific Defensible-Space Zones

**⚠️ Real, specific distance zone 1 — within 30 feet of your property: remove gas, oil, propane, and other fuel sources, along with items likely to catch fire such as garbage and yard waste.** This innermost zone gets the most aggressive real clearing.

**⚠️ Real, specific distance zone 2 — from 30 to 100 feet of your property: reduce vegetation.** **Trim trees, remove stray branches, and clear driveways.** **Real, important community-level point: coordinate with neighbors to remove underbrush and thin trees** — defensible space works best as a connected effort across adjoining properties, not just your own lot in isolation.

**⚠️ Real, specific distance zone 3 — within 200 feet of any structure in the neighborhood: remove tree and shrub canopies that have grown together ("patched together") across this wider radius.** Connected canopy over this distance is what lets fire spread tree-to-tree toward structures even when the ground-level brush has been cleared.

## Real Construction Guidance

**Use fire-resistant construction materials when renovating or building new** — and always check and comply with local building codes and regulations for fire-prone areas, since many jurisdictions in wildfire-risk zones have specific real requirements beyond general best practice.

## Detailed Version

**The real, most important idea on this page: effective wildfire defense isn't one uniform "clear everything near the house" rule — it's 3 real, distinct distance bands (30 feet, 30-100 feet, 200 feet) each targeting a different way fire actually reaches a structure: direct fuel contact close in, ground-level brush spread in the middle band, and tree-to-tree canopy spread at the widest range.** Treating all 3 bands as one undifferentiated "defensible space" effort misses the real reason the FEMA guidance specifies different actions at each distance.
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
                "source_url": FEMA_PDF_URL,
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
