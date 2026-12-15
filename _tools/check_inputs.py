#!/usr/bin/env python3
"""check_inputs.py STAGE_DIR  ->  reads the stage's AGENTS.md "### Working" list and halts (exit 1) when a required input
is missing or empty. Line tags: REQUIRED `path` | ONE-OF `path` (at least one of the ONE-OF lines) | IF-PRESENT `path` |
FIX-FROM `path/output/` (prints the latest FAILED run there - work to redo; never halts).
A path ending in output/ means "the latest run there whose check.md says pass" (latest_pass.py)."""
import os, re, subprocess, sys
stage = os.path.abspath(sys.argv[1]); here = os.path.dirname(os.path.abspath(__file__))
text = open(os.path.join(stage, "AGENTS.md"), encoding="utf-8").read()
m = re.search(r"### Working(.*?)(\n### |\n## )", text, re.S)
if not m:
    print("fail: no '### Working' section in", os.path.join(stage, "AGENTS.md")); sys.exit(1)

def ok(p, fail=False):
    p = os.path.normpath(os.path.join(stage, os.path.expanduser(p)))
    if p.rstrip("/").endswith("output"):
        r = subprocess.run([sys.executable, os.path.join(here, "latest_pass.py"), os.path.dirname(p.rstrip("/"))] + (["--fail"] if fail else []), capture_output=True, text=True)
        return r.returncode == 0, r.stdout.strip() or "(no passing run in %s)" % p
    if os.path.isdir(p):
        return any(os.scandir(p)), p
    return os.path.isfile(p) and os.path.getsize(p) > 0, p

problems, oneof, found = [], [], []
for tag, path in re.findall(r"^- (REQUIRED|ONE-OF|IF-PRESENT|FIX-FROM) `([^`]+)`", m.group(1), re.M):
    good, where = ok(path, fail=(tag == "FIX-FROM"))
    if tag == "FIX-FROM":
        if good: found.append("TO FIX (latest fail): " + where)
        continue
    if tag == "REQUIRED" and not good: problems.append("missing or empty: " + path)
    if tag == "ONE-OF": oneof.append((good, path))
    if good: found.append(where)
if oneof and not any(g for g, _ in oneof):
    problems.append("none of the ONE-OF inputs exist: " + ", ".join(p for _, p in oneof))
if problems:
    print("fail: " + "; ".join(problems)); sys.exit(1)
print("pass"); [print("  input:", f) for f in found]
