#!/usr/bin/env python3
"""Seeds 3 real pages from the OCR'd FM 21-76 (US Army Survival
Manual, 1992/1999) Chapter 16 (Sea Survival) -- mined from the OCR
output cached at /tmp/fm2176.txt.

Checked the existing wiki first: there is NO existing sea/water-
survival content at all -- no shark safety, no seasickness
treatment, no beaching/swimming-ashore technique. This is a
genuine, previously untouched gap, broadly relevant well beyond
open-ocean survival (capsized boat, coastal flooding/evacuation,
swimming ashore from a disabled vessel).

SCOPING NOTE: the chapter also contains extensive, heavily
diagram-dependent content describing specific MILITARY life-raft
equipment (named valve/chamber/ballast components tied to figures
of 7-man and 20-25-man rafts) -- this is both figure-dependent (OCR
preserved only garbled ASCII-art labels) and not practically
relevant to a civilian without that exact equipment, so it is
skipped. The coastal hazard content (coral, specific poisonous/
aggressive fish species, crocodiles) and fishing-technique content
were reviewed but judged lower priority/more niche than the 3
topics seeded here, and are left for a possible future pass.

Idempotent by title, same pattern as the other scripts/seed_*.py files.

Usage:
    python3 scripts/seed_fm2176_sea_survival.py [--base-url http://localhost:8085] [--dry-run]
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
        "title": "Sea Survival — Real Medical Problems (Seasickness, Saltwater Sores & Sun/Glare Injury)",
        "section": "reference",
        "tags": ["sea-survival", "seasickness", "saltwater-sores"],
        "risk_level": "moderate",
        "body_markdown": """## Quick Version

**A raft or small boat produces its own real, distinctive set of medical problems beyond ordinary first aid — motion sickness, skin damage from constant saltwater contact, and glare injury chief among them.**

## ⚠️ Real Seasickness Treatment

