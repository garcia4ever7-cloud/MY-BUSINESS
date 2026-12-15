---
kind: tracking-record
name: PROJECT-INDEX.md
verified: 2026-12-15
scope: all-projects
---

# PROJECT-INDEX.md — navigational index of all projects

Verified by reading source files. Original locations preserved; this system references them, does not duplicate them.

================================================================================
05-LISTING (shops)
================================================================================

LITEDESIGNZ — Etsy shop (flagship: Garden of Memories)
- Purpose: Sell digital slideshow background packs and custom memorial slideshow videos on Etsy
- Location: ~/starnet/docs/litedesignz/ (TEAM-SYNC.md, ADD-A-LISTING.md, SLIDESHOW.md), ~/starnet/docs/LITEDESIGNZ.md
- Phone copy: 05-LISTING/litedesignz-shop.md
- Map file: 05-LISTING/litedesignz-shop.md
- Status: LIVE — 5 active listings, 0 drafts. Blocked on agent automation (Anthropic credit).
- Open: alt text on all 5 listings; memorial pack description + photos; custom video PDF download; Pinterest pin remakes
- Team: Claude Duet, Claude Code, StarNet, owner

NIGHT4CHRIST — Christian printable products (KJV)
- Purpose: KJV scripture printable products for Etsy
- Location: ~/.local/share/StarNet/workspaces/agent/verses-for-hard-days/ ("Verses for Hard Days" — 10 KJV pages, listing draft, approved-to-publish, not yet published)
- Phone copy: 05-LISTING/night4christ-shop.md
- Map file: 05-LISTING/night4christ-shop.md
- Status: APPROVED-TO-PUBLISH, not yet published (no Etsy API; owner taps Publish)
- Constraint: KJV only; no NIV permission; PUBLISHER's NIV set-of-3 draft must NOT be published

================================================================================
03-PRODUCTION (slideshows and packs)
================================================================================

Garden of Memories — memorial slideshow videos
- Purpose: Build memorial slideshow videos from customer photos + text (1–60 photos, ≥5:00, all backgrounds appear once)
- Location: ~/.local/share/StarNet/workspaces/webdesigner/slideshow/gom_build.py (v7), ~/starnet/docs/litedesignz/SLIDESHOW.md
- Phone copy: 03-PRODUCTION/memorial-videos.md
- Status: BUILT AND TESTED (2026-11-30). v5 + soft-edge + BT.709 colour + v7 title cards = locked standard.
- Open: 33 missing DELIVERABLES cards; light vs dark text-card lettering; optional fresh 1080p v3 render

Wedding slideshows
- Purpose: Wedding slideshow backgrounds pack (59 floral garden backgrounds, 3840x2160)
- Location: Listing 4639672419 on Etsy ($39.99)
- Status: LIVE

Quinceañera slideshows
- Purpose: Quinceañera slideshow backgrounds pack (59 floral Mexican garden backgrounds)
- Location: Listing 4640166209 on Etsy ($39.99)
- Status: LIVE

Sweet 16 slideshows
- Purpose: Sweet 16 slideshow backgrounds pack (59 floral garden backgrounds)
- Location: Listing 4640181405 on Etsy ($39.99)
- Status: LIVE

Templates
- Purpose: Slideshow templates, title cards, music fitting, verification
- Location: ~/starnet/docs/litedesignz/gom-tools/ (versioned copies), ~/starnet/docs/litedesignz/music/ (music test scripts as backups)

================================================================================
00-SYSTEMS (StarNet)
================================================================================

StarNet agent station
- Purpose: Autonomous agent station running Etsy shop workflows (research, design, listing drafts, weekly report)
- Location: ~/starnet-next (live tree, v0.15.4), ~/starnet (old tree, 0.12.5), ~/.local/share/StarNet/workspaces/ (live data)
- Phone copy: 00-SYSTEMS/starnet.md
- Status: LIVE v0.15.4, ARMED, save/roster rev 6244 CONSISTENT
- Blocked: Anthropic credit too low; chain orchestrator grant gone
- 10 agents, Fable 5.2 ×4, Opus 5.5 ×6

================================================================================
00-SYSTEMS (technical environment)
================================================================================

Claude Code / Termux / OmniRoute
- Purpose: Local AI coding environment and station runtime on Galaxy Z Fold 8 (Termux, F-Droid build)
- Location: ~/.local/share/claude-termux/versions/2.1.331, ~/start-starnet.sh, ~/.config/starnet/env
- Phone copy: 00-SYSTEMS/technical-environment.md
- Status: Installed and verified (Claude Code 2.1.331, Termux:Boot auto-start tested)

================================================================================
07-CUSTOMERS-AND-DELIVERY
================================================================================

Funeral-home leads (outreach prospect list)
- Purpose: Prospect list of funeral homes for tribute video outreach
- Location: ~/litedesignz-leads/ (private, outside repo), out/funeral-homes-usa/
- Status: RESEARCH DONE (647 homes, 450 fit, 204 with public email). Waiting on owner (Gmail login + postal address)

================================================================================
Source documents (originals, preserved untouched)
================================================================================

- ~/starnet/handoff.md — StarNet live handoff
- ~/starnet/CLAUDE.md — Claude Code project instructions
- ~/starnet/STATION_FIELD_NOTES.md — durable station log
- ~/starnet/docs/LITEDESIGNZ.md — LiteDesignz flagship record
- ~/starnet/docs/litedesignz/TEAM-SYNC.md — team roles, listings, house rules
- ~/starnet/docs/litedesignz/ADD-A-LISTING.md — listing procedure
- ~/starnet/docs/litedesignz/SLIDESHOW.md — slideshow tool record
- ~/.local/share/StarNet/workspaces/ — live agent data (W)
