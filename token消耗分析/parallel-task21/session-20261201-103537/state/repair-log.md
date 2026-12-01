# 修复日志

## 材料R1

### Q-M-R1-01 F02 详情页状态区与时间线区前端规格未收录
- 问题编号：Q-M-R1-01
- 分级：重大
- 修复动作：F02 新增「前端详细设计 4.2 详情页状态区与时间线」条目，锚 107/108，概要补三回写字段空态占位与时间线六类节点呈现规则，锚点已验真
- 牵动条目：resources-index.md F02 详情页状态区与时间线
- 改动行号：resources-index.md:157-159
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`（276 锚点全通过）

### Q-M-R1-02 F01 附件格式与有效值断言无锚点
- 问题编号：Q-M-R1-02
- 分级：重大
- 修复动作：「附件校验与数量边界」补 L64/L67/L68/L69；「必填字段与有效值」补 L211/L213，锚点已验真
- 牵动条目：resources-index.md F01 附件校验与数量边界、必填字段与有效值
- 改动行号：resources-index.md:65-67、69-71
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-M-R1-03 F02 高级搜索条件锚点不足
- 问题编号：Q-M-R1-03
- 分级：重大
- 修复动作：「高级搜索条件与操作符」由 5 锚点扩至 31 锚点，按条件维度逐项补齐 L119、L121-L150，概要补空值、多选组合与五种操作符，锚点已验真
- 牵动条目：resources-index.md F02 高级搜索条件与操作符
- 改动行号：resources-index.md:181-183
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-M-R1-04 F01 PRD6 业务流程漏收 P571
- 问题编号：Q-M-R1-04
- 分级：一般
- 修复动作：F01 PRD6 业务流程补 P571 锚点，已验真
- 牵动条目：resources-index.md F01 PRD6 业务流程
- 改动行号：resources-index.md:29-31
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-M-R1-05 F03 漏收 P647、P648
- 问题编号：Q-M-R1-05
- 分级：一般
- 修复动作：F03 PRD6 业务流程补 P647、P648 锚点，已验真
- 牵动条目：resources-index.md F03 PRD6 业务流程
- 改动行号：resources-index.md:221-223
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-M-R1-06 F03 漏收前端 111-112
- 问题编号：Q-M-R1-06
- 分级：一般
- 修复动作：F03 前端 4.2 操作区补 111、112 行锚点（拒绝后果文案、成功提示文案），已验真
- 牵动条目：resources-index.md F03 前端 4.2 操作区
- 改动行号：resources-index.md:261-263
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-M-R1-07 F01 条目冗余且缺 6.2
- 问题编号：Q-M-R1-07
- 分级：一般
- 修复动作：新增 F01「前端详细设计 6.2 枚举字典新增字段取值」；F01 6.1 改为新增表单相关字段锚点，移除回写类 196 锚点并在概要注明归 F02/F03，锚点已验真
- 牵动条目：resources-index.md F01 6.2 枚举字典、F01 6.1
- 改动行号：resources-index.md:61-63、57-59
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-M-R1-08 缺 3.1 目标条目
- 问题编号：Q-M-R1-08
- 分级：一般
- 修复动作：F02 新增「PRD 3.1 承接目标 GOAL-03」（P67），F03 新增「PRD 3.1 承接目标 GOAL-02」（P63），已验真
- 牵动条目：resources-index.md F02 PRD 3.1 承接目标、F03 PRD 3.1 承接目标
- 改动行号：resources-index.md:93-95、205-207
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-M-R1-09 FUNC-01 未锚事实
- 问题编号：Q-M-R1-09
- 分级：一般
- 修复动作：F01 FUNC-01 补 P275、P276、P279、P282（模块、使用角色、涉及端、待澄清事项），已验真
- 牵动条目：resources-index.md F01 FUNC-01
- 改动行号：resources-index.md:25-27
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

## TP-B02-R1

### Q-TP-F03-R1-01 推送数据包内容无对应 TP
- 问题编号：Q-TP-F03-R1-01
- 分级：重大
- 修复动作：新增 TP-016「验证推送数据包字段完整性」，功能级/数据校验/数据正确性，展开重点含风险唯一标识存在、核心业务字段齐全、回执记录可查，锚点 P650、P661、P691 已验真
- 牵动条目：tp-F03.json TP-016
- 改动行号：tp-F03.json:20
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`（tp_rows=17，checks=30）

