# StarNet status (live)

Source of truth for ChatGPT and helpers. Kept updated by Claude. No keys or passwords.

Kept up to date by Claude (Claude Duet). Last updated: Thu Dec 24, 2026, ~4:30 AM PT, from a read-only check of all three repos on GitHub. For ChatGPT and any other helper: read this first. It holds no keys, tokens or passwords.

## Mission and priorities

1. Main goal: StarNet's agents run the LiteDesignz Etsy shop on their own, with as few owner taps as possible. Spending, publishing and going live stay behind the owner's approval.
2. Secondary: LIVE-STREAM (AI knight story video and a Bible-teaching live stream for non-believers, built on the KJV and GodLogic Apologetics' teachings; core rule: never stray from "Jesus is God").
3. HARVEST is a separate income-hunting agent, not part of the Etsy team. The owner works only from a Samsung Fold phone (Termux, Claude Code, no computer).

## Repos on GitHub (checked Dec 24, ~4:25 AM PT)

- starnet (PUBLIC): `feat/harness-backend-station-20261124` at 15c91920 (Dec 24 1:40 AM PT, handoff note only). `phone-port-v0.15.4` at b790a283 (Dec 22). Local `feat/harness-backend` is never pushed itself; pushes go to the station branch by cherry-pick. Two commits stay local forever: 32afbe2b7 (Etsy audit, private) and e1488c0cd (third-party pages).
- LIVE-STREAM (private): `master` at 82cd79e (Dec 24 1:16 AM PT): 8 knight-memory research notes plus a checked Qur'an source.
- MY-BUSINESS (private, this repo): `main` at 7439274 (Dec 24 4:22 AM PT) before this update: John 1:18 manuscript research and start of John 1:1c.

## StarNet station

- Handoff in the starnet repo: `handoff.md` (START HERE block dated Dec 21; "WHERE WE LEFT OFF" Dec 23 ~9 AM PT).
- Live code: `~/starnet-next` (phone-port-v0.15.4). Docs and scripts: `~/starnet`.
- Gemini: a new API key is saved on the phone (never in any repo). StarNet uses it from the next StarNet start (needs the owner's yes). After it is confirmed, the old commented line and its backup file get deleted.
- Not built yet: the watch-gemini skill (needs the owner's yes).

## Models and fallback

- 10 agents: NIGHT4CHRIST, DESIGNER, PUBLISHER, QC_EDITOR on Anthropic (claude-fable-5-2); SCOUT, HARVEST, STORYWRITER, DIRECTOR, PRODUCER, COPYWRITER on Codex (gpt-6-luna, ChatGPT Go plan, $0).
- Fallback ["openai/gpt-4o"] goes straight to OpenAI (verified Dec 21, about $0.05 per run).

## Scheduled runs

- Weekly chain ebc4f07d "LiteDesignz weekly beat (NIGHT4CHRIST leads)": next Mon Dec 28, 3:00 AM PT, $5 cap. Its unattended grant was checked and fine on Dec 22.
- Weekly business operator cycle (cron): Wednesdays 4:10 AM PT; next Wed Dec 30. It stops at the owner's approval line and never touches Etsy, money or prices. No result of the first run (Wed Dec 23) is written down yet.
- Grant check: Sundays 6:00 PM PT.

## Etsy (LiteDesignz)

- 11 active listings (per the Dec 22 handoff): 6 background packs (Memorial, Wedding, Quinceañera, Sweet 16, Engagement, Graduation), the custom video, Graduation signs, Retirement signs, Quinceañera signs, Retirement advice cards.
- Standing rule: every listing gets its own flowers (flower library `docs/litedesignz/FLOWERS.md` in starnet).
- StarNet can draft, update and publish listings, but cannot change the shop logo or banner (Etsy token has no shops_w).

## LIVE-STREAM

- Knight memory (`07-LLM/knight-memory/`): whole KJV (exact), 24 objections, GodLogic notes and a 39-video list. The knight always reads 3 files (core rule, persona, theme), can search 16, and looks verses up in the whole KJV. The 14 research notes are all "load: no" for now. The loader stays OFF until go-live.
- Honest gaps in the research notes: no opponent quoted from their own sources yet (Muslim, Jehovah's Witness, Unitarian, atheist), no Hebrew or Greek text or other translations in the folder, 1 John 5:7 only second-hand.
- The README's "Where we left off" is still dated Dec 23 and doesn't list the Dec 24 notes.
- Blender and story: last commits Dec 23 by 7:11 AM PT (clay pass, battle sets, fight pacing, resume note). Blender skills plugin 1.1.0 (10 skills) is in Claude Duet.

## Bible research (MY-BUSINESS `research/bible/`)

- John 1:18: six of nine early Greek manuscripts read "only begotten God" (P66, P75, Sinaiticus, Vaticanus, Ephraemi, L); three read "Son" (Alexandrinus, the W supplement, Theta). Confidence high that the earliest copies say "God". Still to check: two readings taken only from an apparatus, later correctors, manuscript dates, church fathers and early versions. The INTF site was unreachable; published scholarly transcriptions were used.
- John 1:1c: started. "The Word was God" (no article before "God") is in every early copy read. Grammar views still to be sourced.
- Not yet added to the knight's memory (needs the owner's yes).

## Waiting on the owner

1. Yes or no on adding the John 1:18 line to the knight's memory.
2. GodLogic video transcripts or screen recordings, so the knight can use his arguments.
3. StarNet restart to switch to the new Gemini key; then delete the old line and backup.
4. The ChatGPT chat's text (export, paste or screenshots).
5. Shop: pick and upload the shop logo; approve or skip the graduation advice cards (cycle 20261222-024522, $4.99); tick Etsy's AI box where shown.
6. Before go-live: test on the GPU host (safety filter, 45-word reply limit), then turn the knight memory on.

## Change log

- Dec 21: fallback fix and gate fix live after sidecar restart; Dec 21 handoff committed (f83857b7a); ChatGPT roadmap reordered with Etsy first.
- Dec 21 ~6:05 AM PT: OpenAI fallback VERIFIED (OK-GPT40-DIRECT, $0.053, commit 83f383d21); weekly chain ebc4f07d ran ok at about $2.26, DESIGNER hit its $1 cap.
- Dec 24 ~4:30 AM PT: full refresh from a read-only check of all three repos: repo heads, scheduled runs, shop, knight memory, John 1:18 and 1:1c research, owner list.
