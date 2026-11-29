#!/usr/bin/env python3
"""Seeds 1 real page from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 2 (Psychological Preparations) --
mined from the layout-preserved text extraction at
/tmp/nwss_layout.txt.

Checked existing coverage first: the wiki already has comprehensive
general survival psychology content ("Survival Mindset — Psychology
& Stressors," from the SERE Student Handbook) covering fear,
anxiety, depression, and group dynamics in general wilderness/
survival contexts. This page does not repeat that general
framework. What's genuinely distinct here: the specific overlap
between psychological terror symptoms and radiation sickness
symptoms (directly relevant to the already-seeded radiation
sickness pages, which note the same confusion from the opposite
direction), and real historical evidence from actual Hiroshima/
Nagasaki survivors (documented by Dr. Walo von Gregerz, a physician
with direct wartime experience) showing that severe, lasting
psychological breakdown was rare even among actual atomic bomb
survivors -- a real, reassuring data point this wiki didn't have.

SCOPING NOTE: Chapter 3 (Warnings and Communications) was also
reviewed but not seeded -- it is almost entirely a description of
the specific 1980s U.S. official nuclear attack warning
infrastructure (NAWAS, the Emergency Broadcast System, specific
1986 EMP-hardening statistics for radio stations), long since
superseded by modern systems (Wireless Emergency Alerts, IPAWS).
Presenting that obsolete infrastructure description as current
guidance would be actively misleading.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_psychology.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Nuclear Attack Psychology — Real Historical Evidence & the Terror/Radiation-Sickness Mix-Up",
        "section": "reference",
        "tags": ["survival-psychology", "nuclear-fallout", "myth-busting"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Complements the existing Survival Mindset — Psychology & Stressors page (general survival psychology) with 2 things specific to a nuclear scenario: real historical evidence of how actual atomic bomb survivors held up psychologically, and a real, practical mix-up worth knowing in advance.**

## ⚠️ Real, Practical Warning: Terror Can Mimic Radiation Sickness

**⚠️ Real, important and genuinely useful fact: anxiety, fear, and terror can produce physical symptoms nearly identical to radiation sickness — nausea, vomiting, extreme trembling, diarrhea.** One real expert source, a physician with direct wartime clinical experience, describes psychological terror as "explosively contagious" — it can spread through a group of people the same way panic does, making the physical symptoms it produces look even more like a real medical event.

**Real, practical implication: without a working radiation meter, don't assume the worst the moment these symptoms appear** — the existing Radiation Sickness — Kearny's Real Dose-Response Thresholds page makes the same point from the radiation side: real radiation sickness symptoms can be genuinely indistinguishable from ordinary fear/stress symptoms without an actual measured dose to go by.

## ⚠️ Real, Reassuring Historical Evidence

**⚠️ Real, documented finding from actual Hiroshima and Nagasaki survivors: open panic or extremely disorganized behavior occurred only in exceptional cases among the hundreds of thousands who lived through those attacks.** **Real, additional finding: serious, permanent psychological harm was rare afterward too** — consistent with how people held up after large-scale conventional bombing campaigns in the same war.

**⚠️ Real, important context: the actual survivors studied had suffered a notably HIGHER proportion of severe burns than most people today would expect to face**, since they had no advance warning or shelter at all. **This makes the real, reassuring finding more significant, not less** — if psychological resilience held up that well under genuinely worse physical circumstances than most prepared people would face, it's a real, meaningful data point for anyone trying to gauge whether psychological breakdown is actually likely.

## Real, Normal Psychological Patterns Worth Recognizing

**Terror (distinct from ordinary fear) develops in two real stages when danger is severe or unexpected enough: first apathy (indifference to one's own safety, inability to act), then a compulsion to flee.** **⚠️ Real, useful counterpoint: the MOST common real reaction to extreme danger isn't terror at all — it's a kind of emotional numbing ("emotional paralysis") that can actually be helpful, letting a person think clearly and act effectively by not being overwhelmed by horrifying sights or compassionate distress in the moment.** Recognizing this numbed state as a real, often-adaptive response — not a sign that something is wrong with you — is itself useful.

## Detailed Version

**The real, unifying idea on this page: the biggest psychological risk after a nuclear event may not be the event itself, but mistaking ordinary fear/terror symptoms for a medical emergency (or vice versa) without the real information (a working radiation meter, knowledge of what actual survivors experienced) needed to tell them apart.** Both the symptom-overlap warning and the historical survivor evidence point to the same practical lesson: get real information before assuming the worst, whether that worst is "this is radiation sickness" or "psychological collapse is inevitable."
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
