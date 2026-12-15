---
kind: shared-rule
name: rules-for-every-ai.md
verified: 2026-12-15
---

# rules-for-every-ai.md — rules every AI follows in MY-BUSINESS (canonical home)

1. Read this master map first, then only the file the question needs.
2. Progressive context loading: open only the relevant project file, then only the specific records needed.
3. Never invent information. Mark missing or unverified information clearly.
4. Never present outdated information as current. Preserve original dates and version numbers.
5. Keep credentials, API keys, passwords, and tokens out of this system.
6. Do not modify StarNet production code or configuration. Do not restart services, spend money, or change agent settings.
7. The owner is the decision-maker. AI helps the owner work; it does not make independent business decisions.
8. Source documents are preserved untouched. This system references them; it does not replace them.

## Shared constraints (were repeated in many stage files; this is their one home)
- Drafts only: nobody but the owner publishes on Etsy. Nothing is published, posted or sent by an agent.
- Higgsfield images need the owner's yes per job.
- Do not modify StarNet production code or configuration; do not restart services, spend money, or change agent settings.
- Never print, copy or move keys or tokens (they stay in `~/.config/starnet/env`).

## Guardrails for every stage
- **Docs over outputs:** learn style, structure and wording only from `` (and a curated `examples/` folder, if one
  is ever added). Never use a previous run in any stage's output folder as a template — old outputs repeat old mistakes.
- **Edit-source principle:** when the owner corrects the same thing in reviews more than once, change the rule at its
  source — the file in `` or the stage's AGENTS.md contract — not just the output, so the next run gets it right.
