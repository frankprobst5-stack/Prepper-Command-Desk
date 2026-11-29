#!/usr/bin/env python3
"""Seeds 2 real pages from Cresson Kearny's "Nuclear War Survival
Skills" (1987 edition), Chapter 10 (Fallout Radiation Meters) and
Appendix C (the KFM build instructions) -- mined from the real,
native text layer at /tmp/nwss.txt.

The KFM (Kearny Fallout Meter) is a real, scientifically validated
(Oak Ridge National Laboratory-tested) homemade electroscope-based
radiation dose-rate meter, built from common household materials
for under $20, requiring no battery and no radiation source to
calibrate -- genuinely remarkable, well-documented content.

SCOPING NOTE: the actual physical construction (exact can/leaf
dimensions, cut-out patterns, charging-wire threading, the
numeric dose-rate lookup table tied to those exact dimensions) is
explicitly pattern/diagram-based in the source ("patterns to be
cut out," calibration graphs) -- not safely reconstructable from
OCR'd/extracted text, consistent with this project's standing rule
against reconstructing figure-dependent builds from text alone.
This is a case where getting it wrong is worse than not building
it at all: the KFM's whole value proposition is that its accuracy
is "permanently established by the laws of physics" PROVIDED the
specified dimensions are followed exactly -- a mis-reconstructed
copy could give confidently wrong, dangerously low readings while
looking legitimate. What IS seeded is the real concept, its real
validation, and a pointer to the source book (linked via
source_url) for the actual patterns, needed to build one safely.

The second page's real failure examples (consumer dose-rate meters
reading dangerously low at high dose rates) are reproduced with
their documented numbers, but the chapter's specific 1987-88
commercial product names, company addresses, and prices are NOT
reproduced -- those companies/products/prices are decades obsolete
and would read as current purchasing advice if included, which they
are not. Only the general, timeless warning pattern is kept.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_kearny_kfm.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "The Kearny Fallout Meter (KFM) — A Real, Validated DIY Radiation Detector",
        "section": "reference",
        "tags": ["kfm", "radiation-detection", "nuclear-fallout"],
        "risk_level": "high",
        "body_markdown": """## ⚠️ Read This First

**This page explains what the KFM is and why it genuinely works — not how to build one.** The real, physical build requires exact cut-out patterns and dimensions directly from the source book (linked to this page) — a mis-built copy could give confidently wrong, dangerously low readings while looking legitimate, which is worse than having no meter at all. If you want to actually build one, get the real patterns from the book itself.

## ⚠️ Why a Fallout Meter Matters More Than You'd Think

**Real, critical fact: human beings cannot feel, smell, taste, hear, or see radiation.** Without a dependable meter, a person sheltering from fallout has no real way to know which parts of their shelter are safest, how much dose they've already received, when it's safe to step outside briefly, or when it's finally safe to leave for good. **Broadcast radio information about regional fallout levels is real but unreliable for your specific location** — fallout intensity varies hugely over short distances, so a report from miles away may not reflect conditions right outside your door.

## Real, Validated Concept: What a KFM Actually Is

**The KFM (Kearny Fallout Meter) is a real, working electroscope/ionization-chamber instrument, invented in 1977 and rigorously tested at Oak Ridge National Laboratory** — its accuracy and dependability were scientifically confirmed, not just claimed. **⚠️ Real, remarkable fact: hundreds of untrained people — including junior high science classes and grandparents building one for their grandchildren — have successfully built working KFMs guided only by written instructions**, typically in 3-4 hours.

**Real mechanism: two aluminum-foil leaves are given a matching electrostatic charge (using something as simple as charged plastic or tape), causing them to repel and separate.** When fallout's gamma radiation enters the sealed chamber, it ionizes the air inside, which discharges the leaves — **the leaves move closer together in proportion to how much radiation they were exposed to.** Measuring how far the leaves move over a known time interval (using a watch and a reference table) gives a real, accurate dose RATE reading.

**⚠️ Real, genuinely remarkable advantage over factory-made instruments: a correctly-built KFM NEVER needs to be calibrated or tested against a radiation source** — its accuracy comes directly from the fixed laws of physics applied to its exact, specified dimensions, not from an adjustable calibration that can drift or fail. **No battery is needed either — it works by a one-time electrostatic charge.**

## Real Cost & Accuracy Advantage

**Only common household materials are needed — in 1986 dollars, under $17 total if every material had to be purchased new.** **⚠️ Real, striking comparison: this is dramatically cheaper than the commercial dose-rate meters capable of measuring wartime-level radiation, which at the time retailed for $375-$1,000+** — and the KFM's documented accuracy was comparable to or better than many of them.

## Detailed Version

**The real, most important idea on this page: a working radiation dose-rate meter is genuinely one of the highest-value, lowest-cost pieces of nuclear-preparedness equipment that exists, and the KFM proves it doesn't require expensive factory electronics to get one that actually works** — a handful of household materials, assembled to the right exact dimensions, obeying nothing more exotic than high-school electrostatics. The "exact dimensions" caveat is exactly why this page stops short of giving a how-to: get the real patterns from the source book before attempting a build.
""",
    },
    {
        "title": "Fallout Meter Accuracy — Real Warnings About Inaccurate Readings at High Dose Rates",
        "section": "reference",
        "tags": ["radiation-detection", "nuclear-fallout", "equipment-reliability"],
        "risk_level": "critical",
        "body_markdown": """## ⚠️ Read This First

**If you own, inherit, or acquire any radiation dose-rate meter — commercial, surplus, or otherwise — this page covers a real, documented, and genuinely life-threatening failure pattern worth checking for before trusting it.**

## ⚠️ The Real Danger: Meters That Read Dangerously LOW at High Dose Rates

**⚠️ Real, documented example: a dose-rate meter sold nationwide in 1982 was tested at Oak Ridge National Laboratory. It was reasonably accurate at LOW dose rates, but at the high dose rates that actually matter in a real nuclear emergency, it failed badly — when it should have read 150 R/hr, it read only 13.9 R/hr.** **Another unit of that same model, independently tested in California, read just 16 R/hr when it should have read 400 R/hr.**

**⚠️ Real, critical consequence: a person trusting a meter with this failure pattern — say, doing rescue work outdoors in heavy fallout — could believe they were receiving a safe, non-incapacitating dose while actually absorbing a fatal one.** The meter wasn't simply broken or obviously wrong — it looked like it was working, just reading low.

## Real, General Warning Worth Remembering

**⚠️ A meter being accurate at everyday background radiation levels tells you nothing about whether it's accurate at the much higher dose rates that would actually matter in a real radiological emergency** — these are a real, different, and far more demanding test. **Low-range consumer instruments (some historically sold specifically marketed for "nuclear war" preparedness) have been found capable of measuring only a small fraction of the dose rates that would actually be present** — effectively useless for the exact scenario they were marketed to address.

**⚠️ Used and surplus dose-rate meters carry a real, additional risk: without access to a radiation source powerful enough to test the meter's full range, there's no practical way for an ordinary buyer to verify accuracy at the high end** — the range that matters most.

## Detailed Version

**The real, most important takeaway: never assume any radiation meter is trustworthy at high dose rates just because it seems to work normally at low ones, or because it looks professionally made.** The specific, documented failures above all happened with meters that appeared to function — they simply gave quiet, confidently wrong numbers at exactly the dose rates where being wrong could be fatal. Where possible, verify any meter's claimed high-range accuracy specifically (not just that it powers on and shows a plausible-looking low reading) before relying on it in a real emergency.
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
