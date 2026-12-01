# 修复日志

## 材料R1

### Q-M-R1-01 查看风险详情用例组未收录
- 问题编号：Q-M-R1-01
- 分级：阻塞
- 修复动作：新增章节「用例设计·查看风险详情（F02 补充线索）」，锚定 Sheet1 F162 与 I162–I165 四类状态详情用例；Sheet1 功能对照清单补录 F8 => "查看风险详情"。锚点已验真
- 牵动条目：resources-index.md 查看风险详情补充线索章节、Sheet1 功能对照清单
- 改动行号：resources-index.md:218、resources-index.md:237-239
- 机验证据：machine_ok=true，failures=0，warnings=0（232 锚点全通过）

### Q-M-R1-02 F01 补充线索概要超出锚点覆盖
- 问题编号：Q-M-R1-02
- 分级：重大
- 修复动作：F01 补充线索补锚 I64 特殊字符、I65 0KB、I66 混合格式、I67 表格压缩、I68 图片、I69 doc/docx、I70 非必填、I71 5 个上限，概要每类附件线索均有对应锚点。锚点已验真
- 牵动条目：resources-index.md F01 补充线索
- 改动行号：resources-index.md:230
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-M-R1-03 F02 搜索维度线索无法定位
- 问题编号：Q-M-R1-03
- 分级：重大
- 修复动作：F02 补充线索补锚 I116/I117 快捷搜索、I118–I120 模糊搜索、I111–I114 多条件组合、I106 重置搜索条件，概要收窄为「多条件组合」。锚点已验真
- 牵动条目：resources-index.md F02 补充线索
- 改动行号：resources-index.md:234
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-M-R1-04 F01 附件格式遗漏 jpg
- 问题编号：Q-M-R1-04
- 分级：重大
- 修复动作：F01 概要与锚点附件格式清单补入 jpg，改为 doc/docx/xls/xlsx/zip/png/gif/jpg。锚点已验真
- 牵动条目：resources-index.md F01 补充线索
- 改动行号：resources-index.md:231
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-M-R1-05 F03 概要误写只读字段
- 问题编号：Q-M-R1-05
- 分级：重大
- 修复动作：F03 概要「审核界面必填校验与只读字段」改为「审核界面字段可编辑性与必填校验」，补锚 I195。锚点已验真
- 牵动条目：resources-index.md F03 补充线索
- 改动行号：resources-index.md:242-243
- 机验证据：machine_ok=true，failures=0，warnings=0

## TP-B02-R1

### Q-TP-F03-R1-01 场景级条目归属错且与前序批次重复
- 问题编号：Q-TP-F03-R1-01
- 分级：重大
- 修复动作：删除 tp-F03.json TP-016「新增-审核通过-推送雪狼完整流程」，该跨功能链路由 tp-F01.json TP-016 唯一承载；F03 全链改由 TP-004/TP-005/TP-009 承载，锚点 P649/P650/P651 保留。编号留空未复用，锚点已验真
- 牵动条目：tp-F03.json TP-016（删除）
- 改动行号：tp-F03.json:19-20
- 机验证据：machine_ok=true，failures=0，warnings=0（checks=60，tp_rows=30）

### Q-TP-F03-R1-02 依据类型误标与无支撑断言
- 问题编号：Q-TP-F03-R1-02
- 分级：重大
- 修复动作：删除 tp-F03.json TP-015，其幂等语义已由 TP-007「每条风险仅一次有效审核结论」与 TP-009「一条风险仅推送一次」原文承载；「重复请求返回原结果」无原文支撑一并去除。编号留空未复用
- 牵动条目：tp-F03.json TP-015（删除）
- 改动行号：tp-F03.json:19
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F03-R1-03 重点与 TP-002 同源重复
- 问题编号：Q-TP-F03-R1-03
- 分级：一般
- 修复动作：TP-004 用例展开重点删去「非待审核状态不可发起审核」，保留三项状态流转重点，删除仅支撑被删重点的 P654 锚点
- 牵动条目：tp-F03.json TP-004
- 改动行号：tp-F03.json:8
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F03-R1-04 越权条与 TP-002 重复
- 问题编号：Q-TP-F03-R1-04
- 分级：一般
- 修复动作：TP-013 改述为接口层越权断言「直接调用审核接口被拒绝、越权调用不产生状态变更与推送」，保留 BR-AUDIT-05（P658）与 P1183 锚点
- 牵动条目：tp-F03.json TP-013
- 改动行号：tp-F03.json:17
- 机验证据：machine_ok=true，failures=0，warnings=0

