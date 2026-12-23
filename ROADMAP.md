# Prepper Command Desk — Roadmap

A self-hosted command dashboard for a home: media library, secure notes, an
offline AI assistant, an offline encyclopedia, home-school lessons, homestead
and emergency logistics tracking, and home-automation control — running on
hardware you already own, nothing sent to the cloud. See [README.md](README.md)
for the full feature list and what's real today.

This file tracks current state and open work only. Full development history
(why things are built the way they are, past decisions, past names) lives in
git log, not here — this stays forward-looking so anyone picking this up can
see what's done and what's left without digging through a journal.

## Architecture at a glance

- **Module system**: `docker-compose.yml` holds always-on core infrastructure
  (`cockpit`, `vault-api`) plus a top-level `include:` list pulling in each
  optional module's own `modules/<name>/compose.fragment.yml` (manifest +
  compose fragment + nginx fragment, one self-contained folder per module).
  `COMPOSE_PROFILES` in `.env` controls which included services actually
  start; `include:` only controls which services Compose knows about.
- **11 real services** when everything's enabled: cockpit (dashboard, port
  8085), vault-api, vigil (home automation, 8082), ollama (offline AI,
  11500), open-webui (AI chat, 8090), kiwix (encyclopedia, 8095), whisper
  (transcription, 8096), flatnotes (notes, 8098), cloud9 + redis (kid
  dashboard, 8099), kolibri (education, 8081).
- **No login by default** — fine on a trusted home LAN, not meant to be
  exposed beyond it without adding your own auth layer first.
- **Nothing phones home.** All AI, encyclopedia, and education content runs
  locally; no cloud dependency anywhere in the core stack.
- **Rebrand finished, 2026-12-23**: the real Prepper Command Desk compass-star
  crest (`branding/logo.jpeg`) now backs the dashboard's header image and
  browser favicon, replacing the old "Project Citadel" castle artwork that
  had kept running in spite of the project's own rename; the two commissioned
  module-icon sprite sheets (`branding/module-icons.jpeg`/`-2.jpeg`, 14 icons
  total) are sliced and wired into 14 of the dashboard's module cards,
  replacing their emoji placeholders.

## Open work

- **Raspberry Pi: real hardware test still needed.** The logic (ARM
  detection, per-module memory tiering, a confirmed Pi-safe ~2.4GB core
  tier) is built and unit-tested, but nobody has actually booted the
  lightweight tier on real Pi hardware yet to confirm RAM/thermal behavior
  holds up in practice.
- **Project IBRIS radar integration — a decision, not yet made.** `/api/radar`
  returns an honest empty/no-data result; no cockpit page currently expects
  real radar data. Wiring in the separate `project-ibris` repo is optional,
  not a gap anyone's blocked on — that repo's own radar dashboard is demo
  data, not a real sensor feed, for context before committing to it.
- **Trunked radio scanner: bridge script not written.** The config API
  (`/api/scanner/config`) and read-side (`/api/scanner`) are real and
  tested; the piece that turns a running `trunk-recorder` instance's own
  statusServer API into `scanner_state.json` hasn't been written, since
  there's been no running trunk-recorder instance to test it against.
  Needs a real RTL-SDR dongle in hand to pick back up.
- **Local weather capture: no daemon yet.** `/api/weather` has the same
  honest-default shape as `/api/radar`/`/api/scanner`. What it should poll
  (a weather-station console, a NOAA SAME radio decoder) depends on what
  hardware an operator actually has — nothing's been guessed at.
- **A few small, known loose ends**: two empty, unreferenced scaffolding
  directories (`appdata/cockpit/media/`, `appdata/cockpit/project-intercept/`)
  safe to delete once confirmed nothing expects them; the internal
  container-path strings (`/citadel-appdata` and its siblings inside
  `docker-compose.yml`/`app.py`) and scattered prose comments across the
  codebase that still say "Citadel" (2026-12-23: every real user-visible
  "Project Citadel" string is now gone — header, footer, favicon, System
  Settings, First Aid, the map's GPX export metadata — the remaining
  "Citadel" text is strictly internal path names and code comments, not
  anything a user sees) are cosmetic leftovers from the
  late-2026 rename to Prepper Command Desk, harmless but not yet swept.
- **Genuinely missing, not built anywhere yet**: a written household
  emergency plan (who does what, where everyone meets — personal to each
  household, nothing generic can cover it), weather prediction without a
  live data feed, and a dedicated veterinary reference (may already be
  partially covered inside the bundled CD3WD/Survivor Library encyclopedia
  archives, unconfirmed).

## Contributing

Issues and pull requests welcome. This is a hobby project, not a commercial
product — expect rough edges. See `README.md`'s own "Development Tips"
section for where the real logic lives (dashboard frontend, vault API,
Project Vigil, nginx routing) before diving in.
