#!/usr/bin/env python3
"""Seeds 3 real pages from the LDS Preparedness Manual (a community-
compiled preparedness manual; this specific content is credited to
Alan T. Hagan) -- mined from the real text layer extracted to
/tmp/LDS-Preparedness-Manual.txt.

Checked existing coverage first: nothing in the wiki covers oxygen
absorbers, long-term dry-food storage container selection, or the
specific real material trade-offs (HDPE vs. PETE vs. Mylar) for
home food storage -- despite extensive existing content on food
procurement/foraging/butchering, nothing addresses this specific,
genuinely technical, calculation-based long-term storage logistics
topic at all.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_food_storage.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Oxygen Absorbers — Which Foods Actually Need Them",
        "section": "reference",
        "tags": ["food-storage", "oxygen-absorbers", "long-term-storage"],
        "risk_level": "low",
        "body_markdown": """## Quick Version

**An oxygen absorber is a small packet that chemically binds free oxygen (by oxidizing fine iron particles into iron oxide), removing it from a sealed container — this blocks oxidative rancidity and starves insects/fungi/aerobic bacteria of the oxygen they need.** **⚠️ Real, important limitation: the packets themselves have a short real shelf life — roughly 6 months from manufacture (for the type that doesn't need an external moisture source) — so use them while fresh rather than stockpiling them indefinitely.**

## ⚠️ Real Guide: Which Foods Actually Benefit

**⚠️ Real, important fact: NOT every food benefits from oxygen absorbers — using them unnecessarily wastes money and packets.**

- **Not particularly needed: unprocessed whole grains (wheat, corn, rye) if you'll use them within about 5 years, and most beans/peas** — these just aren't oxygen-sensitive enough on that timeline to need them (though an absorber can still help deter weevil infestation as a side benefit).
- **⚠️ Real, genuinely benefit from them: processed or high-fat grains and legumes (oats, barley, brown rice, soybeans, peanuts, split peas) kept more than a year, plus whole-grain products (whole wheat flour, rolled oats).**
- **Refined grain products (white rice, white flour, degerminated cornmeal) keep fine for about a year or more WITHOUT absorbers**, as long as they're kept dry and protected from weevils.
- **Dry milk, dry eggs, dry meats, and virtually any dehydrated or freeze-dried food genuinely benefit.**

## ⚠️⚠️ Real, Critical Warning: When NOT to Use Them

**⚠️ Never use oxygen absorbers with foods that have easily transferable fat content on the surface, or with anything high in moisture or containing free liquid** — these need real pressure canning or boiling-water-bath canning instead, not an oxygen absorber.

## ⚠️ Real, Specific Chemistry Warning

**⚠️ Real, important manufacturer guidance (both Multisorb and Mitsubishi): don't use oxygen absorbers in a high-carbon-dioxide environment** — the absorber material will bind CO2 as well as oxygen, and can run out of real capacity before all the oxygen in the container has actually been removed.

## Detailed Version

**The real, most useful idea on this page: matching the tool to the actual food is what makes oxygen absorbers worthwhile — unprocessed whole grains you'll rotate through in a few years don't need them at all, while high-fat or already-processed foods you want to keep for years genuinely do.** Skipping this real distinction either wastes absorbers on food that didn't need them, or — more seriously — skips them on food that will go rancid or get infested without that protection.
""",
    },
    {
        "title": "Oxygen Absorbers — Real Sizing Calculation & Practical Handling",
        "section": "reference",
        "tags": ["food-storage", "oxygen-absorbers", "long-term-storage"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Builds on the existing Oxygen Absorbers — Which Foods Actually Need Them page with the real math for sizing absorbers correctly, plus practical handling notes that prevent real, common mistakes.**

## ⚠️ Real Sizing Calculation

**Absorber capacity is rated in milliliters of oxygen absorbed. Real, specific container-volume conversions:**

| Container | Volume |
|---|---|
| Pint jar (16 fl oz) | 475 mL |
| Quart jar (32 fl oz) | 950 mL |
| Half-gallon jar (64 fl oz) | 1,900 mL |
| #10 can (112 fl oz) | 3,300 mL |
| One gallon jar (128 fl oz) | 3,800 mL |
| Five gallon pail (640 fl oz) | 19,000 mL |
| Six gallon pail (768 fl oz) | 22,800 mL |
| Fifty-five gallon drum (7,040 fl oz) | 208,175 mL |

**⚠️ Real formula: container volume (mL) × 0.21 (since oxygen is 21% of air) = mL of oxygen in the EMPTY container.** Example: a quart jar (950 mL) × 0.21 = 199.5 mL of oxygen when empty.

**⚠️ Real, 3 practical rules for estimating remaining air space once food is actually packed in (exact remaining air volume is genuinely hard to determine otherwise):**
1. **Foods with a lot of open space between particles** (pasta, instant dry milk, instant potato flakes, chunky dehydrated foods, cold cereal): **use HALF the container's volume as the real remaining air estimate.**
2. **Foods that pack more densely** (non-instant milk, dry eggs, flours/meals, small-kernel grains, fine-particle dehydrated foods): **use ONE-THIRD the container volume.**
3. **Alternative: just use the FULL container volume** — less efficient (you'll use a larger absorber than strictly needed), but it adds real margin against microscopic leaks or slow oxygen infusion through the packaging itself.

## ⚠️ Real Practical Handling Warnings

- **⚠️ Real, important container-sturdiness warning: an oxygen absorber removes real atmospheric pressure (21% of it) from inside a sealed container with nothing replacing that volume — thinner-walled containers (notably HDPE plastic buckets) can partially collapse or buckle from this pressure drop, especially under stacked weight, risking a container failure and a fallen stack.** **Real fix: use a Mylar or other high-barrier liner bag inside thinner containers**, sealing the absorber inside that liner specifically so the pressure drop doesn't stress the outer container's walls.
- **⚠️ Real, practical tip for a partially-used pack of absorbers: if you won't use the rest within about 15 minutes, minimize their air exposure** — heat-seal or vacuum-seal the original bag after pushing out as much air as possible, or transfer them into the smallest airtight jar or can that will fit them.
- **⚠️ Real, lesser-known fact: the absorbing reaction releases a small amount of heat** — trivial for one packet, but packets piled on each other during active use can warm each other and accelerate (and waste) their own absorbing capacity before you've even sealed the container. **Real fix: spread packets out on a tray, not stacked, while actively working with them.**

## Detailed Version

**The real, most important idea on this page: oxygen absorbers are a genuinely precise tool, not a "throw one in and hope" product — correctly estimating container volume and remaining air space, protecting containers from the pressure drop they create, and handling unused packets correctly are all real, specific steps that determine whether you actually get the extended shelf life the absorbers are capable of providing.**
""",
    },
    {
        "title": "Choosing Food Storage Containers — Real HDPE vs. PETE vs. Mylar Guidance",
        "section": "reference",
        "tags": ["food-storage", "storage-containers", "long-term-storage"],
        "risk_level": "low",
        "body_markdown": """## Quick Version

**A food storage container needs to do 4 real jobs: block outside moisture/oxygen/heat/light/pests, survive handling, keep microorganisms out, and withstand any heat/pressure processing — and the 3 most common real options (HDPE buckets, PETE bottles, aluminized Mylar) each handle these jobs differently.**

## ⚠️ Real Material 1: HDPE (High-Density Polyethylene) — Most 5/6-Gallon Buckets

**Real properties: moderately rigid, good resistance to fats/oils/moisture/impacts, fair acid resistance — but a relatively POOR barrier to oxygen specifically.**

**⚠️ Real, practical guidance on suitability: whole grains and most legumes aren't delicate enough to need better protection, and will keep for years in a tightly sealed HDPE bucket alone.** **⚠️ Real, important exception: high-fat legumes (peanuts, soybeans) are more oxygen-sensitive and benefit from extra protection; dry milk powder specifically might show real quality decline within just a year in HDPE alone.**

**Real options if you want to use HDPE for an oxygen-sensitive food long-term:** put it on a shorter rotation/use cycle than the packaging's limit, add a second gas barrier (a Mylar liner) inside the bucket, or periodically reopen and refresh/replace the oxygen absorber.

## ⚠️ Real Material 2: PETE/PET Plastic — Recycled Soda & Juice Bottles

**⚠️ Real, genuinely useful fact: ordinary soda, juice, and some water bottles are PETE plastic, available for free reuse in nearly every home.** **Real properties: good barrier against both oxygen AND moisture — properly cleaned, with an intact screw-on lid, PETE bottles work for storing nearly any food, provided they're kept in a dark location** (since PETE is nearly always transparent to light).

**⚠️ Real, notable combination: PETE plus an oxygen absorber is effectively a complete dry-pack canning system on its own.** **Real limitations: container volume is typically capped around 1 gallon, and the sides can flex enough under an absorber's pressure drop to make stacking awkward** — laying bottles on their sides solves this in practice.

## Real Material 3: Aluminized Mylar — Best Overall Barrier

**Plain Mylar (a polyester film) alone has only moderate moisture/oxygen resistance — but laminated with aluminum foil, it becomes a genuinely excellent long-term storage barrier**, with a sealant-plastic layer bonded to the other side so it can be formed into bags or heat-sealed shut. **Real, practical summary: this combined-materials approach achieves barrier properties neither material has on its own**, making it the real standard choice for serious long-term dry-pack storage.

## Real, General Container Requirements (Any Material)

**A genuine food-grade container needs to:**
1. **Block outside moisture, oxygen, and — depending on the food — heat, cold, light, insects, and rodents.**
2. **Survive normal handling and shipping without damage.**
3. **Keep outside microorganisms from reaching the contents** (critical for wet-pack foods specifically — canned vegetables, fruits, meats).
4. **Withstand whatever temperature/pressure processing it will be exposed to** — this is exactly why purpose-built canning jars are recommended over reused mayonnaise jars for home canning: canning jars are made heavier specifically to survive high-heat processing and handling, which ordinary food jars aren't designed for.

## Detailed Version

**The real, unifying idea across all 3 materials: there's no single "best" container — HDPE is cheap and good enough for grains you'll rotate reasonably soon, PETE is free (recycled) and genuinely excellent when combined with an oxygen absorber for smaller quantities, and aluminized Mylar is the real top choice when maximum shelf life for oxygen-sensitive food in larger quantities actually matters.** Picking the right one depends on matching the container's real barrier properties to how oxygen-sensitive the specific food is and how long you actually intend to store it.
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
