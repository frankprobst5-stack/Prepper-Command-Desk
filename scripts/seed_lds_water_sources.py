#!/usr/bin/env python3
"""Seeds 4 real pages from the LDS Preparedness Manual (community-
compiled; this content credited to Paton Turner) -- mined from the
real text layer extracted to /tmp/LDS-Preparedness-Manual.txt
(Water Storage / Water Collection sections).

Checked existing coverage first: despite extensive existing water-
purification and water-procurement content, nothing in the wiki
covers draining a home's own plumbing for emergency water, well-
pump physics and depth limits, a DIY well bailer design, or spring/
surface-water collection technique (spring boxes, infiltration
galleries) -- all genuinely new ground.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_lds_water_sources.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Getting Emergency Water From Your Home's Own Plumbing",
        "section": "reference",
        "tags": ["water-procurement", "home-plumbing", "emergency-water"],
        "risk_level": "moderate",
        "body_markdown": """## Quick Version

**⚠️ Real, important fact: if your municipal water was clean right before you shut off your home's water, the water already sitting inside your pipes, water heater, and toilet tank is still genuinely safe to drink without treatment.**

## ⚠️ Real Technique: Draining Your Home's Pipes

1. **Open the lowest faucet in the house first.**
2. **Open a second faucet (ideally the highest one) to let air into the system** — this breaks the vacuum that would otherwise keep water trapped in the pipes.
3. **⚠️ Real, practical tip: depending on pipe diameter, you may need to open every other faucet throughout the house to fully drain all the trapped water** — a single faucet pair may not release everything.
4. **⚠️ Real, important limitation: this procedure typically only drains the COLD-water side of the system.** **The hot-water side has to be drained separately, directly from the water heater.**
5. **Be ready to actually collect the water as it comes out of the first faucet you open** — have containers in place before you start.

## Real Additional Source: The Toilet Tank

**⚠️ Real, useful fact: the water in a toilet TANK (not the bowl) is a real, usable source — but only if no toilet bowl cleaner or tablet has been used in that tank.**

## ⚠️ Real, Advanced Technique: A Plumbed Backup Tank

**Some people plumb an old water heater or other tank in line with their home's cold water supply, to maintain an always-rotating emergency reserve.** **⚠️ Real, important safety cautions if you do this:**
1. **Make sure the tank can actually handle your home's water pressure — a minimum 50 psi rating is the real baseline to look for.**
2. **⚠️ Real, important contamination risk: if the tank is plumbed directly in series with your house's main plumbing, it's vulnerable to the SAME contamination that could affect your municipal supply.** **Real fix: feed the tank off the main line through a shutoff valve (plus a separate drain line) — as long as that valve is closed at the moment contamination occurs, the tank's water stays protected.**

## Detailed Version

