# LiteDesignz Etsy audit — live pull (2026-12-18)

Source: StarNet's read-only Etsy API key (ETSY_API_KEY), GET requests only. Nothing written to Etsy, $0 spent.
Shop page returns 403 to automated readers, so this pull replaces the saved pages.

## Data pulled (scale-out/litedesignz-etsy/)
- `shop.json` — shop record (id 68905930)
- `listings.json` — full detail for all 5 active listings
- `listing_ids.json` — the 5 listing ids
- `summary.json` — condensed, human-readable view

## Shop
- Name: LiteDesignz — "Treasured memories, beautifully crafted to last."
- Active listings: 5 (all live-verified via API)
- Banner: none (`banner_fullxfull: null`)
- About section: none
- Shop favorers: 0
- Accepts custom requests: false

## Listings (live data)

| Listing | Title | Price | Views | Favorites | Photos | Tags | Title len |
|---|---|---|---|---|---|---|---|
| 4640181405 | Sweet 16 Slideshow Backgrounds … | $39.99 | 12 | 0 | 13 | 13 | 128 |
| 4640166209 | Quinceañera Slideshow Backgrounds … | $39.99 | 8 | 0 | 12 | 13 | 132 |
| 4639672419 | Wedding Slideshow Backgrounds … | $39.99 | 11 | 0 | 10 | 13 | 132 |
| 4635920575 | Memorial Slideshow Backgrounds … | $39.99 | 27 | 0 | 4 | 13 | 137 |
| 4634585355 | Custom Memorial Slideshow Video … | $200.00 | 77 | 0 | 8 | 13 | 139 |

All 5 listings are `download` type, `state=active`, each with 13 tags (all ≤20 chars — complies with the 13-tag / 20-char house rule). AI-note disclosure present in every description. Titles are 128–139 chars (limit 140 — compliant but at the ceiling; nothing to cut safely).

## Top fixes (ranked by impact)

### 1. Memorial pack has only 4 photos — house rule is 5–10 [High]
Listing 4635920575 ("Memorial Slideshow Backgrounds") shows **4 photos**. Every other pack has 8–13. This is the flagship memorial line and it's under-photographed vs. its own standard. Add at least 1–6 more pack photos (own images per listing, never reuse another pack's images).

### 2. Memorial pack description still sells weddings / sweet sixteens [High]
Listing 4635920575's description mentions "memorial slideshows, funeral videos, celebration of life" — good — but the house rule (TEAM-SYNC 12-15) flagged that it still says the set is for weddings/sweet sixteens. Now that each occasion has its own pack (Sweet 16, Quinceañera, Wedding, Memorial), make this one **memorial-only** text. Confusing occasion messaging dilutes search relevance and conversion.

### 3. Custom video download is a PNG instruction sheet — shop standard is PDF [Medium]
Listing 4634585355 ($200 custom video) delivers "a PNG instruction sheet" as its instant download. The shop standard (every background pack) is "one PDF with a Google Drive link". Make the custom video download a PDF too.

### 4. Zero favorites on every listing [Medium]
All 5 listings show `favorites: 0`, shop favorers = 0. No social proof anywhere. The memorial pack (the emotional, highest-intent product) has the most views (27) but 0 favorites — its 4-photo thin gallery (#1) is the likeliest culprit. Fix #1 first.

### 5. Shop has no banner or About section [Medium]
`banner_fullxfull: null` and `about: null`. A memorial shop benefits from trust signals — a banner (icon exists) and an About telling the Garden of Memories story would strengthen conversion, especially for the $200 done-for-you video.

### 6. Alt text missing on all 5 photos (carried over from 12-15 verify) [Low — Duet's browser job]
`etsy_draft.py verify` found alt text missing on photos of all 5 listings. Not visible in the API read, but confirmed earlier. Duet fixes in the browser.

### 7. Pinterest pins cross-link wrong packs (carried over) [Low — Duet's browser job]
The wedding and Sweet 16 pins use memorial images and link to 4635920575 (memorial). Remake them from each pack's own images and link to 4639672419 (wedding) / 4640181405 (Sweet 16).

## What's already good (no action)
- 13 tags on every listing, all ≤20 chars
- Titles within 140-char limit
- AI disclosure in every description
- All descriptions complete (WHAT YOU GET / HOW TO USE / Please note)
- Prices consistent: $39.99 packs, $200 custom video
- 59-background, one-PDF-with-Drive-link standard reflected in copy

## Read-only confirmation
- Etsy shop page returns 403 to automated readers — this API pull is the live source of truth.
- No Etsy state changed, no spend. Key never printed.

Next: Duet (browser) fixes #1–3 and #6–7; owner taps Publish when ready.