## TP-B01-R1

### Q-TP-F01-R1-01 澄清 C-12 未落地
- 问题编号：Q-TP-F01-R1-01
- 分级：重大
- 修复动作：新增 tp-F01.json TP-017「验证处理人与审核人候选与兼任规则」，逐项覆盖处理人候选为项目成员、审核人候选为测试管理人、单选不可多选、两者可相同、创建人可兼任处理人；依据类型标 `澄清依据(C-12)`，锚点 P576、P573。锚点已验真
- 牵动条目：tp-F01.json TP-017（新增）
- 改动行号：tp-F01.json:12
- 机验证据：machine_ok=true，failures=0，warnings=0（checks=74，tp_rows=38）

### Q-TP-F01-R1-02 无原文支撑的权限分支
- 问题编号：Q-TP-F01-R1-02
- 分级：重大
- 修复动作：TP-008 删除「无权限角色不可发起新增」分支并更名为「验证新增风险入口与使用角色」，补锚 P276 功能矩阵测试人员发起新增风险，保留 P578、P595。锚点已验真
- 牵动条目：tp-F01.json TP-008
- 改动行号：tp-F01.json:17
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F01-R1-03 超长处置并列互斥结果
- 问题编号：Q-TP-F01-R1-03
- 分级：一般
- 修复动作：TP-005 改为单一口径「超长一位提交被拦截并提示」，并补「最大长度 300 字符边界提交成功」
- 牵动条目：tp-F01.json TP-005
- 改动行号：tp-F01.json:11
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F01-R1-04 依据类型标注混用
- 问题编号：Q-TP-F01-R1-04
- 分级：一般
- 修复动作：TP-004 仅保留分类与来源（C-08，锚 209/210），级别取值另立 TP-018「验证风险级别取值」，标原文依据，锚前端 211 与 P579。锚点已验真
- 牵动条目：tp-F01.json TP-004、TP-018（新增）
- 改动行号：tp-F01.json:10、tp-F01.json:13
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F01-R1-05 段内排序错乱
- 问题编号：Q-TP-F01-R1-05
- 分级：一般
- 修复动作：调整为 TP-001 → TP-011 → TP-012 界面类前置，TP-013 紧随校验簇
- 牵动条目：tp-F01.json TP-011、TP-012、TP-013
- 改动行号：tp-F01.json:6-7、tp-F01.json:14
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F02-R1-06 精确匹配锚点不足
- 问题编号：Q-TP-F02-R1-06
- 分级：一般
- 修复动作：TP-005 追加前端 72～77 六项精确匹配锚点，与原 71/78 共同支撑分类、来源、级别、状态、处理人、审核人精确匹配。锚点已验真
- 牵动条目：tp-F02.json TP-005
- 改动行号：tp-F02.json:12
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F02-R1-07 段内排序错乱
- 问题编号：Q-TP-F02-R1-07
- 分级：一般
- 修复动作：TP-015/016/017 整体前置至 TP-001 之后形成界面类聚簇，场景级 TP-020 仍收尾
- 牵动条目：tp-F02.json TP-015、TP-016、TP-017
- 改动行号：tp-F02.json:6-8
- 机验证据：machine_ok=true，failures=0，warnings=0

## TC-B02-R1

### Q-TC-F03-R1-01 测试数据非具体值
- 问题编号：Q-TC-F03-R1-01
- 分级：一般
- 修复动作：TC-017、TC-041 测试数据改为「构造：雪狼返回受理回执，回执标识=RCPT-0001」；TC-046 改为「推送时间=审核通过推送成功后非空（构造：审核通过并收到回执）」。锚点与原文一致
- 牵动条目：tc-F03.json TC-017、TC-041、TC-046
- 改动行号：tc-F03.json:21、tc-F03.json:45、tc-F03.json:50
- 机验证据：machine_ok=true，failures=0，warnings=0（checks=97，tc_rows=46）

