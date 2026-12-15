---
kind: reference-map
name: starnet.md
verified: 2026-12-15
scope: station-reference
---

# starnet.md — StarNet agent station

One short map for the StarNet station. Read this first for any StarNet question, then open only the file you need.

## What this project is
StarNet is an autonomous agent station running on a Galaxy Z Fold 8 (Termux, F-Droid build). It runs 10 agents that handle Etsy shop research, design briefs, listing drafts, and weekly reports. Live tree: ~/starnet-next (v0.15.4). Old tree: ~/starnet (0.12.5).

## Current verified status (read 2026-12-15)
- Live state (version, PID, arm state, revision, spend-pending): `starnet-production-status.md`

## 10 agents and model assignments
| Agent | Role | Model |
|---|---|---|
| NIGHT4CHRIST | Commander | Fable 5.2 (Anthropic) |
| SCOUT | Research | Opus 5.5 (Anthropic) |
| DESIGNER | Product creation / Higgsfield prompts | Fable 5.2 (Anthropic) |
| PUBLISHER | Listing drafts | Fable 5.2 (Anthropic) |
| HARVEST | Zero-cost income opportunities | Opus 5.5 (Anthropic) |
| STORYWRITER | Studio | Opus 5.5 (Anthropic) |
| DIRECTOR | Studio | Opus 5.5 (Anthropic) |
| PRODUCER | Studio (approvalMode: ask) | Opus 5.5 (Anthropic) |
| QC_EDITOR | Rule checks | Fable 5.2 (Anthropic) |
| COPYWRITER | Studio (approvalMode: ask) | Opus 5.5 (Anthropic) |

approvalMode: full on 8, ask on 2 (PRODUCER, COPYWRITER)

## Routine schedule (from cron.jobs.json, read 2026-12-15)
- All 11 routines, the weekly chain and why it is blocked: `starnet-workflows.md`

## Blocked
1. Anthropic credit too low — all 10 agents run on direct Anthropic; 12-14 03:03 chain failed "credit balance is too low"
2. Chain orchestrator grant gone — re-tick in SCHEDULES (desk code from ~/.local/state/starnet/sidecar.log)

## Where to read more
- ~/starnet/handoff.md — StarNet live handoff (START HERE)
- ~/starnet/CLAUDE.md — Claude Code project instructions
- ~/starnet/STATION_FIELD_NOTES.md — durable station log (what cost time/money to learn)
- ~/.local/share/StarNet/workspaces/ — live agent data (W)
- ~/.config/starnet/env — provider keys (keys stay here; never copy them out)

## Constraints
- Keys stay in ~/.config/starnet/env; never print or copy them
- Hand edits of agent.roster.json are not obeyed (authority seal) — change agents through StarNet's routes/page only
- Desk codes print in ~/.local/state/starnet/sidecar.log (STARNET_DESK_CODE_TO_LOG=1)
- Shared rules: `../_shared/rules-for-every-ai.md`; brand rules: `../_shared/brand-guidelines.md`
