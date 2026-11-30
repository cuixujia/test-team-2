# 修复日志

## 材料R1

### Q-M-R1-01 索引遗漏 PRD 3.2 包含范围表
- 问题编号：Q-M-R1-01
- 分级：阻塞
- 修复动作：在 resources-index.md 的 docx 分节首部新增「### 3.2 本次任务包含范围」整节，按文档序置于 4.1 之前；收录 P73、P74、P75、P105、P106 共 5 条锚点，并说明第 1 项对应 F01、第 9 项对应 F03 及复用情况；锚点已逐字验真
- 牵动条目：resources-index.md 3.2 本次任务包含范围；F01、F03
- 改动行号：resources-index.md:10-16
- 机验证据：machine_ok=true，failures=0，warnings=0（85 条锚点全部通过）

### Q-M-R1-02 索引遗漏 F01/F02/F03 完成标准段
- 问题编号：Q-M-R1-02
- 分级：重大
- 修复动作：F01 补入 P631、F02 补入 P648、F03 补入 P665 完成标准锚点，置于各节末条锚点之后；锚点已验真
- 牵动条目：resources-index.md F01、F02、F03
- 改动行号：resources-index.md:79、90、100
- 机验证据：machine_ok=true，failures=0，warnings=0（同上轮全量校验）

### Q-M-R1-03 索引遗漏 4.2.1 步骤 3-4
- 问题编号：Q-M-R1-03
- 分级：一般
- 修复动作：4.2.1 补入 P171（构建需求实体入库、状态待处理 PENDING、记操作日志）与 P172（进入待沟通）两条，插于 P170 与 P173 之间；锚点已验真
- 牵动条目：resources-index.md 4.2.1 事件一：需求提出与创建
- 改动行号：resources-index.md:28-29
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-M-R1-04 4.3.1 概要状态数与原文不符
- 问题编号：Q-M-R1-04
- 分级：一般
- 修复动作：4.3.1 概要「需求三态」改为「需求四态」，四项状态值保持原文不变，未引入原文外断言
- 牵动条目：resources-index.md 4.3.1 需求状态流转
- 改动行号：resources-index.md:39
- 机验证据：machine_ok=true，failures=0，warnings=0

## TP-B01-R1

### Q-TP-F01-R1-01 TP-001 依据类型错标
- 问题编号：Q-TP-F01-R1-01
- 分级：重大
- 修复动作：TP-001 依据类型由「原文依据」改为「补充条目」，保留 P630、P161 锚点与重点项，未虚构原文
- 牵动条目：tp-F01.json TP-001
- 改动行号：tp-F01.json:5
- 机验证据：machine_ok=true，failures=0，warnings=0，checks=79

### Q-TP-F02-R1-02 TP-001 依据类型错标
- 问题编号：Q-TP-F02-R1-02
- 分级：重大
- 修复动作：TP-001 依据类型由「原文依据」改为「补充条目」，保留 P647、P646 锚点
- 牵动条目：tp-F02.json TP-001
- 改动行号：tp-F02.json:5
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F02-R1-01 TP-013 上传入口不可用断言无依据
- 问题编号：Q-TP-F02-R1-01
- 分级：重大
- 修复动作：重点项改为「已完成与已取消状态下标题与业务领域修改入口不可用」，对齐 P406 与 C-02 口径
- 牵动条目：tp-F02.json TP-013
- 改动行号：tp-F02.json:6
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F01-R1-02 TP-001/002/011 段内乱序
- 问题编号：Q-TP-F01-R1-02
- 分级：一般
- 修复动作：按规则重排段内顺序，字段校验 TP-002 后移至字段段、TP-011 移出核心规则与异常之间
- 牵动条目：tp-F01.json TP-002、TP-011
- 改动行号：tp-F01.json:5-23
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F02-R1-03 TP-002/013 段内乱序
- 问题编号：Q-TP-F02-R1-03
- 分级：一般
- 修复动作：TP-002/003 字段校验后置至异常段后，TP-013 移至上传展示段紧随 TP-001，TP-007/008 紧随状态段
- 牵动条目：tp-F02.json TP-002、TP-003、TP-007、TP-008、TP-013
- 改动行号：tp-F02.json:5-19
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F01-R1-03 TP-003 与 TP-005 轻度重复
- 问题编号：Q-TP-F01-R1-03
- 分级：一般
- 修复动作：TP-003 删除「返回 BRD 协作会话信息」，入库重点收窄为核心字段完整入库；BRD 会话字段与 Token 缓存归 TP-005
- 牵动条目：tp-F01.json TP-003
- 改动行号：tp-F01.json:6
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F02-R1-04 TP-004 与 TP-005/014 轻度重复
- 问题编号：Q-TP-F02-R1-04
- 分级：一般
- 修复动作：TP-004 删除版本号生成与文档版本表插入断言，改为上传成功与反馈明确；版本号规则归 TP-005、落库归 TP-014
- 牵动条目：tp-F02.json TP-004
- 改动行号：tp-F02.json:7
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F01-R1-04 C-05 未落地
- 问题编号：Q-TP-F01-R1-04
- 分级：一般
- 修复动作：新增 TP-019「验证需求创建入参字段范围」，挂澄清依据(C-05)，断言入参仅含工作空间 ID 与需求标题、不含描述与业务领域，取 max+1 编号未回填空号
- 牵动条目：tp-F01.json TP-019
- 改动行号：tp-F01.json:17
- 机验证据：machine_ok=true，failures=0，warnings=0，entry_lines F01=19

