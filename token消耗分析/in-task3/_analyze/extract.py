# -*- coding: utf-8 -*-
"""主提取：导出 9 个会话的完整轨迹（文本/工具/token）到 _analyze 下。"""
import json, glob, os
from collections import Counter

BASE = r"d:\Project\test-team-2\token消耗分析\in-task3"
OUT = os.path.join(BASE, "_analyze")

def fmt_tool(p):
    st = p.get("state", {})
    status = st.get("status", "?")
    inp = st.get("input", {})
    out = st.get("output", "")
    title = st.get("title", "")
    lines = [f"  TOOL[{p.get('tool')}] status={status}"]
    if title:
        lines.append(f"    title: {title[:200]}")
    inp_s = json.dumps(inp, ensure_ascii=False)
    lines.append(f"    input: {inp_s[:500]}")
    if out:
        out_s = str(out).replace("\n", "\n    | ")
        lines.append(f"    output({len(str(out))} chars):")
        lines.append(f"    | {out_s[:2000]}")
        if len(str(out)) > 2000:
            lines.append(f"    | ...[truncated {len(str(out))-2000} chars]")
    return "\n".join(lines)

files = sorted(glob.glob(os.path.join(BASE, "ses_*.json")))
summary_rows = []

for f in files:
    with open(f, encoding="utf-8") as fh:
        d = json.load(fh)
    info = d["info"]
    msgs = d["messages"]
    sid = info["id"]
    tag = sid.replace("ses_", "")[:10]
    out_path = os.path.join(OUT, f"trace_{tag}.txt")
    L = []
    L.append(f"SESSION {sid}")
    L.append(f"  title: {info.get('title','')}")
    L.append(f"  parent: {info.get('parentID','-')}")
    L.append(f"  agent(model): msgs={len(msgs)}")
    created, updated = info["time"]["created"], info["time"].get("updated", info["time"]["created"])
    L.append(f"  time: created={created} updated={updated} dur={(updated-created)/1000:.1f}s")
    # token 汇总
    tot = Counter()
    for m in msgs:
        mi = m["info"]
        tk = mi.get("tokens") or {}
        if tk:
            tot["total"] += tk.get("total", 0)
            tot["input"] += tk.get("input", 0)
            tot["output"] += tk.get("output", 0)
            tot["reasoning"] += tk.get("reasoning", 0)
            tot["cache_read"] += (tk.get("cache") or {}).get("read", 0)
            tot["cache_write"] += (tk.get("cache") or {}).get("write", 0)
    L.append(f"  TOKENS: {dict(tot)}")
    summary_rows.append((sid, info.get("title",""), info.get("parentID","-"), len(msgs),
                         (updated-created)/1000, dict(tot)))
    L.append("-" * 90)
    for i, m in enumerate(msgs):
        mi = m["info"]
        role = mi.get("role")
        tk = mi.get("tokens") or {}
        t0 = mi.get("time", {})
        dur = (t0.get("completed", t0.get("created", 0)) - t0.get("created", 0)) / 1000
        head = f"[{i:02d}] {role}/{mi.get('agent','-')} finish={mi.get('finish','-')} tok(total={tk.get('total',0)},in={tk.get('input',0)},out={tk.get('output',0)},rsn={tk.get('reasoning',0)},cr={(tk.get('cache') or {}).get('read',0)}) dur={dur:.1f}s"
        L.append(head)
        if role == "assistant" and mi.get("modelID"):
            pass
        for p in m["parts"]:
            pt = p.get("type")
            if pt == "text":
                txt = p.get("text", "")
                L.append(f"  TEXT ({len(txt)} chars):")
                for ln in txt.split("\n"):
                    L.append(f"    {ln}")
            elif pt == "tool":
                L.append(fmt_tool(p))
            elif pt == "step-finish":
                pass  # tokens 已在头部
            elif pt == "patch":
                L.append(f"  PATCH files={p.get('files')}")
            # step-start 跳过
        L.append("")
    with open(out_path, "w", encoding="utf-8") as wf:
        wf.write("\n".join(L))
    print(f"wrote {out_path} ({len(L)} lines)")

# 汇总表
with open(os.path.join(OUT, "token_summary.json"), "w", encoding="utf-8") as wf:
    json.dump([{"sid": s[0], "title": s[1], "parent": s[2], "msgs": s[3], "dur_s": s[4], "tokens": s[5]} for s in summary_rows], wf, ensure_ascii=False, indent=2)
print("done")
