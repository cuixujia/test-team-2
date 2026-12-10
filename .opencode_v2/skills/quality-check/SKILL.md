---
name: quality-check
description: 质检与机验规范——锚点格式、机验说明、各域判定标准
---

# 质检规范

本 skill 定义质检与机验规则。

## 通用纪律

- 质检等于机验加语义检。机验覆盖的格式问题不重复入报告。
- failures 逐条记阻塞并判未收敛；warnings 本身不阻塞，但必须逐条写处置，未处置不得收敛。机验只是送检前置，不单独决定语义收敛。
- 一般项不阻塞收敛，但须列编号并说明不影响正确性、覆盖或可定位性。
- 报告只追加，不改写历史轮次。
- 每个条目每个维度只判一次，思考只写结论，不复述规则。

## 锚点格式

| 原文类型 | 合法格式 |
| --- | --- |
| md、txt、csv | `文件名:起始行-结束行 => 摘抄` |
| docx | `文件名:P段落号#所在节标题 => 摘抄` |
| xlsx | `文件名:Sheet名#单元格 => 摘抄`，区间用 `B3:D5` |

1. 摘抄真实：摘抄须为定位处的连续原文，能在原文中逐字检索到，检索不到即非法；省字、省略、占位、拼接一律禁止；摘抄结尾字符照抄原文，长段取原文连续片段截取，禁在分句处收尾并把结尾标点改写成句号；目标内容不连续时拆成多个锚点。
2. 锚点结构：锚点按第一个 `=>` 切分，左侧位置段、右侧摘抄段；位置段不得含 `=>`；摘抄段取 `=>` 后至锚点结束的全部内容，`=>` 后的空白仅作分隔，摘抄内可原样含 `#`、引号、竖线、`=>`；`;;` 为多锚点分隔符，摘抄内不得出现；摘抄两端空白不计入比对；整行锚点禁反引号包裹、禁真实换行。
3. 比较口径：连续空白统一，其余逐字；引号形态、标点、大小写、全半角、markdown 标记均照抄原文；同一文档内半角与全角引号可能混用，摘抄以本次读取输出中的形态逐字符照抄，禁止统一成任何一种。
4. 类型差异：
   - md、txt、csv：行号为含空行的物理行号，区间须 `1 ≤ 起始 ≤ 结束 ≤ 总行数`，单行可省结束行。
   - docx：段落号仅计非空段落、文档序 P1 起；节标题为该段自身或向上最近的 Heading，首个 Heading 之前可省；禁段落区间，跨段写多锚点；节标题不得含 `#` 或竖线，含禁字时该段落升级澄清。
   - xlsx：Sheet 名不得含 `#`。
   - docx 与 xlsx 的段落号、Sheet 名、单元格坐标一律照抄 `docx_text.py`、`xlsx_text.py` 输出。
