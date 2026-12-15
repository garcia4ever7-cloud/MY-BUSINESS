---
kind: tracking-record
name: DECISIONS.md
verified: 2026-12-15
scope: all-projects
---

# DECISIONS.md — important decisions, constraints, and reasons behind them

All decisions verified against source files. Original dates and version numbers preserved.

================================================================================
LITEDESIGNZ DECISIONS
================================================================================

1. LiteDesignz Garden of Memories = flagship product line (owner, 2026-11-28)
   - Every agent uses this style and theme by default for LiteDesignz work.
   - Source: ~/starnet/docs/LITEDESIGNZ.md, ~/starnet/handoff.md (11-28 block)

2. Style: litedesignz-garden-of-memories (active, MAIN for LiteDesignz)
   - Photoreal cottage-garden scene, soft natural light, building in background, real seasonal
     flowers, open calm centre, no text or verses in art, 4K cropped to 3840x2160.
   - No KJV, verses, or watercolor for LiteDesignz (those are for knight4christ).
   - Source: ~/starnet/docs/LITEDESIGNZ.md, ~/starnet/CLAUDE.md

3. House rules for every listing (TEAM-SYNC.md)
   - 59 light real-photo garden backgrounds (3840x2160) as ONE PDF with Google Drive link
   - No ZIPs (Etsy limit 20 MB per digital file)
   - Own images per listing; cover = Higgsfield device scene from owner's favourited set
   - AI note on every listing description
   - Alt text on every photo; 13 tags (≤20 chars each); title ≤140 chars; 5-10 photos
   - Publish is owner's one tap; helpers stop at checked draft
   - Source: ~/starnet/docs/litedesignz/TEAM-SYNC.md

4. Pricing: packs $39.99, custom memorial video $200 (owner-decided)
   - Source: ~/starnet/docs/litedesignz/TEAM-SYNC.md

5. Chain ebc4f07d = text-only "LiteDesignz weekly beat" (2026-12-15)
   - SCOUT evidence → DESIGNER pack brief + 59 Higgsfield prompts → QC_EDITOR reads ONLY the
     brief → PUBLISHER spec + dry run. No images generated, nothing sent to Etsy unattended.
   - Cap $5, Mon 03:00 LA, next 12-21.
   - Source: ~/starnet/handoff.md (12-14 block)

6. Studio crew routines stay OFF (YouTube Shorts / reels for future)
   - Source: ~/starnet/docs/litedesignz/TEAM-SYNC.md

================================================================================
GARDEN OF MEMORIES DECISIONS
================================================================================

1. v5 + soft-edge + BT.709 colour + v7 title cards = locked standard (owner approved)
   - Order1 v5 approved: "It came out perfect. I loved everything about it."
   - v5 layout defaults = standard; soft-edge default since v5; BT.709 colour since v6;
     v7 title cards since 2026-12-13.
   - Don't change defaults, layout numbers, or LAYOUT.json without owner's OK.
   - Source: ~/starnet/docs/litedesignz/SLIDESHOW.md

2. Theme music: gom-music-nostalgic-long.mp3 automatic for every order (owner, 2026-12-11)
   - Nostalgic violin and piano (Icsilviu, Pixabay), 7:19.5. No "pick the song" step.
   - Fits to video length: keeps piano opening and real ending; shortens at natural joins
     (5:01.4 minimum); extends past 7:19.5 by repeating quiet passage (to 7:59.5); refuses
     beyond that.
   - Source: ~/starnet/docs/litedesignz/SLIDESHOW.md (Theme music)

3. 137 LiteDesignz images registered in BOTH CENTRAL OUTBOX and DELIVERABLES (2026-11-28)
   - Byte-verified by page-style ticketed fetch, no duplicates.
   - Source: ~/starnet/docs/LITEDESIGNZ.md (Outbox check)

4. Higgsfield upscale_image repaints — never use on customer photos
   - Source: ~/starnet/docs/litedesignz/SLIDESHOW.md (MemoryMotionCo lessons)

================================================================================
STARNET DECISIONS
================================================================================

1. Live tree = ~/starnet-next (v0.15.4), not ~/starnet (0.12.5) (switch-over 2026-11-26)
   - Source: ~/starnet/handoff.md

2. Production ARMED since 2026-11-21
   - Source: ~/.local/share/StarNet/workspaces/.production-arm.json, ~/starnet/handoff.md

3. Models: Fable 5.2 ×4, Opus 5.5 ×6 (split 2026-11-26 08:32 PST, owner's yes)
   - Source: ~/starnet/CLAUDE.md (Model rotation)

4. Routines paused except chain ebc4f07d (2026-11-26 08:48 PST, owner's yes)
   - SCOUT, HARVEST, Quality Gate, Concept Queue, Print Kit all enabled:false, state:paused
   - Source: ~/starnet/handoff.md (09:30 block)

5. Chain cap $5, $1 per worker (2026-11-26 ~05:45 PST, owner's yes)
   - Raised from $0.50 chain / $0.25 others.
   - Source: ~/starnet/handoff.md

6. Etsy API connected (read works, drafts built, waiting on owner's Etsy sign-in)
   - App key saved as ETSY_API_KEY; OAuth token saved as ETSY_OAUTH_API_KEY
   - Catalog policy: unattendedSupported:false, so cron agents do not get the key
   - Test draft made 2026-12-12 22:24 PST (listing 4639116000, state=draft); owner should
     delete it on etsy.com
   - Sync scheduled: cronie 1.7.2-4, crontab 17 */6 * * *
   - Source: ~/starnet/handoff.md (12-13 block)

7. Fable 5.2 on NIGHT4CHRIST/DESIGNER/QC_EDITOR/PUBLISHER; Opus 5.5 on other 6 (2026-11-26 08:32)
   - Source: ~/starnet/handoff.md

================================================================================
TECHNICAL ENVIRONMENT DECISIONS
================================================================================

1. Claude Code 2.1.331 (glibc-patched Termux copy), never re-run installer as-is
   - ~/.claude/settings.json has DISABLE_AUTOUPDATER="1"
   - Source: ~/starnet/CLAUDE.md

2. ~/.local/bin/claude removed (updater broke it); claude runs patched version
   - Source: ~/starnet/CLAUDE.md

3. OmniRoute invoked as node omniroute.mjs serve (#!/usr/bin/env node cannot run on Termux)
   - Source: ~/starnet/CLAUDE.md
