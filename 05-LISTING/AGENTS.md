---
kind: stage-contract
name: 05-LISTING
stage: 5
verified: 2026-12-15
---

# AGENTS.md — 05-LISTING

Stage 5 of 7: put a checked product on Etsy as a DRAFT. Only the owner taps Publish.

## Inputs
### Working (halt if a REQUIRED one is missing or empty)
- REQUIRED `../04-QUALITY-CHECK/output/` — latest passing quality check
### Reference (open only what this task needs)
- `../_shared/listing-house-rules.md`
- `litedesignz-shop.md` — live listings and who does what (or `night4christ-shop.md` for that shop)
### Do NOT load
- `output/` (this stage's earlier runs)
- `../99-ARCHIVE/`, `../CHANGELOG.md`
- Any stage folder or `../00-SYSTEMS/` file not listed above
- Budget: under 8,000 tokens loaded (`python3 ../_tools/stage_tokens.py .`).

## Process
1. `python3 ../_tools/check_inputs.py .` — on "fail", stop and report the missing input. Do not guess around it.
2. `etsy-add-listing` skill / PUBLISHER / Claude Duet: build a checked Etsy draft per `../_shared/listing-house-rules.md`; API draft only — owner publishes.
3. Verify the draft three times (`etsy_draft.py` verify).

## Outputs
- Make one run folder: `output/YYYY-MM-DD-<short-name>/`, and write only there:
  - `output/<run>/listing.md` — draft id, editor link, the three verify results
- Large media stays where its tool makes it; the run file records its full path.

## Check
- `python3 ../_tools/write_check.py output/<run> listing.md --forbid FAIL listing.md` writes `output/<run>/check.md`.
- Human gate: the owner reviews and taps Publish on etsy.com.
- On "fail": stop. Nothing moves to the next stage; report the reason.

## Guardrails
- **Docs over outputs:** learn style and structure only from `../_shared/`. Never open earlier runs in `output/` as a
  template, and never load another stage's earlier runs except the one input named above.
- **Edit-source:** a correction the owner makes more than once is fixed at its source (`../_shared/` or this contract),
  not only in the output.
