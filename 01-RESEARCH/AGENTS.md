---
kind: stage-contract
name: 01-RESEARCH
stage: 1
verified: 2026-12-15
---

# AGENTS.md — 01-RESEARCH

Stage 1 of 7: decide what to make next (pack theme, product, fix) from evidence.

## Inputs
### Working (halt if a REQUIRED one is missing or empty)
- REQUIRED `../05-LISTING/litedesignz-shop.md` — what is live now
- IF-PRESENT `../06-MARKETING/output/` — latest passing marketing run (clicks, saves, replies)
- IF-PRESENT `../07-CUSTOMERS-AND-DELIVERY/output/` — latest passing customer run (orders, feedback)
### Reference (open only what this task needs)
- `../_shared/rules-for-every-ai.md`
- `../00-SYSTEMS/starnet-workflows.md` — only when SCOUT/HARVEST run the research
- Shop copy from the Etsy sync (outside this folder, read-only): `~/.local/share/StarNet/workspaces/agent/etsy-shop/listings.md`
### Do NOT load
- `output/` (this stage's earlier runs)
- `../99-ARCHIVE/`, `../CHANGELOG.md`
- Any stage folder or `../00-SYSTEMS/` file not listed above
- Budget: under 8,000 tokens loaded (`python3 ../_tools/stage_tokens.py .`).

## Process
1. `python3 ../_tools/check_inputs.py .` — on "fail", stop and report the missing input. Do not guess around it.
2. Research with SCOUT / HARVEST or Claude. Apify: at most 3 runs per run, 8 per day; no paid tool without the owner's yes.
3. Write one recommendation with its evidence and sources.

## Outputs
- Make one run folder: `output/YYYY-MM-DD-<short-name>/`, and write only there:
  - `output/<run>/research.md` — what to make next, why (evidence with sources), and what was not checked
- Large media stays where its tool makes it; the run file records its full path.

## Check
- `python3 ../_tools/write_check.py output/<run> research.md` writes `output/<run>/check.md` ("pass" or "fail: <reason>").
- Human gate: the owner picks what goes to design.
- On "fail": stop. Nothing moves to the next stage; report the reason.

## Guardrails
- **Docs over outputs:** learn style and structure only from `../_shared/`. Never open earlier runs in `output/` as a
  template, and never load another stage's earlier runs except the one input named above.
- **Edit-source:** a correction the owner makes more than once is fixed at its source (`../_shared/` or this contract),
  not only in the output.
