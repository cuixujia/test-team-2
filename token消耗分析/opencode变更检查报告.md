# .opencode 变更检查报告

## 检查范围

检查对象为 `d:\Project\test-team-2\.opencode\` 当前未提交的全部变更，共 9 个文件。

| 文件 | 变更概况 |
| --- | --- |
| agent/material-expert.md | 索引构建改为三类条目表，示例与字段要求同步改写 |
| agent/qa-expert.md | 补公共章节原文读取规则，补充待澄清口径，改术语 |
| agent/test-expert.md | 补公共章节原文读取规则，改术语 |
| agent/test-manager.md | 派发路径表补索引与会话事实文件 |
| skills/quality-check/SKILL.md | 资料域、TP 域、TC 域判定表改写 |
| skills/quality-check/scripts/verify_citation.py | 修改 `--out` 说明与一处章节注释 |
| skills/test-case-workflow/SKILL.md | 改写展开数量守恒与用例重复两段 |
| skills/test-point-workflow/SKILL.md | 删除虚空引用，修正枚举数量 |
| skills/test-knowledge-canon/references/测试知识指南.md | 删除旧合订本 |

检查标准：文档整洁、语义清晰、不追加散规则、不用括号注释、该合该并、段落合理。

## 总体结论

**不符合要求，需要再收一轮。**

变更方向正确，删除旧合订本和修正引用属于有效重构。但新增文字较多地以长句、长单元格和追加规则的方式落入现有段落，出现了重复、散布、一格里混多类规则、术语不统一、单个段落超长等问题，并有一处新增括号注释直接违反要求。

| 问题类别 | 数量 |
| --- | --- |
| 直接违反要求 | 2 |
| 规则重复与散布 | 7 |
| 语义与术语不精确 | 8 |
| 放置位置不当 | 4 |

## 逐项问题

### 一、直接违反要求

#### 1. 新增括号注释

位置：`skills/quality-check/scripts/verify_citation.py:15`

新增内容：`--out    仅作命令标识（兼容既有命令），结果只打印到 stdout，不落盘`

问题：新增了括号注释「（兼容既有命令）」，直接违反不用括号注释的要求。同时同一参数在两处的说明不一致，docstring 未提文件名约束，argparse 帮助写了文件名约束；第 220 至 221 行仍会对 `--out` 文件名做校验并 fatal，把它描述成「仅作命令标识」并不准确。

建议：统一为不带括号的一句陈述，或直接删掉文件名校验使参数真正只作占位。例如：`--out    兼容既有命令的占位参数；结果只打印到 stdout，不落盘`。

#### 2. 单段超长与多主题混写

位置：`skills/test-case-workflow/SKILL.md:40`

长度：277 字，一段内混写判定点定义、数据变体处理、不同判定点枚举、场景级约束、去重后补足五件事，是本次变更中最需要拆分的段落。

其余超长新增行：

| 位置 | 字数 | 主要问题 |
| --- | --- | --- |
| skills/quality-check/SKILL.md:111 | 192 | 一格混入核算、六点法、机验提示处置、分级 |
| skills/quality-check/SKILL.md:103 | 173 | 判定要点末句重复分级参考列 |
| agent/test-expert.md:52 | 172 | 四类任务逐一点名，后接禁止性规则 |
| agent/qa-expert.md:51 | 131 | 加载、读取顺序、分域规则并成一句 |
| agent/material-expert.md:56 | 122 | 概要与条目数控制两类规则同段 |

### 二、规则重复与散布

#### 3. 公共章节原文读取规则在 qa-expert 出现三处

位置：`agent/qa-expert.md:51`、`agent/qa-expert.md:60`、`agent/qa-expert.md:73`

三处分别写「先读取索引公共章节条目位置对应的原文全文，多个范围一次读完，每会话只读一次」「复检先读取公共章节条目及对应原文」，措辞不同、规则相同。应在执行回合开头写一条共用规则，三处引用位置删去重复表述。第 73 行还删掉了原稿中「索引」的禁止整文件读取约束，留下了可以整文件读索引的口子，属于语义回退。

#### 4. 六点法与独立成例在 test-case-workflow 出现三处

位置：`skills/test-case-workflow/SKILL.md:20`、`skills/test-case-workflow/SKILL.md:34`、`skills/test-case-workflow/SKILL.md:40`

第 20 行写「边界值按六点法逐点独立成例」，第 34 行又写「按六点法逐点落到具体取值并独立成例，禁止把多个边界点并入同一条用例的测试数据」，第 40 行再列 min-1 到 max+1 六个取值。同一规则三写，保留一处即可。

#### 5. 性能与安全的排除规则在 material-expert 重复两处

位置：`agent/material-expert.md:54`、`agent/material-expert.md:170`

第 54 行划分要求写「性能类与安全类要求不建条目，同章节其他内容仍收录」，第 170 行位置字段又写「非功能约束条目不含性能类与安全类小节，同章节只取其余内容」。同一规则出现两次，应压到划分要求一处，位置字段只讲位置写法。

#### 6. 位置多范围规则在 material-expert 重复三处

位置：`agent/material-expert.md:52`、`agent/material-expert.md:53`、`agent/material-expert.md:170`

划分要求两行都写「位置列多个范围」，位置字段又写「同一条目涉及多个不连续范围时用顿号分隔」。只应在位置字段写。

#### 7. 概要可测试要点在 material-expert 重复三处

位置：`agent/material-expert.md:52` 至 `54` 的概要要求列、`agent/material-expert.md:56`、`agent/material-expert.md:171`

三处都要求保留可测试要点。第 171 行「按上述三类条目要求写」回指表列，又多写一遍「保留可测试要点」，属于重复回指。

#### 8. 分级写进判定要点，与分级参考列重复

位置：`skills/quality-check/SKILL.md:89`、`skills/quality-check/SKILL.md:98`、`skills/quality-check/SKILL.md:103`、`skills/quality-check/SKILL.md:111`、`skills/quality-check/SKILL.md:117`

判定要点列分别出现「判阻塞」「判颗粒度过粗重大」「缺漏判重大」「判欠展开重大」「判重大」，与同行的分级参考列内容重复。条件分级应写在分级参考列或由判定要点独立成列，不能两列各写一半。

#### 9. 硬凑检测与用例重复边界重叠

位置：`skills/quality-check/SKILL.md:115`、`skills/quality-check/SKILL.md:117`

两行都用「判定点三要素」作口径，第 115 行豁免句与判错句还同时出现「拆一为多」；第 117 行又写「同一 TP 下不同判定点不得判重复」，与第 115 行豁免清单同义。该合并为一条判定口径加两条结论，避免两行互相解释。

#### 10. 不同判定点清单重复 test-case-workflow 且措辞不一

位置：`skills/quality-check/SKILL.md:115` 与 `skills/test-case-workflow/SKILL.md:40`

同一组豁免清单在 test-case-workflow 已完整列出，quality-check 再列一遍，且把「不同权限角色或权限矩阵格」简写成「不同权限格」。同一口径应只维护一处，或至少逐字一致。

### 三、语义与术语不精确

| 位置 | 现状 | 问题与建议 |
| --- | --- | --- |
| agent/qa-expert.md:51 | 写「全量读取本批 TP 与 TC 文件」 | TP 质检发生在阶段 5，此时尚无 TC 文件，改为「本批产物文件」或按域分写 |
| agent/qa-expert.md:85 | 「含糊、多义、前后不一致、互相矛盾，或出现建议值、待确认、待定、暂定等未决口径」 | 近义词堆叠，「前后不一致」与「互相矛盾」重叠，「待确认、待定、暂定」三项同义，应压缩为一句 |
| skills/quality-check/SKILL.md:89 | 同一格内混用「性能类与安全类」与「性能与安全」；写「公共章节条目须覆盖原文公共章节」 | 术语不统一，且该分句与「公共章节未收录」同义反复，应删并统一术语 |
| agent/material-expert.md:56 | 「约为该文件涉及的业务功能数加 2，即公共章节条目与非功能约束条目各 1 条」 | 「约为」与精确拆解自相矛盾，删去「约为」或删去拆解 |
| agent/material-expert.md:169 | 字段名为「章节」，取值却是「`### 条目名称`」 | 字段名与内容不一致，应改为「条目」 |
| skills/test-point-workflow/SKILL.md:67 | 「八个枚举之一」 | 数量已修正，但「枚举」作名词不准确，改为「八个维度之一」 |
| skills/test-point-workflow/SKILL.md:31 | 「主承载功能」 | 知识源写「主要承载功能」，术语对齐原词 |
| skills/quality-check/SKILL.md:111 | 「按形态计数表」未指出处；硬编码机验提示「该测试点直属用例仅 1 条」 | 形态计数表在 test-case-workflow 内定义，此处无上下文；提示文案与脚本字符串硬绑定，且脚本另有「该测试点无直属用例」提示未提，建议改为「机验数量提示须逐条判定」 |
| skills/quality-check/SKILL.md:115 | 豁免句写「不判重复或拆一为多」，判错句又写「命中……拆一为多……即判错」 | 同一词组出现在免判与判错两侧，主语缺失易误读，应改写为「不同……属于不同判定点；同一判定点内出现……即判错」 |

