#!/usr/bin/env python3
"""Seeds 4 real pages from the Department of Defense Emergency
Preparedness Guidance (Acting Secretary of Defense Patrick M.
Shanahan) -- mined from the real text layer extracted to
/tmp/DoD-Emergency-Preparedness-Guide.txt.

Checked existing coverage first. Despite extensive existing nuclear-
war-fallout content, a dirty bomb (Radiological Dispersion Device)
scenario is a genuinely distinct situation -- a localized, sudden,
unmeasured radiological release rather than the large-scale fallout
already covered -- and wasn't covered. Hazardous materials release
and nuclear power plant emergencies, both calling for the same real
home shelter-in-place sealing technique, also weren't covered. Flood
and tsunami open-water/vehicle survival techniques, and the specific
nuclear-explosion flash-blindness warning and decontamination
procedure (including pets), were genuinely new too.

SCOPING NOTE: the guide's Terror Attack before/during/after
checklist substantially overlaps the already-seeded Run/Hide/Tell
framework (from Sweden's MSB guide) -- not re-seeded as a full page,
though 2 genuinely distinct points (an out-of-town family contact
person, and secondary-device caution after an attack) are folded
into the RDD page's own "before" guidance where they fit naturally.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_dod_prep.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
DOD_PDF_URL = "/files/pdfs/Survival/DoD-Emergency-Preparedness-Guide.pdf"

PAGES = [
    {
        "title": "Flood & Tsunami Water Survival — Real Vehicle & Open-Water Techniques",
        "section": "emergency",
        "tags": ["flood-safety", "tsunami", "water-survival"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, official DoD guidance covering 2 specific survival situations not addressed by the existing flood/hurricane/tsunami content: being trapped in a vehicle by rising water, and being caught in open water during a tsunami.**

## ⚠️ Real, Critical Vehicle-in-Floodwater Guidance

**⚠️ If your vehicle becomes trapped in rapidly moving water: stay inside the vehicle.** **⚠️ If water is rising INSIDE the vehicle, seek refuge on the vehicle's roof** rather than attempting to exit into fast-moving water around the vehicle, which carries its own real drowning risk.

**General real flood rules: never walk, swim, or drive through flood waters, and stay off bridges over fast-moving water** — floodwater depth and current strength are both extremely difficult to judge accurately from outside the water.

## ⚠️ Real Tsunami Open-Water Survival

**⚠️ If you find yourself in the water during a tsunami: grab onto anything that floats** — a raft, a tree trunk, or even a dislodged floating door or piece of furniture.

**⚠️⚠️ Real, counterintuitive and critical boat guidance: if you're in an operational boat when a tsunami approaches, point it toward the oncoming wave and head OUT to sea** — this is the real, correct response specifically because tsunami waves are far more dangerous in shallow water near shore, where they steepen and break, than in open deep water, where the same wave passes with much less violent effect. **⚠️ If you're in a harbor instead, go inland** rather than trying to ride out the wave at the dock.

**Real, practical sign to recognize: tsunami evacuation routes are often marked with a sign showing a wave of water with an arrow pointing toward higher ground.**

## Detailed Version

**The real, unifying idea on this page: both techniques work against strong instinct — staying inside a flooding car instead of trying to swim away, and steering a boat TOWARD an approaching tsunami wave instead of away from it — because in both cases, the instinctive "escape" motion leads into greater real danger (fast-moving open water; a wave breaking violently in shallow water) than the counterintuitive real alternative.**
""",
    },
    {
        "title": "Dirty Bomb (RDD) Response — Real Shelter-Sealing Technique",
        "section": "emergency",
        "tags": ["dirty-bomb", "radiological-dispersion-device", "shelter-in-place"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**A Radiological Dispersion Device (RDD, or "dirty bomb") is a genuinely distinct scenario from the large-scale nuclear fallout already covered extensively in this wiki — a sudden, localized, conventional explosive that spreads radioactive material, with radiation levels that are NOT known until measured by specialized equipment.**

## ⚠️ Real, Honest Uncertainty

**⚠️ Real, important fact to accept up front: after an RDD explosion, you will not know the actual radiation levels until trained personnel measure them with specialized equipment** — your own actions have to be based on the real explosion/release itself, not on an immediately known radiation reading.

## ⚠️ Real Response by Situation

**If the explosion happens INSIDE a building you're in: get out immediately and seek safe shelter elsewhere.**

**If the explosion happens OUTDOORS while you're outside:**
1. **Seek shelter indoors immediately, in the nearest undamaged building.**
2. **⚠️ If no appropriate shelter is available: cover your nose and mouth, and move rapidly (but safely) UPWIND, away from the blast location** — then find shelter as soon as you actually can.
3. **Listen for and follow official instructions.**

**⚠️ If the explosion or release happens while you're already INDOORS:**
1. **If you have time: turn off ventilation and heating systems, and close windows, vents, fireplace dampers, exhaust fans, and clothes dryer vents.**
2. **Retrieve your emergency supplies kit and a battery-powered radio, and bring them to your shelter room.**
3. **Shelter immediately — preferably underground or in an interior room — placing as much distance and dense shielding as possible between yourself and the radioactive source.**
4. **⚠️ Real, specific sealing technique: use duct tape to seal windows and exterior doors that don't fit snugly, reducing infiltration of radioactive particles.** **⚠️ Real, important clarification: plastic sheeting alone does NOT shield against radioactivity or against blast effects from a nearby explosion** — it's the duct-taped seal against particle infiltration that matters here, not the plastic's physical barrier properties.
5. **Listen for and follow official instructions.**

## Real, Related Preparedness Points Worth Having in Place Beforehand

**Designate an out-of-town relative or contact that every family member knows to reach out to if separated** — a shared external contact point is more reliable than trying to reach each other directly when local networks may be overloaded or down. **After any such incident: stay away from the immediate area to avoid injury from possible secondary devices**, which are a real, documented tactic specifically targeting first responders and returning civilians.

## Detailed Version

**The real, most important idea on this page: an RDD is fundamentally a "shelter and seal, don't guess" scenario — because you genuinely cannot know your real exposure level without equipment, the right response is the same regardless of how the explosion looks or sounds: maximize distance and shielding, seal against particle infiltration, and wait for official measurement and instructions rather than trying to self-assess the danger.**
""",
    },
    {
        "title": "Hazardous Materials Release & Nuclear Power Plant Emergencies — Real Shelter-Sealing Technique",
        "section": "emergency",
        "tags": ["hazmat-release", "nuclear-power-plant", "shelter-in-place"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, official DoD guidance for 2 related scenarios that share the same core real technique: sealing your home against an outdoor chemical or radiological release, rather than evacuating.**

## ⚠️ Real Hazardous Materials Release — Shelter-in-Place Sealing

**If a hazardous materials release is reported nearby:**
1. **Bring all family members and pets inside immediately.**
2. **Lock all doors.**
3. **Close all windows, doors, air vents, and fireplace dampers.**
4. **Turn off air conditioning, forced-air heating, exhaust fans, and clothes dryers** — anything that moves outside air into the home.

## ⚠️ Real Nuclear Power Plant Emergency Guidance

**Follow Emergency Alert System instructions on radio or television — this scenario has 2 real, distinct correct responses depending on what you're told to do:**

**If instructed to EVACUATE:** keep car windows and vents closed, and use the car's re-circulated air setting rather than fresh outside air.

**If instructed to REMAIN INDOORS (shelter in place):** turn off the building's air conditioning, central air, ventilation fans, furnace, and any other air intakes — the same real sealing principle as a hazmat release. **Go to a basement or other underground area if possible.** **Shield yourself by placing heavy, dense material between you and the radiation source** (the same real shielding principle covered elsewhere in this wiki's nuclear content). **⚠️ Real, reassuring fact: most radiation loses its strength fairly quickly** — staying out of the immediate incident zone while sheltering is the real priority, not necessarily a prolonged ordeal.

**Minimize your real exposure in either case by maximizing distance between yourself and the radiation source** — whichever specific action (evacuating or staying) that authorities direct, this distance principle is what it's actually accomplishing.

## Detailed Version

**The real, unifying idea tying both scenarios together: whether the threat is an airborne chemical or airborne radioactive material, the same real principle applies — stop outside air from entering your home, and stop recirculating systems from pulling it in.** This is exactly why both checklists converge on the same specific actions (close everything, shut off anything that moves air) despite being 2 genuinely different hazards.
""",
    },
    {
        "title": "Nuclear Explosion — Real Flash-Blindness Warning & Decontamination Procedure",
        "section": "emergency",
        "tags": ["nuclear-detonation", "decontamination", "radiation-safety"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**2 real, specific, immediately actionable facts about a nuclear detonation not yet covered by this wiki's extensive existing nuclear-fallout content: the real flash-blindness danger, and a real, complete decontamination procedure — including for pets.**

## ⚠️⚠️ The Real, Immediate Flash-Blindness Warning

**⚠️ Real, critical rule: do NOT look at the flash or the explosion itself — it can cause blindness.** This is a real, immediate hazard distinct from the blast, thermal, and radiation injuries already covered — it happens in the instant of detonation, before any of the slower-developing dangers.

## Real Immediate Shelter Action

**Find shelter immediately in the nearest building, preferably one built of brick or concrete, to avoid or limit radiation exposure.** **Go into the basement or the middle of the building** — both real, specific choices that maximize distance and shielding mass between you and the source.

## ⚠️ Real, Complete Decontamination Procedure

**⚠️ If you were outside after fallout actually arrived:**
1. **Remove all contaminated clothing.**
2. **Wash any unprotected skin and hair.**
3. **Place the contaminated clothing in a plastic bag, seal it, and set it aside, out of the way** — real, simple containment to stop the contamination from spreading further.

**⚠️ Real, often-overlooked detail: clean any exposed pets too — gently brush their coats to remove particles, then wash them with soap and water.** Pets that were outside during fallout carry the same real contamination risk as a person and need the same real decontamination attention.

## Real, Specific Sheltering Duration

**⚠️ Real, simple default rule: stay inside for 24 hours following the explosion, unless local authorities issue other instructions.** (This is a real, simpler baseline rule than the detailed multi-day/multi-week shelter-in-place timetables covered elsewhere in this wiki's nuclear content — those more detailed schedules apply specifically to heavier, longer-duration fallout scenarios; this 24-hour minimum is the real floor to default to absent more specific guidance.)

## Real Communication During This Period

**Battery-operated or hand-crankable radios will continue to function after a nuclear explosion** — these are a real, reliable source for official information and instructions when other communication may be disrupted.

## Detailed Version

**The real, most important idea on this page: not every nuclear-detonation danger develops slowly — flash blindness happens in the same instant as the explosion itself, which is exactly why it has to be a reflexive, pre-learned response (look away, don't watch) rather than something you decide to do after already seeing the flash.** The decontamination procedure, including the pet-specific step, and the simple 24-hour default sheltering rule round out the practical, immediate actions that come right after that first instant.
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
                "source_url": DOD_PDF_URL,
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
