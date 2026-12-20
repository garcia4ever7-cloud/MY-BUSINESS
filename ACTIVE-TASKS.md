# ACTIVE-TASKS.md — unfinished, blocked, waiting, and ready-for-action items

All items verified against source files. None of these were acted on during this inventory.

================================================================================
BLOCKED — waiting on owner action
================================================================================

1. StarNet agent automation — Anthropic credit too low
   - All 10 StarNet agents run on direct Anthropic. The 12-14 03:03 chain failed with
     "anthropic http 400 — credit balance is too low" after SCOUT ($1.57 lead + $0.28 SCOUT).
   - No agent run works until the owner adds Anthropic credit or chooses other models.
   - Fallback = OpenRouter ($6.18 left of $45, read 2026-12-14). One Haiku run cost $3.82,
     so switching would empty it in 1-2 beats.
   - Source: ~/starnet/handoff.md (12-14 block)

2. Chain ebc4f07d orchestrator grant — re-tick needed
   - After the 12-15 dossier edit, the chain's orchestrator grant is gone
     (unattendedGrants: []). NIGHT4CHRIST's dossier also changed.
   - Re-grant in SCHEDULES with the desk code from ~/.local/state/starnet/sidecar.log.
   - Cap $5, Mon 03:00 LA, next run 12-21. NOT RUN.
   - Source: ~/starnet/handoff.md (12-14 block)

3. Etsy shop listing fixes (Duet's job — browser)
   - Alt text missing on photos of all 5 listings — VERIFIED read-only via Etsy API 2026-12-20 (passes on Custom Video 4634585355; fails on Memorial 4635920575, Wedding 4639672419, Quinceañera 4640166209, Sweet 16 4640181405).
   - Memorial pack 4635920575: 4 photos (aim 5-10); description needs memorial-only text. VERIFIED read-only.
   - Custom video 4634585355: instant download is a PNG; shop standard is PDF. VERIFIED read-only (file is upload-b904b312abe60a94.pdf).
   - Live edits (add alt text, remove Sweet 16 photos 10/11, add AI-disclosure line to Sweet 16 description) require updating live listings — `etsy_draft.py` is drafts-only (no updateListing), so this needs the owner's Etsy sign-in/edit on etsy.com or an authorized live edit.
   - Source: ~/starnet/docs/litedesignz/TEAM-SYNC.md (Gaps found 2026-12-15)

4. Pinterest pin remakes (Duet/owner)
   - 2026-12-18: fixed for all coming weeks (worker fixed, 14/14 links checked). Left: this week's Tue/Thu/Sat pins; corrected
     copies are in Downloads/litedesignz-pinterest-pins/week-of-2026-12-14/fixed (also in litedesignz-for-duet). Swap Saturday's before it posts.
   - Wedding and Sweet 16 pins (week-of-2026-12-14) use memorial images and link to
     4635920575. Remake from each pack's own images; link to 4639672419 / 4640181405.
   - Source: ~/starnet/docs/litedesignz/TEAM-SYNC.md

5. Etsy test draft deletion (owner)
   - A test draft (listing 4639116000, state=draft) was made 2026-12-12 22:24 PST via
     the Etsy API draft tool. Owner should delete it on etsy.com (no listings_d scope
     by design, so it will not publish without a second step).
   - Source: ~/starnet/handoff.md (12-13 block)

================================================================================
WAITING — owner decision pending
================================================================================

6. 33 missing DELIVERABLES cards (slideshow production)
   - Hidden when 16 conversations deleted from the page on 11-28 (5:29–7:09 PM)
     — 34 cards from two conversations: NIGHT4CHRIST's Faith Journal v8 chat (Oct 27–30)
     and one SCOUT routine thread.
   - 23 of 24 files still on disk.
   - Option 1 (recommended): re-register surviving files as new cards (16 images ± documents).
   - Option 2 (not advised): undo conversation deletes by hand-editing session-tombstones.json.
   - Also open: was the 11-28 delete intended?
   - Source: ~/starnet/docs/litedesignz/SLIDESHOW.md (Open), ~/starnet/docs/LITEDESIGNZ.md

7. Light vs dark text-card lettering (slideshow production)
   - Owner asked for light with a gentle shadow, same look as the name card; light letters
     judged too weak on pale misty centres. Name-card look kept; owner may still choose light.
   - Source: ~/starnet/docs/litedesignz/SLIDESHOW.md (Customer text)

8. Funeral-home outreach first batch ~20
   - 647 homes researched (292 duplicates merged), 450 fit, 204 with public email, 44 states.
   - Waiting on owner: Gmail login at private prompt + postal address for CAN-SPAM.
   - Source: ~/starnet/handoff.md (12-13 block)

================================================================================
READY — no owner action needed, can proceed when desired
================================================================================

9. LiteDesignz next occasion pack (StarNet Mon chain)
   - Once chain is unblocked: SCOUT evidence → DESIGNER pack brief + 59 Higgsfield prompts →
     QC_EDITOR checks against rules (text only, no image opening) → PUBLISHER spec + dry run.
   - Next occasion chosen from SCOUT's evidence (graduation, baby shower, anniversary…).
   - Text only — no images generated, nothing sent to Etsy unattended.
   - Source: ~/starnet/handoff.md (12-14 block, StarNet unattended)

12. LiteDesignz Etsy audit saved to MY-BUSINESS
    - Read-only live pull via StarNet's Etsy API key ($0 spent, nothing changed on Etsy).
    - Saved at `05-LISTING/litedesignz-etsy-audit-20261218/`.
    - Scanned for keys/secrets — clean, public Etsy ids only.
    - Source: ~/starnet/scale-out/litedesignz-etsy/ (12-18), moved to MY-BUSINESS 2026-12-20.

10. Garden of Memories slideshow — optional fresh 1080p v3 test render
    - The registered 1080p test video is v1 (5:20). A fresh 1080p v3 render (~10 min) has not
      been made yet.
    - Source: ~/starnet/docs/litedesignz/SLIDESHOW.md (Test results)

11. Reels team (Studio crew for YouTube Shorts)
    - Studio crew kept for future YouTube Shorts / reels from the packs and slideshow samples.
    - Routines stay OFF until the owner starts that work.
    - Source: ~/starnet/docs/litedesignz/TEAM-SYNC.md
