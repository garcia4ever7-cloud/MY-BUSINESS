---
kind: shared-rule
name: slideshow-production-rules.md
verified: 2026-12-15
---

# slideshow-production-rules.md — how a slideshow order is made (canonical home)

One short map for how slideshow production work is performed.

## Production workflow (customer order)

1. Receive customer photos (1–60) and optional text file
2. Run gom_build.py PHOTOS_DIR OUT.mp4 [--name "Name"] [--dates "YYYY – YYYY"] [--text FILE]
   - Photos sorted by filename; 61+ refused; duplicates stopped (sha256 or dHash within 20 bits)
   - Default style: soft-edge (v5 locked standard)
3. Fit music: gom_music_fit.py OUT.mp3 --order PHOTOS_DIR [--text FILE]
   - Automatically uses gom-music-nostalgic-long.mp3 fitted to video length
4. Verify: verify_gom.py VIDEO REPORT PHOTOS_DIR BGS_DIR OUT_JSON [TEXT_FILE]
   - Independent pixel-level check: photos, backgrounds, text scenes, captions, timing, end black
5. Deliver video + report (OUT.report.json with counts, lengths, schedule, every card's exact text)

## Timing rules (v3)
- Any count 1–60 makes at least 5:00 (target = max(5:00, song length))
- All 57 backgrounds appear in every video, each once, in order
- Photos hold up to 14 s each (min 5 s)
- Customer text as timed cards on garden scenes only (never over a face)

## Customer text rules (--text FILE)
- Copied exactly, nothing added (no verses, no captions we wrote)
- Marker lines: @opening, @story, @closing, @caption FILENAME: text
- Cards split at sentence ends and paragraph breaks, ≤ 3 lines / 40 words, never mid-sentence

## Constraints
- No text or verses in the art
- Higgsfield upscale_image repaints — never use on customer photos
- Nothing published to Etsy by an agent
- v5 defaults = standard; don't change without owner's OK

## Source
- ~/starnet/docs/litedesignz/SLIDESHOW.md
