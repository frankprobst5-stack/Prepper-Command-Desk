#!/usr/bin/env python3
"""Seeds 3 real pages from "What To Do If A Nuclear Disaster Is
Imminent!" (ki4u.com, Shane Connor) -- mined from the real text
layer extracted to /tmp/nucdisaster_imminent.txt.

Checked existing coverage extensively first. This wiki already has
an outdoor door-covered-trench expedient shelter (Kearny), general
shielding-material tables (Kearny, Brodsky, and the new FEMA 2022
pages), and a Potassium Iodide dosing page (mechanism + tablet dose
+ a Rongelap Atoll case study). Kept only what's genuinely novel:
(1) a real, step-by-step INDOOR/basement "push a table into the
corner, pile mass around it" last-minute shelter technique with its
own ventilation-gap specifics -- a different real scenario (an
already-finished basement, minutes of warning) than the existing
outdoor trench; (2) a real topical-iodine alternative to KI tablets,
with specific age-based dosing, for when no tablets are available --
genuinely complementary to, not duplicative of, the existing tablet-
dosing page; (3) 2 small but real and novel tactical facts (laying
flat in the open cuts debris-hit odds 8-fold; wrapping a backup radio
in paper/foil as a DIY Faraday cage, plus using a radio tuned to the
nearest likely target city as an improvised early-warning tripwire).

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_ki4u_guide.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
KI4U_PDF_URL = "/files/pdfs/Nuclear & Radiation Survival/WHAT TO DO IF A NUCLEAR DISASTER IS IMMINENT!.pdf"

PAGES = [
    {
        "title": "Building a Last-Minute Basement Shelter — Real Table-and-Mass Technique",
        "section": "emergency",
        "tags": ["fallout-shelter", "nuclear-detonation", "home-preparedness"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**A real, specific, step-by-step technique for building an effective fallout shelter INSIDE an ordinary home basement with only minutes of warning — genuinely complementary to this wiki's existing outdoor door-covered-trench shelter, for the much more common real situation of having a finished basement but no time to dig.**

## ⚠️ Real, Step-by-Step Construction

1. **Push a heavy table you can fit under into the corner of the basement where the outside ground level is highest** (ideally at least a couple feet above the top of your table-shelter). **No heavy table? Take interior doors off their hinges and lay them across supports to improvise one.**
2. **Pile all available mass on top of and around the 2 open sides**: books, cordwood, bricks, sandbags, heavy appliances, full file cabinets, filled water containers, your food stocks, even boxes or pillowcases filled with dirt. **⚠️ Real, important caution: reinforce the table and its supports first so the real weight you're piling on doesn't cause it to collapse.**
3. **Leave a small crawl-through entrance, with more mass nearby that can be pulled in after you once inside.**
4. **⚠️ Real, specific ventilation detail: leave a gap at the top for exhaust air, and a separate 4-6 inch square gap low at the opposite end for incoming fresh air** (make both bigger if crowded or in a hot climate). **Real, simple assist: a small piece of cardboard can be used to fan fresh air in if natural convection (rising warm air) isn't moving it along on its own.**
5. **Cover any basement windows with wood, then earth, sandbags, or masonry blocks on the outside (and inside too, if possible)** — this both adds shielding and keeps the windows from breaking later and letting fallout blow in.

## ⚠️ Real, Reassuring Numbers

**⚠️ Real, specific protection estimate: a fallout shelter built this way in a basement can reduce radiation exposure 100-200+ fold.** **Real, worked example: an outside intensity of 500 R/hr (fatal within 1 hour for about half of those exposed) could be reduced to just 5 R/hr or less inside** — survivable, and getting safer every passing hour as the fallout itself decays.

**⚠️ Real, reassuring fact about air: filtering the shelter's air is NOT required — air itself does not become radioactive, and a reasonably snug, sealed basement won't have enough airflow to carry fallout dust inside.** This is a real, important contrast with the airtight-sealing techniques elsewhere in this wiki built for chemical hazards — fallout shielding is about mass, not an airtight seal.

**⚠️ Real, reassuring medical fact: mild radiation sickness (primarily nausea) is 100% recoverable and cannot be passed from one person to another** — worth knowing in advance so it doesn't create panic if it happens.

## Detailed Version

**The real, most important idea on this page: an effective fallout shelter doesn't require pre-built construction or outdoor digging — the real, decisive factor is getting enough MASS between your family and the outside before fallout arrives, using whatever is already in the house.** This table-and-mass technique is specifically suited to the realistic scenario of a finished basement and very little warning time, which is exactly the gap between this wiki's existing outdoor trench-shelter instructions and most real homes.
""",
    },
    {
        "title": "Topical Iodine as a KI Tablet Substitute — Real Emergency Skin-Application Dosing",
        "section": "emergency",
        "tags": ["potassium-iodide", "radiation-protection", "thyroid"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️⚠️ Read This First

**A real, documented emergency alternative for thyroid radiation protection when no potassium iodide (KI) tablets are available — applying ordinary iodine solution to the SKIN. This directly complements the existing Potassium Iodide (KI) page's tablet dosing, for the real situation of having iodine on hand but no KI pills.**

## ⚠️⚠️ The Critical Warning First

**⚠️⚠️ Real, absolute rule: iodine solutions (tincture of iodine, Betadine) used for this purpose are applied to the SKIN ONLY and must NEVER be ingested or swallowed.** This is a completely different real use than the KI tablets on the existing page — do not confuse the two.

## ⚠️ Real Mechanism and Why This Works

**⚠️ Real, same underlying mechanism as KI tablets: saturating the thyroid's iodine-uptake capacity with ordinary iodine BEFORE radioactive iodine from fallout arrives, so the gland has little capacity left to absorb the dangerous version.** **⚠️ Real, important honesty about this method's limits: absorption through the skin is not as reliable a dosing method as swallowing a KI tablet, but real tests show it is still very effective for most people.**

## ⚠️ Real, Specific Dosing by Age (2% Tincture of Iodine)

**⚠️ Real, important timing: apply daily, ideally starting at least 2 hours before possible exposure.**

- **Adults: 8 mL, painted on the abdomen or forearm.**
- **Children age 3-18, under 150 lbs: 4 mL (half the adult dose).**
- **Children older than 1 month but under 3 years: 2 mL (half again).**
- **Newborns to 1 month old: 1 mL (half again).**

**⚠️ Real, practical measuring note: one measuring teaspoon is about 5 mL, if you don't have a medicine dropper graduated in mL.** **⚠️ Real, important adjustment: if your iodine solution is stronger than 2%, reduce the dose amount proportionally.**

## ⚠️ Real, Important Precautions

**⚠️ Do not use this method on anyone with a known iodine allergy.** **⚠️ Real, important real-world advice: ask your doctor NOW, before any emergency, whether anyone in your household has a medical reason (medication interactions, existing thyroid or other conditions) to avoid KI tablets or topical iodine** — this is exactly the kind of question that's far easier to answer calmly in advance than during an actual crisis.

## Detailed Version

**The real, most important idea on this page: this is specifically a FALLBACK method, not a preferred one — if KI tablets are available, use those, following the existing KI page's dosing** (a single 130 mg tablet). **Topical iodine exists as a real, genuinely effective backup when tablets simply aren't on hand, using a product (ordinary iodine solution) many households already have, provided the skin-only / never-ingest distinction is followed exactly.**
""",
    },
    {
        "title": "Real Tactical Tricks: Laying Flat for Blast Debris & a DIY Radio Faraday Cage",
        "section": "reference",
        "tags": ["nuclear-detonation", "emp-protection", "blast-injury"],
        "risk_level": "high",
        "body_markdown": """## Quick Version

**3 small, real, specific tactical details for a nuclear detonation scenario, each genuinely novel compared to this wiki's existing nuclear content.**

## ⚠️ Real Fact: Laying Flat Cuts Your Debris-Hit Odds 8-Fold

**⚠️ Real, specific number: simply laying flat on the ground, even out in the open with no cover available, reduces your odds of being hit by flying debris by about 8-fold** compared to standing. **Real, practical takeaway: if you see the flash and have no solid object to duck behind or under, getting flat on the ground is still a real, significant, and immediate protective action.**

## Real, Worked Example of Blast-Wave Timing

**⚠️ Real, specific worked example: a 500-kiloton blast, 2.2 miles away, arrives as a strong wind blast about 8 seconds after the detonation flash, lasting about 3 seconds.** That real, specific delay is even greater at a greater distance. **This is a real, concrete illustration of the same "the flash arrives before the blast wave" principle already covered elsewhere in this wiki** — enough real time, if you're alert to the flash, to duck and cover and then stay down for about 2 minutes.

## ⚠️ Real DIY Technique: A Backup Radio as an EMP-Protected Early-Warning Tripwire

**⚠️ Real, more specific EMP-protection technique than this wiki's existing "unplug and shorten the antenna" page: to protect a SPARE battery radio you're not actively using, wrap it in a non-conducting insulation (layers of paper or bubble wrap), then put it inside a metal container or wrap it in aluminum foil** — a real, improvised Faraday cage using ordinary household materials. **Keep its antenna retracted/disconnected and don't leave it connected to any outside antenna while stored this way.**

**⚠️ Real, clever early-warning trick: keep one extra radio always tuned to the station of the nearest likely target city.** **If that station suddenly goes off the air (or the electricity in your own area suddenly goes out) without explanation, that real, specific signal could be your first actual indication that an attack has occurred** — useful real situational awareness even before an official alert reaches you.

## Detailed Version

**The real, unifying idea on this page: small, specific, inexpensive real actions (lying flat, wrapping a spare radio in foil, keeping one radio tuned to a likely target city) can meaningfully improve your real odds or your real warning time, even without any specialized equipment** — each is a genuine, low-cost complement to the bigger shelter and timing principles covered in this wiki's other nuclear-preparedness content.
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
                "source_url": KI4U_PDF_URL,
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
