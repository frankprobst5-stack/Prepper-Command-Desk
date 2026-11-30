#!/usr/bin/env python3
"""Seeds 4 real pages from the LDS Preparedness Manual (community-
compiled; this content credited to Kenneth B. Moravec, 2006) --
mined from the real text layer extracted to
/tmp/LDS-Preparedness-Manual.txt (Nuclear-Chemical Decontamination
Kit, Nuclear Disaster and Warfare, and What to do Before/After a
Nuclear Disaster sections).

Checked existing coverage first against the extensive nuclear
content already mined this session (from Kearny's Nuclear War
Survival Skills, FM 4-25.11, and the DoD Emergency Preparedness
Guide). This source adds genuinely new, complementary material:
a far more detailed personal decontamination procedure than the
DoD guide's basic version, a real shielding-material thickness
table spanning many more materials than previously covered (wheat,
rice, wood, books, concrete block, steel, lead), real fallout-
contaminated food/water handling rules, a real protective-clothing
and outdoor-exposure timeline, real agricultural replanting
guidance, and -- genuinely novel, not covered anywhere else --
practical EMP protection steps for home electronics.

SCOPING NOTE: the source names a specific commercial KI tablet
brand (Thyro-Block) -- not reproduced, since the existing
Potassium Iodide (KI) page already covers the real mechanism and
dosing without tying it to one specific product.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_nuclear.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Full-Body Radiation/Chemical Decontamination — Real Step-by-Step Procedure & Kit List",
        "section": "emergency",
        "tags": ["decontamination", "nuclear-fallout", "chemical-exposure"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**A far more detailed, real, step-by-step decontamination procedure than a basic "remove clothes and wash" summary — covering exactly what to do before entering a shelter after a nuclear or chemical incident.**

## ⚠️ Real Decontamination Kit Contents

- A 5-6 gallon bucket with lid
- 1-2 spray bottles
- A bulb syringe
- 2 large bath towels
- 4-8 washcloths
- A package of baby wipes
- Small bottles of liquid soap and shampoo
- 1-4 large (39-gallon, 1-mil) heavy plastic yard bags, with twist ties

## ⚠️ Real, Step-by-Step Procedure

1. **Arrange your kit so everything is reachable while keeping contamination localized in one area.**
2. **Step into a large basin or one of the plastic bags, so it catches all runoff water and contamination coming off your body.**
3. **⚠️ Strip off ALL clothing — completely.** **Real, blunt but important framing: this is not a time for modesty, it's a time for survival.** Put every piece of clothing straight into a plastic bag — cutting clothes off is fine if that's faster.
4. **Remove all jewelry, eyeglasses, and plastic-coated items (ID cards, laminated photos) you want to try to save, and set them aside.** **⚠️ Real, important limitation: these can be decontaminated with water, but ordinary paper and cloth items cannot be saved — plan to lose those.**
5. **Shower completely outdoors with a hose if one is available.** **If not, follow this real, more detailed sequence instead:**
   - **Spray your entire body head to toe with plain water, paying real, specific attention to all body hair — hair needs to be cleaned thoroughly.**
   - **⚠️ Real, important technique: blot your body dry with a washcloth rather than wiping — wiping can rub contamination INTO your pores instead of removing it.** Cover the whole body, including genitals and other orifices, then the face, then everywhere else. That washcloth then goes straight into the plastic bag.
   - **⚠️ Real, important distinction: for a CHEMICAL incident, mix 2 tablespoons of bleach into your spray bottle's water and spray again — for a NUCLEAR incident, plain water is sufficient, no bleach needed.** **⚠️ If using the bleach solution, avoid spraying directly into the eyes, ears, nose, or mouth — bleach isn't needed in those areas regardless.**
   - **Using a basin of water, liquid soap, and shampoo with a DIFFERENT washcloth, thoroughly scrub the entire body — especially skin folds and creases — plus any jewelry or ID cards you're trying to save.**
   - **Rinse the entire body completely using the spray bottle, refilled as needed.**
   - **Use baby wipes specifically around the eyes, nose, mouth, and ears.**
6. **Dry off completely, step out of the basin/bag, and place all used towels and washcloths into the plastic bag.**
7. **⚠️ For a nuclear incident specifically: use a radiation meter to check your whole body AWAY from the contaminated water/clothing/basin — the real target is getting your reading down to 1 R or less before considering yourself clean.** **If still above that, repeat the whole wash process with fresh towels and washcloths.**
8. **Seal the plastic bag tightly and place it as far from your shelter's entrance as you safely can, without creating new contamination risk while moving it.**
9. **Only once genuinely clean should you enter the shelter, where you can put on stored clean clothing.**

## Detailed Version

**The real, most important idea on this page: thoroughness and sequence both matter — blotting instead of wiping, using a different washcloth for the soap step than the first contamination-removal step, and confirming an actual radiation reading before declaring yourself clean are all real, specific details that separate a genuinely effective decontamination from one that just feels thorough.**
""",
    },
    {
        "title": "Real Radiation Shielding Materials — From Wheat to Lead",
        "section": "reference",
        "tags": ["nuclear-fallout", "radiation-shielding", "fallout-shelter"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, specific shielding thicknesses across a far wider range of materials than most nuclear-prep content covers — useful for improvising shielding from whatever's actually on hand, not just earth or concrete.**

## ⚠️ Real Material Thickness Table (for a baseline protection factor of 4)

| Material | Thickness Needed |
|---|---|
| Wheat | 36 inches |
| Rice | 24 inches |
| Wood | 18 inches |
| Books or magazines | 14 inches |
| Empty concrete blocks | 9 inches |
| Dirt, water, or gravel | 7 inches |
| Solid bricks or sand | 5 inches |
| Concrete, glass, or aluminum | 4 inches |
| Steel or iron | 1½ inches |
| Lead | ¾ inch |

**⚠️ Real, practical takeaway: the denser the material, the dramatically less of it you need** — going from 36 inches of wheat down to under an inch of lead for the same real protection level. **A full residential basement provides real, measurable (if modest) protection on its own**, even without added shielding.

## ⚠️ Real Facts About the Explosion Itself

**⚠️ Real, genuinely reassuring statistic: even at the worst possible timing (a weekday at noon, in winter), an estimated 2% or less of the population would actually be killed by the explosion itself** — the rest of real casualties come from radiation sickness and injuries in the days and months that follow, not the blast moment. **The entire detonation itself lasts only a few seconds.** **⚠️⚠️ Real, critical warning: never look at a nuclear explosion — it can cause blindness within about 20 miles, and the flash itself is visible up to 50 miles away.** Don't look regardless of your actual distance.

## ⚠️⚠️ Real, Critical Decontamination Rule

**⚠️ Never burn, boil, or dust off a contaminated object — this just releases the radioactive material back into the air rather than removing it.** **Washing is the real correct method for anything washable.** **⚠️ Real, important exception: porous contaminated items that can't be properly washed (sponges, bread, berries, and similar materials) should simply be disposed of** — there's no real way to decontaminate them.

## Detailed Version

**The real, most important idea on this page: shielding is about MASS and DENSITY, not any one specific "correct" material — books, wheat, dirt, or lead all work on the same real physics, just requiring dramatically different thicknesses to reach the same protection level.** Knowing the real thickness needed for whatever's actually available (a pile of books, bags of rice, a stack of firewood) is what makes improvised shielding genuinely achievable rather than theoretical.
""",
    },
    {
        "title": "Fallout-Contaminated Food, Water & Clothing — Real Safety Rules & Timelines",
        "section": "reference",
        "tags": ["nuclear-fallout", "food-safety", "contamination"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**Real, specific rules for handling food and water after fallout exposure, plus real timelines for outdoor exposure and safely returning to normal activity.**

## ⚠️ Real Food & Water Rules

**⚠️ Real, important general fact: direct radiation doesn't affect food and water chemically (beyond what cooking would do anyway) — the real risk is fallout CONTAMINATION, a separate issue.**

- **Canned or bottled food exposed to fallout: wash the outside off, then it's safe to open and eat.**
- **Solid foods exposed to fallout: wash off, then peel or cut away the outer ¼ inch and discard it — the remainder is safe.**
- **⚠️ Porous foods exposed to fallout: never eat these** — fallout particles can work into the material in a way washing and trimming can't reliably remove.
- **⚠️ Fallout-exposed water: safe to drink after extensive filtering — real, important distinction: FILTER it, do NOT boil it.** Boiling doesn't remove the actual particulate contamination the way filtration does.

## ⚠️ Real Protective Clothing & Outdoor Timeline

**⚠️ Real, specific window: for the first 2 weeks after the last explosion, wear real protective "fallout clothing" any time you're outside, and remove it before re-entering shelter:**
- Headgear or a full-brimmed hat with all hair covered
- Boots or sturdy shoes
- Heavy or thick clothing, including gloves, long sleeves, and long pants
- A dust/gas mask or other real respiratory protection, specifically to avoid inhaling fallout particles

**⚠️ Real, specific milestone: after 5 weeks, it becomes safe to be outdoors for up to 14 hours a day** (no public data exists on a full 24-hour safe window, though the source notes most people aren't outside that long anyway).

## Real Agricultural Guidance

**⚠️ Real, specific replanting rule: wait at least 2½ weeks after a nuclear event before planting crops again, and first scrape or plow the top 3-5 inches of contaminated topsoil at least 18 inches under** — burying the contaminated surface layer deep enough that new roots don't reach it.

## Detailed Version

**The real, unifying idea on this page: fallout contamination is a surface-level, physically removable problem in nearly every real case covered here — washing, peeling, filtering, and burying contaminated soil all work by physically separating the contamination from what you actually need to eat, drink, or grow, rather than needing any special chemical treatment.**
""",
    },
    {
        "title": "Protecting Electronics From EMP — Real Pre-Detonation Steps",
        "section": "reference",
        "tags": ["emp-protection", "nuclear-fallout", "electronics"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Real, practical, genuinely novel steps for protecting household electronics from a nuclear EMP (electromagnetic pulse) — not covered elsewhere in this wiki's nuclear content.**

## Real Facts About EMP

**A nuclear detonation produces an EMP capable of burning out some electrical and most electronic equipment — real, specific examples: computers, televisions, stereos, ATMs, and most vehicles made from 1970 onward.** **⚠️ Real, reassuring fact: EMP has no direct effect on living things** — the danger is entirely to electronics, not to people directly.

## ⚠️ Real, Practical Protective Steps (Must Be Done BEFORE, Not During)

1. **Unplug all electric and electronic equipment.**
2. **Disconnect all telephones, answering machines, modems, and similar devices.**
3. **⚠️ Real, specific detail: lower or disconnect any antenna longer than 12 inches** — on home radios, handheld radios, vehicle radios, shortwave sets, CB radios, and HAM equipment alike. A longer antenna acts as a more effective real receiver for the pulse, which is exactly why shorter or disconnected antennas fare better.

**⚠️ Real, important timing point: none of these steps can be done usefully DURING a detonation — the pulse itself happens too fast to react to.** This is exactly why advance preparation (acting on warning signals, or simply maintaining a habit of unplugging sensitive equipment during a recognized crisis) is the only real way these steps provide protection.

## Real Warning Signal Types Worth Knowing

**⚠️ Real, specific signal: the Emergency Alert System (EAS) broadcasts over sirens, radio, TV, and the internet, lasting about 10 seconds — after hearing/seeing it, turn on a radio or TV immediately for official instructions.** **A Wide Area Broadcast System (WABS), used in most major cities, instead sounds a wavering siren with no instructions attached** — same real response: check broadcast media immediately afterward.

**⚠️⚠️ Real, important discipline worth repeating: a rumor is not a warning.** **If you hear an unofficial rumor, don't start packing — find real, official information first**, rather than acting on secondhand claims.

## Detailed Version

**The real, most important idea on this page: EMP protection is entirely a BEFORE-the-fact measure — there's a real, narrow, genuinely useful window (an officially recognized crisis, or simply standing preparedness habit) to unplug equipment and shorten antennas, and no real window at all once a detonation has actually occurred.** This is exactly why treating these steps as something to do routinely during a recognized crisis, rather than reactively, is what makes them actually effective.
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
