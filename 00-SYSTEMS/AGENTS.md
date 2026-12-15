---
kind: reference-map
name: 00-SYSTEMS
verified: 2026-12-15
---

# AGENTS.md — 00-SYSTEMS (reference, not a pipeline stage)

How the station, the phone and the tools work. Every stage may read one file here when its task needs it. Nothing here
is written by the pipeline; live state is read, never changed (`../_shared/rules-for-every-ai.md`).

| Question | File |
|---|---|
| Agents, models, blocks | `starnet.md` |
| Live state: version, arm state, revision, spend-pending, read-only checks | `starnet-production-status.md` |
| Routines and the weekly chain | `starnet-workflows.md` |
| How the station is built | `starnet-architecture.md` |
| Where config lives | `starnet-configuration.md` |
| Handoff files | `starnet-handoffs.md` |
| Termux, Claude Code, OmniRoute | `technical-environment.md` |
| Knowledge files, installed skills | `knowledge-and-skills.md` |

Do NOT load the whole folder: one file per question.
