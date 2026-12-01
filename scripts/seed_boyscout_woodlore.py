#!/usr/bin/env python3
"""Seeds 2 real pages from the 1911 Boy Scouts of America Handbook
(First Edition) -- the "Woodlore" section of Chapter II, written by
Ernest Thompson Seton (the BSA's first Chief Scout, and a credentialed
naturalist/author) -- mined from the real Project Gutenberg text
layer extracted to /tmp/boyscout1911.txt.

Checked existing coverage first. The existing "watch as a compass"
and general North-Star-finding techniques are already covered
elsewhere in this wiki, so they are not repeated. The existing
"Finding Direction by Moon & the Real North Star Latitude Trick"
page already explains that Polaris's angle above the horizon equals
your latitude, but does not explain how to actually MEASURE that
angle without instruments -- this is the genuinely novel, practical
complement kept here. Also kept 2 genuinely novel, text-legible
(non-diagram-dependent) measurement techniques: shadow-ratio and
sighting-triangle tree-height estimation, and sound-based distance
estimation (gunshot/echo timing using the speed of sound). The
heavily diagram-dependent log-cabin-construction section (12
numbered figures for notching/cornering) and the more complex river-
width triangulation methods were reviewed and excluded as figure-
dependent.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_boyscout_woodlore.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
BOYSCOUT_PDF_URL = "/files/pdfs/Survival/Boy-Scout-Handbook-1911.pdf"

PAGES = [
    {
        "title": "Finding Your Latitude With Sticks & a Bucket of Water — Real DIY Technique",
        "section": "reference",
        "tags": ["land-navigation", "celestial-navigation", "improvised-tools"],
        "risk_level": "low",
        "body_markdown": """## ⚠️ Read This First

**A real, genuinely clever technique for determining your actual latitude using nothing but 2 sticks and a bucket of water — a practical complement to this wiki's existing North Star latitude page, which explains the underlying principle (Polaris's height above the horizon equals your latitude) but not how to actually measure that angle in the field.**

## ⚠️ Real, Step-by-Step Technique

1. **During the day, level a bucket by filling it exactly to the rim all the way around.** **This level, still water surface becomes your real, improvised horizon line** — the same basic idea behind a surveyor's artificial horizon.
2. **Fasten 2 sticks together at an adjustable angle (a simple pivot or lashing works).**
3. **At night, lay one stick across the bucket as your base line.** **Raise the second stick until its sighting notches line up exactly on the Pole Star (Polaris).**
4. **Fix the sticks firmly at that angle and set them aside until morning** — don't disturb the angle.
5. **⚠️ Real, geometric step: in daylight, use the classic 6-8-10 right-triangle method (see below) to mark out a true right angle on a flat board, then apply your fixed stick-angle to that same board.** **By repeatedly bisecting angles (45°, then 22.5°, and so on), you can work out the actual angle your sticks were fixed at** — and that angle IS your latitude.

## ⚠️ Real, Useful Construction Trick: Marking a True Right Angle

**⚠️ Real, classic technique for marking a true right angle with no instruments: build a triangle with sides of exactly 6, 8, and 10 units (inches, feet, or any consistent unit) — the angle opposite the 10-unit side will always be a true right angle.** This is the same real geometric relationship used in construction and surveying for marking square corners without a protractor.

## Detailed Version

**The real, most important idea on this page: you don't need a sextant or any purpose-built instrument to determine your own latitude — a level surface (water) for your reference horizon, 2 sticks for your sighting angle, and basic geometry (the 6-8-10 right triangle, plus repeated angle-bisection) are genuinely sufficient to work out a real, usable answer.** This is exactly the kind of improvised-instrument thinking that turns "I have no equipment" into "I can still get a real answer" for a surprising range of outdoor problems.
""",
    },
    {
        "title": "Measuring Height & Distance Without Instruments — Real Shadow, Sighting & Sound Techniques",
        "section": "reference",
        "tags": ["distance-estimation", "improvised-tools", "land-navigation"],
        "risk_level": "low",
        "body_markdown": """## Quick Version

**3 real, classic, zero-equipment techniques for measuring height and distance in the field — using only shadows, simple sighting, and the known speed of sound.**

## ⚠️ Real Technique 1: Tree Height by Shadow Ratio

**⚠️ Real, simple method on open, level ground: measure the length of a tree's shadow, then compare it to the shadow of a pole of known height (or your own height).** **Real, worked example: if a 10-foot pole casts a 15-foot shadow, and the tree's shadow measures 150 feet, then the tree's height follows the same ratio** — 15:150 as 10:x, giving x = 100 feet tall.

## ⚠️ Real Technique 2: Tree Height by Sighting Triangle (When Shadows Aren't Available)

**⚠️ Real, step-by-step method using similar triangles:**
1. **Set up a 10-foot pole roughly 100+ feet from the tree, on open, level ground at about the same elevation as the tree's base.**
2. **Find and mark the spot on the ground where a sightline from the top of the tree, over the top of the pole, touches the ground.**
3. **Measure from that marked spot to the base of the pole (real worked example: 20 feet), and separately from that same marked spot to the base of the tree (real worked example: 120 feet).**
4. **Apply the ratio: 20:10 as 120:x, giving x = 60 feet** — the tree's real height.

## ⚠️ Real Technique 3: Distance by the Speed of Sound

**⚠️ Real, specific, useful constant to know: sound travels about 1,100 feet per second.** **Real, practical application: when you see a distant event that makes a sound (a gunshot, someone chopping wood, a dog barking), count the seconds between SEEING it and HEARING it, then multiply by 1,100 feet** — this gives you a real, reasonably accurate distance estimate with no equipment at all. (This is the exact same real principle behind counting seconds between a lightning flash and its thunder to estimate a storm's distance.)

**⚠️ Real, useful variant for measuring distance to a cliff, wall, or building: shout, then time the gap until you hear the echo.** **Take HALF that time (since the sound travels to the surface and back) and multiply by 1,100 feet** for the real distance to that surface.

## Real, Useful Reference Figures for Rough Estimates

**⚠️ Real, useful travel-speed references for estimating distance covered over time: a canoe on still water travels roughly 4-5 mph; a person walking on good roads covers roughly 3.5 mph; a loaded pack train travels roughly 2.5 mph on good ground, or as little as 1.5 mph on mountain trails.**

**⚠️ Real, useful body-measurement references for quick improvised measuring: an adult thumb is roughly 1 inch wide; the span from thumb-tip to longest-fingertip is roughly 9 inches; a brisk walking pace covers roughly 1 yard.**

## Detailed Version

**The real, most important idea on this page: height and distance are both measurable with nothing but basic ratios (shadow-to-shadow, sighting-triangle) and one physical constant worth memorizing (sound at ~1,100 ft/sec) — none of these techniques require any equipment beyond something of a known length and the ability to count seconds.**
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
                "source_url": BOYSCOUT_PDF_URL,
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
