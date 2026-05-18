#!/usr/bin/env python3
"""Audit installed skills for routing quality.

This is a maintenance tool, not the runtime router. Runtime routing should use
OpenClaw's live <available_skills> registry.
"""

import os
import re
from pathlib import Path

roots = [
    Path(os.environ.get("OPENCLAW_WORKSPACE", os.path.expanduser("~/.openclaw/workspace"))) / "skills",
    Path(os.path.expanduser("~/.npm-global/lib/node_modules/openclaw/skills")),
]

def desc(path: Path) -> str:
    text = path.read_text(errors="ignore")
    m = re.search(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return ""
    fm = m.group(1)
    ml = re.search(r"^description:\s*[|>]\s*\n((?:\s+.*\n?)*)", fm, re.M)
    if ml:
        return " ".join(x.strip() for x in ml.group(1).strip().splitlines())
    sl = re.search(r"^description:\s*(.+)", fm, re.M)
    return sl.group(1).strip().strip('"\'') if sl else ""

skills = {}
duplicates = []
for root in roots:
    if not root.exists():
        continue
    for p in sorted(root.glob("*/SKILL.md")):
        name = p.parent.name
        d = desc(p)
        # First root wins: workspace skills override bundled skills.
        if name in skills:
            duplicates.append((name, str(p), skills[name][2]))
            continue
        skills[name] = (len(d), d[:120], str(p))

print(f"Installed skills: {len(skills)} unique ({len(duplicates)} shadowed duplicates)")
weak = [(name, *data) for name, data in skills.items() if data[0] < 40]
print(f"Weak descriptions (<40 chars): {len(weak)}")
for name, n, d, path in weak:
    print(f"- {name}: {n} chars — {path}")
if duplicates:
    print("Shadowed duplicates (workspace override preferred):")
    for name, shadowed, preferred in duplicates[:10]:
        print(f"- {name}: ignored {shadowed}; using {preferred}")
