---
kind: tracking-record
name: CURRENT-STATUS.md
verified: 2026-12-15
scope: all-projects
---

# CURRENT-STATUS.md — verified current condition of each major project

All status verified by reading source files. Nothing was changed, restarted, or spent during this inventory.

================================================================================
1. LITEDESIGNZ — Etsy shop (flagship product line "Garden of Memories")
================================================================================

Status: LIVE — 5 active listings, 0 drafts (read from Etsy 2026-12-15). StarNet agent automation is BLOCKED (Anthropic credit too low — no agent runs work until credit added or models changed).

Source: `~/starnet/docs/litedesignz/TEAM-SYNC.md`, `~/starnet/handoff.md`, `~/starnet/docs/LITEDESIGNZ.md` (read 2026-12-15)

Live listings (read from Etsy 2026-12-15):
- 4634585355 — Custom Memorial Slideshow Video (done for you, 48 h) — $200.00
- 4635920575 — Memorial Slideshow Backgrounds, 59 garden — $39.99 (4 photos; description still says wedding/sweet-16 — needs memorial-only text)
- 4639672419 — Wedding Slideshow Backgrounds, 59 floral garden — $39.99
- 4640166209 — Quinceañera Slideshow Backgrounds, 59 floral Mexican garden — $39.99
- 4640181405 — Sweet 16 Slideshow Backgrounds, 59 floral garden — $39.99

