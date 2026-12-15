---
kind: stage-contract
name: 02-DESIGN
stage: 2
verified: 2026-12-15
---

# AGENTS.md — 02-DESIGN

Stage 2 of 7: turn the chosen research into a design brief (theme, backgrounds, prompts, title-card style).

## Inputs
### Working (halt if a REQUIRED one is missing or empty)
- REQUIRED `../01-RESEARCH/output/` — latest passing research run
### Reference (open only what this task needs)
- `../_shared/brand-guidelines.md`
- `../_shared/listing-house-rules.md`
- `../_shared/slideshow-tools-and-templates.md` — title cards and templates
- `brand-assets.md`, `product-assets.md` — only when existing assets are reused
### Do NOT load
- `output/` (this stage's earlier runs)
- `../99-ARCHIVE/`, `../CHANGELOG.md`
- Any stage folder or `../00-SYSTEMS/` file not listed above
- Budget: under 8,000 tokens loaded (`python3 ../_tools/stage_tokens.py .`).

## Process
1. `python3 ../_tools/check_inputs.py .` — on "fail", stop and report the missing input. Do not guess around it.
2. DESIGNER (or Claude) writes the pack brief and 59 image prompts — text only.
3. Images are made only after the owner's yes per Higgsfield job (cost shown first).

## Outputs
- Make one run folder: `output/YYYY-MM-DD-<short-name>/`, and write only there:
  - `output/<run>/design-brief.md` — theme, colours, flowers, title-card style, listing angle
  - `output/<run>/prompts.md` — the 59 prompts
- Large media stays where its tool makes it; the run file records its full path.

## Check
- `python3 ../_tools/write_check.py output/<run> design-brief.md prompts.md` writes `output/<run>/check.md`.
- Human gate: the owner approves the brief and any Higgsfield job.
- On "fail": stop. Nothing moves to the next stage; report the reason.

## Guardrails
- **Docs over outputs:** learn style and structure only from `../_shared/`. Never open earlier runs in `output/` as a
  template, and never load another stage's earlier runs except the one input named above.
- **Edit-source:** a correction the owner makes more than once is fixed at its source (`../_shared/` or this contract),
  not only in the output.
