---
kind: stage-contract
name: 99-ARCHIVE
stage: archive
verified: 2026-12-15
---

# AGENTS.md — 99-ARCHIVE

Archive: superseded documents and history. Not current state; never used as a template.

## Inputs
### Working (halt if a REQUIRED one is missing or empty)
- REQUIRED `archive-index.md` — what is archived and where
- IF-PRESENT `../_shared/` — the file being superseded, when retiring a shared rule
### Reference (open only what this task needs)
- `../_shared/rules-for-every-ai.md`
### Do NOT load
- Anything not named in the archiving request
- `../CHANGELOG.md`
- Budget: under 8,000 tokens loaded (`python3 ../_tools/stage_tokens.py .`).

## Process
1. `python3 ../_tools/check_inputs.py .` — on "fail", stop and report the missing input. Do not guess around it.
2. Move the superseded file here (never delete it) and add a dated line to `archive-index.md`.
3. Fix every link that pointed to it (`python3 ../_tools/check_links.py ..`).

## Outputs
- Make one run folder: `output/YYYY-MM-DD-<short-name>/`, and write only there:
  - `output/<run>/archive.md` — what was moved, from where, and why
- Large media stays where its tool makes it; the run file records its full path.

## Check
- `python3 ../_tools/check_links.py ..` must print "pass"; then `python3 ../_tools/write_check.py output/<run> archive.md` writes `output/<run>/check.md`.
- On "fail": stop. Nothing moves to the next stage; report the reason.

## Guardrails
- **Docs over outputs:** learn style and structure only from `../_shared/`. Never open earlier runs in `output/` as a
  template, and never load another stage's earlier runs except the one input named above.
- **Edit-source:** a correction the owner makes more than once is fixed at its source (`../_shared/` or this contract),
  not only in the output.
