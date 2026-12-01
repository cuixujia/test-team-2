# -*- coding: utf-8 -*-
"""提取 QA 会话与材料会话的 assistant TEXT（犹豫点分析）+ 工具调用序列摘要。"""
import os

BASE = r"d:\Project\test-team-2\token消耗分析\in-task3\_analyze"
targets = {
    "trace_dd4a3aa7cf.txt": "qa材料质检R1+R2",
    "trace_dd498a0e7f.txt": "qaTP质检R1+R2",
    "trace_dd48a8ff3f.txt": "qaTC质检R1+R2",
    "trace_dd4a1f770f.txt": "material索引修复R1",
    "trace_dd4a9be52f.txt": "material功能识别",
}

for fn, label in targets.items():
    lines = open(os.path.join(BASE, fn), encoding="utf-8").read().split("\n")
    out = [f"##### {label} ({fn}) #####"]
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("[") and "assistant/" in ln:
            out.append(f"\n>>> {ln[:150]}")
            i += 1
            in_text = False
            while i < len(lines):
                l2 = lines[i]
                if l2.startswith("["):
                    break
                if l2.strip().startswith("TEXT"):
                    in_text = True
                    out.append("  TEXT>>")
                    i += 1
                    continue
                if l2.strip().startswith("TOOL["):
                    in_text = False
                    out.append("  " + l2.strip()[:120])
                    i += 1
                    continue
                if in_text and (l2.startswith("    ") or l2.startswith("  ")):
                    out.append("  " + l2.strip())
                i += 1
            continue
        i += 1
    outp = os.path.join(BASE, "qa_texts_" + fn.replace("trace_", "").replace(".txt", "") + ".txt")
    open(outp, "w", encoding="utf-8").write("\n".join(out))
    print(outp, len(out))
