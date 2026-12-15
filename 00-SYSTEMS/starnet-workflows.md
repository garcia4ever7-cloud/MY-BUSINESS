---
kind: reference-map
name: starnet-workflows.md
verified: 2026-12-15
---

# starnet-workflows.md — StarNet Workflows

One short map for StarNet workflows. Routine definitions live in `~/.local/share/StarNet/workspaces/cron.jobs.json` (do not hand-edit production config). This file summarizes them for reference.

## Full routine schedule (from cron.jobs.json, read 2026-12-15)

| # | Routine | ID | Schedule | Agent | Model | Provider | Cap | State | Next run | Last run status |
|---|---------|----|----------|-------|-------|----------|-----|-------|----------|-----------------|
| 1 | Etsy Scout daily research | 7b22107c-… | cron 0 9 * * * (daily 09:00 LA) | scout | claude-opus-5-5 | anthropic | $1.00 | paused | 2026-11-27 | error/budget ($0.69) |
| 2 | Research Etsy for new product opportunities | 3d117f09-… | cron 0 9 * * * (daily 09:00 LA) | scout | nvidia/nemotron-3.5-super-vl:free | openrouter | $0.25 | paused | 2026-10-21 (past) | ok ($0.80) |
| 3 | Weekly Etsy reel batch | 22fbfaa5-… | cron 0 10 * * 1 (Mon 10:00 LA) | agent (NIGHT4CHRIST) | gemini-flash-lite-latest | gemini | $0.25 | paused | 2026-11-02 (past) | ok ($0.00) |
| 4 | Reel scripture-risk pre-check | a0481b6e-… | cron 0 9 * * 1 (Mon 09:00 LA) | agent (NIGHT4CHRIST) | gemini-flash-lite-latest | gemini | $0.25 | paused | 2026-11-02 (past) | ok ($0.00) |
| 5 | Etsy business health snapshot | e0116cbd-… | cron 0 9 * * 1 (Mon 09:00 LA) | agent (NIGHT4CHRIST) | gemini-flash-lite-latest | gemini | $0.25 | paused | 2026-11-02 (past) | error/openrouter 400 ($0.00) |
| 6 | Weekly Income Opportunity Scan (HARVEST) | d22650c8-… | cron 0 10 * * 2 (Tue 10:00 LA) | harvest | claude-opus-5-5 | anthropic | $1.00 | paused | 2026-12-01 | ok ($0.04) |
| 7 | Dispatch smoke test (NIGHT4CHRIST→SCOUT) | ec4436a4-… | cron 0 4 * * * (daily 04:00 LA) | agent (NIGHT4CHRIST) | gemini-flash-lite-latest | gemini | $0.10 | scheduled | 2026-11-03 (past) | declined ($0.01) |
| 8 | **LiteDesignz weekly beat (the chain)** | ebc4f07d-… | **cron 0 3 * * 1 (Mon 03:00 LA)** | **agent (NIGHT4CHRIST)** | **claude-fable-5-2** | **anthropic** | **$5.00** | **enabled / error** | **2026-12-21** | **error: Anthropic credit too low ($1.57)** |
| 9 | Etsy Quality Gate Draft | 41a7de48-… | cron 0 9 * * 1 (Mon 09:00 LA) | agent | null | null | $1.00 | paused | 2026-11-30 (past) | ok ($0.00) |
| 10 | Scripture Art Concept Queue | e7fccdb8-… | cron 0 9 * * 1 (Mon 09:00 LA) | agent | null | null | $1.00 | paused | 2026-11-30 (past) | ok ($0.01) |
| 11 | Print Kit Readiness Plan | b8c6f80c-… | cron 0 9 * * 1 (Mon 09:00 LA) | agent | null | null | $1.00 | paused | 2026-11-30 (past) | ok ($0.00) |

## Chain ebc4f07d — "LiteDesignz weekly beat" (text only) — THE ONLY ENABLED ROUTINE
- Schedule: Mon 03:00 LA, next 12-21
- Cap: $5 (lead + ALL workers, one pool on v0.15.4), $1 per worker (env)
- Flow: SCOUT reads shop copy + saved research → DESIGNER writes pack brief + 59 Higgsfield prompts (text only) → QC_EDITOR reads ONLY the brief (text only, no image opening) → PUBLISHER writes listing packet (spec JSON + dry run)
- No images generated; nothing sent to Etsy unattended
- Blocked: (1) orchestrator grant gone — unattendedGrants is empty, re-tick in SCHEDULES with desk code from ~/.local/state/starnet/sidecar.log; (2) Anthropic credit too low — 12-14 03:03 chain failed "credit balance is too low"

## Paused routines (10 OFF)
- All paused 2026-11-26 08:48 PST (owner's yes), enabled:false, state:paused:
  - SCOUT daily research (7b22107c)
  - HARVEST Weekly Income Scan (d22650c8)
  - Etsy Quality Gate Draft (41a7de48)
  - Scripture Art Concept Queue (e7fccdb8)
  - Print Kit Readiness Plan (b8c6f80c)
  - Research Etsy for new product opportunities (3d117f09)
  - Weekly Etsy reel batch (22fbfaa5)
  - Reel scripture-risk pre-check (a0481b6e)
  - Etsy business health snapshot (e0116cbd)

## Not paused but not enabled
- Dispatch smoke test (ec4436a4): state=scheduled, last run declined because production was DISARMED

## Where to read more
- ~/starnet/handoff.md — routines and schedules
- ~/starnet/docs/litedesignz/chain-ebc4f07d-litedesignz-beat.txt — current chain prompt
- ~/.local/share/StarNet/workspaces/cron.jobs.json — routine definitions (do not hand-edit)
- ~/.local/state/starnet/sidecar.log — desk codes for SCHEDULES re-tick

## Constraints
- Hand edits of agent.roster.json are not obeyed (authority seal)
- Change agents through StarNet's routes/page only
- .spend-pending must be empty before any restart
- Shared rules: `../_shared/rules-for-every-ai.md`; brand rules: `../_shared/brand-guidelines.md`