Open issues (from `etsy_draft.py verify`, read-only):
- Alt text missing on photos of all 5 listings (Duet's job — browser)
- Memorial pack (4635920575) has 4 photos (aim 5-10); description needs memorial-only text
- Custom video (4634585355): instant download is a PNG instruction sheet; shop standard is PDF
- Pinterest pins: fixed 2026-12-18 — each pack pin links to its own listing and uses its cover photo (weeks 12-21 and 12-28 checked, 14/14). This week's (12-14) Tue/Thu/Sat pins carried the old copy; corrected copies are in that week's fixed subfolder (also in litedesignz-for-duet).

Etsy API: read works; drafts built end-to-end (test draft 4639116000 made 2026-12-12 22:24 PST — owner should delete it on etsy.com; sync now covers active+draft+inactive+expired+sold_out; sync scheduled via cronie every 6h but not scheduled in StarNet cron).

Blocked: Direct Anthropic account answered "credit balance is too low" on 2026-12-14 03:03. All 10 StarNet agents run on it, so no agent run works until the owner adds credit or chooses other models. After the 12-15 dossier edit, the chain's `orchestrator` grant must be re-ticked in SCHEDULES (desk code from `~/.local/state/starnet/sidecar.log`).

Team: Claude Duet (browser listings, shop text, Higgsfield mockups), Claude Code (builds, renders, repairs), StarNet (research, drafts, reports), owner (Publish tap, money).

================================================================================
2. NIGHT4CHRIST — Christian printable products (KJV)
================================================================================

Status: SEPARATE shop from LiteDesignz. KJV rules stay for knight4christ (not LiteDesignz).

Source: `~/starnet/docs/LITEDESIGNZ.md` (read 2026-12-15)

- Products: KJV scripture printables (see `~/.local/share/StarNet/workspaces/agent/verses-for-hard-days/` for "Verses for Hard Days" — 10 KJV scripture printable pages, listing draft, approved-to-publish, not yet published)
- No NIV permission; KJV only
- No Etsy API; publishing is manual (owner taps Publish on etsy.com)
- PUBLISHER's NIV set-of-3 draft must NOT be published

================================================================================
3. GARDEN OF MEMORIES — memorial slideshow videos (slideshow production)
================================================================================

Status: BUILT AND TESTED (2026-11-30). v5 + soft-edge + BT.709 colour + v7 title cards = locked standard. Nothing went to Etsy; $0 spent building.

Source: `~/starnet/docs/litedesignz/SLIDESHOW.md`, `~/starnet/docs/LITEDESIGNZ.md` (read 2026-12-15)

Tool: `~/.local/share/StarNet/workspaces/webdesigner/slideshow/gom_build.py` (v7) + `gom_titles.py` + `verify_gom.py` (v5, at `webdesigner/workshop/gom-slideshow/verify_gom.py`)
Backgrounds: 57 backgrounds (`slideshow/bgs/00–56.jpg`, 00 = intro; includes the 36 r4 backgrounds). Mockups: 6.
Images: 137 LiteDesignz images registered in BOTH CENTRAL OUTBOX and DELIVERABLES (byte-verified)
Theme music: `gom-music-nostalgic-long.mp3` automatic for every order (Nostalgic violin and piano, 7:19.5; Icsilviu, Pixabay)

Customer order:
- order1 v5 (2026-12-07): 58 photos, soft-edge, 7:12.533, pass incl. layout 58/58

Open (owner decision pending):
- 33 missing DELIVERABLES cards (hidden when 16 conversations deleted 11-28 5:29–7:09 PM). 23 of 24 files still on disk.
- Light vs dark text-card lettering
- Optional fresh 1080p v3 test render

Goals (owner, 2026-11-30): 2 of 3 met — digital downloads and memorial slideshow videos done. Reels next.

================================================================================
4. STARNET — agent station
================================================================================

Status: LIVE v0.15.4 (`~/starnet-next`, branch phone-port-v0.15.4). ARMED. save/roster rev 6244 CONSISTENT.

Source: `~/starnet/handoff.md` (read 2026-12-15)

- health ok, sidecar 8820, `.spend-pending` 0, ARMED
- Production ARMED since 2026-11-21
- 10 agents: NIGHT4CHRIST (Commander), SCOUT, DESIGNER, PUBLISHER, HARVEST, STORYWRITER, DIRECTOR, PRODUCER, QC_EDITOR, COPYWRITER
- Models: Fable 5.2 ×4 (NIGHT4CHRIST, DESIGNER, QC_EDITOR, PUBLISHER), Opus 5.5 ×6 (SCOUT, HARVEST, STORYWRITER, DIRECTOR, PRODUCER, COPYWRITER)
- approvalMode: full on 8, ask on 2 (PRODUCER, COPYWRITER)
- Routines: 11 total — 1 enabled (chain ebc4f07d), 10 paused (paused 2026-11-26 08:48 PST, owner's yes), 1 scheduled-not-run (smoke test). Full schedule in 00-SYSTEMS/starnet-workflows.md.
- Chain `ebc4f07d` → "LiteDesignz weekly beat" (text only). Cap $5, Mon 03:00 LA, next 12-21. NOT RUN — blocked on Anthropic credit + orchestrator grant.

Blocked:
1. Anthropic credit too low — no agent runs work until credit added or models changed
2. Chain `orchestrator` grant gone — re-tick in SCHEDULES (desk code)

================================================================================
5. CLAUDE CODE / TERMUX / OMNIROUTE — technical environment
================================================================================

Status: Installed and verified.

Source: `~/starnet/CLAUDE.md`, `~/starnet/STATION_FIELD_NOTES.md` (read 2026-12-15)

- Claude Code 2.1.331 (glibc-patched, Termux); shim at `~/.local/share/claude-termux/versions/2.1.331`
- `~/.local/bin/claude` removed (updater broke it); `claude` runs patched version
- `~/.claude/settings.json` has `DISABLE_AUTOUPDATER="1"`
- StarNet live tree: `~/starnet-next`; old tree: `~/starnet` (0.12.5)
- OmniRoute via `node "$PREFIX/lib/node_modules/omniroute/bin/omniroute.mjs" serve`
- `start-starnet.sh` starts OmniRoute first, then StarNet, with wake lock
- Termux:Boot auto-start tested 2026-11-26 00:33 PST

================================================================================
6. FUNERAL-HOME LEADS (outreach prospect list)
================================================================================

Status: RESEARCH DONE. Nothing sent. Waiting on owner (Gmail login + postal address for CAN-SPAM).

Source: `~/starnet/handoff.md` (read 2026-12-15), `~/litedesignz-leads/` (private, outside repo)

- 647 homes (292 duplicates merged), 450 fit, 204 with public email (53 general inbox), 44 states
- Only 5 mention tribute videos on their sites
- Collector bug fixed (name from linkName anchor); 9 street-address names corrected
- Next: first batch ~20 for approval

================================================================================
7. PINTEREST ORGANIC
================================================================================

Status: PLAN DONE. 6 pins made from 59 backgrounds ($0, checked by eye).

Source: `~/starnet/handoff.md` (read 2026-12-15)

- Plan: `~/litedesignz-leads/pinterest/pinterest-plan.md` (verdict Test, decision date 2027-03-13)
- Pins: `Downloads/litedesignz-pinterest-pins/`

================================================================================
8. DAILY PREP WORKER
================================================================================

Status: LIVE (cron `30 7 * * *`), verified firing under cron 08:52.

Source: `~/starnet/handoff.md` (read 2026-12-15)

- Worker: `~/litedesignz-leads/worker/ld_worker.py`
- Output: `Downloads/litedesignz-daily-report.md`
- Never sends, posts, or publishes; no Higgsfield (credits need a yes per job)
