# litedesignz-shop.md — LiteDesignz (Etsy shop)

One short map for the LiteDesignz shop work. Read this first for any LiteDesignz question, then open only the file you need.

## What this project is
LiteDesignz is the live Etsy shop selling digital slideshow background packs and custom memorial slideshow videos. Flagship product line: "Garden of Memories" (owner-approved, 2026-11-28).

## Current verified status
- LIVE: 5 active listings, 0 drafts (read from Etsy 2026-12-15)
- Blocked: Anthropic credit too low — no StarNet agent runs work until credit added or models changed (12-14 03:03 chain failed "credit balance is too low")
- Blocked: Chain ebc4f07d orchestrator grant gone — re-tick in SCHEDULES (desk code from ~/.local/state/starnet/sidecar.log)

## Live listings (Etsy, read 2026-12-15)
| Listing | What | Price |
|---|---|---|
| 4634585355 | Custom Memorial Slideshow Video (done for you, 48 h) | $200.00 |
| 4635920575 | Memorial Slideshow Backgrounds, 59 garden | $39.99 |
| 4639672419 | Wedding Slideshow Backgrounds, 59 floral garden | $39.99 |
| 4640166209 | Quinceañera Slideshow Backgrounds, 59 floral Mexican garden | $39.99 |
| 4640181405 | Sweet 16 Slideshow Backgrounds, 59 floral garden | $39.99 |

## House rules (every listing — TEAM-SYNC.md)
- Canonical: `../_shared/listing-house-rules.md`

## Open issues (from etsy_draft.py verify, read-only)
1. Alt text missing on photos of all 5 listings (Duet's job — browser)
2. Memorial pack 4635920575: 4 photos (aim 5-10); description needs memorial-only text
3. Custom video 4634585355: instant download is a PNG; shop standard is PDF
4. Pinterest pins week-of-2026-12-14: wedding and Sweet 16 pins use memorial images, link to 4635920575 — remake from each pack's own images, link to 4639672419 / 4640181405

## Who does what (TEAM-SYNC.md)
| Helper | Does | Never does |
|---|---|---|
| Claude Duet (browser) | Makes/edits listings on etsy.com, writes shop text, Higgsfield mockups | Publish |
| Claude Code (~/starnet) | Builds/repairs tools, renders slideshow videos, makes API drafts when asked, keeps docs | Publish, spend, touch keys/payments |
| StarNet (agents) | Research (SCOUT, HARVEST), design briefs (DESIGNER), rule checks (QC_EDITOR), listing packets (PUBLISHER), weekly report (NIGHT4CHRIST) | Publish, spend outside caps, generate Higgsfield images (owner yes per job) |
| Owner | Taps Publish, approves money/prices/Higgsfield jobs/new product line | — |

## Where to read more
- ~/starnet/docs/litedesignz/TEAM-SYNC.md — who does what, listings, house rules, gaps, next work
- ~/starnet/docs/litedesignz/ADD-A-LISTING.md — one listing procedure (Duet, etsy-add-listing skill, PUBLISHER skill)
- ~/starnet/docs/litedesignz/SLIDESHOW.md — Garden of Memories slideshow tool record
- ~/starnet/docs/LITEDESIGNZ.md — shop text, branding, master Higgsfield jobs, backgrounds, credits, rules
- ~/starnet/handoff.md — StarNet live handoff (start here for station work)

## Constraints
- No KJV, verses, or watercolor on LiteDesignz (those are knight4christ)
- Shared rules: `../_shared/rules-for-every-ai.md`; brand rules: `../_shared/brand-guidelines.md`
