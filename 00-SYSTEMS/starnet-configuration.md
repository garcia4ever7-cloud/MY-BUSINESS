---
kind: reference-map
name: starnet-configuration.md
verified: 2026-12-15
scope: station-reference
---

# starnet-configuration.md — StarNet Configuration Documentation

One short map for StarNet configuration documentation.

## What this area contains
StarNet configuration, agent dossiers, skill records, cron jobs, and production status files.

## Where configuration lives (originals in Termux, preserved untouched)
- Agent save: ~/.local/share/StarNet/workspaces/agent.save.json (durable source)
- Agent roster: ~/.local/share/StarNet/workspaces/agent.roster.json (live in-memory mirror)
- Cron jobs: ~/.local/share/StarNet/workspaces/cron.jobs.json
- Skill store: sidecar/skillstore.js (custom/runtime skills via POST /api/agent-skills/manage)
- Production arm: ~/.local/share/StarNet/workspaces/.production-arm.json
- Spend-pending: ~/.local/share/StarNet/workspaces/.spend-pending/ (must be empty before restart)
- Provider keys: ~/.config/starnet/env (never copy keys out)

## Live state (read 2026-12-15)
- `starnet-production-status.md`

## Where to read more
- ~/starnet/handoff.md — current state and configuration notes
- ~/starnet/CLAUDE.md — model routing, station laws, architecture

## Constraints
- Do not hand-edit agent.roster.json (authority seal) — change agents through StarNet's routes/page only
- Count .spend-pending receipts before every restart
- Shared rules: `../_shared/rules-for-every-ai.md`; brand rules: `../_shared/brand-guidelines.md`