### Q-TP-F02-R1-05 C-04 未落地
- 问题编号：Q-TP-F02-R1-05
- 分级：一般
- 修复动作：TP-009 补「派发成功后不存在待派发状态」，依据类型改为澄清依据(C-04)
- 牵动条目：tp-F02.json TP-009
- 改动行号：tp-F02.json:10
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F01-R1-05 TP-013 预设未定义字段
- 问题编号：Q-TP-F01-R1-05
- 分级：一般
- 修复动作：删除「只读字段不可编辑」，改为「标题与需求信息字段可编辑」「非需求信息字段不进入编辑提交体」
- 牵动条目：tp-F01.json TP-013
- 改动行号：tp-F01.json:18
- 机验证据：machine_ok=true，failures=0，warnings=0

## TP-B02-R1

### Q-TP-F03-R1-01 TP-015 场景级与功能级重复
- 问题编号：Q-TP-F03-R1-01
- 分级：重大
- 修复动作：删除 TP-015，场景流程起点属 F01 且无跨功能点链路，编号留空不回填
- 牵动条目：tp-F03.json TP-015
- 改动行号：tp-F03.json:18-19（原行删除）
- 机验证据：machine_ok=true，failures=0，warnings=0，tp_rows=13

### Q-TP-F03-R1-02 TP-014 权限断言无支撑
- 问题编号：Q-TP-F03-R1-02
- 分级：一般
- 修复动作：删除 TP-014 访问权限控制条目；NFR04 适用功能为 F01、F05，不含 F03，无澄清口径
- 牵动条目：tp-F03.json TP-014
- 改动行号：tp-F03.json:18（原行删除）
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F03-R1-03 TP-009 基准越界
- 问题编号：Q-TP-F03-R1-03
- 分级：一般
- 修复动作：比对基准改为「台账展示值与需求记录字段取值一致」，收回到 P663 范围内
- 牵动条目：tp-F03.json TP-009
- 改动行号：tp-F03.json:13
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F03-R1-04 TP-013 依据类型不单一
- 问题编号：Q-TP-F03-R1-04
- 分级：一般
- 修复动作：删除「起始日期晚于结束日期拦截」断言，使断言与澄清依据(C-10) 完全对应，剩余 3 项
- 牵动条目：tp-F03.json TP-013
- 改动行号：tp-F03.json:15
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TP-F03-R1-05 TP-012/013 排序
- 问题编号：Q-TP-F03-R1-05
- 分级：一般
- 修复动作：TP-012、TP-013 前移至 TP-009 之后、异常项 TP-010/011 之前，编号不变
- 牵动条目：tp-F03.json TP-012、TP-013
- 改动行号：tp-F03.json:14-17
- 机验证据：machine_ok=true，failures=0，warnings=0

## TC-B01-R1

### Q-TC-F01-R1-01 TC-033 预期双分支不可判定
- 问题编号：Q-TC-F01-R1-01
- 分级：重大
- 修复动作：预期收敛为「两次提交后需求 ID 全局唯一，无重复记录」，步骤 3 改为查表核对唯一性，判重分支交由 TC-031/032
- 牵动条目：tc-F01.json TC-033
- 改动行号：tc-F01.json:37
- 机验证据：machine_ok=true，failures=0，warnings=0，checks=258，tc_rows=178

