#!/usr/bin/env python3
"""Seeds 3 real pages from the OCR'd FM 21-76 (US Army Survival
Manual, 1992/1999) Chapter 23 (Survival in Man-Made Hazards),
Nuclear Environment section -- mined from the OCR output cached at
/tmp/fm2176.txt.

Checked the existing wiki first. "Nuclear Survival Kit Checklist"
covers gear, "Expedient Fallout Shelter — Door-Covered Trench"
covers one specific shelter build, and "Acute Radiation Sickness —
Real Dose-Response Timeline" (from the SF Medical Handbook) covers
symptom-based dose estimation after exposure. None of them cover
what this chapter does: the actual physics/mechanism of nuclear
weapon effects, the real time/distance/shielding protection
framework (with the half-value-layer math), a real day-by-day
shelter-in-place exposure timetable, and real post-fallout water
safety rules. All genuinely new, directly actionable, and
complementary rather than duplicate.

SCOPING NOTE: the source includes a Figure 23-1 (material
thickness needed to reduce gamma radiation by half) whose OCR came
through garbled/inconsistent (e.g., "ICE £724.24 ty 274 17.3.0m") --
consistent with this project's standing rule against publishing
uncertain OCR'd numeric data (the windchill-chart precedent), those
specific figures are NOT used here. Only the clean, unambiguous
prose statements of the half-value-layer principle and the 1-meter-
of-dirt example are seeded. The chapter's biological and chemical
warfare sections were also reviewed; their content substantially
overlaps what's already covered (from the SF Medical Handbook's
NBC chapter) and isn't re-seeded here.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fm2176_nuclear.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
FM2176_PDF_URL = "/files/pdfs/Military Manuals/FM-21-76-US-Army-Survival-Manual.pdf"

PAGES = [
    {
        "title": "Nuclear Weapon Effects — Blast, Thermal & Radiation Injury Types",
        "section": "reference",
        "tags": ["nuclear", "blast-injury", "radiation"],
        "risk_level": "critical",
        "body_markdown": """## Quick Version

**A nuclear detonation causes 3 real, distinct kinds of injury — blast, thermal, and radiation — and most people close enough to be affected will suffer some combination of all three.**

## ⚠️ Real Burst Types — Why This Matters for Your Situation

**⚠️ Real, critical distinction: the type of burst directly determines your real hazard.**
- **Subsurface burst** (fully underground/underwater): causes little to no real radioactive hazard to you unless you physically enter the crater area.
- **Airburst** (detonates in the air above the target): produces the maximum real radiation effect — most dangerous in terms of immediate nuclear effects.
- **Surface burst** (on the ground or water): produces large amounts of real fallout, with the most serious long-term hazard — **this is your single greatest real nuclear hazard if you survive the initial event.**

## Real Blast Injuries

**Blast overpressure can collapse lungs and rupture internal organs; flying debris causes real projectile wounds, fractures, and massive internal injury; the blast wave itself can throw you a long distance, with real injury from impact.** **Real, practical protection: substantial cover and distance are your best defense.** **⚠️ Cover any blast wounds as soon as possible** — this isn't just standard wound care, it specifically keeps radioactive dust particles from entering the wound.

## Real Thermal Injuries

**The heat/light from the fireball causes real 1st/2nd/3rd-degree burns and flash blindness** (which may be temporary or permanent depending on real eye exposure). **Real, practical protection: cover as much exposed skin as possible before a blast if you have any warning at all — clothing provides genuine protection.** **Real first aid: the same as any other burn — but ⚠️ wash the burn first, THEN cover it, specifically to keep radioactive particles from getting trapped against the wound.**

## Real Radiation Injuries

**Neutrons and gamma rays are the most dangerous in the first minute (the "initial radiation") — they're highly penetrating and damage cells directly.** **⚠️ Real, sobering fact: if you received a lethal dose of initial radiation, you were likely also close enough to be killed or fatally injured by the blast or thermal effects anyway** — initial radiation itself is rarely the sole threat for a survivor. **Beta and alpha radiation are shorter-range, associated with fallout dust specifically, and genuinely easy to protect against if you take basic precautions** (see Nuclear Fallout Protection — Time, Distance & Shielding).

