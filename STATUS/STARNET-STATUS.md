# StarNet status (live)

Source of truth for ChatGPT and helpers. Kept updated by Claude. No keys or passwords.

Kept up to date by Claude (Claude Duet). Last updated: Mon Dec 21, 2026, ~6:05 AM PT. For ChatGPT and any other helper: read this first. It is the shared picture of where StarNet stands. It holds no keys, tokens or passwords.

## Mission and priorities

1. Main goal: StarNet's agents run the LiteDesignz Etsy shop on their own, with as few owner taps as possible. Spending, publishing and going live stay behind the owner's approval.
2. Secondary: LIVE-STREAM (AI knight story video and live stream).
3. HARVEST is a separate income-hunting agent, not part of the Etsy team. The owner works only from a Samsung Fold phone (Termux, Claude Code, no computer).

## StarNet station (verified Dec 21, 4:47 AM PT, read-only)

- Branch feat/harness-backend, HEAD f83857b7a.
- Sidecar PID 7948 (launcher 7934). Health ok. Production ARMED. .spend-pending empty. Config integrity CONSISTENT, rev 6301.
- Live fixes: production gate fix da43140c1, fallback routing fix 7427a3b45.
- Since then, 2 more local commits (not pushed): 5eb958b47 (Sync rule at the top of CLAUDE.md; Dec 20-21 Graduation brief marked CLOSED) and 83f383d21 (fallback marked VERIFIED in handoff.md CURRENT STATE).
- Full handoff in the repo: docs/handoffs/2026-12-21-starnet-handoff.md (pointer at the top of handoff.md CURRENT STATE).

## Models and fallback

- 10 agents: 4 on Anthropic, 6 on Codex (ChatGPT Go plan).
- Fallback chain ["openai/gpt-4o"]: openai/ slugs go straight to OpenAI (API key, billed per use). Every other slug still goes through OpenRouter (about $6 left).
- Fallback VERIFIED Dec 21: saved chain ["openai/gpt-4o"], and the openai/ prefix routes to the direct OpenAI provider, not OpenRouter. The owner's test returned OK-GPT40-DIRECT, outcome succeeded, cost $0.053.
- Suggested: set a monthly spending limit on the OpenAI account.

## Git rules

- The starnet repo is PUBLIC. Push only with the owner's yes for that push.
- 9 commits are unpushed on feat/harness-backend (none pushed). Two must never be pushed: 32afbe2b7 (Etsy audit, already in the private MY-BUSINESS repo) and e1488c0cd (third-party pages with an example private key).
- Upstream tracking is wrong: it points at origin/feat/harness-backend-20261122. The real target is origin/feat/harness-backend-station-20261124. Fix that before any push.

## Weekly chain

- Chain ebc4f07d "LiteDesignz weekly beat (NIGHT4CHRIST leads)", Mondays 03:00 PT, $5 cap.
- Ran Mon Dec 21 03:07 PT, status ok, total about $2.26.
- NIGHT4CHRIST (claude-fable-5.2) succeeded, $1.251. SCOUT (gpt-6-luna / codex) succeeded. DESIGNER (claude-fable-5.2) stopped out_of_budget at its $1 per-worker cap (a file write timed out, then a shell error).
- unattendedGrants ['orchestrator'] is present, so no re-tick is needed. Next run Mon Dec 28 03:00 PT.
- Open: DESIGNER's $1 per-worker cap stopped it mid-run. The owner decides whether to raise it.

## Etsy (LiteDesignz)

- The Dec 20-21 Graduation brief in StarNet is CLOSED: it was a pipeline test only. The real Graduation and Engagement packs are made outside StarNet (Claude Duet and the owner, with new flowers).

- Alt text done on all 39 photos across the 4 pack listings (Dec 20).
- Open: Graduation pack QC decisions (flower rule, ranunculus, cover image, $39.99 price), then publish.
- Open: Engagement listing publish (needs the owner's Etsy sign-in).

## LIVE-STREAM (reported by Claude Duet, Dec 21)

- Blender previews done for fights 1 to 18 of 26 on a cloud computer.
- Giant Fear and Ring of Swords have first-version clips (Dec 19), not yet redone with the locked white knight.
- Higgsfield Blender box with phone camera control works (Dec 19). It costs 71 credits an hour. Renting, Chrome sign-in, Walking mode and Allow taps are manual every time.
- Higgsfield balance 111.59 credits. Video budget: 100 credits total. The rest stays for Etsy templates.
- Two fight builders, both kept. The cloud builder (made the previews) is being pushed to a new branch, cloud-fight-builder, in the private LIVE-STREAM repo (pending). The phone builder on phone-sync passes spec checks for all 26 fights, but its renderer only renders 24 of 120 frames of fight 1, wrongly framed.
- Never done yet: a GPU host running the pipeline, a call through the repo's Higgsfield client, any StarNet connection to LIVE-STREAM.

## Next steps (in order)

1. Finish the Graduation and Engagement Etsy listings.
2. Build the autonomous Etsy workflow: agents research, write, design, check and prepare listings with minimal owner steps.
3. Owner decides whether to raise DESIGNER's $1 per-worker cap.
4. Sort the 9 commits: fix upstream, keep the two private ones out.
5. Then a read-only StarNet connection to LIVE-STREAM.

## Change log

- Dec 21: fallback fix and gate fix live after sidecar restart; Dec 21 handoff committed (f83857b7a); ChatGPT roadmap reordered with Etsy first.
- Dec 21 ~6:05 AM PT: OpenAI fallback VERIFIED (OK-GPT40-DIRECT, $0.053, commit 83f383d21); Sync rule added to CLAUDE.md and Graduation pipeline-test brief closed (5eb958b47); 9 commits unpushed; weekly chain ebc4f07d ran ok at about $2.26, DESIGNER hit its $1 cap; fallback test removed from next steps.
