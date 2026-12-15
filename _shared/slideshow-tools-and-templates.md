---
kind: shared-rule
name: slideshow-tools-and-templates.md
verified: 2026-12-15
---

# slideshow-tools-and-templates.md — slideshow tools, title cards, music (canonical home)

One short map for slideshow templates, title cards, and production helpers.

## What this area contains
Templates, title card designs, music fitting tools, and verification scripts for the slideshow production line.

## Where templates live (originals in Termux, preserved untouched)
- Title cards: ~/.local/share/StarNet/workspaces/webdesigner/slideshow/gom_titles.py
  (--title-style hero|minimal|whole-soft|whole-print, --portrait, --portrait-crop, --intro-only)
- Versioned copies: ~/starnet/docs/litedesignz/gom-tools/ (v5, v6, v7 kept as backups)
- Music test scripts: ~/starnet/docs/litedesignz/music/ (build scripts for test1/test2/test3/test5/nostalgic — kept as backups only)
- Verification: ~/starnet/docs/litedesignz/verify/ (check-all.mjs, final.txt)

## Title card styles (v7, 2026-12-13)
- hero, minimal, whole-soft, whole-print (--title-style)
- --portrait, --portrait-crop, --intro-only (8 s proof)
- Default with --name: whole-soft if --portrait, else minimal; plain = old serif card

## Music versions (gom-music-nostalgic-long.mp3, automatic for every order)
- 37 fitted versions (5:01.4–7:59.5)
- Full version 7:19.5; short version 5:12.9
- Refuses beyond 7:59.5 (exit 5)

## Verification
- verify_gom.py v5 — independent frame-by-frame pixel check of photos, backgrounds, text scenes, captions, timing, end black

## Source
- ~/starnet/docs/litedesignz/SLIDESHOW.md
- ~/starnet/docs/litedesignz/MUSIC-PICKS.md

## The builder and its files (originals in Termux, preserved untouched)
- Builder: ~/.local/share/StarNet/workspaces/webdesigner/slideshow/gom_build.py (v7)
- Title cards: gom_titles.py (--title-style hero|minimal|whole-soft|whole-print, --portrait, --portrait-crop, --intro-only)
- Checker: verify_gom.py (v5)
- Backgrounds: slideshow/bgs/00–56.jpg (00 = intro) + bgs/LAYOUT.json
- 36 r4 backgrounds also available (bg-gom-r4-01..36)
- Music fitting: gom_music_fit.py OUT.mp3 --order PHOTOS_DIR [--text FILE]

## Theme music (automatic for every order)
- gom-music-nostalgic-long.mp3 (Nostalgic violin and piano, Icsilviu, Pixabay, 7:19.5)
- Every order automatically gets this song fitted to video length. No "pick the song" step.
- 37 fitted versions (5:01.4–7:59.5). Refuses beyond 7:59.5 (exit 5).
- Source: ~/starnet/docs/litedesignz/MUSIC-PICKS.md