### Q-TC-F03-R1-02 验证对象跨至雪狼侧
- 问题编号：Q-TC-F03-R1-02
- 分级：一般
- 修复动作：TC-027 改为「验证推送记录按唯一标识关联本地源风险记录」，前置步骤预期改本系统侧可观测（本地推送任务记录、回执标识非空），锚点由 P691 换为 P687、P676
- 牵动条目：tc-F03.json TC-027
- 改动行号：tc-F03.json:31
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F03-R1-03 步骤未覆盖负向分支
- 问题编号：Q-TC-F03-R1-03
- 分级：一般
- 修复动作：TC-028 补风险 A（仅查看等非审核操作→无推送）与风险 B（审核通过→生成一条推送）对照步骤并同步预期；TC-030 删除已审核态不可执行的重触发动作，改为查询本地推送任务记录统计条数
- 牵动条目：tc-F03.json TC-028、TC-030
- 改动行号：tc-F03.json:32、tc-F03.json:34
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F03-R1-04 预期非观测性表述
- 问题编号：Q-TC-F03-R1-04
- 分级：一般
- 修复动作：TC-003 预期改为「六项字段均无可编辑控件；页面无保存或提交按钮；无行内必填报错；页面不呈现编辑入口」四项可判断言
- 牵动条目：tc-F03.json TC-003
- 改动行号：tc-F03.json:7
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F03-R1-05 逐按钮逐字段近似重复
- 问题编号：Q-TC-F03-R1-05
- 分级：一般
- 修复动作：经评估不合并，维持原状。合并将使 TP-002、TP-012 条数低于其用例展开重点项数（4/4），破坏数量守恒；两组条目差异为原文规定的独立分支，机验重复检查 0 失败。经理确认接受保留
- 牵动条目：tc-F03.json TC-004、TC-005、TC-039、TC-040、TC-041
- 改动行号：未改动
- 机验证据：machine_ok=true，failures=0，warnings=0

## TC-B01-R1

### Q-TC-F01-R1-01 测试数据泛化未给具体值
- 问题编号：Q-TC-F01-R1-01
- 分级：重大
- 修复动作：53 条测试数据逐条替换为具体值，风险内容=服务器磁盘空间不足，分类/来源/级别取前端 6.2 字典实际值，处理人=张三、审核人=李四；未选与字典外值按原判定保留。无占位
- 牵动条目：tc-F01.json TC-005～TC-066 中 53 条
- 改动行号：tc-F01.json:9-25、tc-F01.json:27-44、tc-F01.json:53-58、tc-F01.json:60-72
- 机验证据：machine_ok=true，failures=0，warnings=0（checks=358，tc_rows=165）

