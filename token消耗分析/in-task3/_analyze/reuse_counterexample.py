# -*- coding: utf-8 -*-
"""核对：三次同构修复派发场景的 task_id 传参对照。"""
import json

f = r"d:\Project\test-team-2\token消耗分析\in-task3\ses_dd4aa0b23ffeLsPNnECMDZZvl2.json"
d = json.load(open(f, encoding="utf-8"))
msgs = d["messages"]

print("全部 task 调用（msg序号 / description / subagent_type / task_id参数）:")
for i, m in enumerate(msgs):
    for p in m.get("parts", []):
        if p.get("type") == "tool" and p.get("tool") == "task":
            inp = p.get("state", {}).get("input", {})
            tid = inp.get("task_id", "(未传)")
            print(f"  msg{i:02d}  {inp.get('description',''):<26} {inp.get('subagent_type',''):<26} task_id={tid}")

print()
print("三次修复派发消息（msg11/23/36）的完整 input task_id 与派发前叙述:")
for idx in [11, 23, 36]:
    m = msgs[idx]
    desc, tid = "", ""
    for p in m.get("parts", []):
        if p.get("type") == "tool" and p.get("tool") == "task":
            inp = p.get("state", {}).get("input", {})
            desc = inp.get("description", "")
            tid = inp.get("task_id", "(未传)")
    # 前一条 assistant 的文本叙述
    prev_txt = ""
    for p in msgs[idx - 1].get("parts", []):
        if p.get("type") == "text":
            prev_txt = p.get("text", "")
    print(f"\n[msg {idx}] 派发: {desc}  task_id参数={tid}")
    print(f"  前序叙述: {prev_txt[:150]}")
