---
kind: reference-map
name: technical-environment.md
verified: 2026-12-15
scope: station-reference
---

# technical-environment.md — Technical Environment (Termux, Claude Code, OmniRoute)

One short map for the technical environment. Read this first for any setup/environment question.

## What this project is
Local AI coding environment and station runtime on a Galaxy Z Fold 8 (Termux, F-Droid build). Runs StarNet, Claude Code, OmniRoute, and related tooling.

## Current verified status (read 2026-12-15)
- Claude Code 2.1.331 (glibc-patched Termux copy), verified live 2026-11-24
  - Shim: ~/.local/share/claude-termux/versions/2.1.331
  - ~/.local/bin/claude removed (updater broke it); claude runs patched version
  - ~/.claude/settings.json has DISABLE_AUTOUPDATER="1"
- StarNet live tree: ~/starnet-next (branch phone-port-v0.15.4)
  - Old tree: ~/starnet (0.12.5)
  - v0.15.4 committed + pushed on branch phone-port-v0.15.4
- OmniRoute: invoked as `node "$PREFIX/lib/node_modules/omniroute/bin/omniroute.mjs" serve`
  (#!/usr/bin/env node cannot run on Termux)
- Startup: ~/start-starnet.sh (OmniRoute first, then StarNet, with wake lock)
- Quick check: ~/starnet-up.sh (UP/DOWN)
- Open in Chrome: http://127.0.0.1:8787
- Termux:Boot auto-start tested 2026-11-26 00:33 PST (brought StarNet up on its own)

## Termux-specific fixes (port to v0.15.4)
- workspace-owner.js: hard-link fallback (Android refuses linkSync); EPERM fix (kill(pid,0) can answer EPERM; /proc/<pid> ENOENT proves dead holder)
- process-identity.js: Node reports android → treated as linux (enables /proc/<pid>/stat start-time check)
- persist/replace.js: EACCES counted as no-hard-links on Android
- Not run on purpose: onnxruntime-node install scripts (voice; glibc binaries won't load on Android)

## Where to read more
- ~/starnet/CLAUDE.md — Claude Code project instructions (startup cheat sheet, model rotation, security, tests)
- ~/starnet/STATION_FIELD_NOTES.md — durable station log
- ~/starnet-next/PHONE_PORT_NOTES.md — port write-up
- ~/.config/starnet/env — provider keys (never copy keys out)
- ~/.local/state/starnet/sidecar.log — station log (desk codes print here)

## Constraints
- Do not restart StarNet from Claude Code's shell (leaks LD_PRELOAD/CLAUDE_* env); use clean env -i recipe or owner's Termux tab
- Count .spend-pending receipts before every restart (must be empty)
- Shared rules: `../_shared/rules-for-every-ai.md`; brand rules: `../_shared/brand-guidelines.md`