### Q-TC-F01-R1-02 TC-036 与 TC-016 同值改名重复
- 问题编号：Q-TC-F01-R1-02
- 分级：重大
- 修复动作：删除 TC-036，空值判定保留在 TC-016，编号留空不复用
- 牵动条目：tc-F01.json TC-036（删除）
- 改动行号：tc-F01.json:40（原）
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F01-R1-03 六点法边界缺项
- 问题编号：Q-TC-F01-R1-03
- 分级：重大
- 修复动作：新增 TC-087（1 字符）、TC-088（2 字符）、TC-089（299 字符），补齐 0/1/2/299/300/301 六点法中的 1/2/299
- 牵动条目：tc-F01.json TC-087、TC-088、TC-089（新增）
- 改动行号：tc-F01.json:45-47
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F01-R1-04 同测试点内顺序交错
- 问题编号：Q-TC-F01-R1-04
- 分级：一般
- 修复动作：TP-005 段内重排为正向（300/首尾空格/换行）→反向（301/纯空格）→边界（1/2/299）
- 牵动条目：tc-F01.json TP-005 段（TC-036～041 区间）
- 改动行号：tc-F01.json:40-47
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F01-R1-05 备注锚点不支撑判定点
- 问题编号：Q-TC-F01-R1-05
- 分级：一般
- 修复动作：TC-085 改锚 P649（已审核/待同步），TC-086 改锚 P651（推送时间、回执标识）。锚点已验真
- 牵动条目：tc-F01.json TC-085、TC-086
- 改动行号：tc-F01.json:91-92
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F01-R1-06 数据与预期未具体化
- 问题编号：Q-TC-F01-R1-06
- 分级：一般
- 修复动作：TC-070 预期改具体实例 RSK-2026-0001 并补测试数据；TC-078 写明在合法 a.pdf 末尾追加 EICAR 测试串；TC-079 写明 MZ 头可执行文件改名为 a.pdf
- 牵动条目：tc-F01.json TC-070、TC-078、TC-079
- 改动行号：tc-F01.json:76、tc-F01.json:84-85
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-01 空结果与无附件占位重复
- 问题编号：Q-TC-F02-R1-01
- 分级：重大
- 修复动作：删除 TC-009（保留 TC-052 空结果）、TC-010（保留 TC-021 无附件占位），编号留空不复用
- 牵动条目：tc-F02.json TC-009、TC-010（删除）
- 改动行号：tc-F02.json:13-14（原）
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-02 TC-067 与 TC-035 场景重复
- 问题编号：Q-TC-F02-R1-02
- 分级：重大
- 修复动作：删除 TC-067，保留 TC-035，编号留空不复用
- 牵动条目：tc-F02.json TC-067（删除）
- 改动行号：tc-F02.json:71（原）
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-03 摘要长度边界缺项
- 问题编号：Q-TC-F02-R1-03
- 分级：重大
- 修复动作：TC-065 由 60 字符改 51 字符，新增 TC-080 覆盖 49 字符，形成 49/50/51 相邻边界
- 牵动条目：tc-F02.json TC-065、TC-080（新增）
- 改动行号：tc-F02.json:66、tc-F02.json:68
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-04 备注锚点不支撑判定点
- 问题编号：Q-TC-F02-R1-04
- 分级：一般
- 修复动作：TC-048 改锚 前端:110，TC-055 改锚 前端:240。锚点已验真
- 牵动条目：tc-F02.json TC-048、TC-055
- 改动行号：tc-F02.json:50、tc-F02.json:57
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-05 依据类型误标
- 问题编号：Q-TC-F02-R1-05
- 分级：一般
- 修复动作：TC-060、TC-063 依据类型由「澄清依据(C-13)」改为「原文依据」，与前端 82/83 行来源一致
- 牵动条目：tc-F02.json TC-060、TC-063
- 改动行号：tc-F02.json:62、tc-F02.json:65
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-06 前置条件与步骤重复矛盾
- 问题编号：Q-TC-F02-R1-06
- 分级：一般
- 修复动作：TC-015、TC-016 前置改为「已登录测试管理人账号」，进入列表页动作只留在步骤
- 牵动条目：tc-F02.json TC-015、TC-016
- 改动行号：tc-F02.json:17-18
- 机验证据：machine_ok=true，failures=0，warnings=0

## TC-B01-R2

### Q-TC-F01-R1-01 遗留 TC-077 数据仍泛化
- 问题编号：Q-TC-F01-R1-01
- 分级：重大
- 修复动作：TC-077 测试数据改为「附件=含内联脚本的 a.html 文件；风险内容=服务器磁盘空间不足；分类=技术风险；来源=测试发现；级别=高；处理人=张三；审核人=李四」，与本批具体化口径一致，脚本类附件判定保留。锚点已验真
- 牵动条目：tc-F01.json TC-077
- 改动行号：tc-F01.json:83
- 机验证据：machine_ok=true，failures=0，warnings=0（checks=358，tc_rows=165）

### Q-TC-F01-R2-01 TC-087 伪边界与同值改名
- 问题编号：Q-TC-F01-R2-01
- 分级：重大
- 修复动作：TC-087 风险内容由「风险」改为「险」，构成真实 1 字符；与 TC-088（2 字符）、TC-089（299 字符）互不同值。锚点已验真
- 牵动条目：tc-F01.json TC-087
- 改动行号：tc-F01.json:45
- 机验证据：machine_ok=true，failures=0，warnings=0
