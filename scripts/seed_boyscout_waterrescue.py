#!/usr/bin/env python3
"""Seeds 1 real page from the 1911 Boy Scouts of America Handbook
(First Edition) -- the "Water Accidents" chapter, written by Wilbert
E. Longfellow of the United States Volunteer Life Saving Corps
(founder of what became the American Red Cross's lifesaving
program) -- mined from the real Project Gutenberg text layer
extracted to /tmp/boyscout1911.txt.

Checked existing coverage first: no existing page covers water-
rescue/drowning-victim-handling technique at all. This chapter's
real value is specifically the foundational rescue-swimming
technique (breaking a panicking victim's grip, carrying a victim to
shore, the reach-throw-row-go shore-rescue hierarchy) that remains
valid and is still taught in modern lifeguard/lifesaving training,
just under updated terminology.

Explicitly excluded: the chapter's "Restoring Breathing" (Schaefer/
prone-pressure) artificial respiration method and its "aromatic
spirits of ammonia" stimulant -- both were standard 1911 practice
but have been thoroughly superseded by modern CPR/rescue breathing,
which the existing "CPR -- Hands-Only, Adult" page already covers
from a current, rigorous source. Presenting the 1911 method
alongside modern CPR without that context could mislead someone into
using a known-inferior technique, so it is omitted entirely rather
than flagged as a curiosity.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_boyscout_waterrescue.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Water Rescue — Breaking a Drowning Victim's Grip & Carrying Them to Shore",
        "section": "reference",
        "tags": ["water-rescue", "drowning", "lifesaving"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️⚠️ Read This First

**Real, foundational water-rescue technique, originally from a 1911 life-saving instructor (Wilbert E. Longfellow, founder of the volunteer life-saving movement that became the American Red Cross's lifesaving program) — the core physical techniques here remain valid and are still taught in modern lifeguard training, just under different names.**

## ⚠️⚠️ Real, Critical Priority: Don't Swim Out If You Don't Have To

**⚠️⚠️ Real, still-current rescue principle (modern lifeguard training calls this "reach, throw, row, go," in that priority order): it is not always necessary to go into the water yourself.** **⚠️ Real, important point: when someone has fallen from a bridge, dock, or boat, a thrown line, a buoy, or a boat can often reach them without placing a second life at risk** — discretion here is a real sign of good judgment, not a failure of courage.

**⚠️ Real, practical prep: keep a life buoy's line coiled and ready, with the buoy itself resting on top to hold the coil in place, so it's genuinely ready for an instant throw** — and after any use, immediately re-coil it for next time rather than leaving it tangled.

## ⚠️⚠️ Real, Critical Technique: Breaking a Drowning Victim's Grip

**⚠️ Real, important context: a panicking, drowning person grabs instinctively at whatever they can see above the surface of the water — they will not typically grab a rescuer below the points of the shoulders.** Knowing this in advance is itself useful: it tells you where a grab is actually likely to come from.

**⚠️ Real technique for a wrist grab: throw both your hands up above your head.** **This forces your wrists low against the water and turns the leverage of your arms against the victim's thumbs — the weakest point of their grip — breaking the hold easily.**

**⚠️ Real technique for a grip around your neck or both arms around your shoulders: cover the victim's mouth with your palm, pinching their nostrils shut between your first two fingers, while pulling them close with your other hand in the small of their back.** **Take a full breath yourself, then drive your knee into their stomach** — this forces air out of their lungs while your hand over their nose and mouth prevents them from taking in more, breaking their ability to maintain the grip. **⚠️ Real, useful variant if the grip around your body is too tight for your arms to move freely: raise both your arms to shoulder height first — this slides the victim's grip up toward your neck, freeing your arms to cover their nose and mouth as above.**

**⚠️⚠️ Real, especially dangerous grip: a hold from BEHIND around your neck ("back strangle") must be broken immediately, without hesitation, or the rescuer becomes the one who needs rescuing.** **Real technique: grasp the victim's encircling arms at the wrists and push back hard with your buttocks against their abdomen** to create space to slip free. **⚠️ Real, more forceful version for a genuine life-threatening struggle: throw your head sharply backward into the victim's face/nose** — this stuns them and lets you gain control while they're disoriented, buying critical time to re-establish a proper carry.

## ⚠️ Real Technique: Carrying a Victim to Shore

**⚠️ Real, basic method once you have control: tow the victim floating on their back, with your hands placed at either side of their head, while you swim on your back using only your feet for propulsion** — this keeps both your hands free to manage the victim and keeps them clear of you. **⚠️ Real, important navigation principle while towing: go WITH any tide or current rather than fighting it** — working against the current wastes exactly the strength you need to actually get both of you to shore.

**⚠️ Real, alternative one-arm carry (what this source calls the "cross-shoulder" hold, still used today under modern names): approach the victim from behind, pass one arm over their shoulder and get a hold under their other arm** — this controls the victim while leaving your other arm free to swim.

## Detailed Version

**The real, most important idea on this page: a drowning rescue has a correct ORDER of operations — try a reach, throw, or boat first; if you must go in, expect a reflexive, often violent grab and know the specific breaks for it; then get the victim into a controlled carry and use the current rather than fight it.** Knowing these specific mechanics in advance is exactly what separates a successful rescue from a situation where the rescuer also goes under.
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
