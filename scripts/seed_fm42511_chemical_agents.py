#!/usr/bin/env python3
"""Seeds 2 real pages from FM 4-25.11 (First Aid, Dec 2002 tri-
service manual: Army/Navy/Air Force) Chapter 7 (First Aid in a
Nuclear, Biological, and Chemical Environment) -- mined from the
native text layer extracted to /tmp/fm42511.txt (no OCR needed).

Checked existing coverage first. The wiki already has real content
on nerve agent/organophosphate poisoning (from the SF Medical
Handbook), but blister agents, choking agents, and cyanogen (blood)
agents were not covered anywhere. Chlorine specifically (one of the
choking agents) has genuine civilian relevance beyond chemical
warfare -- chlorine gas leaks from water-treatment or pool-chemical
accidents are a real, documented civilian hazard.

SCOPING NOTE: this same chapter's Incapacitating Agents, Biological
Agents, Toxins ("yellow rain"), and Nuclear Detonation sections were
reviewed but not seeded -- incapacitating-agent care is thin/niche
and only reachable via already-covered general supportive-care
principles; biological agents and nuclear detonation sections in
this chapter are themselves thin (pointing to "treat observable
symptoms" without further real detail); and the toxins section
describes a historically disputed and narrow chemical-warfare claim
(alleged "yellow rain" mycotoxin attacks) of low real relevance to
this wiki's civilian audience.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fm42511_chemical_agents.py [--base-url http://localhost:8085] [--dry-run]
"""
import argparse
import os
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parent.parent
FM42511_PDF_URL = "/files/pdfs/Medical/FM-4-25-11-First_Aid.pdf"

PAGES = [
    {
        "title": "Blister Agents & Choking Agents — Real Signs & the 1-Minute Decontamination Window",
        "section": "emergency",
        "tags": ["chemical-exposure", "blister-agents", "chlorine-gas"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Covers real first aid for blister agents (mustard, lewisite) and choking agents — the latter includes chlorine, which has genuine civilian relevance beyond chemical warfare: chlorine gas leaks from water-treatment plants, pool-chemical storage, or household bleach-plus-ammonia mixing are a real, documented hazard.**

## ⚠️ Blister Agents (Vesicants) — Real Signs

**Real, important distinction: lewisite and phosgene oxime (CX) cause immediate, intense pain on contact — but mustard agents cause NO initial pain at all.** **⚠️ Real, dangerous consequence: with mustard specifically, signs of real injury may not appear for several hours after exposure** — the absence of pain is not reassurance. Once they do appear: inflammation and blisters that are actually burns, with severity directly tied to how concentrated the agent was and how long it stayed in contact with skin. High-concentration exposure can also cause vomiting and diarrhea.

## ⚠️⚠️ The Real, Critical Decontamination Window

**⚠️ Real, absolute rule: decontaminate exposed skin within 1 minute of contact if at all possible — this short window is what actually determines whether a burn forms.** **⚠️ Real, equally important counter-rule: once blisters have actually formed, do NOT attempt to decontaminate that skin — the agent has already been absorbed, and there's no further benefit, only added pain.** Instead, cover blisters loosely with a dressing and secure it. **Real, important threshold: blistering over a wide area of the body counts as a serious burn — this needs real medical help immediately, not home management.**

## Real Choking Agents (Lung-Damaging Agents)

**This category includes phosgene, diphosgene, chlorine, and chloropicrin.** **Real signs:** tearing, coughing, choking sensation, chest tightness, nausea/vomiting, headache.

**⚠️ Real, important warning: a smell like newly-mown hay can indicate phosgene specifically — but do NOT rely on smell as your indicator of a chemical exposure**, since many dangerous agents (and dangerous concentrations) can be effectively odorless or the smell can fade due to olfactory fatigue even as exposure continues.

**Real, practical self-aid: if a small amount was inhaled with no symptoms, normal activity can continue — but if breathing difficulty, nausea, vomiting, or unusual shortness of breath on exertion appears, stop activity and rest quietly while arranging medical help.** **⚠️ Real, important danger: death from ordinary brief exposure is unlikely, but prolonged exposure to a high concentration — or delaying getting away from the source — can be fatal**, since lung fluid buildup (pulmonary edema) can continue worsening for hours after the exposure itself ends.

## Detailed Version

**The real, unifying idea across both agent types on this page: the danger isn't always proportional to how much pain or odor you notice at the moment of exposure — mustard's painless onset and phosgene's unreliable hay-like smell both mean the real injury can be developing invisibly while you feel fine.** This is exactly why the real, fixed rules (decontaminate within 1 minute regardless of pain; rest and seek care if ANY of the listed choking-agent symptoms appear, smell or no smell) matter more than how bad things feel in the moment.
""",
    },
    {
        "title": "Cyanide (Blood Agent) Poisoning — Real Signs & the Seconds-Matter Warning",
        "section": "emergency",
        "tags": ["cyanide-poisoning", "chemical-exposure", "toxicology"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**Covers real signs and the critical speed-of-response fact for cyanide (hydrogen cyanide and cyanogen chloride) exposure — these "blood agents" interfere with the body's ability to actually use oxygen, even with normal breathing and blood oxygen levels.**

## Real Signs

**Tearing, irritation of the eyes/nose/throat, a sudden urge to breathe faster that's hard to suppress, nausea, coughing, chest tightness, headache, dizziness, and — in severe cases — unconsciousness.**

## ⚠️⚠️ The Real, Critical Speed Warning

**⚠️ Real, life-or-death fact: hydrogen cyanide acts so fast that within just a few seconds of a serious exposure, a person can lose the physical ability to put on their own protective mask or get themselves to safety.** **⚠️ Real, specific warning sign: a sudden, hard-to-suppress stimulation of breathing, or a smell like bitter almonds, both call for IMMEDIATE action — not a wait-and-see approach.** If a face covering/mask is available, get it on immediately; holding your breath while doing so helps, though the agent itself strongly stimulates the urge to breathe, making this genuinely difficult.

**⚠️ Real, important group-safety point: because this agent can disable someone too fast for them to help themselves, a nearby person should be ready to get a mask onto someone who is suddenly unable to do it themselves.**

**Cyanogen chloride** acts somewhat less explosively fast than hydrogen cyanide but still calls for the same real urgency: mask up immediately at the first sign of eye, nose, or throat irritation rather than waiting for symptoms to worsen.

## Real, Important Follow-Up

**Anyone who suspects cyanide/blood-agent exposure should seek real medical help immediately** — this isn't a self-limiting exposure to simply wait out.

## Detailed Version

**The real, most important idea on this page: with most chemical exposures, there's at least a brief window to react — cyanide is the real exception, where the margin between "notice something is wrong" and "too incapacitated to act" can be just seconds.** This is exactly why recognizing the specific early signs (the bitter-almond smell, the sudden urge to breathe) and reacting instantly — rather than pausing to confirm what's happening — is the single most important real skill for this particular hazard, more than for almost anything else in this wiki.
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
                "source_url": FM42511_PDF_URL,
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
