---
kind: stage-contract
name: 07-CUSTOMERS-AND-DELIVERY
stage: 7
verified: 2026-12-15
---

# AGENTS.md — 07-CUSTOMERS-AND-DELIVERY

Stage 7 of 7: customers — orders in, finished work out, leads kept.

## Inputs
### Working (halt if a REQUIRED one is missing or empty)
- REQUIRED `customers-and-leads.md` — customer records and the lead list
- IF-PRESENT `../06-MARKETING/output/` — latest passing marketing run (replies, new leads)
- IF-PRESENT `../04-QUALITY-CHECK/output/` — latest passing check (a customer video ready to deliver)
### Reference (open only what this task needs)
- `../_shared/slideshow-production-rules.md` — what an order needs (photos, text, title style)
- `../_shared/rules-for-every-ai.md`
### Do NOT load
- `output/` (this stage's earlier runs)
- `../99-ARCHIVE/`, `../CHANGELOG.md`
- Any stage folder or `../00-SYSTEMS/` file not listed above
- Budget: under 8,000 tokens loaded (`python3 ../_tools/stage_tokens.py .`).

## Process
1. `python3 ../_tools/check_inputs.py .` — on "fail", stop and report the missing input. Do not guess around it.
2. New order: write `output/<run>/order.md` (photo folder path, customer text file path, title style, portrait) — `03-PRODUCTION` builds from it.
3. Delivery: only after a PASS in `04-QUALITY-CHECK`; customer photos are deleted after delivery (listing promise).

## Outputs
- Make one run folder: `output/YYYY-MM-DD-<short-name>/`, and write only there:
  - `output/<run>/order.md` — for a new order, or
  - `output/<run>/delivery.md` — what was delivered, when, and where
- Large media stays where its tool makes it; the run file records its full path.

## Check
- `python3 ../_tools/write_check.py output/<run> order.md` (or with delivery.md) writes `output/<run>/check.md`.
- Human gate: the owner confirms the order details and the delivery message.
- On "fail": stop. Nothing moves to the next stage; report the reason.

## Guardrails
- **Docs over outputs:** learn style and structure only from `../_shared/`. Never open earlier runs in `output/` as a
  template, and never load another stage's earlier runs except the one input named above.
- **Edit-source:** a correction the owner makes more than once is fixed at its source (`../_shared/` or this contract),
  not only in the output.
