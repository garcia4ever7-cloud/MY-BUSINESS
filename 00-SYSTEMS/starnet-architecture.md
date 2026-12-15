---
kind: reference-map
name: starnet-architecture.md
verified: 2026-12-15
scope: station-reference
---

# starnet-architecture.md — StarNet Architecture

One short map for StarNet architecture. Read this first for any architecture question.

## What this area contains
StarNet station architecture: one process, one truth. node sidecar/index.js is the entire backend — HTTP + SSE on :8787, every /api/* route, the in-process agent loop, and the static file server for frontend/.

## Key architectural principles (from ~/starnet/CLAUDE.md)
- One process, one truth — no separate API server or build step for the frontend
- Two copies of agent state must agree (agent.save.json + agent.roster.json); newer updatedAt wins; _saveRevision outranks updatedAt
- Capability is granted by what's built (CAP_REGISTRY maps station object types to tool grants), not configured per-agent
- No headless path creates a new agent (team.summon only requests; headless callers dispatch to existing agentId)
- Two distinct "skill" mechanisms: library skills (global, default:false) and custom/runtime skills (per-agent via POST /api/agent-skills/manage)
- Provider credentials resolve from the sidecar process's environment only (~/.config/starnet/env)
- Everything round-trips through shared/ event/schema contracts (additive-only)

## Live state (read 2026-12-15)
- `starnet-production-status.md`

## Source
- ~/starnet/CLAUDE.md (Architecture section)
- ~/starnet-next/CODE_MAP.md
