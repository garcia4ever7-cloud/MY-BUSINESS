---
kind: tracking-record
name: CHANGELOG.md
verified: 2026-12-15
scope: knowledge-system
---

# CHANGELOG.md — dated history of changes to this knowledge system

All entries dated. Original source documents remain untouched in their original locations.

================================================================================
2026-12-18 — Lead Playbook: Ultra Sales installed (basic); website-only skills moved out; Pinterest fixes (owner-approved)
================================================================================

- Reviewed champmack.ai/lead-playbook (10 steps, 8 skill packs). Installed only Ultra Sales (step 7) in basic tier, adapted to the
  phone and the Etsy shop like leads and scale were; reasons for the other seven: 00-SYSTEMS/knowledge-and-skills.md.
- Moved (not deleted) 7 website-only skills to ~/.claude/skills-removed-20261218/ (RESTORE.md there).
- Pinterest worker: pack pins link to their own listing and use its cover; quinceañera added, graduation removed; HD 1920x1080
  copy. Corrected copies of this week's Tue/Thu/Sat pins made.
- Same day: Ultra Sales set to write-to-file (mailbox and Instantly skipped) to keep the no-agent-sends rule. lint_pipeline's
  6 missing-frontmatter failures predate this entry (same list at 9dd3459).

================================================================================
2026-12-15 — ICM self-audit and fixes (owner's audit prompt)
================================================================================

- Root AGENTS.md rewritten as a pure routing table (67 -> 47 lines); its 8 rules moved to _shared/rules-for-every-ai.md.
  New CLAUDE.md: one-line pointer to AGENTS.md. (Old root map kept: ~/my-business-backups/AGENTS.md.pre-icm-20261215)
- _shared/ (factory, one canonical home each): rules-for-every-ai.md (+ guardrails: docs over outputs, edit-source),
  brand-guidelines.md (from 02-DESIGN), listing-house-rules.md (from 05-LISTING/litedesignz-shop.md), slideshow-
  production-rules.md (was 03-PRODUCTION/production-workflow.md), slideshow-tools-and-templates.md (was
  02-DESIGN/templates-and-title-cards.md + the tool and music sections of memorial-videos.md).
- Duplicates replaced by relative links: live station state (canonical 00-SYSTEMS/starnet-production-status.md), the
  routine table (00-SYSTEMS/starnet-workflows.md), the lead summary (07-CUSTOMERS-AND-DELIVERY/customers-and-leads.md),
  generic constraints in 9 files. Root records (CURRENT-STATUS, PROJECT-INDEX, ACTIVE-TASKS, DECISIONS) keep their
  dated summaries on purpose.
- Stage contracts 01-07 + 99 rewritten in 4 parts: Inputs (Working with REQUIRED / ONE-OF / IF-PRESENT / FIX-FROM,
  Reference, Do NOT load, 8k-token budget), Process (halt on missing input), Outputs (output/YYYY-MM-DD-<name>/),
  Check (check.md "pass" / "fail: <reason>"). 99-ARCHIVE's list moved to 99-ARCHIVE/archive-index.md.
- _tools/: check_inputs.py, latest_pass.py, write_check.py (--rows, --forbid), check_links.py, stage_tokens.py.
- Verified: 166 relative links resolve; every stage under 2.8k tokens; gates tested end to end in a temporary copy
  (pass unlocks the next stage, missing file fails, QC FAIL loops to 03 via FIX-FROM, 05 stays locked).

================================================================================
2026-12-15 — Restructured into a sequential stage pipeline (owner's request)
================================================================================

- Nested project folders flattened into stage folders in execution order: 00-SYSTEMS (reference), 01-RESEARCH,
  02-DESIGN, 03-PRODUCTION, 04-QUALITY-CHECK, 05-LISTING, 06-MARKETING, 07-CUSTOMERS-AND-DELIVERY, 99-ARCHIVE.
- Each stage has an AGENTS.md contract: what it reads (the previous stage's out-* files), what it does, and that it
  writes only into its own folder (out-YYYY-MM-DD-<name>.md). 01-RESEARCH and 04-QUALITY-CHECK are new stages.
- Every file's content kept; only its title line and internal paths changed. Root AGENTS.md routing rewritten;
  PROJECT-INDEX.md, CURRENT-STATUS.md and 99-ARCHIVE/AGENTS.md paths updated. Older entries below keep the paths
  they had at the time. Six empty folders removed. Backup: ~/my-business-backups/MY-BUSINESS-20261215-pre-stages.tar.gz
- Moves (old -> new):
  01-BUSINESSES/LITEDESIGNZ/AGENTS.md -> 05-LISTING/litedesignz-shop.md
  01-BUSINESSES/NIGHT4CHRIST/AGENTS.md -> 05-LISTING/night4christ-shop.md
  02-SLIDESHOW-PRODUCTION/MEMORIAL/AGENTS.md -> 03-PRODUCTION/memorial-videos.md
  02-SLIDESHOW-PRODUCTION/PRODUCTION-WORKFLOWS/AGENTS.md -> 03-PRODUCTION/production-workflow.md
  02-SLIDESHOW-PRODUCTION/WEDDING/AGENTS.md -> 03-PRODUCTION/wedding-pack.md
  02-SLIDESHOW-PRODUCTION/QUINCEANERA/AGENTS.md -> 03-PRODUCTION/quinceanera-pack.md
  02-SLIDESHOW-PRODUCTION/TEMPLATES/AGENTS.md -> 02-DESIGN/templates-and-title-cards.md
  03-STARNET/AGENTS.md -> 00-SYSTEMS/starnet.md (ARCHITECTURE, CONFIGURATION-DOCUMENTATION, HANDOFFS,
    PRODUCTION-STATUS, WORKFLOWS -> 00-SYSTEMS/starnet-architecture|configuration|handoffs|production-status|workflows.md)
  04-TECHNICAL-ENVIRONMENT/AGENTS.md -> 00-SYSTEMS/technical-environment.md
  05-CUSTOMERS-AND-PROJECTS/AGENTS.md -> 07-CUSTOMERS-AND-DELIVERY/customers-and-leads.md
  06-BRAND-ASSETS/AGENTS.md -> 02-DESIGN/brand-assets.md (BRAND-GUIDELINES, PRODUCT-ASSETS -> 02-DESIGN/brand-guidelines.md,
    product-assets.md; MARKETING -> 06-MARKETING/marketing.md)
  07-KNOWLEDGE-AND-WORKFLOWS/AGENTS.md -> 00-SYSTEMS/knowledge-and-skills.md

================================================================================
2026-12-15 — Routine schedule incorporated into MY-BUSINESS (this session)
================================================================================

- 03-STARNET/WORKFLOWS/AGENTS.md — expanded with full 11-routine schedule from cron.jobs.json (IDs, models, providers, caps, states, next runs, blocked reasons)
- 03-STARNET/AGENTS.md — routines section updated with full schedule table
- CURRENT-STATUS.md — StarNet section updated with routine count (11 total, 1 enabled, 10 paused)

Created MY-BUSINESS/ in Android shared storage Downloads:
- AGENTS.md — master map
- CURRENT-STATUS.md — verified current condition of each major project
- ACTIVE-TASKS.md — unfinished, blocked, waiting, ready items
- PROJECT-INDEX.md — navigational index of all projects
- DECISIONS.md — decisions, constraints, reasons
- CHANGELOG.md — this file
- 01-BUSINESSES/LITEDESIGNZ/AGENTS.md
- 01-BUSINESSES/NIGHT4CHRIST/AGENTS.md
- 02-SLIDESHOW-PRODUCTION/MEMORIAL/AGENTS.md
- 03-STARNET/AGENTS.md
- 04-TECHNICAL-ENVIRONMENT/AGENTS.md

Source: all content verified by reading source files in ~/starnet/, ~/starnet-next/, ~/transcripts/, ~/.claude/skills/, ~/storage/shared/Download/.

================================================================================
Earlier changes (from source documents, for reference only)
================================================================================

2026-12-15 — LiteDesignz TEAM SYNC done (TEAM-SYNC.md, ADD-A-LISTING.md; chain ebc4f07d → weekly beat; blocked on Anthropic credit + orchestrator grant)
2026-12-13/14 — Garden of Memories v7 (v5 layout + BT.709 colour + four title cards); funeral-home leads done (647 homes); Pinterest plan done
2026-12-11 — Song chosen: gom-music-nostalgic-long.mp3 automatic for every order
2026-12-08 — Slideshow v5 is locked standard (owner approved order1 v5)
2026-11-30 — Slideshow team built (gom_build.py v3); 137 LiteDesignz images registered
2026-11-28 — LiteDesignz flagship product line approved; Higgsfield vs Outbox byte-verify (59 images, both views)
2026-11-26 — Station switched to v0.15.4; models split (Fable 5.2 ×4, Opus 5.5 ×6); routines paused except chain
2026-11-21 — Production ARMED
