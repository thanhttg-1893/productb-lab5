#!/usr/bin/env python3
"""Replace #[KEY] tokens in the Markdown files with real issue numbers from scripts/state.json."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = json.load(open(os.path.join(ROOT, "scripts", "state.json")))["issues"]
for f in ["README.md", "PREMISE.md", "task-breakdown.md", "estimate.md", "progress-report.md", "AI-report.md"]:
    p = os.path.join(ROOT, f); t = open(p).read()
    t2 = re.sub(r"#\[([A-Z0-9.\-]+)\]", lambda m: f"#{s[m.group(1)]['number']}" if m.group(1) in s else m.group(0), t)
    open(p, "w").write(t2); print(f, "missing:", sorted(set(re.findall(r"#\[([A-Z0-9.\-]+)\]", t2))))