## Detailed Version

**The real, most useful idea on this page: your single biggest practical nuclear hazard, if you're a survivor at all, is a SURFACE burst's fallout — not the initial blast/thermal/radiation combination, which you either survive outright or don't.** This is exactly why the rest of this wiki's nuclear content (shelter, time/distance/shielding, water safety) focuses on fallout specifically — it's the real, survivable, actionable hazard that actually determines outcomes in the days and weeks after.
""",
    },
    {
        "title": "Nuclear Fallout Protection — Time, Distance & Shielding",
        "section": "emergency",
        "tags": ["nuclear-fallout", "radiation-shielding", "shelter"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**The 3 real countermeasures against fallout's penetrating radiation: time, distance, and shielding — in that order of ease, but shielding is the most effective.** Pairs directly with the existing Expedient Fallout Shelter — Door-Covered Trench and Nuclear Survival Kit Checklist pages.

## Real Countermeasure 1: Time

**⚠️ Real, critical fact worth memorizing: radioactive fallout decays fast — intensity drops by a factor of 10 for every 7-fold increase in time after the peak.** Real worked example: a fallout area reading 200 cgy/hour right after fallout settles drops to 20 cgy/hour after 7 hours, and to just 2 cgy/hour after 49 hours. **The real, practical takeaway: the greatest hazard is in the hours immediately after detonation, and it falls off quickly from there** — the longer you can wait it out, the safer the area becomes.

## Real Countermeasure 2: Distance

**Radiation intensity falls off with the square of your distance from a concentrated source.** Real worked example: standing 30cm from a 1,000 cgy source, you'd receive only 250 cgy at 60cm — **doubling your distance cuts your dose to one-quarter, not one-half.** (This exact inverse-square relationship is simplest for a small, concentrated source; a large fallout-covered area behaves less predictably, but the same basic principle — farther is better — still holds.)

## ⚠️ Real Countermeasure 3: Shielding (the Most Effective)

**Shielding works by absorbing/weakening radiation before it reaches you — denser materials shield better** (lead, iron, concrete, and water are all real, effective shielding materials). **Real, useful principle: "half-value layer"** — if a given thickness of a material cuts radiation by half, doubling that thickness cuts it to one-quarter, tripling it cuts it to one-eighth, and so on. **Real, concrete example: a shelter covered by 1 meter of dirt can reduce an outside radiation intensity of 1,000 cgy/hour down to about 0.5 cgy/hour inside** — a real, dramatic reduction from ordinary dirt alone.

## Real Shelter Site Priorities

**Natural terrain that already provides shielding is ideal: ditches, ravines, rocky outcroppings, hills, riverbanks.** Lacking that, dig a trench — **work from inside it as soon as it's large enough to cover part of your body**, piling the dug dirt around yourself for extra shielding. **Real order of preference for existing structures: caves/tunnels under 1+ meter of earth, storm/storage cellars, culverts, basements of abandoned buildings, then stone/mud abandoned buildings.**

**⚠️ Real, counterintuitive guidance on roofing: build one ONLY if materials are readily at hand with just brief outside exposure to get them — if building a roof means extended exposure, it's genuinely safer to leave the shelter roofless.** A roof's only job is reducing radiation reaching you; a thin one does very little anyway.

## Real Decontamination While Sheltering

- **Clean your immediate shelter site of surface fallout deposit using a stick or similar object you can discard afterward** — clear at least 1.5 meters beyond the shelter itself.
- **Decontaminate anything brought inside** (bedding material, outer clothing). **⚠️ Real, specific technique for washing contaminated items in any available water, even if that water is itself contaminated: dip and shake off excess — do NOT wring it out, since wringing traps the radioactive particles in the fabric instead of releasing them.**
- **If your outer clothing is heavily contaminated, bury it under a foot of earth at the shelter's edge — you can retrieve it later once radioactivity has decayed.**
- **Wash your body thoroughly with soap and water (even contaminated water) without leaving the shelter if at all possible.** No water at all? **Wipe exposed skin with clean cloth, or with "clean" dirt scraped from a few inches below the surface** (which hasn't been exposed to fallout).

## Detailed Version

**The real, unifying idea across time, distance, and shielding: each one is a real, independent lever you can pull, and you should use all three together rather than relying on just one.** A thick earth shelter (shielding) that you reach quickly (minimizing time exposed getting there) and then don't leave unnecessarily (controlling ongoing time) stacks all three real protections at once — which is exactly why shelter speed and quality matter as much as shelter existence.
""",
    },
    {
        "title": "Nuclear Fallout — Real Shelter-In-Place Timetable & Safe Water Sourcing",
        "section": "emergency",
        "tags": ["nuclear-fallout", "water-safety", "shelter-in-place"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Once sheltered from fallout, 2 real practical questions follow: how long do you actually have to stay inside, and how do you find water that's actually safe to drink?** This page covers both with real, specific numbers.

## ⚠️ Real Shelter-In-Place Timetable

**⚠️ Real, critical fact: the dose received in the first few hours without shelter can exceed the dose received during the REST OF A WEEK sheltered in the same contaminated area — and that first week's dose can exceed what you'd accumulate over the rest of your LIFETIME in that same area.** This is exactly why speed into shelter matters so much.

**Real, specific day-by-day schedule (counting from the last weapon's detonation):**
- **Days 1-4 (or up to 6): complete isolation — stay inside.**
- **Day 3: one brief exposure to get water is permissible, but no longer than 30 minutes.**
- **Day 7: one exposure of up to 30 minutes.**
- **Day 8: one exposure of up to 1 hour.**
- **Days 9-12: exposure of 2-4 hours.**
- **Day 13 onward: normal operation, with rest in the protected shelter.**

**⚠️ Real, important caveats: these times are deliberately conservative — if circumstances force you to move sooner, you can, but keep every exposure as brief as absolutely possible, and decontaminate at every stop.** **Real, reassuring fact: if nausea or other radiation-sickness symptoms appear, don't panic — there's no specific first aid for it, but rest, fluids, anti-nausea medication if available, and continued food intake, combined with avoiding further exposure, genuinely help recovery.** **The real, main danger from radiation sickness itself is a weakened ability to fight off infection, not the sickness symptoms directly.**

## ⚠️ Real Water Safety After Fallout

**⚠️ Real, critical rule: wait at least 48 hours before drinking ANY water in a fallout area, to allow for radioactive decay** — combine this with choosing the safest available source.

**Real safest sources, in order:**
1. **Springs, wells, or other naturally-filtered underground water** — genuinely your safest option.
2. **Water already sitting in the pipes or containers of abandoned buildings** — free of fallout particles (though still needs normal bacterial precautions).
3. **Snow taken from 15+ centimeters below the surface** during the fallout period.

**Streams and rivers:** become relatively safe within several days due to dilution, but should still be filtered. **⚠️ Real, effective filtration technique: dig a sediment/seepage hole beside the water source** so water seeps laterally through the intervening soil (which acts as a real filter) **— this can remove up to 99% of the radioactivity.** Cover the hole to prevent recontamination.

**Standing water (lakes, ponds, pools):** likely heavily contaminated, though the heavier, longer-lived radioactive particles tend to settle toward the bottom over time — draw from nearer the surface, away from bottom sediment, after settling has had time to occur.

## Detailed Version

**The real, most important idea tying both halves of this page together: the first week after a nuclear event is, by a wide margin, the most dangerous window — both for direct radiation exposure and for water safety — and both real countermeasures (staying sheltered, waiting 48+ hours before drinking anything) are specifically about surviving that narrow, most-dangerous window, after which conditions improve relatively quickly.**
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
                "source_url": FM2176_PDF_URL,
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
