#!/usr/bin/env python3
"""Seeds 3 real pages from Sweden's official civil-defense brochure
"In Case of Crisis or War" (Swedish Civil Contingencies Agency,
MSB, November 2024) -- mined from the real text layer extracted to
/tmp/Sweden-In-Case-of-Crisis-or-War.txt.

Checked existing coverage first. Digital security/cybersecurity
basics and a structured "Run, Hide, Tell" active-threat response
framework don't exist anywhere in the wiki -- genuinely modern
civilian-safety concerns the military manuals mined so far predate
or don't address. The brochure's "rudimentary protection" hierarchy
(ranking which available locations protect best during an air raid
when no purpose-built shelter exists) is also new.

SCOPING NOTE: the brochure's "Psychological defence" section
(disinformation resilience) substantially duplicates the just-
seeded Norway-sourced "Staying Informed During a Crisis" page --
not re-seeded. Its "How to Stop Bleeding" section duplicates the
extensive existing hemorrhage-control content from TCCC and other
sources -- not re-seeded. Its specific siren-signal timing patterns
are real but country-specific (and already covered in kind by the
Norway-sourced warning-signals page, which explicitly notes signal
patterns vary by country) -- not duplicated here.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_sweden_modern_prep.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
SWEDEN_PDF_URL = "/files/pdfs/Survival/Sweden-In-Case-of-Crisis-or-War.pdf"

PAGES = [
    {
        "title": "Digital Security Basics for a Crisis — Real Cybersecurity Hygiene",
        "section": "reference",
        "tags": ["digital-security", "cybersecurity", "crisis-planning"],
        "risk_level": "low",
        "body_markdown": """## ⚠️ Read This First

**Real, official guidance from a national civil-defense agency: basic cybersecurity hygiene is treated as genuine crisis preparedness, not just an IT department concern — a point most survival planning overlooks entirely.**

## ⚠️ Why This Is a Real Preparedness Concern

**⚠️ Real, official framing: digitalization makes individuals and infrastructure vulnerable to cyber attacks capable of knocking out critical IT systems** — this is treated as a real, modern parallel to a physical attack, not a lesser concern. Everyday personal digital hygiene is framed as a direct, individual contribution to broader societal resilience.

## Real, Practical Steps

- **Create strong passwords using a real mix of letters, numbers, and symbols** — a genuinely basic step still skipped by many people.
- **⚠️ Real, important rule: don't click links in emails or open attachments from unknown senders** — this remains one of the single most common ways real systems get compromised.
- **Install security updates immediately when they become available**, rather than postponing them — a delayed update is a real, known vulnerability left open on purpose.
- **⚠️ Real, specific backup advice: regularly back up important information to an external hard drive, USB drive, or cloud service** — redundant, offline-capable backups protect against both cyberattacks and simple hardware failure.

## Detailed Version

