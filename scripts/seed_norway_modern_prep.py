#!/usr/bin/env python3
"""Seeds 3 real pages from Norway's official civil-defense brochure
"How you can play your part in Norway's emergency preparedness"
(Norwegian Directorate for Civil Protection, DSB) -- mined from the
real text layer extracted to /tmp/Norway-One-Week-Preparedness-Guide.txt.

A modern (current, as of this writing) official civil-defense guide
-- genuinely different in character from the military manuals mined
so far, which predate or don't address several distinctly modern
civilian-disaster concerns. Checked existing coverage first: none
of financial/payment resilience, crisis-misinformation resilience,
or modern siren/communication-backup content exists anywhere in
the wiki.

SCOPING NOTE: most of the brochure's water/food/heating/hygiene
basics substantially overlap content already covered from other
sources (water storage quantities, bleach disinfection ratios,
general hygiene) and are not re-seeded. The real water-heater-as-
emergency-source tip and the "preparedness buddy" mutual-aid concept
are folded into the communication/backup page below rather than
given their own pages, since they're each too short alone to
justify a separate page.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_norway_modern_prep.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
NORWAY_PDF_URL = "/files/pdfs/Survival/Norway-One-Week-Preparedness-Guide.pdf"

PAGES = [
    {
        "title": "Financial Resilience During a Crisis — Real Modern Prep Advice",
        "section": "reference",
        "tags": ["financial-preparedness", "crisis-planning", "payment-systems"],
        "risk_level": "low",
        "body_markdown": """## ⚠️ Read This First

**Real, modern civil-defense advice directly from Norway's official emergency-preparedness guidance: being unable to pay for things is a real, distinct crisis risk most physical-survival preparation doesn't address at all.**

## ⚠️ Real, Specific Risks to Payment Systems

**⚠️ Real, official framing: even normally secure and reliable payment systems can fail during a crisis — from digital attacks, human error, system faults, or a power failure.** This isn't a hypothetical edge case; it's specifically called out as a real planning concern by a national civil-defense authority.

## Real, Practical Steps

- **Hold several different payment cards** — debit and/or credit cards from different banks, so a single bank's outage doesn't leave you with zero working payment method.
- **⚠️ Real, specific advice: keep some cash at home, in varied and smaller denominations** — scaled to your household size and the kind of purchases you'd realistically need to make. Small denominations matter specifically because exact change may not be available if electronic payment is down everywhere.
- **Keep accounts at more than one bank** — real, simple protection against one institution's technical problems leaving you with no accessible funds at all.

## Real, Practical Evacuation Tie-In

**⚠️ Real, specific reminder worth cross-referencing with any evacuation checklist: if you have to leave home at short notice, bank cards and cash are explicitly listed alongside warm clothing, ID documents, medicines, and a phone as real, essential grab-and-go items** — not an afterthought.

## Detailed Version

