#!/usr/bin/env python3
"""latest_pass.py STAGE_DIR [--fail]  ->  prints the newest run folder in STAGE_DIR/output/ whose check.md starts with
"pass" (or with "fail" when --fail). Exit 1 and print nothing if there is none. Deterministic: newest = highest name
(run folders are named YYYY-MM-DD-<name>)."""
import os, sys
stage = sys.argv[1]; want = "fail" if "--fail" in sys.argv else "pass"
out = os.path.join(stage, "output")
runs = sorted((d for d in os.listdir(out) if os.path.isdir(os.path.join(out, d))), reverse=True) if os.path.isdir(out) else []
for r in runs:
    c = os.path.join(out, r, "check.md")
    if os.path.isfile(c) and open(c, encoding="utf-8").read().lstrip().lower().startswith(want):
        print(os.path.join(out, r)); sys.exit(0)
sys.exit(1)