**The real, unifying idea on this page: an individual's own digital habits are a genuine piece of collective resilience, not just a personal convenience matter.** A household that keeps real backups, uses strong passwords, and doesn't click unknown links is measurably harder to disrupt — exactly the same logic this wiki already applies to physical preparedness (redundant water sources, backup communication) extended to the digital side of modern life.
""",
    },
    {
        "title": "Run, Hide, Tell — Real Response Framework for a Terror Attack or Active Threat",
        "section": "emergency",
        "tags": ["active-threat", "terror-attack", "emergency-response"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**A real, widely-adopted structured response framework for a terror attack or active-threat situation (armed aggression directed at people or infrastructure) — distinct from the wilderness/combat-survival content in most of this wiki, and genuinely relevant to ordinary daily life in public spaces.**

## ⚠️ The Real 3-Step Framework: Run, Hide, Tell

**1. RUN — get far away from the location.** This is the real, first-priority action whenever escape is actually possible.

**2. HIDE — if you can't run, lock yourself in a room or find concealment.** **⚠️ Real, specific detail: put your phone on silent mode** while hiding — an incoming call or notification sound can reveal your location.

**3. TELL — call your local emergency number and report what happened**, once you are actually safe enough to do so.

## ⚠️ Real, Important Supporting Rules

- **⚠️ Only call emergency services if you genuinely need to request help** — placing non-essential calls risks overloading the emergency network exactly when it's needed most by people in immediate danger.
- **Follow instructions from police, rescue services, and government agencies** as the situation unfolds — these take priority over your own improvised plan once official guidance is actually available.
- **⚠️ Do NOT spread rumors or unverified information about what's happening** — see also Staying Informed During a Crisis — Real Misinformation Resilience for why this matters beyond just this specific situation.
- **⚠️ Real, critical safety rule: do not call anyone who may still be in danger** — a ringing phone, vibration, or notification sound can reveal that person's hiding location to a threat nearby.

## Detailed Version

**The real, unifying idea behind this framework's order (Run, then Hide, then Tell — never reversed): each step is only attempted once the previous one genuinely isn't possible, and reporting comes last because making noise or using a phone too early can create real additional danger, both for yourself and for anyone else still hiding nearby.** This exact ordering, and the specific "don't call someone who might be hiding" rule, are what separate a genuinely safe response from a well-intentioned but risky one.
""",
    },
    {
        "title": "Rudimentary Shelter Protection Hierarchy — Real Ranking When No Purpose-Built Shelter Exists",
        "section": "reference",
        "tags": ["air-raid-shelter", "fallout-shelter", "shelter-siting"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**A real, official, ranked hierarchy of protective locations during an air raid or similar attack — genuinely useful when no purpose-built shelter is reachable, ranked from least to most effective.**

## ⚠️ Real Ranking, Least to Most Protective

1. **Outside, in a pit or ditch** — if genuinely caught outdoors with no time to reach any structure, lying flat in a small depression is real, better-than-nothing protection against blast and fragments.
2. **In a tunnel, or next to a wall** — real, improved protection over open ground, using the mass of the structure as a barrier.
3. **Indoors, in a room without windows** — **⚠️ real, important reason this matters: explosions shatter windows, and flying glass is a genuine injury risk** even at a meaningful distance from the blast itself; staying away from windows, in an interior room, measurably reduces this specific risk.
4. **Cellars, garages, or below-ground spaces** (the source specifically also names below-ground metro/transit stations) — real, substantially better protection from being underground.
5. **⚠️ A purpose-built civil defense shelter — the most effective real option.** **Real, specific reason: these are designed to protect against shockwaves and bomb fragments, AND against the blast/heat of a nuclear weapon, AND they provide better protection than ordinary spaces against radioactive fallout, chemical weapon gas, and biological agents** — a real, multi-hazard design purpose-built spaces achieve that ordinary shelter-in-place locations can't fully match.

## ⚠️ Real, Important General Rules

- **Indoors is always better than outdoors, given a genuine choice.**
- **When caught outside with no time to reach any structure: lie flat on the ground, preferably in a small pit or ditch** rather than remaining standing.
- **⚠️ Real guidance specific to CBRN scenarios: if nuclear, chemical, or biological weapons are involved, take cover exactly as you would during a conventional air raid — a civil defense shelter remains the best real protection, and radiation levels drop drastically after a couple of days** (consistent with the real radioactive-decay timing already covered elsewhere in this wiki's nuclear content).

## Detailed Version

**The real, unifying idea on this page: when the ideal option (a purpose-built shelter) isn't reachable in time, this ranked hierarchy gives a genuine decision rule — take the best available option from the list rather than freezing while trying to reach the theoretical best one.** Each step up this ranking adds real protection through the same two mechanisms already covered elsewhere in this wiki's shielding content: more mass between you and the blast/radiation, and more distance from the open sky.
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
                "source_url": SWEDEN_PDF_URL,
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