**Seasickness (nausea/vomiting from a raft's motion) is more than just unpleasant — it causes real, extreme fluid loss and exhaustion, can spread to others nearby, and the vomit smell/sight can trigger a cycle in the whole group.** **⚠️ Real, worth-knowing fact: vomiting and blood in the water both attract sharks to the raft** (see Shark Safety — Real Avoidance & Attack-Response Rules).

**Real treatment:**
1. **Wash both the person and the raft to remove the sight and smell of vomit** — this alone helps break the cycle for others.
2. **Withhold food until nausea passes** — eating makes it worse.
3. Have the person lie down and rest.
4. **Give seasickness medication if available — real, specific technique: if the person can't keep oral pills down, they can be inserted rectally instead for the body to absorb.**
5. **Real field tricks reported by actual survivors: focusing on the horizon, or rigging a canopy to block the view of the moving water, has helped some people** — swimming briefly alongside the raft has also helped others, though this needs extreme caution given other real hazards in open water.

## Real Saltwater Sores

**These form from a break in skin exposed to saltwater for an extended period — they can scab over and produce pus.** **⚠️ Real, important rule: do NOT open or drain these sores.** Instead: flush with fresh water if available, let them dry, and apply antiseptic if you have it.

## Real Eye/Glare Injuries

**If flame, smoke, or another contaminant gets in the eyes: flush immediately with salt water, then with fresh water if available**, apply ointment if you have it, and **bandage both eyes for 18-24 hours** (longer if damage looks severe). **For simple sun/water glare causing bloodshot, inflamed eyes: a light bandage helps, but real prevention — sunglasses, improvised if necessary — is much better than treating it after the fact.**

## Real Constipation & Difficult Urination

**⚠️ Real, important rule: do NOT take a laxative for raft-related constipation — it will worsen your real dehydration**, which is already a greater threat than the constipation itself. The same logic applies to difficult urination from dehydration: **it's generally best left untreated rather than risking further fluid loss.** Exercise as much as practical and drink water when available instead.

## Real Sunburn

**A serious real problem at sea — remember that reflection off the water causes sunburn even in shade from direct sun overhead.** Stay in shade, keep skin and head covered, and use sunburn cream or lip balm from a first aid kit if available.

## Detailed Version

**The real, unifying theme across every condition on this page: the correct treatment is often LESS intervention than instinct suggests** — don't drain the sores, don't take a laxative, don't force food during nausea. Each of these conditions is already complicated by real, ongoing dehydration risk, and the wrong "obvious" treatment (draining, laxatives) makes that underlying risk worse rather than better.
""",
    },
    {
        "title": "Shark Safety — Real Avoidance & Attack-Response Rules",
        "section": "reference",
        "tags": ["shark-safety", "sea-survival", "swimming-safety"],
        "risk_level": "high",
        "body_markdown": """## Quick Version

**Of several hundred shark species, only about 20 are known to attack humans — but any shark longer than 1 meter is real, worth treating as potentially dangerous.** The most dangerous real species named: great white, hammerhead, mako, and tiger sharks (also gray, blue, lemon, sand, nurse, bull, and oceanic whitetip).

## Real Shark Behavior Worth Knowing

**Sharks near the surface (the ones you're likely to actually see) often show a visible dorsal fin.** **⚠️ Real, important fact: sharks don't need to roll onto their side to bite — some larger species' jaws sit far enough forward to bite a floating object head-on, without twisting.** **Real, acute senses: smell (blood draws them in) and vibration (a struggling swimmer, an underwater explosion, even a fish thrashing on a line) — sight, smell, OR sound can each independently attract one.** **⚠️ Real, important group-behavior fact: most reported attacks involved more than one shark — once one finds a target, others tend to join quickly, and sharks will even eat an injured shark as readily as other prey.** **Real timing: most reported contacts happened in daylight, especially late afternoon** — though sharks do feed at all hours.

## ⚠️ Real Prevention — If You're in the Water

- **Stay with other swimmers — a group can keep watch in all directions and fight off or deter a shark far better than one person alone.**
- **⚠️ Real, important and counterintuitive rule: keep ALL your clothing on, including shoes.** Historically, unclothed people in a group have been attacked first, mainly in the feet — clothing also protects against abrasion if a shark brushes against you.
- **⚠️ Avoid urinating in the water; if you must, do so in small amounts, letting each one dissipate before the next.** Handle defecation or vomiting the same way — small amounts, thrown as far from yourself as possible.
- **If an attack seems imminent: splash and yell just enough to keep the shark at a distance** — yelling underwater or repeatedly slapping the water has scared sharks off in real cases. **Conserve your strength in case it actually attacks.**
- **If attacked: kick and strike the shark, aiming for the gills or eyes.** **⚠️ Avoid striking the nose with your bare hand — if your hand glances off and hits the teeth, you'll injure yourself.**

## Real Prevention — If You're in a Raft/Boat and See Sharks

- **Stop fishing immediately — if you've already hooked something, let it go, and never clean a fish in the water with sharks around.**
- **Don't throw garbage overboard.**
- **Keep arms, legs, and gear from hanging over the side into the water.**
- **Stay quiet; don't move around more than necessary.**
- **⚠️ Bury any dead as soon as possible — if many sharks are present, do the burial at night specifically.**
- **If an attack on the raft seems imminent: hit the shark with anything available EXCEPT your bare hands** (an oar works, but be careful not to lose or break it) — striking with your hand risks injuring yourself more than the shark.

## Detailed Version

**The real, most counterintuitive and memorable rule on this page: staying fully clothed, shoes included, is real protection, not an impediment** — it's the opposite of the common assumption that swimming unencumbered is safer. That single fact, plus avoiding anything that puts blood, waste, vibration, or struggling motion into the water, covers the great majority of what actually attracts a shark's attention in the first place — avoidance remains far more effective than any response once one is already circling.
""",
    },
    {
        "title": "Detecting Land & Real Techniques for Swimming or Rafting Safely to Shore",
        "section": "reference",
        "tags": ["sea-survival", "swimming-safety", "surf-safety"],
        "risk_level": "high",
        "body_markdown": """## Quick Version

**Finding land is only half the problem — getting through surf to the beach safely without being capsized, caught in a rip current, or smashed into rock/coral is a real, separate skill with its own real technique.**

## ⚠️ Real Signs Land Is Near

- **A single cumulus cloud that stays fixed in a clear sky (or stays still while every other cloud moves) often hovers over or just downwind of an island.**
- **In the tropics, a greenish tint in the sky can come from sunlight reflecting off a shallow lagoon or coral shelf.**
- **⚠️ Real, useful water-color clue: deep water is dark green or dark blue; lighter-colored water suggests shallow water, and land may be near.**
- **At night or in fog: the musty smell of mangrove swamps/mud flats carries a long way, and the roar of surf is audible well before it's visible.**
- **Seabirds consistently calling from one direction suggests their roosting site is nearby on land — and the direction flocks fly at dawn (away from land, toward feeding) versus dusk (back toward land) can indicate where land actually is.** (Daytime flight direction means nothing — they're just searching for food.)
- **⚠️ Real caution: mirages happen at any latitude but are more common in the tropics, especially midday — a real mirage changes apparent shape/elevation when viewed from a different height, while real land does not.**

## ⚠️ Real Technique: Getting a Raft Through Surf

**Take your time and choose your landing point carefully:** avoid landing with a low sun directly in your eyes; prefer the lee (sheltered) side of an island or a point of land; look for real gaps in the surf line and aim for them; **avoid coral reefs and rocky cliffs — real, useful fact: coral reefs don't form near the mouths of freshwater streams**, so a river mouth is a safer target; avoid rip currents or strong tidal currents that could pull you back out to sea.

**Going through the surf itself:**
1. Take down the mast; keep clothes and shoes ON to prevent cuts; inflate your life vest.
2. **Trail the sea anchor behind the raft on as much line as you have, constantly adjusting tension on it** — this is what keeps the raft pointed toward shore and prevents the stern from swinging around and capsizing you.
3. **Real crew technique for a multi-person raft: split into two groups facing away from each other on opposite sides — as a heavy wave bears down, one group rows toward the sea until the crest passes, then the other group rows toward shore until the next wave approaches.** Repeat as needed.
4. **Don't jump out of the raft until it has actually grounded** — then exit quickly and pull it clear of the water.

## ⚠️ Real Technique: Swimming Through Surf (No Raft)

**Keep shoes and at least one layer of clothing on for protection.** Use the sidestroke or breaststroke to conserve energy. **In moderate surf: ride in on the back of a small wave by swimming forward with it, diving to shallow depth just before it breaks** to end the ride safely. **In high surf: swim in the trough BETWEEN waves — face and submerge through each oncoming wave, then work toward shore in the next trough.** If caught in an undertow, push off the bottom (or swim to the surface) and resume working toward shore the same way.

**⚠️ Real, specific body-position technique for landing on a rocky shore:** advance behind a large wave into the breakers, then **face the shore and sit, with your feet forward and 60-90cm (2-3 feet) LOWER than your head** — this lets your feet absorb the impact if you strike a rock or reef rather than your head or torso. If you don't make it to shore on that wave, swim out using your hands only, then repeat the same seated, feet-forward position for the next one. **Crossing a rocky or coral reef uses the same real posture: feet together, knees slightly bent, in a relaxed sitting position to cushion the impact.**

**Real, useful detail: water is calmer in the lee of heavy seaweed growth — use it, but crawl over the TOP of seaweed with overhand strokes rather than trying to swim through it.**

## Detailed Version

**The real, unifying idea tying land-detection and shore-approach together: both are about reading the water and surroundings for information most people never think to look for** — a single still cloud, a color change in the water, a pattern in the surf, or a seasonal bird-flight direction. And once land is found, the real danger shifts entirely to the surf itself — the feet-forward seated position for a rocky landing is exactly the kind of specific, learnable technique that turns an otherwise injurious impact into a survivable one.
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