### 四、放置位置不当

| 位置 | 问题 | 建议 |
| --- | --- | --- |
| agent/material-expert.md:53 | 「供测试专家与质检专家读取」是用途说明，放进划分要求列 | 删除，用途不属于划分规则 |
| agent/material-expert.md:56 | 概要与条目数控制两类规则合成一段 | 拆成两条 bullet，或把条目数控制移入独立的条目数小节 |
| agent/qa-expert.md:60 | 「加载 quality-check，不执行机验命令」后直接接读取顺序 | 读取顺序单列一句或单列一条 |
| agent/test-expert.md:52 | 「不得仅凭索引概要推断」属约束，塞进读取步骤；四类任务逐一点名冗余 | 约束移入执行约束；四类任务改为「各任务」 |
| skills/quality-check/SKILL.md 各判定表 | 判定要点列承担规则、例外、分级三件事 | 分级只留分级参考列；例外拆成独立判定行或独立说明 |

## 检查通过项

- 删除 `skills/test-knowledge-canon/references/测试知识指南.md` 合理：全仓已无任何引用，前四部分为分册副本，第五部分仅有标题无正文，无内容损失。
- `skills/test-point-workflow/SKILL.md` 两处修正有效：删除「归属不明查主件说明」，把「十枚举」改为「八个枚举」。
- 术语迁移完整：「用例充分性」改为「展开数量守恒」、「条目合并」改为「TP 粒度」后，全仓已无旧词残留，qa-expert、test-expert 的自检项同步到位。
- `agent/test-manager.md` 派发路径补全正确：TC 质检补 `state/briefing.md`，三条复检补 `scope/resources-index.md`，与各角色实际读取要求一致，格式与同表其余行一致。
- `agent/material-expert.md` 索引示例已按三类条目新命名规则同步，示例与字段要求表一致。
- `verify_citation.py:63` 注释与 `:217` 帮助文本修正正确，47 项测试全部通过。

## 建议处理顺序

1. 先修 `verify_citation.py:15` 的括号注释与 `--out` 说明不一致，最简单且属硬性违规。
2. 拆分 `test-case-workflow/SKILL.md:40` 为 bullet 列表，并合并第 20、34、40 行重复的六点法规则。
3. 收口 qa-expert 三处公共章节读取规则为一条共用规则，同时恢复对索引整文件读取的禁止表述。
4. 收口 material-expert 重复的位置、性能安全排除与概要要求，拆开第 56 行并统一术语与字段名。
5. 清理 quality-check 判定表：分级移出判定要点列，合并硬凑检测与用例重复口径，去掉硬编码机验文案和与 test-case-workflow 重复的豁免清单。
6. 逐条处理其余术语与长句，统一「主要承载功能」「八个维度」「本批产物文件」等表述。
