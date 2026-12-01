# -*- coding: utf-8 -*-
"""维度兼容验证：短名/全名/非法名 三个 case 走真实机验。"""
import json, os, subprocess, tempfile, sys

BASE = r"d:\Project\test-team-2\.opencode_v2\skills\quality-check\scripts"
tmp = tempfile.mkdtemp()

def make_tp(dim):
    rows = [
        ["TP-001", "F01 测试", "验证测试点维度校验", "功能级", dim, "布局与适配", "方向", "原文依据",
         "产品需求说明书PRD.docx:P601#完成标准 => \"附件上传可选，无附件不影响提交成功。\""],
    ]
    p = os.path.join(tmp, "tp-F01.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump({"name": "F01-TP", "headers": ["AI测试点编号", "系统功能", "测试点", "类型", "测试维度", "所属小类", "用例展开重点", "依据类型", "备注"], "rows": rows}, f, ensure_ascii=False)
    return p

docs = r"d:\Project\test-team-2\file\project-docs"
# 找真实 PRD（file\project-docs 或别处）
for cand in [r"d:\Project\test-team-2\file\project-docs", r"d:\Project\test-team-2\project-docs"]:
    if os.path.isdir(cand) and any("PRD" in n for n in os.listdir(cand)):
        docs = cand
        break

cases = ["界面与体验", "界面与体验（UI/UX）", "界面与体验(UI/UX)", "随便写的维度"]
for dim in cases:
    tp = make_tp(dim)
    r = subprocess.run([sys.executable, os.path.join(BASE, "verify_citation.py"),
                        "--docs", docs, "--tp", tp],
                       capture_output=True, text=True, encoding="utf-8")
    try:
        out = json.loads(r.stdout)
        fails = [f["field"] + ": " + f["reason"][:60] for f in out["failures"]]
        print(f"维度=[{dim}] ok={out['ok']} failures={len(out['failures'])}")
        for x in fails[:3]:
            print("   ", x)
    except Exception as e:
        print(f"维度=[{dim}] 解析失败: {e}, stdout[:200]={r.stdout[:200]}")
