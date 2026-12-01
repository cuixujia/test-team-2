# -*- coding: utf-8 -*-
"""查看消息 part 的完整结构样例。"""
import json, glob, os

BASE = r"d:\Project\test-team-2\token消耗分析\in-task3"
f = os.path.join(BASE, "ses_dd4a1f770ffe1CMu2cy7YZeUxs.json")
with open(f, encoding="utf-8") as fh:
    d = json.load(fh)

seen = set()
for m in d["messages"]:
    for p in m["parts"]:
        t = p.get("type")
        if t in seen:
            continue
        seen.add(t)
        print("#" * 70)
        print(f"PART TYPE = {t}")
        # 打印 keys 和截断内容
        s = json.dumps(p, ensure_ascii=False)
        print(s[:1600])
print("#" * 70)
print("message info sample (assistant):")
for m in d["messages"]:
    if m["info"]["role"] == "assistant":
        print(json.dumps({k: v for k, v in m["info"].items() if k != "summary"}, ensure_ascii=False)[:800])
        break