### Q-TP-F03-R1-02 C-10 审核界面只读未落实
- 问题编号：Q-TP-F03-R1-02
- 分级：重大
- 修复动作：新增 TP-017「验证审核界面主数据只读」，功能级/元素交互，展开重点含风险内容不可编辑、级别不可编辑、审核仅落审核结论，澄清依据 C-10，锚点 P683、前端第 113 行已验真
- 牵动条目：tp-F03.json TP-017
- 改动行号：tp-F03.json:21
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F03-R1-03 二次确认弹窗取消分支无 TP
- 问题编号：Q-TP-F03-R1-03
- 分级：重大
- 修复动作：TP-014 测试点收敛为「验证审核二次确认弹窗」，用例展开重点增列「取消弹窗后状态不变」，原四类判定保留于展开重点，锚点已验真
- 牵动条目：tp-F03.json TP-014
- 改动行号：tp-F03.json:18
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F03-R1-04 TP-002 与 TP-005 重叠
- 问题编号：Q-TP-F03-R1-04
- 分级：一般
- 修复动作：TP-002 删除「流程终止反馈」，仅保留「拒绝操作执行、状态变更」，流程终止与不推送交由 TP-005 承载
- 牵动条目：tp-F03.json TP-002
- 改动行号：tp-F03.json:6
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F03-R1-05 TP-014 命名并列双结果
- 问题编号：Q-TP-F03-R1-05
- 分级：一般
- 修复动作：TP-014 命名收敛为单一验证对象「验证审核二次确认弹窗」
- 牵动条目：tp-F03.json TP-014
- 改动行号：tp-F03.json:18
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F03-R1-06 TP-010 按钮不可用口径不一致
- 问题编号：Q-TP-F03-R1-06
- 分级：一般
- 修复动作：TP-010 改为「取消审核权限后按钮不渲染」，对齐前端第 246 行与 P693「看不到」口径
- 牵动条目：tp-F03.json TP-010
- 改动行号：tp-F03.json:14
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

## TP-B01-R1

