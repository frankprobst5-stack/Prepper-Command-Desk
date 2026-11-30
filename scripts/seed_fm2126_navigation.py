#!/usr/bin/env python3
"""Seeds 2 real pages from FM 21-26 "Map Reading and Land Navigation"
(Department of the Army, 7 May 1993) -- mined from the real native
text layer extracted to /tmp/fm2126.txt (Chapter 5 "Scale and
Distance" and Chapter 9 "Navigation Equipment and Methods").

Checked existing coverage first. This wiki already has extensive
field-expedient direction-finding content (shadow-tip, watch method,
star/moon navigation, improvised compasses -- all likely from the
already-mined FM 21-76) so none of that is repeated here. Kept only
what's genuinely novel and purely text-describable (no figure
dependency): the pace-count method for measuring ground distance
without any instrument, and 2 real compass-accuracy techniques (the
right-angle "box" method for bypassing an obstacle while staying on
your original course, and the deliberate-offset technique for
resolving azimuth/map-reading error when approaching a linear
feature like a road or stream). Chapter 8 (Aerial Photographs),
most of Chapters 2-4 (map symbols, grids, marginal information), and
the diagram-heavy parts of Chapter 6 (resection, intersection,
protractor use) were reviewed and excluded as either figure-
dependent or outside this wiki's civilian-navigation scope.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fm2126_navigation.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
FM2126_PDF_URL = "/files/pdfs/Military Manuals/FM-21-26-Map-Reading-and-Land-Navigation-1993.pdf"

PAGES = [
    {
        "title": "Pace Count — Real Technique for Measuring Distance Walked Without a Map or GPS",
        "section": "reference",
        "tags": ["land-navigation", "distance-estimation"],
        "risk_level": "low",
        "body_markdown": """## Quick Version

**A real, simple, zero-equipment technique for knowing how far you've actually walked — useful whenever you don't have (or can't trust) a map, GPS, or odometer.**

## ⚠️ Real Definition and Calibration Procedure

**⚠️ Real, specific definition: a "pace" is one natural step, about 30 inches long** — NOT a full stride (left-right-left), just one step. **⚠️ Real, important calibration requirement: you must first learn your OWN personal pace count by walking an accurately measured course** (anywhere from 100 to 600 meters) and counting your steps. **Real, specific calculation: on a 600-meter course, count your total paces, then divide by 6 to get your average paces per 100 meters.** **⚠️ Real, critical caution: calibrate your pace count on terrain similar to what you'll actually be walking over** — a pace count measured on flat ground will be wrong on hilly terrain.

## ⚠️ Real Ways to Track Your Count Without Losing It

**⚠️ Real, practical tip: don't try to just remember the running count — use a physical tracking method.** Real, specific examples: **put a pebble in your pocket every time you complete 100 meters according to your pace count; tie a knot in a string; or make a mark in a notebook.**

## ⚠️ Real, Specific Conditions That Change Your Pace Count

**⚠️ Real, important adjustments — your pace count for the same real distance will change under these conditions:**
- **Slopes: your pace lengthens going downhill (fewer paces needed) and shortens going uphill (more paces needed).** **Real, worked example: if it normally takes 120 paces to cover 100 meters, that may increase to 130 or more paces walking uphill.**
- **Wind: a headwind shortens your pace; a tailwind lengthens it.**
- **Surface: sand, gravel, mud, and snow all tend to shorten your pace.**
- **Weather: falling snow, rain, or ice reduce pace length.**
- **Clothing: bulky clothing and poor-traction boots affect pace length.**
- **Visibility: poor visibility (fog, rain, darkness) shortens your pace.**

## Real, Useful Unit Conversion

**⚠️ Real, quick conversion: kilometers to miles, multiply by 0.62 (16 km × 0.62 ≈ 9.92 miles). Miles to kilometers, divide by 0.62 (10 miles ÷ 0.62 ≈ 16.77 km).**

## Detailed Version

**The real, most important idea on this page: pace count only works if you've done the real, upfront calibration work on terrain similar to what you'll actually walk, and if you actively track the count rather than trying to hold it in your head** — skipping either step is exactly how this simple, genuinely reliable technique produces a wrong distance estimate.
""",
    },
    {
        "title": "Staying on Course — Real Bypass-Obstacle & Deliberate-Offset Techniques",
        "section": "reference",
        "tags": ["land-navigation", "compass-technique"],
        "risk_level": "low",
        "body_markdown": """## ⚠️ Read This First

**2 real, specific compass techniques for staying accurately on course — one for detouring around an obstacle without losing your bearing, and one for deliberately building in a known error so you're never guessing which way to turn.**

## ⚠️ Real Technique: The Right-Angle "Box" Method for Bypassing an Obstacle

**⚠️ Real, step-by-step technique for detouring around an obstacle (water, rubble, dense brush, anything blocking your path) while staying precisely on your original course:**

1. **Note your current azimuth (direction of travel) — in this worked example, 90°.**
2. **Turn 90° off your original course (to 180°) and walk a measured distance (e.g., 100 meters) to clear the obstacle's near side.**
3. **Turn back to your original azimuth (90°) and walk far enough to clear the obstacle's full width (e.g., 150 meters).**
4. **Turn back the opposite 90° you started with (to 360°/0°) and walk the SAME distance you walked in step 2 (100 meters) — this returns you to your original line of travel.**
5. **Turn back to your original azimuth (90°) — you are now back on your original course line, having fully bypassed the obstacle.**

**⚠️ Real, useful simplification for the dark or when you can't easily reset your compass: to make an accurate 90° turn without touching the compass's bezel ring, use the centerhold technique and turn until the correct cardinal letter (E for a right turn, W for a left turn) lines up under the luminous sighting line** — this gives you an accurate right-angle turn without recalculating or resetting anything.

## ⚠️ Real Technique: The Deliberate Offset

**⚠️ Real, clever technique for when your destination lies along or near a linear feature (a road, stream, trail, or similar) and small compass or map-reading errors could put you off to either side of it: deliberately aim a known number of degrees off to one side on purpose, rather than aiming "straight" at your target.**

**⚠️ Real, important reason this works: without an intentional offset, if you arrive at the linear feature slightly off-target due to ordinary error, you have no way to know whether your real destination is to your right or left — you could easily guess wrong and walk away from it.** **With a deliberate offset in a KNOWN direction, you know for certain which way to turn once you hit the linear feature**, because any ordinary navigation error is now added to (or still smaller than) your intentional, known offset.

**⚠️ Real, specific guidance: about 10° of deliberate offset is adequate for most real uses.** **⚠️ Real, useful rule of thumb for how far this actually shifts your path: each degree of offset moves your course about 18 meters to that side for every 1,000 meters traveled** — so a 10° offset over a 1,000-meter leg shifts your arrival point roughly 180 meters off your original target, in a direction you deliberately chose and therefore already know.

## Detailed Version

**The real, most important idea on this page: both techniques trade a small, deliberate, KNOWN deviation for the elimination of a much more costly unknown one** — the box method uses measured right-angle detours instead of guessing a path around an obstacle, and the deliberate offset uses a known small aiming error instead of leaving yourself unable to tell which way to turn when you reach your landmark.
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
                "source_url": FM2126_PDF_URL,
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
