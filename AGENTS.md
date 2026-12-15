---
kind: master-map
name: AGENTS.md
verified: 2026-12-15
---

# AGENTS.md — MY-BUSINESS map (read this first, then one file)

The owner's businesses (LiteDesignz, NIGHT4CHRIST), slideshow production, StarNet and the phone's tools.
Work runs as stages in order; each stage's `AGENTS.md` is its contract (inputs, process, outputs, check).

Before any task: `_shared/rules-for-every-ai.md`.

## Stages (in execution order)

| Stage | Contract | Reads from |
|---|---|---|
| Research | `01-RESEARCH/AGENTS.md` | live listings; `06`/`07` results |
| Design | `02-DESIGN/AGENTS.md` | `01-RESEARCH/output/` |
| Production | `03-PRODUCTION/AGENTS.md` | `02-DESIGN/output/` or a `07` order; `04` fails |
| Quality check | `04-QUALITY-CHECK/AGENTS.md` | `03-PRODUCTION/output/` |
| Listing (drafts) | `05-LISTING/AGENTS.md` | `04-QUALITY-CHECK/output/` (pass) |
| Marketing | `06-MARKETING/AGENTS.md` | `05-LISTING/output/` or live listings |
| Customers and delivery | `07-CUSTOMERS-AND-DELIVERY/AGENTS.md` | `06` results; `04` pass |
| Archive | `99-ARCHIVE/AGENTS.md` | superseded files |

## Shared (factory) and tools

| What | Where |
|---|---|
| Rules for every AI, guardrails | `_shared/rules-for-every-ai.md` |
| Brand look | `_shared/brand-guidelines.md` |
| Listing house rules | `_shared/listing-house-rules.md` |
| Slideshow order procedure | `_shared/slideshow-production-rules.md` |
| Slideshow tools, title cards, music | `_shared/slideshow-tools-and-templates.md` |
| Checks (inputs, links, tokens, check.md) | `_tools/` |
| Station, phone, skills (reference) | `00-SYSTEMS/AGENTS.md` |

## Quick routes

| Question | File |
|---|---|
| Status of each project | `CURRENT-STATUS.md` |
| What is open, blocked, waiting | `ACTIVE-TASKS.md` |
| All projects and where they live | `PROJECT-INDEX.md` |
| Decisions and reasons | `DECISIONS.md` |
| What changed and when | `CHANGELOG.md` |
| LiteDesignz shop and listings | `05-LISTING/litedesignz-shop.md` |
| NIGHT4CHRIST line | `05-LISTING/night4christ-shop.md` |
| Memorial slideshow line | `03-PRODUCTION/memorial-videos.md` |
| Pinterest and outreach | `06-MARKETING/marketing.md` |
| Leads and customers | `07-CUSTOMERS-AND-DELIVERY/customers-and-leads.md` |
| StarNet live state | `00-SYSTEMS/starnet-production-status.md` |
