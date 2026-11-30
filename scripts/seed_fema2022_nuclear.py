#!/usr/bin/env python3
"""Seeds 5 real pages from FEMA's "Planning Guidance for Response to
a Nuclear Detonation" (Third Edition, May 2022) -- a current,
official, multi-agency (FEMA/DHS/DOE/HHS/DoD/EPA) document, mined
from the real text layer extracted to /tmp/fema2022nuclear.txt.

This is the single most current, authoritative nuclear-response
source in the Vault -- genuinely updating and refining the extensive
nuclear content already built from older sources (Kearny's 1987
book, the 2002 DoD guide, the LDS manual). Checked existing coverage
throughout: this 2022 doctrine is built around a more realistic
modern threat (a single improvised/terrorist nuclear device in a
city) rather than the large-scale Cold War exchange scenario the
older sources addressed, which is exactly why its real guidance
differs in specifics (a real 12-24 hour initial shelter window,
not Kearny's multi-day/multi-week schedule) while confirming the
same underlying physics (fallout decay, shielding, the time/
distance/shielding framework) already covered.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fema2022_nuclear.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
FEMA2022_PDF_URL = "/files/pdfs/Nuclear & Radiation Survival/Planning-Guidance-for-Response-to-Nuclear-Detonation-May-2022-FEMA.pdf"

PAGES = [
    {
        "title": "Get Inside, Stay Inside, Stay Tuned — The Current Official US Nuclear Response Doctrine",
        "section": "emergency",
        "tags": ["nuclear-detonation", "fema-guidance", "fallout-shelter"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**This is the current (2022), official, multi-agency US doctrine for the first hours after a nuclear detonation — genuinely built around a more realistic modern scenario (a single improvised/terrorist device) than the large-scale Cold War exchange the older nuclear content in this wiki addresses. The underlying physics (fallout decay, shielding) is the same real science already covered — this page gives the current, specific, real timing and action.**

## ⚠️⚠️ The Real, 3-Part Doctrine

**⚠️ Real, official framing: "Get Inside, Stay Inside, Stay Tuned" is the single most important protective action — it mitigates fallout exposure, and applies whether you had tens of minutes of warning or none at all.**

1. **GET INSIDE a basement or the middle of a large, dense building.** **⚠️ Real, important point: it's best to already be in shelter when fallout actually arrives — any shelter is better than being outside for an extended period**, even an imperfect one.
2. **STAY INSIDE for 12-24 hours, unless given additional official guidance.**
3. **STAY TUNED for instructions and updates — AM/FM radio is the most reliable option, with television, cellphone, or internet as viable backups if available.**

**⚠️ Real, important exception: immediate threats to life always take priority** — evacuate immediately if facing fire, building collapse, or a medical emergency, even if that means leaving shelter before the 12-24 hour window ends.

## ⚠️ Real, Specific Numbers Behind the Doctrine

**⚠️ Real, specific initial radius: this "Get Inside" instruction should go out to everyone within 50 miles of a detonation, regardless of whether specific fallout hazard areas have actually been confirmed yet** — real uncertainty about fallout's exact magnitude and direction justifies this wide initial precaution.

**⚠️ Real, striking decay fact: fallout emits over HALF of its total energy within just the FIRST HOUR after deposition** — an even more specific version of the general radioactive decay principle already covered in this wiki's nuclear content, confirming the same real physics from a current, authoritative source.

**⚠️ Real, practical timing detail: in many areas, fallout itself won't actually arrive until an hour or more after the detonation** — meaning there's often real, genuine time to get to shelter before fallout itself becomes a factor, even if the blast/thermal effects were already over in seconds.

## Detailed Version

**The real, most important idea on this page: this is current, official, specifically updated guidance for the actual, more probable modern nuclear threat — a single device, not an all-out exchange — and its shorter, more specific 12-24 hour initial window reflects that real, different scenario rather than contradicting the longer multi-day/multi-week shelter timelines covered elsewhere in this wiki, which were built around the different Cold War scenario those older sources actually addressed.**
""",
    },
    {
        "title": "What Counts as Adequate Shelter — Real 2022 FEMA Standard",
        "section": "reference",
        "tags": ["fallout-shelter", "fema-guidance", "radiation-shielding"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**The current, official, specific definition of "adequate shelter" for nuclear fallout — a real, concrete standard, not a vague "find cover" instruction.**

## ⚠️ The Real Definition

**⚠️ Real, official standard: an "adequate" shelter is heavy enough construction (concrete, brick, or cement) to reduce radiation exposure from fallout by a factor of 10 or more** — and, where there's advance warning before detonation, to also help mitigate blast effects.

## ⚠️ Real Guidance by Location Type

- **Best: underground spaces — basements, subway tunnels, underground parking garages — or the center of large, heavy buildings.** **Real, useful fact: most commercial buildings contain some adequate shelter space.**
- **⚠️ Real, important nuance: smaller single-family homes — particularly wood or steel-frame houses — usually do NOT provide adequate protection above ground, though being inside one is still far better than being outside.** **Thicker-walled masonry buildings and residential basements generally DO provide adequate protection.**
- **⚠️⚠️ Real, absolute rule: cars and other vehicles are never adequate shelter** — they lack the dense shielding material that actually matters.

## ⚠️ Real Shielding Material Categories

**⚠️ Real, good shielding materials: concrete, brick, stone, and earth.** **⚠️ Real, minimal shielding materials: wood, drywall, and thin sheet metal.** **⚠️ Real, genuinely useful trick: many LAYERS of minimal-shielding material can still add up to adequate real protection** — the source specifically gives the example of a central room surrounded by many intervening drywall layers/interior walls. If you're in an ordinary house with no basement, moving to the most interior room, with as many walls as possible between you and the outside, is a real, meaningful improvement over a room with exterior walls.

## ⚠️ Real, Important Clarification: Shelters Don't Need to Be Airtight

**⚠️ Real, critical distinction from the chemical/biological sealing techniques covered elsewhere in this wiki: fallout shielding works through MASS, not an airtight seal.** **Structures do not need to be sealed to protect against fallout radiation** — a building with minor damage can still serve as adequate shelter as long as it's structurally sound and has sufficient shielding mass. **Real, practical dust/smoke guidance: close windows and doors to limit outdoor air coming in, but still maintain enough ventilation for adequate indoor air quality** — this is about comfort and dust, not a radiation-blocking seal.

## ⚠️ Real, Quantified Protection Factor Examples

**⚠️ Real, concrete meaning of "protection factor" (PF): a PF of 10 means a person in that location receives 1/10th the dose of someone standing in the open; a PF of 200 means 1/200th the dose.** Houses with basements, large multi-story buildings, parking garages, and tunnels can generally achieve a PF of 10 or more — single-story wood-frame houses without basements, and vehicles, cannot.

## Detailed Version

**The real, most important idea on this page: "shelter" has a specific, checkable real standard (PF ≥10, achieved through mass — concrete/brick/stone/earth, or many stacked layers of weaker material) rather than being any enclosed space** — and critically, that standard doesn't require sealing the way a chemical or biological hazard would, which is exactly why "close the windows for comfort, but don't worry about a perfect seal" is the real, correct approach specifically for fallout.
""",
    },
    {
        "title": "Moving From a Poor Shelter to a Better One — Real FEMA Timing Math",
        "section": "emergency",
        "tags": ["fallout-shelter", "fema-guidance", "evacuation-timing"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, specific, official guidance for exactly the situation many people will actually face: starting out in a real but imperfect shelter (an ordinary house), with a better one somewhere nearby.**

## ⚠️ The Real Timing Rule

**⚠️ Real, important clarification first: this timing is based on your CURRENT shelter's quality and the travel time to a better one — NOT on taking an actual radiation reading, which most people won't have the equipment to do.**

**⚠️ Real, specific numbers, when an adequate shelter is within about 15 minutes' travel:**
- **If your current shelter has a protection factor of about 2 (a typical ordinary house with no basement): stay no longer than 30 minutes from the time of detonation before moving to the better shelter.**
- **If your current shelter has a protection factor of about 4 (a somewhat better-protected space): you can stay for 1-2 hours before moving.**

**⚠️ Real, important point this rule does NOT depend on: your actual local radiation level** — the calculation is about weighing your current shelter's real protection against the real travel-time cost and radiation exposure of moving, not about waiting for a meter reading you likely won't have.

## Real, Related Visible-Fallout Clue

**⚠️ Real, useful (but limited) visual sign: fallout particles may be visible as fine, sandy material actively falling, or accumulating on CLEAN surfaces.** **⚠️ Real, important limitation: these particles may not be noticeable on rough or dirty surfaces** — so the ABSENCE of visible fallout on a dirty surface is not real proof that an area is actually safe.

## Real, Practical Self-Assessment Questions

**⚠️ Real, useful planning exercise worth doing now, before any actual event: where is the nearest place that would count as genuinely adequate shelter from where you usually are? How long could you comfortably stay in your home or workplace as-is? How long until you'd run out of basic supplies or medication? How would you actually receive further instructions if you had to move?**

## Detailed Version

**The real, most important idea on this page: "should I move to a better shelter" is a real, calculable decision — not a guess — once you know your current shelter's rough protection factor and how far away a genuinely better one is.** Doing the planning exercise above BEFORE any real event (identifying your nearest adequate shelter and the realistic travel time to it) is exactly what turns this real timing rule from an abstract formula into something you could actually act on under pressure.
""",
    },
    {
        "title": "The 5 Nuclear Hazard Zones — Real 2022 FEMA Planning Framework",
        "section": "reference",
        "tags": ["nuclear-detonation", "fema-guidance", "blast-zones"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Real, current, official framework dividing the area around a nuclear detonation into 5 distinct zones — each with different real survival odds and different correct real actions. Distances below are reference figures for a 10 kiloton detonation specifically; actual distances scale with the real yield of a given device.**

## ⚠️ Real Blast Damage Zones (3 Total)

**Severe Damage Zone (SDZ):** **⚠️ Real, specific reference radius: about ½ mile for a 10 kT detonation.** Few or no buildings remain standing; rubble can reach 30+ feet deep near ground zero. **⚠️ Real, sobering fact: those outdoors at the time of detonation in this zone will not survive.** People in robust underground structures (parking garages, subway tunnels) at the moment of detonation may survive the initial blast, but real response here is considered unfeasible until radiation levels drop substantially over the following days.

**Moderate Damage Zone (MDZ):** **⚠️ Real, specific reference radius: about 1 mile for a 10 kT detonation.** Substantial damage to most structures; reinforced buildings may remain standing while wood-frame houses are largely destroyed. **⚠️ Real, important and hopeful fact: many casualties in the MDZ survive and benefit the most from urgent medical care**, compared to survivors in other zones — this is real, important triage information.

**Light Damage Zone (LDZ):** **⚠️ Real, specific reference radius: about 3 miles for a 10 kT detonation.** Nearly all windows break (even ones facing away from the blast), causing real injuries from flying glass — most injuries here are not life-threatening, and self-care or outpatient care is often adequate. **⚠️ Real, useful timing fact: fallout will likely take 10 minutes or more to arrive in this zone**, giving real time to get to shelter first.

## ⚠️ Real Radiation Zones (2 Total, Overlapping the Blast Zones)

**Dangerous Radiation Zone (DRZ):** **⚠️ Real, specific threshold: outdoor exposure rates above 10 R/hr** — high enough to cause real radiation injury or death with extended exposure. **This zone reaches its maximum size within the first few hours, then shrinks rapidly as fallout decays.**

**Hot Zone (HZ):** **⚠️ Real, specific range: 0.01-10 R/hr** — not an immediate danger, but high enough to warrant real protective measures against long-term health risk (including cancer). **⚠️ Real, striking scale: this zone can extend hundreds of miles in some directions, reaching its maximum size after about a day before shrinking.** **⚠️ Real, important caution: weather can create irregular "hot spot" patches of this zone far outside the main predicted fallout area** — don't assume distance alone makes a location safe.

## Detailed Version

**The real, most important idea on this page: "how far from the detonation" and "how radioactive" are 2 real, separate questions with 2 separate real zone systems, and they don't perfectly overlap** — the LDZ (a blast zone, ~3 miles) and the HZ (a radiation zone, potentially hundreds of miles) can both apply to the exact same physical location at once. Knowing which zone you're actually in, for each of the 2 real hazard types, is what determines the genuinely correct real response, rather than treating "far from the blast" as automatically meaning "radiation-safe."
""",
    },
    {
        "title": "Simple Fallout Decontamination — Real 2022 FEMA Guidance",
        "section": "emergency",
        "tags": ["nuclear-fallout", "decontamination", "fema-guidance"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, current, official guidance confirming that basic fallout decontamination is simpler than it might seem — a genuinely reassuring complement to the more elaborate decontamination procedures already covered in this wiki's nuclear content.**

## ⚠️ The Real, Simple Version

**⚠️ Real, official, reassuring fact: most fallout contamination on a person can be eliminated by a change of clothes and footwear, plus brushing off or wiping any exposed skin.** This doesn't replace a more thorough real decontamination procedure when time and resources allow for one, but it's the genuine, real baseline that matters most, and it's achievable almost anywhere.

## ⚠️ Real Risk Hierarchy Worth Knowing

**⚠️ Real, important fact: external exposure (fallout particles on your skin, clothes, and surroundings) dominates total real radiation dose — inhaling or ingesting radioactive particles is a real but secondary concern by comparison.** This is exactly why the simple "change clothes, brush off skin" approach addresses the real majority of the risk, even without an elaborate full-body wash.

## ⚠️ Real Evacuation Direction Principle

**⚠️ Real, important and easily-overlooked point: when evacuating, move away from BOTH the detonation location AND the areas of highest fallout concentration** — these are not always the same direction. Fallout drifts downwind, so the real safest evacuation path may need to angle away from the blast site in a direction that also avoids the actual fallout plume, not simply radiate straight outward from ground zero.

## Detailed Version

**The real, most important idea on this page: effective fallout decontamination doesn't require elaborate equipment to meaningfully reduce real risk — the single highest-value action (removing contaminated clothing and dealing with exposed skin) addresses the dominant real exposure pathway (external contact) on its own.** More thorough procedures add real additional protection when circumstances allow, but this simple version is genuinely effective and achievable by nearly anyone, in nearly any situation.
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
                "source_url": FEMA2022_PDF_URL,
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