### Q-TP-F01-R1-01 TP-002 成功反馈提示无锚点且未落地 C-18
- 问题编号：Q-TP-F01-R1-01
- 分级：重大
- 修复动作：TP-002 展开重点改为「成功提示明确文案 / 提供跳转列表入口」，备注补 P597 锚点，已验真
- 牵动条目：tp-F01.json TP-002
- 改动行号：tp-F01.json:6
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`（tp_rows=40，checks=88）

### Q-TP-F01-R1-02 TP-003 跨功能链路却标功能级
- 问题编号：Q-TP-F01-R1-02
- 分级：重大
- 修复动作：TP-003 类型由功能级改为场景级
- 牵动条目：tp-F01.json TP-003
- 改动行号：tp-F01.json:7
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F01-R1-03 TP-015 锚点与 C-01 结论相反
- 问题编号：Q-TP-F01-R1-03
- 分级：重大
- 修复动作：TP-015 删除与 C-01 相反的 L218 锚点，改锚 P160、P576，已验真
- 牵动条目：tp-F01.json TP-015
- 改动行号：tp-F01.json:19
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F01-R1-04 TP-014 处理人范围与 C-13 冲突
- 问题编号：Q-TP-F01-R1-04
- 分级：重大
- 修复动作：TP-014 处理人取值改为「项目测试管理人列表」，删除矛盾锚点 L286，改锚 P160、P576
- 牵动条目：tp-F01.json TP-014
- 改动行号：tp-F01.json:18
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F01-R1-05 TP-006 未落地 C-12 四位序号
- 问题编号：Q-TP-F01-R1-05
- 分级：重大
- 修复动作：TP-006 补「序号为 4 位补零递增」
- 牵动条目：tp-F01.json TP-006
- 改动行号：tp-F01.json:10
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F01-R1-06 命名泛化后缀
- 问题编号：Q-TP-F01-R1-06
- 分级：一般
- 修复动作：TP-002、TP-004、TP-005 命名去除泛化后缀
- 牵动条目：tp-F01.json TP-002、TP-004、TP-005
- 改动行号：tp-F01.json:6、8、9
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F01-R1-07 TP-001 入口按钮与弹窗形态缺锚点
- 问题编号：Q-TP-F01-R1-07
- 分级：一般
- 修复动作：TP-001 补 P595 入口锚点与 P578 入口收敛锚点，展开重点补「入口仅为模块内新增按钮」
- 牵动条目：tp-F01.json TP-001
- 改动行号：tp-F01.json:5
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F01-R1-08 C-02 三项非必填无断言
- 问题编号：Q-TP-F01-R1-08
- 分级：一般
- 修复动作：新增 TP-019「验证三项扩展字段非必填」，澄清依据 C-02
- 牵动条目：tp-F01.json TP-019
- 改动行号：tp-F01.json:23
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F02-R1-01 TP-004 与 TP-011 切 Tab 分页断言互斥
- 问题编号：Q-TP-F02-R1-01
- 分级：重大
- 修复动作：TP-011 删除「切 Tab 跨页参数保持」，改为「每页条数切换后保持」；TP-004 保留重置第 1 页口径
- 牵动条目：tp-F02.json TP-004、TP-011
- 改动行号：tp-F02.json:12、19
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F02-R1-02 TP-009 未明确默认排序
- 问题编号：Q-TP-F02-R1-02
- 分级：重大
- 修复动作：TP-009「恢复默认排序」明确为「恢复创建时间倒序」，依据改 C-15
- 牵动条目：tp-F02.json TP-009
- 改动行号：tp-F02.json:17
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F02-R1-03 级别/状态色板无 TP
- 问题编号：Q-TP-F02-R1-03
- 分级：重大
- 修复动作：新增 TP-020「级别三色与状态五色标签」，锚点 97/98/263 已验真
- 牵动条目：tp-F02.json TP-020
- 改动行号：tp-F02.json:9
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F02-R1-04 TP-016 跨功能却标功能级
- 问题编号：Q-TP-F02-R1-04
- 分级：重大
- 修复动作：TP-016 类型改为场景级，移至段末
- 牵动条目：tp-F02.json TP-016
- 改动行号：tp-F02.json:25
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F02-R1-05 TP-010/TP-011 维度与小类错配
- 问题编号：Q-TP-F02-R1-05
- 分级：一般
- 修复动作：TP-010、TP-011 维度小类改为「基础功能/功能正确性」
- 牵动条目：tp-F02.json TP-010、TP-011
- 改动行号：tp-F02.json:18、19
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F02-R1-06 TP-018 边界规则过粗
- 问题编号：Q-TP-F02-R1-06
- 分级：一般
- 修复动作：TP-018 拆为「验证列表查询失败提示」；新增 TP-021「验证非法详情 id 处理」
- 牵动条目：tp-F02.json TP-018、TP-021
- 改动行号：tp-F02.json:23、24
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F02-R1-07 段内排序交错
- 问题编号：Q-TP-F02-R1-07
- 分级：一般
- 修复动作：tp-F02.json 重排为界面类（TP-001/012/013/017/020）前置、异常（TP-018/021）近段末、场景级（TP-016）收尾
- 牵动条目：tp-F02.json 全段
- 改动行号：tp-F02.json:5-25
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TP-F02-R1-08 返回列表保留筛选上下文无覆盖
- 问题编号：Q-TP-F02-R1-08
- 分级：一般
- 修复动作：TP-012 展开重点补「返回列表保留筛选上下文」，备注补 L117
- 牵动条目：tp-F02.json TP-012
- 改动行号：tp-F02.json:6
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

## TC-B01-R1

### Q-TC-F01-R1-01 TC-012 时间格式锚点不含格式
- 问题编号：Q-TC-F01-R1-01
- 分级：一般
- 修复动作：TC-012 备注补 `前端详细设计文档.md:190` 「创建时间（yyyy-MM-dd HH:mm:ss）」锚点，与既有 P573 以 `;;` 并列，已验真
- 牵动条目：tc-F01.json TC-012
- 改动行号：tc-F01.json:16
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`（tc_rows=185，checks=276）

