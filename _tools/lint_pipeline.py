#!/usr/bin/env python3
"""lint_pipeline.py — dry-run pre-commit verification for MY-BUSINESS.

Read-only check that no unapproved edits can slip through a commit.
Exit 0 if everything passes; exit 1 with the failure list otherwise.
Run: python3 _tools/lint_pipeline.py
"""
import os, re, subprocess, sys

ROOT = os.path.abspath(os.path.dirname(os.path.abspath(__file__))) + "/.."
STAGES = [
    "01-RESEARCH/AGENTS.md",
    "02-DESIGN/AGENTS.md",
    "03-PRODUCTION/AGENTS.md",
    "04-QUALITY-CHECK/AGENTS.md",
    "05-LISTING/AGENTS.md",
    "06-MARKETING/AGENTS.md",
    "07-CUSTOMERS-AND-DELIVERY/AGENTS.md",
    "99-ARCHIVE/AGENTS.md",
]

# Listing-house-rule / brand-rule keywords that must live only in _shared/,
# never inline in an AGENTS.md route map. Kept specific to avoid false
# positives on tool names (etsy_draft.py), path refs (etsy-shop), verb usage
# ("drafted"), and domain terms ("publish", "KJV", "NIV").
BUSINESS_RULE_KEYWORDS = [
    "13 tags", "alt text", "AI note", "59 backgrounds", "one PDF",
    "Google Drive", "Drive link", "title <=140", "5-10 photos", "watercolor",
]


def md_files():
    out = []
    for d, _, fs in os.walk(ROOT):
        if ".git" in d:
            continue
        for f in fs:
            if f.endswith(".md"):
                out.append(os.path.join(d, f))
    return sorted(out)


def has_frontmatter(path):
    try:
        with open(path, encoding="utf-8") as fh:
            first = fh.readline()
        return first.strip() == "---"
    except OSError:
        return False


def check_frontmatter():
    problems = []
    for p in md_files():
        rel = os.path.relpath(p, ROOT)
        if not has_frontmatter(p):
            problems.append("missing YAML frontmatter: " + rel)
    return problems


def check_stage_contracts():
    problems = []
    for rel in STAGES:
        p = os.path.join(ROOT, rel)
        if not os.path.isfile(p):
            problems.append("missing stage contract: " + rel)
            continue
        text = open(p, encoding="utf-8").read()
        for section in ("### Working", "### Reference", "## Process",
                        "## Outputs", "## Check", "## Guardrails"):
            if section not in text:
                problems.append("%s: missing section %s" % (rel, section))
        # Acceptance criteria: Check section must invoke write_check.py
        m = re.search(r"## Check(.*?)(\n## |\Z)", text, re.S)
        if m and "write_check.py" not in m.group(1):
            problems.append("%s: Check section does not call write_check.py" % rel)
        # No inline business rules in route maps
        low = text.lower()
        for kw in BUSINESS_RULE_KEYWORDS:
            if kw.lower() in low:
                problems.append("%s: inline business rule '%s' belongs in _shared/" % (rel, kw))
    return problems


def check_links():
    r = subprocess.run([sys.executable, os.path.join(ROOT, "_tools/check_links.py"), ROOT],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return ["check_links.py: " + r.stdout.strip().replace("\n", "; ")]
    return []


def main():
    problems = []
    problems += check_frontmatter()
    problems += check_stage_contracts()
    problems += check_links()

    if problems:
        print("lint_pipeline: FAIL — %d problem(s)" % len(problems))
        for pr in problems:
            print("  - " + pr)
        sys.exit(1)
    n_md = len(md_files())
    print("lint_pipeline: PASS — %d markdown files, %d stage contracts, "
          "frontmatter + acceptance criteria + links all clean" % (n_md, len(STAGES)))
    sys.exit(0)


if __name__ == "__main__":
    main()
