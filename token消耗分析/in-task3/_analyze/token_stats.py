# -*- coding: utf-8 -*-
"""token 汇总：每会话 billing 口径 + 上下文峰值 + 明细 CSV。"""
import json, os, glob

BASE = r"d:\Project\test-team-2\token消耗分析\in-task3"
OUT = os.path.join(BASE, "_analyze")

rows = []
for f in sorted(glob.glob(os.path.join(BASE, "ses_*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    info = d["info"]
    msgs = d["messages"]
    tot = {"total": 0, "input": 0, "output": 0, "reasoning": 0, "cache_read": 0, "cache_write": 0}
    calls = 0
    peak_ctx = 0
    for m in msgs:
        if m["info"]["role"] != "assistant":
            continue
        calls += 1
        tk = m["info"].get("tokens") or {}
        tot["total"] += tk.get("total", 0)
        tot["input"] += tk.get("input", 0)
        tot["output"] += tk.get("output", 0)
        tot["reasoning"] += tk.get("reasoning", 0)
        tot["cache_read"] += (tk.get("cache") or {}).get("read", 0)
        tot["cache_write"] += (tk.get("cache") or {}).get("write", 0)
        peak_ctx = max(peak_ctx, tk.get("total", 0))
    dur = (info["time"]["updated"] - info["time"]["created"]) / 1000
    rows.append({
        "sid": info["id"][-12:], "title": info.get("title", "")[:22], "calls": calls,
        "dur_s": round(dur, 1), "ctx_peak": peak_ctx, **tot,
        "tokens_per_s": round(tot["total"] / dur, 0) if dur else 0,
    })

grand = {k: sum(r[k] for r in rows) for k in ["total", "input", "output", "reasoning", "cache_read", "cache_write"]}

print("=" * 110)
hdr = f"{'会话':<16}{'任务':<24}{'步数':>4}{'时长s':>8}{'ctx峰值':>10}{'总token':>12}{'非缓存in':>10}{'out':>8}{'cache读':>12}"
print(hdr)
print("-" * 110)
for r in sorted(rows, key=lambda x: -x["total"]):
    print(f"ses_{r['sid']:<12}{r['title']:<24}{r['calls']:>4}{r['dur_s']:>8}{r['ctx_peak']:>10,}{r['total']:>12,}{r['input']:>10,}{r['output']:>8,}{r['cache_read']:>12,}")
print("-" * 110)
print(f"{'合计':<40}{sum(r['calls'] for r in rows):>4}{sum(r['dur_s'] for r in rows):>8}{'-':>10}{grand['total']:>12,}{grand['input']:>10,}{grand['output']:>8,}{grand['cache_read']:>12,}")
print()
print("九会话占比（按 total）:")
for r in sorted(rows, key=lambda x: -x["total"]):
    print(f"  {r['title']:<24} {r['total']:>12,}  {r['total']/grand['total']*100:5.1f}%")

json.dump(rows, open(os.path.join(OUT, "token_final.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("\nsaved token_final.json")
