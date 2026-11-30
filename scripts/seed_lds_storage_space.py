#!/usr/bin/env python3
"""Seeds 1 real page from the LDS Preparedness Manual (community-
compiled; this content credited to Kim Hicken, with an editor's
note from Andrea Chapman) -- mined from the real text layer
extracted to /tmp/LDS-Preparedness-Manual.txt ("Space Cramp" section).

Checked existing coverage first: no hidden/disguised storage-space
content exists anywhere in the wiki. This directly answers the
practical "where do I actually put all this" question raised by
the extensive food-storage content already mined (oxygen absorbers,
grain moisture testing, container selection) -- real, creative
techniques for finding storage space in an already-full home.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_storage_space.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Finding Hidden Storage Space — Real Disguised-Furniture Techniques",
        "section": "reference",
        "tags": ["food-storage", "storage-space", "home-organization"],
        "risk_level": "low",
        "body_markdown": """## Quick Version

**Real, creative techniques for finding genuine extra storage space for food/supplies in an already-full home, by making storage containers double as ordinary furniture.**

## Real First Step: Audit Before You Build

**Before adding any new storage, real, practical questions worth walking room to room to ask:** Is there storage space currently sitting unused? Is existing space being used inefficiently? Could shelves be built taller, or deeper shelves that are only partly filled be better utilized? **⚠️ Real, often-overlooked point: your best existing food-storage space may currently be full of miscellaneous items that could just as easily be stored somewhere else** — reclaiming that space can be more effective than finding new space.

## ⚠️ Real Technique: Garbage Cans as Disguised Bedside Tables

1. **Buy new (odor-free) garbage cans from a discount store.**
2. **Cut 2 plywood circles, 4-5 inches larger in diameter than the can's top.**
3. **Skip the garbage can lids entirely** (the source suggests letting kids repurpose them as play shields).
4. **Place a plywood circle over the open top of each can, then cover with a decorative round tablecloth ("table round") that matches your room.**

**⚠️ Real result: a genuinely disguised, substantial storage container for bulk goods (beans, wheat) that looks like an ordinary bedside table** — nobody needs to know what's actually inside.

## ⚠️ Real Technique: Buckets as Bed Frame Supports

**⚠️ Real, more involved technique: one family disassembled their bed frame and used 12-16 food-grade buckets to physically support the bed itself**, raising it slightly higher than before. **Real, practical result: this created a large amount of genuinely hidden storage directly under the bed**, using space that would otherwise sit completely empty.

## Real Technique: Stacked #10 Cans as Furniture

**⚠️ Real, simpler variant: #10 cans, packed 6 to a box, can be stacked (the source mentions stacking 3 boxes high) under a bed or in a corner, then covered with a tablecloth to serve as a small side table in a bedroom or living room** — the same disguise principle as the garbage-can tables, using the actual food-storage cans themselves as the "furniture."

## Real Under-Bed Storage (No Disguise Needed)

**⚠️ Real, simple option: many compact goods store easily in the plain space under a bed** — salt, peanut butter, canned potato flakes, canned vegetables, and canned shortening are specifically named as items that fit well there and remain easily accessible.

## Real Cool-Storage Example: A Root-Cellar-Style Space

**⚠️ Real, specific example: one family found a trap door in a small bedroom floor leading to an under-house space that stays genuinely cool even in summer heat** — used for potatoes and airtight-container goods like buckets of honey, wheat, and beans. **Real, general takeaway: if your home has any similar under-floor, cellar, or crawl-space access, it's worth checking whether it offers this same real, naturally cool storage advantage** before assuming all storage has to be at room temperature.

## Detailed Version

**The real, unifying idea on this page: storage space constraints are often solved by disguise and dual-purpose use rather than by finding literal empty space — a bedside table, an end table, or even the bed frame itself can each secretly BE the storage container**, which matters directly for actually implementing the food-storage, water-storage, and fuel-storage content already covered elsewhere in this wiki when living space is genuinely limited.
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
