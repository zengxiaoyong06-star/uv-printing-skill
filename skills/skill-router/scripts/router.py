#!/usr/bin/env python3
"""Match a request to installed skills. Usage: router.py "需求" """
import json, os, re, sys
q = sys.argv[1] if len(sys.argv) > 1 else ""
home = os.path.expanduser("~")
cands = []
# local custom skills
base = f"{home}/workspace/custom-skills"
for name in sorted(os.listdir(base)):
    if name == "skill-router": continue
    p = f"{base}/{name}/SKILL.md"
    if os.path.isfile(p):
        head = open(p, encoding="utf-8", errors="ignore").read(1200)
        cands.append((name, head, p))
# library index
idx = f"{home}/workspace/skills-library/skills-index.json"
if os.path.isfile(idx):
    for e in json.load(open(idx, encoding="utf-8")):
        cands.append((e["name"], f"{e.get('title','')} {e.get('description','')} {e.get('category','')}", e.get("url","")))
def score(text):
    s = 0
    for tok in re.findall(r"[a-z0-9\-]+|[\u4e00-\u9fff]{2,}", q.lower()):
        if tok in text.lower(): s += len(tok)
    for ch in set(q):
        if "\u4e00" <= ch <= "\u9fff" and ch in text: s += 1
    return s
ranked = sorted(((score(n+" "+t), n, loc) for n, t, loc in cands), reverse=True)
for s, n, loc in ranked[:5]:
    if s > 0: print(f"{s}\t{n}\t{loc}")
if not ranked or ranked[0][0] == 0:
    print("NO_MATCH -> use find-skills")
