#!/usr/bin/env python3
"""Seeds 2 real pages from the LDS Preparedness Manual (community-
compiled; this content credited to Kenneth B. Moravec) -- mined
from the real text layer extracted to /tmp/LDS-Preparedness-Manual.txt.

Checked existing coverage first: no pandemic-preparedness strategy
or household-quarantine-procedure content exists anywhere in the
wiki.

SCOPING NOTE: the source's "Facts About Avian Flu" section is
specifically dated (H5N1-era mortality statistics, Tamiflu
availability claims, a specific pandemic-threshold framing from the
mid-2000s bird flu scare) -- none of that disease-specific factual
content is reproduced, since presenting it as current fact would be
misleading. What IS seeded is the real, lasting PROCEDURAL content:
the critical distinction between quarantine (biological, lasts
days to months, requires fresh air) and shelter-in-place (chemical/
nuclear, short-term, requires an airtight seal) -- and a structured,
pre-symptomatic household isolation strategy that doesn't depend on
which specific pathogen is involved.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_pandemic.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Household Quarantine — Real Procedure & the Critical Chemical-vs-Biological Distinction",
        "section": "emergency",
        "tags": ["quarantine", "pandemic-preparedness", "household-isolation"],
        "risk_level": "high",
        "body_markdown": """## ⚠️⚠️ Read This First — The Single Most Important Distinction

**⚠️ Real, critical warning: do NOT seal your home with duct tape and plastic for a biological quarantine — you will run out of breathable oxygen within a short time.** **That airtight-sealing technique is specifically for a CHEMICAL event, where you only need to hold a seal for 1-2 hours.** **A biological quarantine is fundamentally different: it typically lasts days, weeks, or even months — you need to actually keep breathing fresh air the whole time, which means going outside into your own yard is fine. What you must avoid is breathing the SAME air as an infected person, not fresh outdoor air itself.**

## Real Reason to Quarantine

**Quarantine responds to a biological threat specifically — not chemical or nuclear, which call for short-term shelter-in-place sealing instead** (see the existing Hazardous Materials Release & Nuclear Power Plant Emergencies page for that different technique). **A proper quarantine protects you by controlling WHO and WHAT you come into contact with, not by sealing out the air itself.**

## ⚠️ Real, 3-Stage Quarantine System

**Stage 1 (most common/basic): go home, lock the doors, and stay there.** **⚠️ Real, specific rule: you can go out into your own front or back yard and breathe freely — just don't breathe air shared with anyone who might be infected.** **⚠️ Real, specific distance: keep a minimum of 20 feet between yourself/your household and anyone known or suspected to be infected.** Anyone (including certain animals, depending on the specific biological threat) who may have been in a possibly-infected area should be kept separately quarantined until cleared or until the relevant incubation period has fully passed — **real, important reminder: most biological threats don't show symptoms for several days after exposure**, so a lack of visible symptoms isn't the same as being cleared.

**⚠️ Real, specific caregiver protective equipment, if someone truly must care for an infected family member (the source acknowledges this is sometimes practically unavoidable, e.g., a mother caring for a sick child): a disposable non-breathable Tyvek-type suit, a tight-fitting N-95 or N-100 mask with 2 straps (a better mask with a biological filter is preferable if available), and latex or rubber gloves — all treated as single-use and disposed of properly afterward.** **⚠️ Real, important discipline: minimize actual exposure time to the bare minimum even with this equipment on**, and remain in Stage 1 quarantine (no store, work, church, school — genuinely stay home) for the full real duration the specific threat requires.

**Stage 2 (more serious):** being near the threat, even behind a locked door, poses a more serious real risk — a full gas mask with a biological filter replaces the simple N-95 at this stage. **Real guidance: wait for official warnings before deciding you need to escalate to this level.**

**Stage 3 (most serious):** requires a full protective suit. **⚠️ Real, important point: the source is explicit that an ordinary citizen should never need to be involved in a situation requiring this level** — this is squarely in professional/hazmat-team territory.

## Real Technique If You're Uncertain About Your Own Exposure

**⚠️ If you're not sure whether you yourself have been exposed, quarantine yourself separately from the rest of your own family** — a garage or a specially set-apart room in the house — until you're confident one way or the other, rather than risking exposing your whole household while unsure.

## Detailed Version

**The real, most important idea on this page: quarantine and shelter-in-place solve 2 genuinely different problems and use opposite techniques — sealing your home airtight works for a brief chemical exposure but would suffocate you over the days-to-months timescale a real biological quarantine requires.** Confusing the two, and sealing a home for what's actually a biological threat, is exactly the kind of well-intentioned mistake this page exists to prevent.
""",
    },
    {
        "title": "Pre-Emptive Household Isolation — A Real Pandemic Strategy",
        "section": "reference",
        "tags": ["pandemic-preparedness", "household-isolation", "infectious-disease"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**A real, structured strategy for sequestering a household BEFORE an infectious outbreak actually reaches your community — distinct from the reactive Household Quarantine page, which covers what to do once a threat is already present nearby.**

## ⚠️ Real, Core Idea: Treat the Outside World as Infected Before It's Confirmed

**⚠️ Real, important timing principle: the strategy works best when implemented BEFORE the infection actually hits the community** — schools, meetings, and public venues ideally get cancelled or avoided before the outbreak starts locally, not after.

## Real Household-Level Actions

- **Children stay home from school and don't play with friends outside the household.**
- **Parents work from home as much as realistically possible.**
- **The family avoids public events entirely** — sporting events, cultural events, religious services, and similar gatherings.
- **⚠️ Real, critical discipline: if any family member genuinely must leave the sequestered home, they need to be educated and committed to maintaining real protective measures while out, and on return** — a single unprotected exposure defeats the purpose of sequestering everyone else.

## ⚠️ Real, Important Framing for Parents

**⚠️ Real, central point worth internalizing: the household is only as safe as its weakest link — safety holds only as long as EVERY family member stays protected and doesn't bring the infection home.** This is exactly why the plan treats "someone has to leave the house" as a real, serious event requiring real protective equipment and protective behavior, not a routine errand.

## Real, Important Note on Children Specifically

**⚠️ Real, important risk factor: children are flagged as a genuinely higher-risk transmission point — less-than-ideal hygiene habits, close contact with others in enclosed settings (like classrooms), and inconsistent handwashing all contribute.** Real response: keep children sequestered within the family group, isolated from others who might be infected, and trained at their own level in basic self-protection.

## Real, Important Point: This Doesn't Require Official Support

**⚠️ Real, genuinely empowering fact: this plan can be implemented by a single family or individual without waiting for government or community backing** — it works as long as the household is willing to actually maintain the separation it requires. Community-level support (official encouragement, coordinated school/venue closures, protective equipment for essential workers) helps, but isn't a prerequisite for a family protecting itself.

## Detailed Version

**The real, unifying idea on this page: this is fundamentally a PRE-EMPTIVE strategy, not a reactive one — the real protective value comes specifically from starting sequestration before the infection is already circulating locally, since by the time a household reacts to visible community spread, meaningful exposure may have already occurred.** This is exactly why the plan emphasizes early timing and total family-unit commitment over partial or delayed measures.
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
