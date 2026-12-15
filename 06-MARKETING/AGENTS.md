---
kind: stage-contract
name: 06-MARKETING
stage: 6
verified: 2026-12-15
---

# AGENTS.md — 06-MARKETING

Stage 6 of 7: bring buyers to live listings — Pinterest and funeral-home outreach.

## Inputs
### Working (halt if a REQUIRED one is missing or empty)
- ONE-OF `../05-LISTING/output/` — latest passing listing run (a new listing to promote)
- ONE-OF `../05-LISTING/litedesignz-shop.md` — live listings (regular weekly pins)
### Reference (open only what this task needs)
- `marketing.md` — Pinterest plan, outreach, daily worker
- `../_shared/brand-guidelines.md`
- `../07-CUSTOMERS-AND-DELIVERY/customers-and-leads.md` — only for outreach
### Do NOT load
- `output/` (this stage's earlier runs)
- `../99-ARCHIVE/`, `../CHANGELOG.md`
- Any stage folder or `../00-SYSTEMS/` file not listed above
- Budget: under 8,000 tokens loaded (`python3 ../_tools/stage_tokens.py .`).

## Process
1. `python3 ../_tools/check_inputs.py .` — on "fail", stop and report the missing input. Do not guess around it.
2. Pins come from each pack's own images and link to that pack's own listing.
3. Email batches are drafted for approval. Nothing is posted or sent without the owner's yes.

## Outputs
- Make one run folder: `output/YYYY-MM-DD-<short-name>/`, and write only there:
  - `output/<run>/marketing.md` — pins made (file paths), or the email batch (file path) waiting for approval
- Large media stays where its tool makes it; the run file records its full path.

## Check
- `python3 ../_tools/write_check.py output/<run> marketing.md` writes `output/<run>/check.md`.
- Human gate: the owner posts pins and approves every email batch.
- On "fail": stop. Nothing moves to the next stage; report the reason.

## Guardrails
- **Docs over outputs:** learn style and structure only from `../_shared/`. Never open earlier runs in `output/` as a
  template, and never load another stage's earlier runs except the one input named above.
- **Edit-source:** a correction the owner makes more than once is fixed at its source (`../_shared/` or this contract),
  not only in the output.
