# -*- coding: utf-8 -*-
"""会话复用专项分析：
1) 经理每次 task 调用的完整 input keys 与返回 task_id（是否续接）
2) 每个会话承载的任务数与 user prompt（是否含三件套固定句）
3) 每会话"第一个任务"与"续接任务"的 token 分段统计
"""
import json, glob, os

BASE = r"d:\Project\test-team-2\token消耗分析\in-task3"
files = sorted(glob.glob(os.path.join(BASE, "ses_*.json")))

REUSE_PHRASE = "禁止重读未变化的已读文件"

print("=" * 100)
print("A. 经理(test_manager) task 调用明细")
print("=" * 100)
for f in files:
    d = json.load(open(f, encoding="utf-8"))
    if "test_manager" not in d["info"].get("title", ""):
        continue
    for i, m in enumerate(d["messages"]):
        for p in m.get("parts", []):
            if p.get("type") == "tool" and p.get("tool") == "task":
                st = p.get("state", {})
                inp = st.get("input", {})
                out = str(st.get("output", ""))
                tid = out.split("task_id:")[1].split()[0] if "task_id:" in out else "?"
                print(f"\n[msg {i}] task: {inp.get('description')}")
                print(f"  input keys: {list(inp.keys())}")
                for k, v in inp.items():
                    if k == "prompt":
                        # 检查三件套固定句与开头
                        has = REUSE_PHRASE in str(v)
                        print(f"  prompt: {len(str(v))} chars, 含复用固定句={has}")
                        print(f"  prompt head: {str(v)[:120]}...")
                    else:
                        print(f"  {k}: {v}")
                print(f"  -> 返回 task_id: {tid}")

print()
print("=" * 100)
print("B. 各会话任务构成与分段 token（user 消息 = 任务边界）")
print("=" * 100)
rows = []
for f in files:
    d = json.load(open(f, encoding="utf-8"))
    info = d["info"]
    msgs = d["messages"]
    # 切分任务段
    segs = []
    cur = None
    for m in msgs:
        mi = m["info"]
        if mi["role"] == "user":
            if cur:
                segs.append(cur)
            txt = ""
            for p in m.get("parts", []):
                if p.get("type") == "text":
                    txt = p.get("text", "")
            cur = {
                "task_head": txt.split("\n")[0][:40],
                "has_reuse": REUSE_PHRASE in txt,
                "aid": info["id"][-12:],
                "total": 0, "out": 0, "steps": 0, "ctx_peak": 0,
            }
        elif mi["role"] == "assistant" and cur:
            tk = mi.get("tokens") or {}
            cur["total"] += tk.get("total", 0)
            cur["out"] += tk.get("output", 0)
            cur["steps"] += 1
            cur["ctx_peak"] = max(cur["ctx_peak"], tk.get("total", 0))
    if cur:
        segs.append(cur)
    sid = info["id"][-12:]
    title = info.get("title", "")[:26]
    print(f"\nses_{sid}  [{title}]  任务段数={len(segs)}")
    for j, s in enumerate(segs):
        tag = "任务1(首建)" if j == 0 else f"任务{j+1}(续接)"
        print(f"  {tag}: 「{s['task_head']}」 steps={s['steps']} tok={s['total']:,} out={s['out']:,} ctx峰值={s['ctx_peak']:,} 含复用固定句={s['has_reuse']}")
        rows.append({"sid": sid, "title": title, "seg": j + 1, "task": s["task_head"],
                     "steps": s["steps"], "total": s["total"], "out": s["out"],
                     "ctx_peak": s["ctx_peak"], "has_reuse_phrase": s["has_reuse"]})

json.dump(rows, open(os.path.join(BASE, "_analyze", "session_reuse.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("\nsaved _analyze/session_reuse.json")
