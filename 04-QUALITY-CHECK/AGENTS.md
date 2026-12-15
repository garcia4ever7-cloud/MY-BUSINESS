---
kind: stage-contract
name: 04-QUALITY-CHECK
stage: 4
verified: 2026-12-15
---

# AGENTS.md — 04-QUALITY-CHECK

Stage 4 of 7: prove the product is right before anyone sees it. Nothing passes on a guess.

## Inputs
### Working (halt if a REQUIRED one is missing or empty)
- REQUIRED `../03-PRODUCTION/output/` — latest passing production run
### Reference (open only what this task needs)
- `../_shared/brand-guidelines.md`
- `../_shared/listing-house-rules.md`
- `../_shared/slideshow-tools-and-templates.md` — `verify_gom.py` and the title-card proof
### Do NOT load
- `output/` (this stage's earlier runs)
- `../99-ARCHIVE/`, `../CHANGELOG.md`
- Any stage folder or `../00-SYSTEMS/` file not listed above
- Budget: under 8,000 tokens loaded (`python3 ../_tools/stage_tokens.py .`).

## Process
1. `python3 ../_tools/check_inputs.py .` — on "fail", stop and report the missing input. Do not guess around it.
2. Videos: run `verify_gom.py` and look at 3+ frames and the 5.5 s title frame. Packs and listings: QC_EDITOR rule check; `etsy_draft.py` verify for drafts.
3. Write one line per item: `PASS` or `FAIL: <reason>`, with the command and its output as evidence.

## Outputs
- Make one run folder: `output/YYYY-MM-DD-<short-name>/`, and write only there:
  - `output/<run>/qc-report.md` — every item with PASS or FAIL and its evidence
- Large media stays where its tool makes it; the run file records its full path.

## Check
- `python3 ../_tools/write_check.py output/<run> qc-report.md --forbid FAIL qc-report.md` writes `output/<run>/check.md`: "pass" only when no item failed.
- A failed run is read by `03-PRODUCTION` (FIX-FROM) and goes back for repair; a passing run goes to `05-LISTING` or `07-CUSTOMERS-AND-DELIVERY`.
- On "fail": stop. Nothing moves to the next stage; report the reason.

## Guardrails
- **Docs over outputs:** learn style and structure only from `../_shared/`. Never open earlier runs in `output/` as a
  template, and never load another stage's earlier runs except the one input named above.
- **Edit-source:** a correction the owner makes more than once is fixed at its source (`../_shared/` or this contract),
  not only in the output.
