#!/usr/bin/env python3
"""stage_tokens.py STAGE_DIR [--limit 8000]  ->  estimates the tokens a stage loads: its AGENTS.md + every file listed
in its "### Reference" section (chars / 4). Exit 1 when over the limit."""
import os, re, sys
stage = os.path.abspath(sys.argv[1]); limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 8000
c = os.path.join(stage, "AGENTS.md"); text = open(c, encoding="utf-8").read(); total = len(text); used = [c]
m = re.search(r"### Reference(.*?)(\n### |\n## )", text, re.S)
for ref in re.findall(r"`([^`\s]+\.md)`", m.group(1) if m else ""):
    p = os.path.normpath(os.path.join(stage, ref))
    if os.path.isfile(p): total += len(open(p, encoding="utf-8").read()); used.append(p)
tok = total // 4
print("%s: ~%d tokens from %d files (limit %d)" % (os.path.basename(stage), tok, len(used), limit))
sys.exit(1 if tok > limit else 0)