5. 支持类型：仅 md、txt、csv、docx、xlsx 支持锚点，doc、xls、pdf、ppt、pptx、rtf、odt 不支持，遇到升级澄清。
6. 落盘转义：
   - md 文件：锚点原样书写，不做任何转义。
   - json 文件：仅对摘抄自身的特殊字符做一层 JSON 转义，一个 `"` 写 `\"`，一个 `\` 写 `\\`，其余字符原样；不得双重转义，否则摘抄验真失败。判据：文件还原后的锚点串与原文逐字一致。

### 锚点书写示例

| 情形 | 解释 | 原文 | md 文件写法 | json 文件写法 |
|---|---|---|---|---|
| 摘抄含半角引号 | 每个 `"` 写 `\"` | `超限提示"名称超长"` | `prd1.md:8 => 超限提示"名称超长"` | `"prd1.md:8 => 超限提示\"名称超长\""` |
| 摘抄含全角引号 | 全角照抄，无需转义 | `状态置为“待审核”后派发` | `prd1.md:9 => 状态置为“待审核”后派发` | `"prd1.md:9 => 状态置为“待审核”后派发"` |
| 原文含 `\"` 两字符 | 反斜杠写 `\\`、引号写 `\"` | `printf("a\"b")` | `demo.md:3 => printf("a\"b")` | `"demo.md:3 => printf(\"a\\\"b\")"` |
| 多锚点 | 两个锚点用 ` ;; ` 分隔 | `系统支持新增个人客户与对公客户`与`表单字段：姓名、年龄` | `prd1.md:5 => 系统支持新增个人客户与对公客户 ;; prd1.md:7 => 表单字段：姓名、年龄` | `"prd1.md:5 => 系统支持新增个人客户与对公客户 ;; prd1.md:7 => 表单字段：姓名、年龄"` |
| 错误：内容引号双重转义 | 文件还原后多出反斜杠，验真必失败 | `状态置为"待审核"` | md 无此问题 | `"prd1.md:10 => 状态置为\\\"待审核\\\""` |

### office 原文读取

docx/xlsx 禁用 read 工具，用下列标准命令读取：

| 目的 | 命令 | 作用与传参 |
| --- | --- | --- |
| docx 标题树 | `python3 SKILLS_ROOT/quality-check/scripts/docx_text.py <docx绝对路径> --toc` | 输出全部标题及各自覆盖的段落区间，据此决定精读范围 |
| docx 通读全文 | `python3 SKILLS_ROOT/quality-check/scripts/docx_text.py <docx绝对路径> --all` | 输出全部段落，功能识别类通读任务用 |
| docx 读段落 | `python3 SKILLS_ROOT/quality-check/scripts/docx_text.py <docx绝对路径> --range <A-B,C-D>` | 输出多段区间文本；区间用 `614-616,900-935`，越界自动钳位，无需先知总段数 |
| docx 关键词定位 | `python3 SKILLS_ROOT/quality-check/scripts/docx_text.py <docx绝对路径> --search <关键词>` | 输出含关键词的段落号与上下文 |
| xlsx Sheet 清单 | `python3 SKILLS_ROOT/quality-check/scripts/xlsx_text.py <xlsx绝对路径> --sheets` | 输出各 Sheet 名与行列规模 |
| xlsx 读行 | `python3 SKILLS_ROOT/quality-check/scripts/xlsx_text.py <xlsx绝对路径> --rows <Sheet名> <A-B,C-D>` | 输出该 Sheet 行区间文本；区间为 `10-20,35-40` 形式的多段行区间，空行与越界行自动跳过 |
| xlsx 关键词定位 | `python3 SKILLS_ROOT/quality-check/scripts/xlsx_text.py <xlsx绝对路径> --search <关键词>` | 输出含关键词的 Sheet、行号与内容 |

传参纪律：文档路径、Sheet 名与关键词一律不加引号；逐字执行，禁止管道与命令拼接；读原文优先用多区间一次读完，禁止逐段十几次调用。

## 机验说明

`verify_citation.py` 检查锚点真实性与格式、JSON 清单结构、字段类型、值域、关联、澄清编号、TC 条数下限与用例重复。退出码 0 无失败，1 有失败，2 用法或致命错误。payload 含 `ok`、`summary`、`failures`、`warnings`、`entry_lines`、`fatal_messages`；`entry_lines` 为功能文件→编号→条目行号映射。

命令执行要求：脚本使用绝对路径，参数按下方表格填写；路径不加引号，不设 shell 变量，不使用管道或 `; echo` 等命令拼接；不读脚本源码，不自建检查脚本。执行前核对输入路径与参数，减少命令试错。`--out` 仅作命令标识，结果打印到 stdout，不落盘。

多文件机验：`--tp`、`--tc` 重复传参逐个传本批功能文件，一条命令验完整批。TP 机验传本批各 `tp-{功能号}.json`；TC 机验传本批各 `tc-{功能号}.json`，并按功能号附带对应的 `tp-{功能号}.json` 做关联与数量守恒校验，不检 TP 内容本身。

机验覆盖：备注字符串按 `;;` 拆分、单锚点格式、反引号与 DOCX 节标题禁字、编号、枚举、TP/TC 挂载、C 编号与四要素完全重复。

| 场景 | 命令 |
| --- | --- |
| 索引生成 | `python3 SKILLS_ROOT/quality-check/scripts/verify_citation.py --docs <根>/project-docs --index <会话>/scope/resources-index.md --out <会话>/state/citation-result.json` |
| 索引质检 | `python3 SKILLS_ROOT/quality-check/scripts/verify_citation.py --docs <根>/project-docs --index <会话>/scope/resources-index.md` |
| TP 生成 | `python3 SKILLS_ROOT/quality-check/scripts/verify_citation.py --docs <根>/project-docs --tp <会话>/output/tp/tp-{功能号1}.json --tp <会话>/output/tp/tp-{功能号2}.json --clar <会话>/state/clarifications.md --out <会话>/state/citation-result.json` |
| TP 质检 | `python3 SKILLS_ROOT/quality-check/scripts/verify_citation.py --docs <根>/project-docs --tp <会话>/output/tp/tp-{功能号1}.json --tp <会话>/output/tp/tp-{功能号2}.json --clar <会话>/state/clarifications.md` |
| TC 生成与修复 | `python3 SKILLS_ROOT/quality-check/scripts/verify_citation.py --docs <根>/project-docs --tp <会话>/output/tp/tp-{功能号1}.json --tc <会话>/output/tc/tc-{功能号1}.json --tp <会话>/output/tp/tp-{功能号2}.json --tc <会话>/output/tc/tc-{功能号2}.json --clar <会话>/state/clarifications.md --out <会话>/state/citation-result.json` |
| TC 质检 | `python3 SKILLS_ROOT/quality-check/scripts/verify_citation.py --docs <根>/project-docs --tp <会话>/output/tp/tp-{功能号1}.json --tc <会话>/output/tc/tc-{功能号1}.json --tp <会话>/output/tp/tp-{功能号2}.json --tc <会话>/output/tc/tc-{功能号2}.json --clar <会话>/state/clarifications.md` |

## 资料域

资料域只对索引质量判收敛。索引遗漏进入修复回路；待澄清问题与待澄清资料缺口只登记为澄清事项，不修改索引，不阻塞索引质量收敛。

| 维度 | 判定要点 | 分级参考 |
| --- | --- | --- |
| 索引遗漏 | 选中功能相关章节、表格未收录，或锚点错误导致内容无法定位 | 阻塞 |
| 概要失真 | 概要与原文语义不一致，或信息不足以判断该节是否值得打开 | 重大 |
| 索引冗余 | 与圈定范围明显无关的条目 | 一般 |

资料分类与澄清登记：

- 待澄清问题：原文规则矛盾、术语多义或业务规则未明确。
- 待澄清资料缺口：测试方法论要求验证的对象、行为或规则在原文中未出现，或原文信息不足以形成明确判定口径。例如，方法论要求验证字段长度、类型、必填性或字符约束，但原文只说明字段存在。以测试点为粒度聚合，同一测试点的多个缺失关注点合并为一条。

## TP 域

| 维度 | 判定要点 | 分级参考 |
| --- | --- | --- |
| 颗粒度 | `用例展开重点` 项数少于 PRD 客观分支即过粗，拆 TP 而非补 TC。单条用例即过细，多条独立规则即过粗 | 阻塞或重大 |
| 命名规范 | 风格漂移、结果词、处理逻辑、具体值、并列双结果谓词、验证词重复，命中即判错 | 重大 |
| 功能级与场景级互斥 | 场景级重复功能级细节，同一逻辑两处出现或近似重复 | 重大 |
| 臆造检测 | `原文依据` 的验证对象须有原文支撑；`补充条目` 只判对象锚点、知识链发散与是否新增字段 | 阻塞 |
| 澄清一致 | `澄清依据(C-编号)` 语义须与 C 条目一致；接受默认建议或默认生效的项，确认默认建议未引入新风险 | 误用阻塞；风险重大 |
| 全集覆盖 | 逐功能查正向、反常、规则遗漏、过细、过粗；圈定小类每个至少 1 条 TP；每块覆盖缺口须挂 C 编号，回读 C 条目确认覆盖 | 无 C 支撑的整块缺失阻塞；漏补重大 |
| 范围一致性 | 选中功能的每个叶子功能点均有 TP，无范围外条目，场景级挂载正确 | 缺失阻塞 |
| 排序 | 同功能 TP 相邻，功能级在前、场景级收尾，段内正向、核心、异常、边界 | 一般 |

## TC 域

| 维度 | 判定要点 | 分级参考 |
| --- | --- | --- |
| 展开完整性 | 字段校验类核字段清单乘约束矩阵，含补充条目的发散约束、空值逐字段遍历；边界值按六点法 min-1、min、min+1、max-1、max、max+1 逐点覆盖；逐主 TP 按 `test-case-workflow` 守恒表核算形态条数，实际明显低于核算线即整批欠展开 | 矩阵、边界点或清单缺项重大；欠展开重大 |
| 方法适配 | TP 形态与 `测试方法` 对应。状态流转类全非状态迁移、组合类全无决策表即提示 | 错配一般 |
| 臆造检测 | `原文依据` 的测试数据与预期须有原文支撑；`补充条目` 只判对象锚点、知识链发散与是否新增字段 | 阻塞 |
| 澄清一致 | `澄清依据(C-编号)` 语义须与 C 条目一致；接受默认建议或默认生效的项，确认默认建议未引入新风险 | 误用阻塞；风险重大 |
| 硬凑检测 | 同值改名、近似重复、伪边界、拆一为多、按 TP 均摊条数、空壳充数、补充条目复制改名 | 均摊或空壳阻塞，其余重大 |
| 字段质量 | 逐列核标题、测试数据、测试步骤、预期结果。已明确的角色、状态、字段或文案泛化即判错 | 重大 |
| 用例重复 | 测试点、测试数据、测试步骤、预期结果四要素全同已由机验覆盖，语义验不复核；同值改名等近似重复走硬凑检测 | 阻塞级，以机验 failures 为准 |
| 排序 | 用例跟主 TP，同主 TP 相邻，段内正向、反向、边界 | 一般 |
