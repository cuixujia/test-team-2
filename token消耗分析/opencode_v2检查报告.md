# `.opencode_v2` 配置检查报告

## 一、结论

`.opencode_v2` 的主流程骨架完整，角色分工、7 阶段流程、批次并发、QA 回路、R2 不重复机验等设计基本合理。但目前仍存在会影响实际运行的问题，尤其是以下三类：

1. **权限边界主要依赖提示词自律，没有真正落到权限和工具层。**
2. **`SKILLS_ROOT` 没有可靠注入来源，标准命令仍可能无法构造。**
3. **部分机验规则与脚本实现不一致，可能出现 `machine_ok=true` 但产物并不完整的情况。**

整体看，当前版本已经不是“流程缺失”，而是“关键边界仍依赖模型自觉”。建议优先整改权限、路径注入和确定性校验，再处理规则歧义与可维护性。

---

## 二、P0：优先处理

### 1. 权限实际是“黑名单”，不是“白名单”，`python3*` 可以绕过大部分限制

三个子 agent 都允许：

- `read/glob/grep: allow`
- `bash: "python3*": allow`

相关位置：

- [material-expert.md](../.opencode_v2/agent/material-expert.md#L4-L22)
- [test-expert.md](../.opencode_v2/agent/test-expert.md#L4-L24)
- [qa-expert.md](../.opencode_v2/agent/qa-expert.md#L4-L24)

这意味着模型虽然被提示词要求“禁止自建脚本、只能写指定目录、不能访问工作区外”，但它仍然可以执行：

```text
python3 -c "..."
python3 /任意路径/脚本.py
```

这可以直接读写文件、访问网络，绕过 `write/edit` 权限限制。V2 默认 `external_directory` 还是放行的，因此 `read/glob/grep: allow` 也能访问工作区外。

**影响：**

- “只写 `output/tp/`、只读 `project-docs`”等边界没有真正生效。
- 子 agent 没有被显式禁止 `question`、`webfetch`、`websearch` 等工具，可能绕过经理直接问用户或引入外部知识。
- 历史运行中已经出现工作区外扫描，当前权限设计仍可能复现。

**建议：**

- 改成显式白名单：默认 `* deny`，只允许 `skill/read/glob/grep` 的必要路径。
- 子 agent 显式 `deny question`，只允许经理问用户。
- 禁止宽泛的 `python3*`，只允许固定的 `verify_citation.py`、`docx_text.py`、`xlsx_text.py` 命令，或者封装成专用工具。
- 增加 `external_directory: deny/ask`。

---

### 2. `SKILLS_ROOT` 仍然没有可靠来源

经理的 `briefing.md` 骨架里已经删掉了 `SKILLS_ROOT`，但所有 skill 命令仍在用它：

- [quality-check/SKILL.md](../.opencode_v2/skills/quality-check/SKILL.md#L75-L95)
- [test-knowledge-canon/SKILL.md](../.opencode_v2/skills/test-knowledge-canon/SKILL.md#L8-L10)

而经理派发协议只要求传业务路径，不传 `SKILLS_ROOT`：

- [test-manager.md](../.opencode_v2/agent/test-manager.md#L48-L55)
- [test-manager.md](../.opencode_v2/agent/test-manager.md#L88-L102)

**影响：**

子 agent 加载 skill 后，仍然不知道应该把 `SKILLS_ROOT` 替换成什么绝对路径。之前经理通过扫描 home、cache、其他项目来找路径，当前配置只是把经理这边的显式要求删掉了，并没有真正解决路径来源问题。

**建议：**

- 由 Harness/插件注入 `SKILLS_ROOT`；
- 或者由 `skill` 工具直接返回资源绝对路径；
- 更彻底的是封装 `docx.read`、`quality.verify` 等工具，不让模型拼脚本路径。

---

### 3. 如果直接把 `.opencode_v2` 当运行目录，它不会被 OpenCode 自动加载

OpenCode 标准项目目录是 `.opencode/`，不是 `.opencode_v2/`。插件注释自己也写的是：

- [show_artifact/index.ts](../.opencode_v2/plugins/show_artifact/index.ts#L6-L8)

如果有部署脚本把 `.opencode_v2` 复制或改名为 `.opencode`，这项只是提醒；否则整套 agent、skill、plugin 都不会被加载。

---

## 三、P1：会导致执行错误或结果不可信

### 4. `TP-修复` 没有加载 `test-knowledge-canon`

任务表里：

- `TP-生成` 加载 `test-knowledge-canon`
- `TP-修复` 只加载 `test-point-workflow`、`quality-check`

见 [test-expert.md](../.opencode_v2/agent/test-expert.md#L37-L42)。

但后面的知识路由又明确要求 `TP-修复` 读取 `test-knowledge-canon` 的维度、颗粒度、生成流程等段落：

- [test-expert.md](../.opencode_v2/agent/test-expert.md#L76-L87)

**影响：** TP 修复涉及颗粒度、命名、维度覆盖时，修复方缺少规则来源，容易与 QA 使用不同判据。

**建议：** `TP-修复` 也加载 `test-knowledge-canon`，或者把修复所需规则完整迁移到 `test-point-workflow`。

---

### 5. 机验把“TP 完全没有 TC”只当 warning，但规则说这是确定性失败

脚本逻辑：

- `tc_count == 0`：只加 warning
- `0 < tc_count < 2`：才判 failure

见 [verify_citation.py](../.opencode_v2/skills/quality-check/scripts/verify_citation.py#L386-L405)。

但 skill 明确写机验负责“每 TP 至少 2 条 TC”：

- [quality-check/SKILL.md](../.opencode_v2/skills/quality-check/SKILL.md#L91-L104)

现有测试甚至固定了“两个 TP 零用例仍返回 exit 0”的行为：

- [test_verify_citation.py](../.opencode_v2/skills/quality-check/scripts/test_verify_citation.py#L286-L292)

**影响：** `machine_ok=true` 可能掩盖整个 TP 漏展开，语义 QA 一旦漏判，错误产物就会进入收敛。

**建议：** `tc_count == 0` 至少应为 failure；如果坚持 warning，则 skill 和测试必须同步改口。

---

### 6. `docx_text.py --all` 不是真正通读全文，长段落会被截断

`--all` 复用 `cmd_range`，而 `cmd_range` 会把超过 200 字的段落截断：

- [docx_text.py](../.opencode_v2/skills/quality-check/scripts/docx_text.py#L12-L13)
- [docx_text.py](../.opencode_v2/skills/quality-check/scripts/docx_text.py#L57-L72)
- [docx_text.py](../.opencode_v2/skills/quality-check/scripts/docx_text.py#L114-L119)

但 skill 把 `--all` 定义为“通读全文”，功能识别也依赖它：

- [quality-check/SKILL.md](../.opencode_v2/skills/quality-check/SKILL.md#L75-L87)

同样，`xlsx_text.py` 的单元格输出也有 60/80 字截断：

- [xlsx_text.py](../.opencode_v2/skills/quality-check/scripts/xlsx_text.py#L14-L15)
- [xlsx_text.py](../.opencode_v2/skills/quality-check/scripts/xlsx_text.py#L63-L68)

**影响：** 功能识别、索引构建可能漏掉长段落或长单元格后半部分的关键约束。

**建议：**

- `--all` 不截断；
- `--range/--rows` 增加 `--full` 或明确输出截断标记；
- `--toc` 的父标题区间目前只到下一个任意标题，不含子标题内容，也建议修正为父节覆盖完整子节。

---

### 7. `show_artifact` 没有工作区边界，可列举任意绝对路径

插件只检查 `isAbsolute` 和路径存在：

- [show_artifact/index.ts](../.opencode_v2/plugins/show_artifact/index.ts#L33-L59)

但经理规则要求“一切工具路径固定在工作空间根之下”：

- [test-manager.md](../.opencode_v2/agent/test-manager.md#L113-L117)

**影响：** 权限和提示词都没有阻止模型调用 `show_artifact` 列举 `C:\`、`/home/...` 等目录。虽然它不读取文件内容，但会暴露目录和文件名。

**建议：** 插件接收 `workspaceRoot`，解析 `realpath` 后强制校验目标必须位于工作区内。

---

### 8. 需求详情工具契约不一致

经理阶段 6 写的是“调用需求详情查询工具”，但没有写工具名和字段映射：

- [test-manager.md](../.opencode_v2/agent/test-manager.md#L159-L164)

仓库里的 MCP 工具实际是：

- 工具名：`get_requirement_detail`
- 入参：`requirementId`
- 返回中有 `title`，没有“需求分组名称”

见：

- [requirement.ts](../mcp/src/tools/requirement.ts#L9-L19)
- [requirement.ts](../mcp/src/tools/requirement.ts#L45-L67)

**影响：**

- 模型可能猜工具名；
- 可能把 `title` 映射到“需求名称”，但“需求分组名称”永远拿不到；
- 规则只允许失败重试一次，可能形成无意义重试或错误留空。

**建议：** 在经理配置中写死工具名、入参和字段映射；MCP 要么补充 `groupName`，要么明确该字段允许为空。

---

### 9. 机验没有校验文件名、`name` 字段和 headers 的完整契约

脚本只检查：

- `name` 是否匹配 `^[^-]+-TP$` 或 `^[^-]+-TC$`
- 必需 columns 是否存在

但没有检查：

- `tp-F01.json` 的 `name` 必须是 `F01-TP`
- 文件名本身必须是 `tp-{功能号}.json`
- headers 必须完全一致且顺序固定
- 不允许重复 header 或额外 header

见 [verify_citation.py](../.opencode_v2/skills/quality-check/scripts/verify_citation.py#L117-L133)。

但 workflow 要求的是固定顺序、逐字一致：

- [test-point-workflow/SKILL.md](../.opencode_v2/skills/test-point-workflow/SKILL.md#L49-L57)
- [test-case-workflow/SKILL.md](../.opencode_v2/skills/test-case-workflow/SKILL.md#L72-L78)

**影响：** `tp-F01.json` 可以出现 `"name": "F99-TP"`，或者 headers 重排后仍通过，破坏文件与功能号的对应关系。

**建议：** 机验增加文件名、`name`、headers 三方一致性校验。

---

## 四、P2：规则歧义和可维护性问题

### 10. `exit 2` 的处理过于粗暴

当前规则把所有 `exit 2` 都视为阻塞：

- [quality-check/SKILL.md](../.opencode_v2/skills/quality-check/SKILL.md#L106-L110)
- [qa-expert.md](../.opencode_v2/agent/qa-expert.md#L59-L65)

但 `exit 2` 同时包含命令拼错、路径不存在、文档解析失败、脚本致命错误。命令拼错本可修正一次，当前规则会直接终止任务。

**建议：** 区分“命令构造错误”和“产物/脚本致命错误”，只允许前者修正后重跑一次。

---

### 11. R2 规则默认 QA 一定在 R1 原会话中

QA 的 R2 流程明确写“不重复加载已加载 skill”：

- [qa-expert.md](../.opencode_v2/agent/qa-expert.md#L52-L57)

这依赖 R1/R2 同会话。经理虽然规定了会话复用，但也允许重建会话：

- [test-manager.md](../.opencode_v2/agent/test-manager.md#L70-L86)

一旦 R1 会话丢失并重建，R2 会陷入“不能加载 skill，但会话里没有 skill”的矛盾。

**建议：** 增加冷启动复检协议：若为 R2 新会话，则允许加载当前域 skill，但仍不跑机验。

---

### 12. 编号稳定性与物理排序仍有歧义

规则同时要求：

- 编号永久稳定、新增取最大号+1
- 同 TP 相邻
- 段内按正向/异常/边界排序

见：

- [test-point-workflow/SKILL.md](../.opencode_v2/skills/test-point-workflow/SKILL.md#L28-L31)
- [test-point-workflow/SKILL.md](../.opencode_v2/skills/test-point-workflow/SKILL.md#L61-L72)
- [test-case-workflow/SKILL.md](../.opencode_v2/skills/test-case-workflow/SKILL.md#L39-L43)

但没有明确写：“编号不要求物理行序单调，重排只改行序、不改编号。” 这容易诱导模型手工交换超长 JSON 行。

**建议：** 明确编号与排序独立；增加结构化 JSON 变换工具处理重排、删除、插入。

---

### 13. Skill 里仍混入 agent 执行流程，职责边界不够干净

例如：

- `quality-check` 包含命令执行次数、失败处理、R2 执行策略；
- `test-knowledge-canon` 写“测试专家按本表读取，经理不读”；
- `test-point-workflow` 写“取段范围由委派方给定”。

见：

- [quality-check/SKILL.md](../.opencode_v2/skills/quality-check/SKILL.md#L75-L110)
- [test-knowledge-canon/SKILL.md](../.opencode_v2/skills/test-knowledge-canon/SKILL.md#L8-L10)
- [test-point-workflow/SKILL.md](../.opencode_v2/skills/test-point-workflow/SKILL.md#L6-L8)

这与项目既有规范“agent 写执行动作，skill 只写规则、判据、格式和示例”不完全一致，也容易让经理、测试专家、QA 三方重复维护同一流程。

---

## 五、验证结果

- 直接在当前 Windows 环境运行单测：**失败**，30 个错误，主要是子进程 stdout 编码被按 UTF-8 解码，但 Python 默认输出 GBK。
- 设置 `PYTHONUTF8=1` 后：**43/43 通过**。
- 知识库行号已核对，未发现明显错位。
- V2 插件的 `Plugin.define + ctx.tool.transform + JSON Schema + { content }` 写法与 V2 插件 API 一致。

---

## 六、建议修复顺序

1. **先修权限白名单和 `python3*` 宽泛授权**
2. **解决 `SKILLS_ROOT` 的确定注入**
3. **修 `TP-修复` 缺少知识库加载**
4. **修“零 TC 只 warning”的机验逻辑**
5. **修 DOCX/XLSX 截断和 `show_artifact` 路径边界**
6. **再处理编号排序、R2 冷会话、`exit 2` 等规则歧义**

---

## 七、已确认合理的设计

以下机制建议保留：

- 7 阶段主流程和 4 个用户关口完整。
- 经理、资料专家、测试专家、质检专家职责基本清晰。
- 批次最多 2 个功能点、并发上限 3、按完成顺序回收任务的规则明确。
- TP 全批收敛后再进入 TC，阶段隔离清楚。
- R2 及以后 QA 不重复跑机验，只核对 repair-log 证据。
- 澄清问题与资料缺口分开登记，C 编号机制完整。
- `show_artifact` 插件的 V2 API 使用方式正确。
- 知识库 references 行号与当前文件基本一致。
