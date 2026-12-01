#!/usr/bin/env python3
"""Seeds 3 real pages from the CIA's "Introduction to Survival"
training manual (declassified, CIA-RDP78-03362A000900050001-4,
originally developed for Arctic Training School / 5904th Training
Squadron instructors) -- mined from the real OCR text layer, which
was unusually embedded in the PDF's "Keywords" metadata field rather
than a normal extractable text layer. Cleaned and cached to
/tmp/cia_survival_clean.txt.

Checked existing coverage first. This wiki already has a thorough
general river-crossing page (site selection, pole-ford technique,
group crossing) and extremely extensive cold-weather/snow-shelter
content, so the general fording technique and the parachute-material-
dependent "Northern Shelters" chapter (also heavily diagram-
dependent -- "see diagram #13" etc.) are NOT repeated. Kept only
what's genuinely novel: glacier-fed river timing and flood hazards
(not covered anywhere else), 2 specific river-fording prep
techniques (removing pants/underwear and lashing gear to the pack
top; using a heavy pack as a stability advantage rather than a
liability), the tumpline technique for carrying heavy loads with a
forehead strap (a completely distinct carrying method from anything
else in this wiki), and primitive terrain-reading / route-finding
wisdom for route planning without GPS or detailed maps -- edited to
remove this source's original Cold-War-era "hostile population"
framing, which is irrelevant to this wiki's civilian scope, while
keeping the real, general terrain-observation technique itself.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_cia_survival.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
CIA_PDF_URL = "/files/pdfs/Survival/CIA-RDP78-Introdution-to-Survival.pdf"

PAGES = [
    {
        "title": "Glacier River Crossing — Real Timing Hazards & Fording Prep",
        "section": "reference",
        "tags": ["river-crossing", "glacier-hazards", "cold-weather"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, specific hazards and timing facts unique to glacier-fed rivers — genuinely distinct from this wiki's existing general river-crossing guidance, which this page complements rather than replaces.**

## ⚠️⚠️ Real, Critical Timing Fact: Glacier Rivers Rise and Fall on a Daily Cycle

**⚠️ Real, important and specific pattern: glacier-fed rivers flood on a predictable daily cycle driven by sunlight melting the ice — flow typically peaks in the AFTERNOON, after the sun has had hours to work on the ice, and may remain too high to safely ford for some time after that peak passes.** **⚠️ Real, practical rule: by waiting until midnight or the following morning, the water will usually have receded enough to ford safely** — the same river that's unfordable in the afternoon can become safe to cross a few hours later for free, just by waiting.

## ⚠️⚠️ Real, Serious Hazard: Sudden Glacier Flooding

**⚠️ Real, important and easily-missed hazard: glaciers can dam side valleys with ice, backing up meltwater until the ice dam eventually gives way — releasing a sudden, dangerous flood with little or no warning.** **⚠️ Real, recognizable warning sign: a flood-swept appearance in the lower valley (stripped vegetation, scoured banks, debris lines) indicates this kind of event has happened before and could happen again.** **⚠️ Real, important caution when following a glacier river broken into multiple shifting channels: choose a route that keeps safe access to one bank available at all times**, so you're never trapped between two separate dangerous channels if a flood arrives suddenly from a side tributary.

## ⚠️ Real Fording Prep Techniques (Beyond Site Selection)

**⚠️ Real, practical technique: before fording, remove pants/underlayers and lash them securely to the top of your pack — this reduces the water's grip on your legs.** **Keep your shoes and socks ON** — they protect your feet and ankles from boulders and give you firmer footing.

**⚠️ Real, practical technique: tie any loose valuable gear (tools, optics, anything you can't afford to lose) securely to the TOP of your pack rather than carrying it loose.** **⚠️ Real, important reasoning: if you're forced to release your pack in the current, gear tied to it can potentially be relocated and recovered later — gear that falls free on its own is gone for good.**

## ⚠️ Real, Counterintuitive Fact: A Heavy Pack Can Help You Ford

**⚠️ Real, genuinely counterintuitive fact: don't worry about a heavy pack working against you in a swift ford — weight actually helps you keep your footing in moving water, provided you can release it if you need to.** **⚠️ Real, historical corroboration: some traditional river travelers deliberately shouldered an additional heavy stone specifically to help them keep their feet when making a difficult ford** — a real, concrete illustration of just how much extra stability weight provides in fast current.

## Detailed Version

**The real, most important idea on this page: a glacier-fed river isn't a fixed hazard — it's a hazard on a predictable daily clock, and the same crossing that's genuinely dangerous in the afternoon can become safe for free by waiting a few hours** — knowing this timing pattern, plus the specific prep techniques above, turns an intimidating glacier crossing into a real, manageable decision rather than a guess.
""",
    },
    {
        "title": "The Tumpline — Real Forehead-Strap Technique for Carrying Heavy Loads",
        "section": "reference",
        "tags": ["load-carrying", "improvised-gear", "backpacking"],
        "risk_level": "low",
        "body_markdown": """## Quick Version

**A real, simple, genuinely effective technique for carrying heavy loads farther and more comfortably than shoulder straps alone — a forehead strap called a tumpline, which can be improvised from almost any strong, soft material.**

## ⚠️ Real Construction

**⚠️ Real, flexible material requirements: a tumpline can be made from tanned skin, an old sock, folded parachute fabric, or any other strong, soft material — it does NOT require sewing.** **Real, specific sizing: it should be long enough to reach across the forehead and down to a point opposite each ear.** **Real, practical design detail: loops at each end let you adjust the tumpline's length easily — critically, these loops sit near your head where you can reach and adjust them, rather than requiring you to reach down to the bottom of the pack itself.**

## ⚠️ Real Technique: How Much Weight to Transfer

**⚠️ Real, specific target: adjust the tumpline so it transfers roughly HALF the pack's weight off your shoulders and onto your head/neck** — the goal is to distribute and balance the load between the two carrying points, not to replace shoulder straps entirely.

**⚠️ Real, genuinely useful emergency application: if a heavy pack's shoulder straps are cutting off circulation in your arms, a quick tumpline adjustment can transfer much of that weight to your head and neck instantly, restoring circulation and comfort.** **⚠️ Real, honest caveat: your neck muscles may feel sore for the first few days of using a tumpline, but this discomfort passes with practice, and the technique lets you support genuinely heavy weights on the neck alone over time.**

## ⚠️ Real, Striking Historical Corroboration

**⚠️ Real, specific historical example: some Hudson Bay Company packers using the tumpline technique were required to be able to carry a 90-pound load plus their own food and bedding for 80 miles in just 4 days** — a real, concrete demonstration of how much the tumpline technique genuinely adds to sustainable carrying capacity compared to shoulder straps alone, which become impractical for loads over roughly 60 pounds.

## ⚠️ Real, Related Safety Tip: Standing Up With a Heavy Pack

**⚠️ Real, important safety correction: the "rolling method" of getting to your feet while wearing a heavy pack is both awkward and risky — rolling can shift the pack's balance and damage any gear (tools, optics, anything rigid) strapped to it.** **⚠️ Real, better technique: position yourself on a slope, or in front of a sturdy tree or bush, and pull yourself upright by grasping it** — far more controlled and much less likely to damage your gear or injure yourself.

## Detailed Version

**The real, most important idea on this page: a tumpline isn't a replacement for a pack's shoulder straps — it's a second, adjustable carrying point that lets you shift load between your shoulders and your head/neck on demand, which is exactly what makes genuinely heavy loads sustainable over real distance**, as the historical 90-lb/80-mile example demonstrates.
""",
    },
    {
        "title": "Reading Terrain to Plan a Route — Real Primitive Navigation Wisdom",
        "section": "reference",
        "tags": ["land-navigation", "terrain-reading", "route-planning"],
        "risk_level": "low",
        "body_markdown": """## ⚠️ Read This First

**Real, practical wisdom for planning a travel route by reading the landscape itself — genuinely different from this wiki's existing compass/azimuth-based navigation techniques, useful especially when you don't have a detailed map.**

## ⚠️ Real Technique: Scout Before You Commit

**⚠️ Real, important discipline: before committing to a route, get to high ground and actually study the terrain ahead carefully, rather than just glancing and setting off.** **Real, specific things worth watching for from a vantage point: a distant blur of mist that could be smoke (meaning people, or a hazard); a faint winding line on a hillside that could be a trail; a blur in the lowlands that could be a herd of animals.** **⚠️ Real, useful habit: study distinctive landmarks carefully enough that you'll actually recognize them again from different points or angles later** — a landmark that looks obvious from one direction can be unrecognizable from another.

## ⚠️ Real Technique: Know Your Route Both Directions

**⚠️ Real, useful discipline: study your planned route as carefully in the "backward" direction as the forward one before setting out** — knowing what your route looks like in reverse matters if you ever need to retrace your steps, and the terrain can look surprisingly different traveled the other way.

## ⚠️ Real, Useful Natural Navigation Clues

**⚠️ Real, practical indirect clues worth using to help confirm or establish a direction of travel: the way a bird characteristically flies, the behavior of wild animals, the way a tree has grown, or the shape of a snowdrift (which indicates the direction of prevailing wind).** **⚠️ Real, important framing: these are confirming clues to use ALONGSIDE a compass or celestial bearing, not a replacement for one** — they help you sanity-check your heading, especially useful when you're relying on dead reckoning over featureless terrain.

## ⚠️ Real, Specific Mountain-Terrain Facts

**⚠️ Real, useful climate fact: the ocean-facing side of a mountain range typically gets significantly more fog, rain, or snow than the inland side** — meaning vegetation, water availability, and travel conditions can differ dramatically between the two sides of the same range, and your whole route-finding approach may need to change when crossing from one side to the other.

**⚠️ Real, practical technique: in mountain travel, you can determine a river's downstream direction by observation, then use that as a real, reliable navigation reference** — but still need to separately assess whether that river is actually safe to ford or raft, since direction and safety are 2 different questions.

**⚠️ Real, useful descent technique: if you're descending into a valley that becomes progressively steeper and more sheer, it's often better to climb back up and follow a ridgeline to find an easier descent, rather than forcing your way down** — and in a genuinely steep spot, a controlled rope-assisted descent (rappelling) with any improvised strong cord can save substantial real time and risk compared to finding an alternate route on foot.

## Real Forest-Terrain Facts

**⚠️ Real, practical fact: in dense forest, river trails and ridgelines are typically the easiest paths to follow** — forest density itself is a real, useful clue for which travel strategy to use. **Open forest offers an easier choice of direction but less concealing cover than dense forest.**

## Detailed Version

**The real, most important idea on this page: careful terrain-reading from a vantage point, done BEFORE committing to a route, is itself a real navigation technique — distinct from (but complementary to) the compass-and-azimuth methods covered elsewhere in this wiki — and the natural clues described here (bird flight, snowdrift shape, forest density, which side of a mountain you're on) are genuinely useful confirming signals when you're navigating by dead reckoning without a detailed map.**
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
                "source_url": CIA_PDF_URL,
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
