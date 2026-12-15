#!/usr/bin/env python3
"""write_check.py RUN_DIR FILE [FILE...] [--rows CSV MIN] [--forbid TEXT FILE]  ->  writes RUN_DIR/check.md: "pass" when every listed output
file exists and is not empty (a CSV has at least MIN data rows; FILE does not contain TEXT), else "fail: <reason>". Exit 1 on fail."""
import csv, os, sys
run = sys.argv[1]; args = sys.argv[2:]; rows = None
if "--rows" in args:
    i = args.index("--rows"); rows = (args[i + 1], int(args[i + 2])); args = args[:i] + args[i + 3:]
forbid = None
if "--forbid" in args:
    i = args.index("--forbid"); forbid = (args[i + 1], args[i + 2]); args = args[:i] + args[i + 3:]
reasons = [("missing or empty: " + f) for f in args if not (os.path.isfile(os.path.join(run, f)) and os.path.getsize(os.path.join(run, f)) > 0)]
if rows:
    p = os.path.join(run, rows[0])
    n = sum(1 for _ in csv.reader(open(p, encoding="utf-8"))) - 1 if os.path.isfile(p) else -1
    if n < rows[1]: reasons.append("%s has %d data rows, need %d" % (rows[0], n, rows[1]))
if forbid:
    p = os.path.join(run, forbid[1])
    if os.path.isfile(p) and forbid[0] in open(p, encoding="utf-8").read():
        reasons.append("%s contains %s" % (forbid[1], forbid[0]))
text = "pass\n" if not reasons else "fail: " + "; ".join(reasons) + "\n"
open(os.path.join(run, "check.md"), "w", encoding="utf-8").write(text)
print(text.strip()); sys.exit(0 if not reasons else 1)
