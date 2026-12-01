# -*- coding: utf-8 -*-
"""扫描 in-task3 会话 JSON：结构、token、报错、工具统计。"""
import json, glob, os, sys
from collections import Counter, defaultdict

BASE = r"d:\Project\test-team-2\token消耗分析\in-task3"
files = sorted(glob.glob(os.path.join(BASE, "ses_*.json")))

def part_types(msg):
    return Counter(p.get("type") for p in msg.get("parts", []))

for f in files:
    with open(f, encoding="utf-8") as fh:
        d = json.load(fh)
    info = d["info"]
    msgs = d["messages"]
    dur = info["time"].get("updated", 0) - info["time"].get("created", 0)
    print("=" * 80)
    print(f"file: {os.path.basename(f)}")
    print(f"  id={info['id']}  parent={info.get('parentID','-')}")
    print(f"  title: {info.get('title','')}")
    print(f"  msgs={len(msgs)}  duration={dur/1000:.1f}s")
    # message roles/agents
    roles = Counter()
    pt_all = Counter()
    for m in msgs:
        mi = m.get("info", {})
        ag = mi.get("agent", mi.get("role", "?"))
        roles[(mi.get("role"), ag)] += 1
        pt_all += part_types(m)
    print(f"  roles/agents: {dict(roles)}")
    print(f"  part types: {dict(pt_all)}")
sys.exit(0)
