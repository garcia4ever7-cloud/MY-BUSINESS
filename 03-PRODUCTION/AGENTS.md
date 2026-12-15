---
kind: stage-contract
name: 03-PRODUCTION
stage: 3
verified: 2026-12-15
---

# AGENTS.md — 03-PRODUCTION

Stage 3 of 7: make the product — a background pack, or a customer's slideshow video.

## Inputs
### Working (halt if a REQUIRED one is missing or empty)
- ONE-OF `../02-DESIGN/output/` — latest passing design run (pack work)
- ONE-OF `../07-CUSTOMERS-AND-DELIVERY/output/` — latest passing order run (video work)
- FIX-FROM `../04-QUALITY-CHECK/output/` — latest FAILED check: redo exactly what it names first
### Reference (open only what this task needs)
- `../_shared/slideshow-production-rules.md` — the order procedure, timing and text rules
- `../_shared/slideshow-tools-and-templates.md` — builder, title cards, music, checker
- `../_shared/listing-house-rules.md` — packs: file format, tags and photo counts
- `memorial-videos.md`, `wedding-pack.md` or `quinceanera-pack.md` — only the line being made
### Do NOT load
- `output/` (this stage's earlier runs)
- `../99-ARCHIVE/`, `../CHANGELOG.md`
- Any stage folder or `../00-SYSTEMS/` file not listed above
- Budget: under 8,000 tokens loaded (`python3 ../_tools/stage_tokens.py .`).

## Process
1. `python3 ../_tools/check_inputs.py .` — on "fail", stop and report the missing input. Do not guess around it.
2. If `check_inputs` printed TO FIX, fix that first.
3. Video: gom_build v7 (`--intro-only` proof, then full render) with the fitted song. Pack: pack spec per `../_shared/listing-house-rules.md`.

## Outputs
- Make one run folder: `output/YYYY-MM-DD-<short-name>/`, and write only there:
  - `output/<run>/production.md` — what was made, the exact commands, and the full path of every media file
- Large media stays where its tool makes it; the run file records its full path.

## Check
- `python3 ../_tools/write_check.py output/<run> production.md` writes `output/<run>/check.md` (mechanical: the record exists). The real quality gate is stage 04.
- On "fail": stop. Nothing moves to the next stage; report the reason.

## Guardrails
- **Docs over outputs:** learn style and structure only from `../_shared/`. Never open earlier runs in `output/` as a
  template, and never load another stage's earlier runs except the one input named above.
- **Edit-source:** a correction the owner makes more than once is fixed at its source (`../_shared/` or this contract),
  not only in the output.
