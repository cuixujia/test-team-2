# -*- coding: utf-8 -*-
"""原文自带反斜杠+引号的边界实验：
正例：摘抄照抄原文反斜杠 -> 验真通过？
反例：摘抄把原文反斜杠"修掉" -> 验真失败？
"""
import json, os, subprocess, sys, tempfile

BASE = r"d:\Project\test-team-2\.opencode_v2\skills\quality-check\scripts"
tmp = tempfile.mkdtemp()
doc = os.path.join(tmp, "config.md")
Q = '"'
BS = "\\"
with open(doc, "w", encoding="utf-8") as f:
    f.write("\n" * 56)
    # 原文第 57 行：字面含反斜杠+引号（文档里写转义示例）  value=\"all\"
    f.write("配置 value=" + BS + Q + "all" + BS + Q + " 表示全部匹配\n")

lines = open(doc, encoding="utf-8").read().split("\n")
HEADERS = ["AI测试点编号", "系统功能", "测试点", "类型", "测试维度", "所属小类", "用例展开重点", "依据类型", "备注"]
out = []
out.append("=== 原文第 57 行（机验 read_lines 读到的内容）===")
out.append(repr(lines[56]))
out.append("原文含反斜杠: %s, 含引号: %s" % (BS in lines[56], Q in lines[56]))

# 正例：逻辑层锚点——摘抄原样含反斜杠+引号，外层定界符照写
ANCHOR_OK = "config.md:57 => " + Q + "value=" + BS + Q + "all" + BS + Q + " 表示全部匹配" + Q
# 反例：模型好心修掉原文反斜杠
ANCHOR_BAD = "config.md:57 => " + Q + "value=" + Q + "all" + Q + " 表示全部匹配" + Q

out.append("")
out.append("=== 模型逻辑层锚点（json.dumps 之前，裸字符）===")
out.append("正例: " + repr(ANCHOR_OK))
out.append("反例: " + repr(ANCHOR_BAD))

def make_tp(path, anchor):
    rows = [["TP-001", "F01 测试", "验证配置解析", "功能级", "基础功能", "业务规则", "方向", "原文依据", anchor]]
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"name": "F01-TP", "headers": HEADERS, "rows": rows}, f, ensure_ascii=False)

tp1 = os.path.join(tmp, "tp-F01.json")
tp2 = os.path.join(tmp, "tp-F01b.json")
make_tp(tp1, ANCHOR_OK)
make_tp(tp2, ANCHOR_BAD)

raw1 = open(tp1, encoding="utf-8").read()
i = raw1.find("config.md")
out.append("")
out.append("=== json.dumps 落盘字节（正例）——注意反斜杠被转成 \\\\ 、引号被转成 \\\" ===")
out.append(raw1[i:i + 80])

for label, tpp in [("正例(反斜杠照抄)", tp1), ("反例(反斜杠被修掉)", tp2)]:
    r = subprocess.run([sys.executable, os.path.join(BASE, "verify_citation.py"),
                        "--docs", tmp, "--tp", tpp], capture_output=True, text=True, encoding="utf-8")
    o = json.loads(r.stdout)
    out.append("")
    out.append("=== %s 机验 ok=%s failures=%d ===" % (label, o["ok"], len(o["failures"])))
    for fl in o["failures"]:
        out.append("  %s: %s" % (fl["field"], fl["reason"][:70]))

open(r"d:\Project\test-team-2\token消耗分析\in-task3\_analyze\backslash_demo.txt", "w", encoding="utf-8").write("\n".join(out))
print("written")
