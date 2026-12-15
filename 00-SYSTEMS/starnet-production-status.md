---
kind: reference-map
name: starnet-production-status.md
verified: 2026-12-15
---

# starnet-production-status.md — StarNet Production Status

One short map for StarNet production status. This is read-only — do not modify production.

## What this area contains
Live production status of the StarNet station: arm state, health, sidecar PID, spend-pending, and routine state.

## Live production status (read 2026-12-15)
- Production: ARMED since 2026-11-21T08:32:28.502Z (by: unattributed)
- File: ~/.local/share/StarNet/workspaces/.production-arm.json
- Arm/disarm: POST /api/production/arm {armed: true|false}
- Health: http://127.0.0.1:8787/api/health (expect: ok)
- Sidecar PID: pgrep -af 'node sidecar/index\.js'
- Spend-pending: ~/.local/share/StarNet/workspaces/.spend-pending/ (MUST be empty before restart)
- Save/roster rev: 6244 CONSISTENT
- Sidecar: 8820, launcher: 8798

## Read-only checks (do not modify production)
- curl -s -m 4 http://127.0.0.1:8787/api/health
- ls ~/.local/share/StarNet/workspaces/.spend-pending/ (must be empty)
- pgrep -af 'node sidecar/index\.js'
- tail -50 ~/.local/state/starnet/sidecar.log

## Constraints
- Do not change spending limits
- Do not trigger paid API calls
- Do not run production workflows
- Count .spend-pending receipts before every restart
- Shared rules: `../_shared/rules-for-every-ai.md`; brand rules: `../_shared/brand-guidelines.md`
