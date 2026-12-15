#!/usr/bin/env python3
"""check_links.py [ROOT]  ->  every relative path written in backticks in the .md files must exist, resolved from the
folder of the file that names it (ICM: relative links only). Skips placeholders (<...>, *, YYYY), absolute and home
(~) paths, URLs, and CHANGELOG.md (history keeps old paths on purpose). Exit 1 with the broken list."""
import os, re, sys
root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
bad, n = [], 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".md") or f == "CHANGELOG.md":
            continue
        p = os.path.join(d, f)
        for ref in re.findall(r"`([^`\s]+)`", open(p, encoding="utf-8").read()):
            if ref.startswith(("~", "/", "http")) or re.search(r"[<>*]|YYYY", ref):
                continue
            if not re.search(r"(\.md|\.py|\.csv|\.json|/)$", ref) or "/" not in ref and not ref.endswith(".md"):
                continue
            if not re.match(r"^(\.\./|\./|_shared/|_tools/|0\d-|99-|output/|[A-Za-z0-9_-]+\.(md|py)$)", ref):
                continue
            n += 1
            if not os.path.exists(os.path.normpath(os.path.join(d, ref))):
                bad.append("%s -> %s" % (os.path.relpath(p, root), ref))
print(("fail: %d broken of %d links:\n  " % (len(bad), n)) + "\n  ".join(bad) if bad else "pass: all %d relative links resolve" % n)
sys.exit(1 if bad else 0)
