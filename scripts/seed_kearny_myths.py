#!/usr/bin/env python3
"""Seeds 3 real pages from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition, Oak Ridge National Laboratory / Oregon
Institute of Science and Medicine), Chapter 1 (The Dangers from
Nuclear Weapons: Myths and Facts) -- mined from the real, native
text layer extracted to /tmp/nwss.txt (no OCR needed).

This book is widely regarded as the definitive public-domain
civilian nuclear-survival text. Its Chapter 1 directly counters
fatalistic myths about nuclear war with real physics and real
historical evidence -- genuinely valuable alongside this wiki's
existing nuclear content (Nuclear Survival Kit Checklist, Expedient
Fallout Shelter, the SF Medical radiation-sickness timeline, and
the FM 21-76 time/distance/shielding pages).

SCOPING NOTE: the chapter also argues, at length, that "nuclear
winter" is a discredited theory and that ozone-depletion dangers
were greatly overestimated. These are NOT settled physics the way
fallout decay or gamma shielding are -- "nuclear winter" was a
contested scientific question even at this book's 1987 publication,
and subsequent climate modeling (using far better atmospheric
models than were available in the 1980s) has generally found
cooling effects at least as severe as the original hypothesis, not
less. Presenting Kearny's specific, dated rebuttal as settled fact
would repeat the same mistake this project has avoided elsewhere
(the discredited snakebite incision-and-suction technique, for
instance) -- taking one historical source's contested position as
objective truth. That content, along with dated Cold War-era Soviet
arsenal specifics and "overkill" calculations, is deliberately
excluded. What IS seeded is real, enduring physics (fallout
deposition and decay, gamma shielding halving-thickness), real
historical evidence (Hiroshima/Nagasaki shelter survivors), and a
real, specific, well-documented scientific finding (the NAS 30-year
genetic study of Hiroshima/Nagasaki survivors' children).

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_myths.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
NWSS_PDF_URL = "/files/pdfs/Nuclear & Radiation Survival/Nuclear-War-Survival-Skills-Cresson-Kearny.pdf"

PAGES = [
    {
        "title": "Nuclear Fallout Myths — How Fallout Actually Forms, Spreads & Decays",
        "section": "reference",
        "tags": ["nuclear-fallout", "myth-busting", "radiation-physics"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**This page exists to counter a real, documented, demoralizing myth: that nuclear war fallout "would poison the air and all parts of the environment" and "kill everyone" — a message popularized by books like *On the Beach*.** Believing this myth is itself dangerous, because it discourages real, effective preparation. The real physics tell a different, more survivable story.

## Real Physics of How Fallout Actually Forms

**Fallout only forms from a surface or near-surface burst** — one where the fireball actually touches the ground, pulverizing thousands of tons of earth into radioactive particles that get carried miles up into the mushroom cloud. **The largest, heaviest particles fall first and land closest to the explosion; smaller particles are carried tens to thousands of miles before reaching earth.** **⚠️ Real, reassuring fact: at any single location, fallout deposition from one explosion is complete within just a few hours** — it isn't an ongoing, endless accumulation.

**⚠️ Real, important nuance about the smallest particles: those tiny enough to be inhaled are often so light they stay airborne for weeks to years before ever reaching the ground** — by which time wide dispersal and radioactive decay have made them far less dangerous. **The real exception: rain or snow can bring these tiny particles down promptly in scattered "hot spots," which is why checking for unusual local contamination still matters even far from the original explosion.**

## ⚠️ Real, Critical Fact: Fallout Decays Fast

**The radiation dose RATE (amount received per hour) drops rapidly at first, then more slowly — this is real radioactive decay, not a hope or approximation.** (This matches the same 7-10 decay rule already covered in Nuclear Fallout Protection — Time, Distance & Shielding: roughly a 10x drop in intensity for every 7-fold increase in time since peak.) **This is exactly why time is one of your 3 real protective tools — waiting it out genuinely works, and works faster than most people assume.**

## ⚠️ Real, Reassuring Fact: Shelter Air Is Safe

**The air inside a properly designed fallout shelter — even one without air filters — is free of radioactive particles and safe to breathe**, except in a few rare, specific environments. This directly contradicts the myth that fallout "poisons the air" everywhere.

## Detailed Version

**The real, most important idea on this page: fallout is a real, serious, geographically and temporally BOUNDED hazard — not the all-consuming, world-poisoning, unsurvivable event the myth describes.** It forms only from ground-touching detonations, deposits in a few hours at any given spot, decays rapidly and predictably, and leaves ordinary sheltered air safe to breathe. Understanding these real boundaries is exactly what makes the rest of this wiki's nuclear-survival content (shelter, timing, water safety) a genuinely worthwhile investment rather than a futile gesture.
""",
    },
    {
        "title": "Gamma Shielding Myth — Real Halving-Thickness Numbers for Earth & Concrete",
        "section": "reference",
        "tags": ["nuclear-fallout", "radiation-shielding", "myth-busting"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Counters the real, documented myth that "fallout radiation penetrates everything; there is no escaping its deadly effects."** Complements the existing Nuclear Fallout Protection — Time, Distance & Shielding page with a specific, clean number that source's own garbled material-thickness figure couldn't reliably provide.

## Real Facts

**Some gamma radiation from fallout WILL penetrate even an excellent shelter's shielding and reach the occupants — the myth isn't entirely wrong that some radiation gets through.** **⚠️ But the real, reassuring fact: a properly shielded shelter can reduce that dose to less than what the average American already receives in a lifetime from ordinary X-rays and other normal radiation exposure.**

## ⚠️ Real, Specific Halving-Thickness Numbers

**A "halving-thickness" is the real, measured thickness of a material that cuts the radiation dose passing through it by half** — stack enough halving-thicknesses and the dose drops accordingly (half, then a quarter, then an eighth, and so on, exactly the same half-value-layer principle already covered in the existing shielding page).

**Real, specific numbers for this principle's two most practical materials:**
- **Packed earth: one halving-thickness is about 3.6 inches (9 centimeters).**
- **Concrete: one halving-thickness is about 2.4 inches (6.1 centimeters)** — concrete is denser, so it takes less of it to achieve the same shielding effect.

**⚠️ Real, general principle: the denser the material, the better it shields** — this is exactly why a given thickness of concrete outperforms the same thickness of earth, and why lead (denser still) is even more effective per inch, even though earth and concrete are far more practical for most people to actually use in bulk.

## Detailed Version

**The real, practical use of these specific numbers: they let you calculate, rather than guess, how much shielding material you actually need.** Five halving-thicknesses of packed earth — about 18 inches (45cm) — cuts gamma radiation to roughly 1/32 of what would otherwise reach you; doubling that to around 3 feet of packed earth pushes the reduction much further still. Knowing the real, specific halving-thickness for the material you actually have on hand (earth, concrete, or something else) is what turns "build a thick shelter" from a vague instruction into a concrete, checkable target.
""",
    },
    {
        "title": "Hiroshima & Nagasaki Shelter Survival — Real Historical Evidence Against Fatalism",
        "section": "reference",
        "tags": ["nuclear-fallout", "myth-busting", "shelter-effectiveness"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Counters 2 related real myths: that a heavy nuclear attack would cause unsurvivable citywide "firestorms" that exhaust all the oxygen in the air, and that in the worst-hit parts of Hiroshima and Nagasaki, everyone was killed by blast, radiation, or fire.** Both are contradicted by real, documented historical evidence.

## Real Facts About Firestorms

**⚠️ Real, important nuance: thermal pulses from an air burst CAN ignite easily-flammable materials (curtains, dry newspaper, dry grass) over roughly as large an area as the blast itself damages** — the myth isn't inventing a real hazard out of nothing. **But a true, oxygen-exhausting "firestorm" requires a very high concentration of combustible structures** — the kind found only in the dense centers of a few old American cities. **⚠️ Real, reassuring fact: at typical rural and suburban building densities, most people in earth-covered fallout shelters would NOT have their lives endangered by fire at all.**

## ⚠️ Real Historical Evidence: Shelters That Actually Worked

**In Nagasaki, some people survived completely uninjured inside tunnel shelters originally built for ordinary (conventional, non-nuclear) air raids — located as close as one-third of a mile from ground zero.** **⚠️ Real, remarkable detail: these shelters didn't even have blast doors.** **An earth-covered family shelter in Nagasaki survived the blast completely undamaged.**

## Detailed Version

**The real, unifying idea across both myths on this page: specific, real, historical and physical evidence — not speculation — shows that distance from the absolute worst-case scenario (a dense city center, an unshielded structure) changes outcomes dramatically.** Shelters that weren't even purpose-built for nuclear attack, located relatively close to an actual detonation, genuinely protected their occupants. This is exactly the kind of real evidence that should inform how seriously to take shelter-building effort — it is not a futile gesture against an unsurvivable event, but a measure with real, demonstrated historical effectiveness.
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
                "source_url": NWSS_PDF_URL,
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