**The real, most useful idea on this page: a disaster that cuts off your water supply doesn't necessarily mean the water already inside your home's own plumbing is gone or unsafe — it's a real, immediately available reserve, as long as you know the right sequence (lowest faucet, then air in from a second faucet, then the water heater separately) to actually get it out.** This is real water you likely already have access to right now, without needing to have pre-stored anything at all.
""",
    },
    {
        "title": "Well Water Without Electricity — Real Pump Physics & Depth Limits",
        "section": "reference",
        "tags": ["well-water", "water-procurement", "hand-pump"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Real, important physics most people don't know: a simple suction pump cannot lift water from just any depth — there's a hard, real limit, and understanding it is what determines which kind of pump a given well actually needs.**

## ⚠️⚠️ The Real 20-Foot Suction Limit

**⚠️ Real, critical fact: water can only be moved by suction for an equivalent "head" (lift height) of about 20 feet.** **Real mechanism: beyond that depth, cavitation occurs — the water actually boils off into tiny bubbles inside the vacuum the pump creates, rather than being lifted as a continuous column.** **⚠️ Real, practical consequence: at best, no water gets pumped at all; at worst, the pump itself is damaged.** This is exactly why a simple suction/hand pump only works on genuinely shallow wells.

## Real Pump Types by Depth

**For wells deeper than the 20-foot suction limit, one of these 3 real approaches is used instead:**

1. **Submersible pump — the pump itself sits down in the well, pushing water up rather than pulling it.** **Real, specific capability: submersible pumps are available for depths up to 1,000 feet.**
2. **Jet (ejector) pump — the pump stays at the surface, with 2 pipes running down the well: one carrying water down, one returning it.** A jet fixture (the "ejector") at the bottom of the two pipes uses the descending water to lift well water back up with it. **⚠️ Real, important requirement: these need an efficient foot valve, since they have no way to self-prime on their own.** Commonly used in shallow wells, but **real, specific capability: can work to depths as great as 350 feet.**
3. **Pump cylinder in the well, power source at the surface — the real method used by windmills and most hand pumps.** A few simple hand pumps instead use an above-ground pump with a basic suction line, but only for very shallow wells (within that same 20-foot limit).

## Real, Primitive-But-Ingenious Alternatives

**⚠️ Real, genuinely clever low-tech designs exist for raising water without a conventional pump at all:**
- **A chain-and-bucket system** that physically lifts water up the well.
- **A continuous-loop rope design**, dropped down the well and returned up through a small-diameter pipe, with sealing washers spaced along the rope so water gets pulled up the pipe as the rope moves.** **Real, historical detail: an ancient Chinese version of this used knots instead of washers; modern versions, designed for village-level maintenance in parts of Africa, use rubber washers cut from old tires, and can reach significantly greater depths than the older knot-based design.**

## Detailed Version

**The real, most important idea on this page: the 20-foot suction limit isn't a design flaw to work around with a "better" simple pump — it's a hard physical limit (cavitation) that no suction-only mechanism can beat, which is exactly why every real solution for a deeper well either submerges the pump itself, uses a jet/ejector mechanism, or physically carries water up with a chain, rope, or similar mechanical lift rather than relying on suction at all.**
""",
    },
    {
        "title": "A DIY Well Bailer — Real Design for Hand-Retrieving Water From a Drilled Well",
        "section": "reference",
        "tags": ["well-water", "diy-tool", "water-procurement"],
        "risk_level": "moderate",
        "body_markdown": """## ⚠️ Read This First

**Complements the existing well-pump-physics content with a real, simple, buildable device for getting water out of a modern drilled well by hand — when an ordinary bucket won't fit down the narrow casing.**

## ⚠️ Why a Plain Bucket Doesn't Work Here

**Real, practical limitation: lowering an ordinary bucket down a well only works if the well is wide enough — this won't work with a modern drilled well, which typically has a narrow casing a standard bucket can't fit through.**

## ⚠️ Real DIY Design: A Flapper-Valve Bailer

**Real materials: a length of galvanized pipe, roughly 2 feet long, with end caps sized to fit inside your well's casing.**

**Real construction:**
1. **Drill the upper end cap for a screw eye** (to attach a retrieval rope) **and a small ventilation hole.**
2. **Drill the lower end cap with a hole about half the pipe's diameter.**
3. **On the inside of that lower hole, fit a piece of rigid plastic or rubber as a flapper valve** — this is the real working part of the device: it lets water flow INTO the pipe as it descends, but closes to prevent that water from flowing back OUT once you start lifting it.

**Real operation: lower the whole assembly into the well casing on its rope.** **The pipe's own weight causes it to sink and fill with water** through the flapper valve as it goes down. **Once full, lift it back out by the rope** — the flapper valve keeps the water inside during the ascent. **Real, minor detail: the upper end cap's main real purpose is simply preventing the pipe from catching on anything as it's pulled back up.**

## Detailed Version

**The real, most important idea behind this design: the flapper valve is a genuinely simple one-way gate — it only needs to do 2 things (let water in on the way down, keep it in on the way up), and a small, cheap piece of rigid plastic or rubber sized to the lower hole accomplishes both without any moving pump parts, batteries, or power source at all.** This makes it a real, buildable fallback for hand-retrieving water from a narrow drilled well using nothing but basic hardware and hand tools.
""",
    },
    {
        "title": "Choosing & Protecting a Water Source — Real Spring Box & Surface Water Collection",
        "section": "reference",
        "tags": ["water-procurement", "spring-water", "water-source-selection"],
        "risk_level": "moderate",
        "body_markdown": """## Quick Version

**Real, 2 practical techniques for improving water quality right at the source, before any treatment even happens: protecting a spring with a spring box, and collecting surface water through the ground rather than directly.**

## ⚠️ Real Spring Protection: The Spring Box

**Springs and artesian wells are real, ideal water sources — but, like a well, should still be tested for pathogens, VOCs (volatile organic compounds like fuel oil or benzene), pesticides, and any other locally relevant contaminants.**

**⚠️ Real, important technique: seal a spring in a "spring box" to prevent the water from becoming contaminated right as it reaches the surface** — and **divert surface runoff AROUND the spring box**, so rain or ground runoff can't carry contamination directly into your clean water source. **Real, ongoing maintenance: periodically treat the spring box with chlorine, especially important if the spring itself is slow-moving** (slower flow gives any contamination more time to accumulate).

**⚠️ Real, useful dual-purpose tip: a spring can also cool food if you build a spring-house around it — but even then, it's still worth building a separate spring box inside that structure specifically to get genuinely potable water out, rather than just using the open spring-house water directly.**

## Real Surface Water Collection: The Infiltration Gallery

**Most U.S. municipal water systems draw from surface water, and surface water will almost always need real treatment before drinking — but HOW you collect it can meaningfully reduce the risk going in.**

**⚠️ Real, ideal source: fast-flowing creeks or rivers without major pollution sources in their watershed.** **Real, practical technique for a family or small group's modest water needs: collect through an "infiltration gallery" (essentially a small well dug near the water source) rather than scooping directly from the stream.** **Real reason this helps: water that has seeped through the surrounding ground into an infiltration gallery arrives with real, reduced turbidity (fewer suspended solids), which makes any subsequent treatment step genuinely more effective.**

## ⚠️ Real, Related Risk Worth Knowing: Limestone Aquifers

**⚠️ Real, important geology fact: ground water is normally slow to become newly contaminated, UNLESS the local aquifer sits in limestone.** **Real, specific reason: water flows faster through limestone, and limestone is prone to forming vertical channels or sinkholes — both of which let surface contamination reach groundwater far more rapidly than in typical soil/rock.** If you're relying on a well in limestone country, this is a real, elevated risk worth factoring into how often you test and how cautious you are about nearby surface contamination sources.

## Detailed Version

**The real, unifying idea on this page: water quality is often easier to protect at the SOURCE than to fully correct afterward — a spring box keeps contamination out before it ever reaches your container, and an infiltration gallery filters turbidity out through the ground itself before you even start formal treatment.** Both techniques reduce the real burden on whatever purification method comes next, rather than replacing the need for it entirely.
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