### Q-TC-F01-R1-02 TC-018/TC-019 断言接近
- 问题编号：Q-TC-F01-R1-02
- 分级：一般
- 修复动作：TC-018 差异化为「条数」断言（共 3 条未合并）；TC-019 差异化为「编号一一对应」断言，测试数据改用 F01205_RM0001/0002/0003
- 牵动条目：tc-F01.json TC-018、TC-019
- 改动行号：tc-F01.json:22、23
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TC-F01-R1-03 TC-061 锚点未支撑范围断言
- 问题编号：Q-TC-F01-R1-03
- 分级：一般
- 修复动作：TC-061 备注改锚 P159#4.1（测试管理人身份）与 P160#4.1（处理人/审核人输入项），替换仅述必填的 P576
- 牵动条目：tc-F01.json TC-061
- 改动行号：tc-F01.json:65
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TC-F01-R1-04 TP-012 段内反向用例夹在边界组
- 问题编号：Q-TC-F01-R1-04
- 分级：一般
- 修复动作：TC-054 与 TC-055 换位，纯空格反向用例移至边界组之后，TP-012 段内聚合为正向→边界→反向
- 牵动条目：tc-F01.json TC-054、TC-055
- 改动行号：tc-F01.json:58、59
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TC-F02-R1-01 TC-004 表头列锚点引搜索条件行
- 问题编号：Q-TC-F02-R1-01
- 分级：重大
- 修复动作：TC-004 锚点由 67 改为 82「列表表格列依次清单」，覆盖表头列断言，已验真
- 牵动条目：tc-F02.json TC-004
- 改动行号：tc-F02.json:8
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TC-F02-R1-02 TC-034 全部视图断言引「我创建的」口径
- 问题编号：Q-TC-F02-R1-02
- 分级：重大
- 修复动作：TC-034 锚点由 P233（我创建的）改为 P230「按用户可见权限展示可访问风险」，与全部视图断言一致
- 牵动条目：tc-F02.json TC-034
- 改动行号：tc-F02.json:38
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TC-F02-R1-03 TC-029 可见范围断言与 C-17 冲突
- 问题编号：Q-TC-F02-R1-03
- 分级：重大
- 修复动作：TC-029 锚点由 57（冲突原文）改为 P613 BR-LIST-01「按用户可见权限过滤，不可越权看到无权限风险」+ P230，与 C-17 口径一致
- 牵动条目：tc-F02.json TC-029
- 改动行号：tc-F02.json:33
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TC-F02-R1-04 TC-044 与 TC-078 近似重复
- 问题编号：Q-TC-F02-R1-04
- 分级：重大
- 修复动作：两例差异化断言：TC-044 改「Tab=我创建的、空内容返回 5 条未过滤为 0」；TC-078 改「空内容+分类=技术风险返回 9 条且无长度提示」；删除无原文支撑的「空关键词返回全部 30 条」断言，依据类型改「补充条目」，条数守恒 104 不变
- 牵动条目：tc-F02.json TC-044、TC-078
- 改动行号：tc-F02.json:48、82
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TC-F02-R1-05 TC-003/005/006 锚点偏移
- 问题编号：Q-TC-F02-R1-05
- 分级：一般
- 修复动作：TC-003 锚点 67→80；TC-005 锚点 31→83；TC-006 锚点 30→82，均逐字命中
- 牵动条目：tc-F02.json TC-003、TC-005、TC-006
- 改动行号：tc-F02.json:7、9、10
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TC-F02-R1-06 TC-010/TC-011 详情锚点段落偏移
- 问题编号：Q-TC-F02-R1-06
- 分级：一般
- 修复动作：TC-010 锚点 106→105；TC-011 锚点 106→107 状态与处理进展四字段
- 牵动条目：tc-F02.json TC-010、TC-011
- 改动行号：tc-F02.json:14、15
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

## TC-B02-R1

### Q-TC-F03-R1-01 C-12 风险编号格式未落地
- 问题编号：Q-TC-F03-R1-01
- 分级：重大
- 修复动作：全部用例前置条件、测试数据与接口参数风险编号统一为「项目编号_RM+4 位递增序号」，`RSK-2026-0001`～`0007` → `F01205_RM0001`～`0007`，TC-034 跨项目编号 → `F01206_RM0001`，共替换 100 处，逐风险唯一递增
- 牵动条目：tc-F03.json 全量（重点 TC-032、TC-034）
- 改动行号：tc-F03.json:5-58
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`（tc_rows=54，checks=106）

### Q-TC-F03-R1-02 C-09 状态命名未落地
- 问题编号：Q-TC-F03-R1-02
- 分级：重大
- 修复动作：前置条件、测试数据、预期结果与用例名称按 6.2 字典改写为 `已审核·待同步`、`已关闭·审核拒绝`、`已关闭·处理完成`；备注锚点摘抄保持原文不动
- 牵动条目：tc-F03.json 第 5-29、41、44 行等
- 改动行号：tc-F03.json:5-29、41、44
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TC-F03-R1-03 TC-038 与 TC-029 判定近似重复
- 问题编号：Q-TC-F03-R1-03
- 分级：一般
- 修复动作：TC-038 改为「验证审核通过后操作区审核入口即时消失」差异判定点，步骤增观察前后态，预期「按钮消失；状态标签刷新为已审核·待同步」，备注补前端 155、112
- 牵动条目：tc-F03.json TC-038
- 改动行号：tc-F03.json:42
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`

### Q-TC-F03-R1-04 TC-040 与 TC-030 判定近似重复
- 问题编号：Q-TC-F03-R1-04
- 分级：一般
- 修复动作：TC-040 改为「验证切换模拟身份为非审核视角后审核入口消失」差异判定点，预期「切换前渲染通过/拒绝，切换后按钮消失且页面整体只读」，备注改挂前端 46、53、113、159
- 牵动条目：tc-F03.json TC-040
- 改动行号：tc-F03.json:44
- 机验证据：`machine_ok: true`，`failures: 0`，`warnings: 0`