**The real, unifying idea on this page: most survival preparation focuses on physical needs (water, food, shelter, warmth) and treats "can I actually pay for things" as someone else's problem — but a national civil-defense authority treats it as a real, first-class planning concern in its own right.** Diversifying across cards, banks, and physical cash is a real, low-cost way to make sure a purely financial-system disruption doesn't compound a physical crisis you're otherwise well-prepared for.
""",
    },
    {
        "title": "Staying Informed During a Crisis — Real Misinformation Resilience",
        "section": "reference",
        "tags": ["crisis-communication", "misinformation", "information-literacy"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Real, modern civil-defense guidance on a genuinely distinct risk most older survival manuals don't address at all: false information spreading during a crisis, and why it matters as much as physical preparedness.**

## ⚠️ Why This Is a Real, Specific Danger

**⚠️ Real, official framing: crisis situations are inherently confusing, which creates fertile ground for both honest misunderstanding AND deliberate disinformation.** **Real, important point: hostile parties can knowingly spread false information specifically to destabilize society during a crisis** — this isn't just random rumor, it can be a deliberate tactic. **The information you receive directly shapes the choices you make, which is exactly why evaluating it carefully is a real safety behavior, not just intellectual caution.**

## Real, Practical Steps for Evaluating Information

- **Get information from public authorities and editorially-controlled journalistic media** (outlets bound by real journalistic standards/codes of ethics) as your primary real sources.
- **⚠️ Real, specific red flag: be especially skeptical of any information that feels surprising, frightening, or makes you angry** — these emotional reactions are exactly what makes false information spread fastest, which is precisely why they deserve extra scrutiny rather than being taken at face value.
- **Check who is actually behind a piece of information** — some sources knowingly spread incorrect information for their own purposes.
- **⚠️ Real, modern-specific caution: be aware that text, audio, images, and video can all be manipulated** — "I saw it with my own eyes" is a weaker real verification standard than it used to be.
- **Think before sharing information with others** — passing along something unverified spreads the same real risk to people who trust you as their source.

## Detailed Version

**The real, unifying idea on this page: in a crisis, bad information can be as dangerous as a physical hazard, because it directly drives the real decisions you make about shelter, evacuation, resources, and who to trust.** The specific real tell — content that provokes a strong emotional reaction (fear, anger, surprise) — is worth treating as a deliberate prompt to slow down and verify, not a reason to act or share faster.
""",
    },
    {
        "title": "Modern Warning Signals & Emergency Communication Backup — Real Norwegian Civil-Defense Guidance",
        "section": "reference",
        "tags": ["warning-signals", "emergency-communication", "mutual-aid"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Real, current (not Cold-War-era) civil-defense guidance on siren meanings and staying connected when normal communication fails — genuinely different and more current than the 1980s U.S. warning-system content reviewed (and skipped as obsolete) from other sources in this wiki.**

## ⚠️ Real, Current Siren Signal Meanings

**⚠️ Real, specific pattern worth memorizing: 3 series of wailing siren, with a 1-minute pause between each series, means "Important notice — seek information" (turn on the radio/check official channels).** **⚠️ Short, repeated siren intervals for about 1 minute means "Danger, risk of attack — seek cover" immediately.** **A continuous 30-second siren tone means the danger has passed.**

**⚠️ Real, important caveat: exact siren patterns and their meanings are set by each country/region's own civil-defense authority — if you're not in Norway, check your own local authority's current system rather than assuming these exact patterns apply** (this is also why the equivalent 1980s U.S. system was excluded elsewhere in this wiki as obsolete — systems genuinely change over time, and acting on an outdated pattern is itself a real risk).

## Real Communication Backup Plan

- **A battery-powered, wind-up, or solar-rechargeable radio is real, resilient backup** when power and cell networks fail — official emergency broadcasts are specifically designed to keep functioning through exactly this kind of outage.
- **Keep a power bank charged, and charge your phone in a car if home power is out.**
- **⚠️ Real, practical tip: if mobile data/calls aren't working but you still have Wi-Fi, check whether your phone can make Wi-Fi calls, or whether you have internet-based messaging apps that don't need a cell signal.**
- **⚠️ Real, useful backup: check whether a family member or neighbor has a mobile plan with a DIFFERENT carrier than yours** — one network failing doesn't mean all of them are down.
- **Keep a paper list of important phone numbers** — useful if you need to borrow someone else's phone and your own contacts aren't accessible.

## ⚠️ Real, Overlooked Emergency Water Source: Your Water Heater

**⚠️ Real, practical tip: your home's water heater tank holds a real, usable reserve of water for hygiene purposes (not drinking) during a water-supply failure — unplug the heater first, then drain it from the valve at the bottom.**

## Real "Preparedness Buddy" Concept

**⚠️ Real, structured mutual-aid idea worth adopting: identify a specific "preparedness buddy" — someone you've actually discussed real roles with in advance** (who might need help, who can give help, and with what specifically — first aid, translation, a spare phone on a different network, equipment loans, shared cooking). **This turns "neighbors should help each other" from a vague hope into a real, pre-arranged plan two or more households can actually act on when something happens.**

## Detailed Version

**The real, unifying idea on this page: staying informed and connected during a crisis isn't just about having one backup device — it's about layering several independent, genuinely different channels (siren awareness, battery radio, charged power bank, alternate-network phone access, a prearranged human buddy) so that no single point of failure cuts you off entirely.**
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
                "source_url": NORWAY_PDF_URL,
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