### Q-TC-F02-R1-01 TC-043 中断场景被大小校验拦截
- 问题编号：Q-TC-F02-R1-01
- 分级：重大
- 修复动作：测试数据改为 45MB 合法 pdf 并于上传 50% 时断网，退出大小校验阶段进入 MinIO 传输链路
- 牵动条目：tc-F02.json TC-043
- 改动行号：tc-F02.json:47
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-02 TC-009 删除断言与 P404 冲突
- 问题编号：Q-TC-F02-R1-02
- 分级：重大
- 修复动作：移出删除可用性断言（删除场景由 TP-011 的 TC-033/035/036 覆盖），用例收敛为派发与修改按钮状态；锚点改 P626、P306
- 牵动条目：tc-F02.json TC-009
- 改动行号：tc-F02.json:13
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F01-R1-02 TC-055 数据字数与声明不符
- 问题编号：Q-TC-F01-R1-02
- 分级：一般
- 修复动作：24 字示例补足为「客户管理需求测试验证场景边界用例一号补充说明文档」，脚本核验 24 字
- 牵动条目：tc-F01.json TC-055
- 改动行号：tc-F01.json:53
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F01-R1-03 TC-044/045 依据类型错标
- 问题编号：Q-TC-F01-R1-03
- 分级：一般
- 修复动作：依据类型由澄清依据(C-07) 改为原文依据，锚点 P161/P624 保留
- 牵动条目：tc-F01.json TC-044、TC-045
- 改动行号：tc-F01.json:46、58
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F01-R1-04 TC-105 空列表派发张力
- 问题编号：Q-TC-F01-R1-04
- 分级：一般
- 修复动作：预期补「空领域列表视为已完成业务领域分类，关联记录 0 条」，依据类型维持 C-08
- 牵动条目：tc-F01.json TC-105
- 改动行号：tc-F01.json:109
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F01-R1-05 TP-002/TP-011 段内交错
- 问题编号：Q-TC-F01-R1-05
- 分级：一般
- 修复动作：段内重排为正向（含边界）在前、反向在后，编号与 TP 归属不动
- 牵动条目：tc-F01.json TP-002、TP-011 段
- 改动行号：tc-F01.json:46-64、65-76
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-03 TC-031 前置与数据不一致
- 问题编号：Q-TC-F02-R1-03
- 分级：一般
- 修复动作：前置改为「其下唯一任务为待拆解」，与数据 T1=待拆解及步骤对齐
- 牵动条目：tc-F02.json TC-031
- 改动行号：tc-F02.json:35
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-04 TC-070 前置与步骤不一致
- 问题编号：Q-TC-F02-R1-04
- 分级：一般
- 修复动作：前置改为 MinIO 可用，数据改为首次上传 jpg、重传 pdf，与步骤一致
- 牵动条目：tc-F02.json TC-070
- 改动行号：tc-F02.json:74
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-05 TC-026 预期二选一
- 问题编号：Q-TC-F02-R1-05
- 分级：一般
- 修复动作：预期收敛为「再次派发被拒绝，状态仍为处理中，日志无第二条派发流转记录」
- 牵动条目：tc-F02.json TC-026
- 改动行号：tc-F02.json:30
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F02-R1-06 TP-002 段正向夹在反向间
- 问题编号：Q-TC-F02-R1-06
- 分级：一般
- 修复动作：TC-052 前移至段首，段序 TC-052/049/050/051/053/054/055
- 牵动条目：tc-F02.json TP-002 段
- 改动行号：tc-F02.json:53-59
- 机验证据：machine_ok=true，failures=0，warnings=0

## TC-B02-R1

### Q-TC-F03-R1-01 缺省 90 天口径未落实
- 问题编号：Q-TC-F03-R1-01
- 分级：重大
- 修复动作：TC-004/019/023/044 补创建时间数据并把预期限定在查询日 90 天缺省范围内，TC-023 去掉「全量」表述
- 牵动条目：tc-F03.json TC-004、TC-019、TC-023、TC-044
- 改动行号：tc-F03.json:8、23、27、47
- 机验证据：machine_ok=true，failures=0，warnings=0，checks=89，tc_rows=57

### Q-TC-F03-R1-02 TC-014 补造展示口径
- 问题编号：Q-TC-F03-R1-02
- 分级：一般
- 修复动作：删除「最近一条日志摘要」，改为「操作日志列有值，可查看操作记录，记录条数与删除前一致」，依据维持原文（P663/P651）
- 牵动条目：tc-F03.json TC-014
- 改动行号：tc-F03.json:18
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F03-R1-03 TC-047 数据不足
- 问题编号：Q-TC-F03-R1-03
- 分级：一般
- 修复动作：补 R1/R1b/R2 三条当日与次日时间数据，预期收窄为含 R1 与 R1b、不含 R2
- 牵动条目：tc-F03.json TC-047
- 改动行号：tc-F03.json:50
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F03-R1-04 TC-052 无支撑提示文案
- 问题编号：Q-TC-F03-R1-04
- 分级：一般
- 修复动作：删除死文案，改为「查询被拒绝，页面给出时间范围不合法类提示（文案以实际为准）」，仍标补充条目
- 牵动条目：tc-F03.json TC-052
- 改动行号：tc-F03.json:55
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F03-R1-05 TC-009 与 TC-005 重复断言
- 问题编号：Q-TC-F03-R1-05
- 分级：一般
- 修复动作：TC-009 删除「页面无存档触发按钮」，改为「创建后未执行存档操作即可查到 R3，存档由系统自动触发」
- 牵动条目：tc-F03.json TC-009、TC-005
- 改动行号：tc-F03.json:13
- 机验证据：machine_ok=true，failures=0，warnings=0

### Q-TC-F03-R1-06 TC-024 冗余分支
- 问题编号：Q-TC-F03-R1-06
- 分级：一般
- 修复动作：删除 TC-024（已被 TC-021/TC-022 覆盖），TP-005 保留 4 条，编号留空
- 牵动条目：tc-F03.json TC-024、TC-021、TC-022
- 改动行号：tc-F03.json 原 28 删除，后续行下移
- 机验证据：machine_ok=true，failures=0，warnings=0，tc_rows=57

### Q-TC-F03-R1-07 TC-013 方法错配
- 问题编号：Q-TC-F03-R1-07
- 分级：一般
- 修复动作：测试方法「边界值」改为「等价类」
- 牵动条目：tc-F03.json TC-013
- 改动行号：tc-F03.json:17
- 机验证据：machine_ok=true，failures=0，warnings=0
