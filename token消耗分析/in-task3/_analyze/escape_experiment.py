# -*- coding: utf-8 -*-
"""对照实验：md 锚点含半角引号时，"JSON 合法"与"机验通过"是否等价。

A: json.dumps 构造（转义完全对称正确）  -> 预期机验通过
B: 模拟 TC-009 实际字节（开头转义、结尾不转义，JSON 仍合法） -> 预期机验报"锚点格式非法"
"""
import json, os, subprocess, sys, tempfile

BASE = r"d:\Project\test-team-2\.opencode_v2\skills\quality-check\scripts"
tmp = tempfile.mkdtemp()

# 原文：模拟前端详设 57 行（含半角引号）
doc = os.path.join(tmp, "前端详细设计文档.md")
with open(doc, "w", encoding="utf-8") as f:
    f.write("\n" * 56)
    f.write('- "全部"视图按用户可见权限过滤（BR-LIST-01），Mock 数据预置可见范围差异。\n')

HEADERS = ["AI测试点编号", "系统功能", "测试点", "类型", "测试维度", "所属小类", "用例展开重点", "依据类型", "备注"]
ANCHOR = '前端详细设计文档.md:57 => "全部"视图按用户可见权限过滤（BR-LIST-01），Mock 数据预置可见范围差异。'

def run_case(label, tp_path):
    r = subprocess.run([sys.executable, os.path.join(BASE, "verify_citation.py"),
                        "--docs", tmp, "--tp", tp_path],
                       capture_output=True, text=True, encoding="utf-8")
    out = json.loads(r.stdout)
    fails = [(f["field"], f["reason"][:70]) for f in out["failures"]]
    print(f"[{label}] 机验 ok={out['ok']} failures={len(out['failures'])}")
    for fld, rsn in fails:
        print(f"    {fld}: {rsn}")
    print()

# ---- 实验 A：json.dumps 构造，转义完全正确 ----
rows_a = [["TP-001", "F01 测试", "验证默认视图权限过滤", "功能级", "基础功能", "业务规则", "方向", "原文依据", ANCHOR]]
tp_a = os.path.join(tmp, "tp-F01.json")
with open(tp_a, "w", encoding="utf-8") as f:
    json.dump({"name": "F01-TP", "headers": HEADERS, "rows": rows_a}, f, ensure_ascii=False)
raw_a = open(tp_a, encoding="utf-8").read()
print("A 的 JSON 合法性:", "OK" if json.loads(raw_a) is not None else "FAIL")
print("A 备注字节片段:", raw_a[raw_a.find("md:57"):raw_a.find("md:57") + 60])
run_case("A 完美转义", tp_a)

# ---- 实验 B：手工字节（模拟 TC-009 实际形态：开头 \" 转义、结尾不转义）----
rows_line = ('    ["TP-001", "F01 测试", "验证默认视图权限过滤", "功能级", "基础功能", "业务规则", "方向", "原文依据", '
             '"前端详细设计文档.md:57 => \\"全部\\"视图按用户可见权限过滤（BR-LIST-01），Mock 数据预置可见范围差异。"]')
tp_b = os.path.join(tmp, "tp-F01.json")
with open(tp_b, "w", encoding="utf-8") as f:
    f.write('{\n  "name": "F01-TP",\n  "headers": ' + json.dumps(HEADERS, ensure_ascii=False) + ',\n  "rows": [\n'
            + rows_line + '\n  ]\n}\n')
raw_b = open(tp_b, encoding="utf-8").read()
try:
    parsed = json.loads(raw_b)
    decoded_remark = parsed["rows"][0][8]
    print("B 的 JSON 合法性: OK（json.loads 成功）")
    print("B 解码后备注值  :", decoded_remark[:50], "... 结尾字符:", repr(decoded_remark[-6:]))
except Exception as e:
    print("B 的 JSON 合法性: FAIL", e)
run_case("B TC-009同款字节", tp_b)
