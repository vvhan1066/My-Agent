# My-Agent 重建计划（完整版）

> 目标：以 COPYS 的完整工作流为蓝本，构建一套属于用户自己的、面向**通用个人知识库**的完整版知识蒸馏系统。
> 版本：v1.0（2026-11-17，Step 4 收尾定稿；Step 5 取消、Step 6 并入）
> 当前阶段：Step 1–4 已完成，系统进入 v1.0。**v1.0 指规则、Skill、脚本与测试齐备，不指发布就绪**：知识规模与语义正确性仍以 `06-runtime/state/current-health.json` 和实际审阅为准。

---

## 一、已确定的设计决策

| 决策 | 选择 | 理由 |
|---|---|---|
| 领域 | 通用个人知识库 | 不绑定信息图表史；16 类核心 + 2 类按需 KU 作为可替换默认值 |
| 规模 | 完整版 | 保留 COPYS 的完整流程语义、质量治理与知识图谱，不砍能力 |
| Skill | 18 个 leaf Skill 全量 | 覆盖生产、验证、质量、成长、输出、检查、展示、协调完整链路 |
| 脚本 | 按需（精选确定性执行器） | 不照搬 41 个脚本；只保留真正重复、可测试、需长期维护的机械工作 |
| 客户端 | Claude Code + Codex | `.agents/` 为唯一语义根，两个客户端只做薄适配 |
| 层级主轴 | `domain -> dimension -> theme -> topic -> KU` 完整五级 | 全能力支持；dimension / theme 按需启用，不预建 33 个 Theme |
| 语言 | 中文优先 | 报告、规则、状态默认中文；代码与字段保留英文 |

目录约定（2026-11-17 增列）：`docs/references/` 为外部参照区：仅作格式对照、校验压测与差异分析用，不是来源、不摄入。细节以 `docs/references/知识元分析/README.md` 为准。

---

## 二、与 COPYS 的差异

| 维度 | COPYS | My-Agent 完整版 |
|---|---|---|
| 领域 | 信息图表史 | 通用个人知识库 |
| Skill 数量 | 18 leaf | 18 leaf（全保留，语义按通用领域重写） |
| 层级 | 5 级 + 33 Theme 假设 | 5 级主轴全支持，不预建 Theme |
| 脚本 | 41 个 | 精选核心执行器，其余按需 |
| 客户端 | Hook 为 POSIX 写法 | Windows 优先适配 |
| 展示层 | 三书品牌 + D3 图谱 | 保留知识图谱能力，去掉源项目品牌 |
| 领域配置 | 信息图表史 taxonomy | 通用 taxonomy（16 核心 + 2 按需） |
| 数据实例 | 已有真实知识 | 空数据骨架，从零积累 |

---

## 三、步骤总览

```text
Step 1  权威规则层与目录骨架                 ✅ 已完成
Step 2  字段契约与样例                       ✅ 已封版（字段层 v1.1，26/26 PASS，2026-11-17）
Step 3  调试工作流                           ✅ 已关账（2026-11-17）
Step 4  脚本与测试                           ✅ 已完成（2026-11-17，6 个必做脚本 + 54 测试全绿）
Step 5  客户端适配与 Hook                    ❌ 已取消（2026-11-17）：不接线 agent_guard 就没有意义
Step 6  复盘与 v1.0 定稿                     ⤵ 已并入 Step 4 收尾（2026-11-17 完成：复盘见 06-runtime/governance/retrospect-2026-11-17.md）
```

每一步完成后先验证再进入下一步；不把“文件已创建”当成“流程已跑通”。

---

## 四、Step 1 已完成

### 文件

```text
AGENTS.md
CLAUDE.md
README.md
.gitignore
pyproject.toml
.agents/pipeline.md
.agents/guards/state-honesty.md
.agents/skills/README.md
01-domain/index.md
01-domain/taxonomy-registry.md
01-domain/workflow-overrides.md
01-domain/naming-conventions.md
01-domain/type-candidates.yml
04-knowledge/quality/claim-registry.yml
04-knowledge/quality/relations.yml
04-knowledge/quality/verification-log.md
04-knowledge/other/README.md
04-knowledge/other/ledger.jsonl
02-sources/_catalog.md
03-processing/README.md
05-outputs/README.md
06-runtime/README.md
docs/rebuild-plan.md
```

### 验收

- `AGENTS.md` 能独立说明系统定位、对象模型、原则、分发和优先级。
- 所有被引用的现有文件都存在；计划中的文件明确标注 Step。
- 空数据表使用明确格式，不声称已摄入或已验证。
- 目录骨架覆盖来源、处理、知识、输出、运行和测试。

---

## 五、Step 2 — 字段契约与样例（已封版）

### 目标

把知识元的字段、正文五节、值形式与类型专有字段固化为可执行契约，并用真实样例压测。

### 状态

**已封版（字段层 v1.1，校验 26/26 PASS，2026-11-17）**

- 契约：`01-domain/knowledge-unit-field-contract.md` v1.1。
- 样例：`01-domain/examples/geoffrey-hinton.md`（person，26/26 通过）。
- 反例：`01-domain/examples/person-counter-examples.md`（12 条）。
- 封版校验脚本：`scripts/validate_knowledge_unit.py`（Step 2 封版校验用；Step 4 再门禁化并配测试）。
- 未包含：18 个 Skill 正文未创建；Skill 语义在 Step 3 调试中按需补写。

### 封版范围

- 18 类 KU 的通用字段与类型专有字段（person / institution / work / term / 观念细化，其余骨架）。
- 正文五节、值形式规则、未知三选一。
- `观念` 作为 `term` 的 `sub_type`（concept / theory / principle），不新增类型。

### 验收

- `python scripts/validate_knowledge_unit.py 01-domain/examples/geoffrey-hinton.md` 26/26 PASS。
- 字段定义只出现一次，Skill 与文档不复制契约。

---

## 六、Step 3 — 调试工作流

### 状态

**已关账（2026-11-17）**。三条关账条件均满足：18/18 Skill 建完并通过复核；契约对照清单经裁决（映射表正式化、不迁移、1 项立项、5 项搁置）且立项方案已落地（0 字段变更）；跑通记录补齐「Step 3 总览」。详见 `06-runtime/automation/20261117-step3-workflow-debug/summary.md` 第八节。

### 目标

用一个真实来源走完整链路，暴露契约与流程问题，产出「跑通记录 + 卡点清单」。**不写“已完成”。**

### 来源

- 来源 1：`D:\MinerU_markdown_5第1章史前时代_2122601769166020608.md`（10113 字 / 63 段 / 6 节 / 6 图），登记为 `02-sources/prehistory-ch01/`。
- 来源 2：`设计史论-第一讲(1).pdf`（25 页课件），登记为 `02-sources/design-history-lec01/`（2026-11-17）。专门做观点型文本的边界测试：观点不得升格为 claim、不可建卡角色进 mention 池、工具或平台落 `tool` / `model` 还是 `other` 池。边界测试 2026-11-17 跑完并通过（5 项判据全 PASS），结果见 `06-runtime/automation/20261117-step3-workflow-debug/summary.md` 第五、六节。

### 链路

```text
登记来源 -> 完整阅读 -> source-map（6 节 / 63 段）
-> semantic-units -> 按 v1.1 建卡 -> 证据 -> 状态派生
-> query（≥3 次，含 1 次“来源不足”）
-> compose 短输出 + file-back 状态
```

### 产物

- `03-processing/prehistory-ch01/`：source-map、semantic-units、候选账本、缺陷记录（`defects.md`）、图版字段（`figures.md`）。
- `跑通记录`：每步输入、输出、卡点。
- `卡点清单`：契约没写清的回补契约；流程设计错的改流程。

### 卡点清单

> 编号口径（2026-11-17 用户核定）：本表为历史记录，不回改；**现行编号以跑通记录 §三 为准**（`06-runtime/automation/20261117-step3-workflow-debug/summary.md`）。本表的 K3 与跑通记录 K10 指同一卡点，**K3 已停止使用**。合计 10 个不同卡点：K1、K2、K4、K5、K6、K7、K8、K9、K10、K11（编号带空号，不前移）。

| # | 卡点 | 类型 | 处置 | 状态 |
|---|---|---|---|---|
| K1 | `naming-conventions.md` §三 未登记 `defects.md` / `figures.md` | 契约缺项 | 回补 naming-conventions | ✅ 已解决（2026-11-17，两文件及用途已正式登记） |
| K2 | 契约 §6.1 无公元前区间写法，图版年代无处可填 | 契约缺项 | 回补字段契约 | ✅ 已解决（2026-11-17，新增 §6.6 考古学年代；`figures.md` 的 3 个「待定」按原文证据回填） |
| ~~K3~~ | `06-runtime/README.md` 仍写「尚未生成健康快照；0 来源」 | 文档同步 | 改为引用 `current-health.json` | ✅ 已解决（2026-11-17，口径与 AGENTS §七 同款）；**编号已退役，现行编号为 K10** |
| K4 | `AGENTS.md` §七 原先手写数字 | 文档同步 | 改为引用 `current-health.json` | ✅ 已解决（2026-11-17，`scripts/write_health.py` 已生成快照） |
| K5 | `work` 字段表无图版专用字段（`plate_no`、`credit`） | 契约缺项 | 回补 §7.3 | ✅ 已解决（2026-11-17，含 credit 不构成学术证据、不得反推 collection 两条约束） |
| K6 | `relations.yml` 的 `predicate` 无受控词表 | 契约缺项 | 立 `01-domain/rules/predicates.yml` | ✅ 已解决（2026-11-17，初版 4 个已用谓词，COPYS 作映射底稿；02 轮改回 COPYS 词形 `instantiates` / `successor_of`；同日批准 `depends_on`，现 5 个） |
| K7 | `evidence` JSONL 字段结构未在契约中定义 | 契约缺项 | 回补契约 §十一 | ✅ 已解决（2026-11-17，9 字段定死，5 条历史记录已迁移） |
| K8 | 18 个 SKILL.md 未创建，query / compose 按语义手工执行 | 流程/Skill 缺口 | Step 4 前补 Skill 正文 | 已建 18/18 并结构校验（2026-11-17，三批共 18 个；第三批待用户复核） |
| K9 | `05-outputs/index/index.md` 无生成器 | 流程/脚本缺口 | 补生成器或取消索引 | 未解决（本轮输出元数据写在草稿头部） |
| K11 | 来源 2 的 10 条 evidence 已写回，`verification-log.md` 无对应日志行（apply 与记日志不原子） | 流程缺陷 | 回补 10 行；`verify` 加硬规则「写回与记日志是同一动作的两半」 | 已回补（2026-11-17）；根因待 Step 4 门禁化加日志完整性检查 |

### 验收

- 逐行覆盖无缺口；至少 1 个 KU、1 条 claim、1 条 evidence 可反查。
- query 能回答“来源是什么、验证到什么程度、哪里仍不确定”，含 1 次明确“来源不足”。
- compose 输出不把候选写成事实，登记 file-back 状态。
- 卡点清单有明确归属与处理结果（回补契约 / 改流程 / 遗留）。

---

## 七、Step 4 — 脚本与测试

### 状态

**已完成（2026-11-17）**。施工方案见 `docs/step4-plan.md`（已批准；脚本清单、门禁顺序、测试范围、明确不做，含 2026-11-17 计划变更记录）。施工顺序 M1 → M2 →（检查点）→ M3 → M4 → 收尾，全部走完：6 个必做脚本落地，`python -m unittest discover -s tests` 54 个用例全绿，`audit_repo` 13/13 无 `blocking`、本机 0 warning，复盘见 `06-runtime/governance/retrospect-2026-11-17.md`。另 7 个脚本按需待建，各有触发条件（见方案 §3.2）。

### 目标

只把 Step 3 验证过、真正重复且确定性的机械工作固化为脚本，并配测试与门禁。不照搬 41 个脚本。

### 计划脚本（核心，按需增减）

| 脚本 | 职责 | 风险 |
|---|---|---|
| `scripts/validate_knowledge_unit.py` | KU 契约校验（Step 2 已存，Step 4 门禁化并配测试；修两个盲点） | 只读 |
| `scripts/check_evidence_log.py` | 仓库级门禁：`applied` evidence 与 `verification-log.md` 行一一对应（K11 根因） | 只读 |
| `scripts/build_output_index.py` | 生成 `05-outputs/index/index.md`（K9） | 派生写回（`--fix`） |
| `scripts/agent_guard.py` | 双客户端 PreToolUse 硬门禁（已降为按需：Step 5 取消，将来接客户端时再做） | 只读判断 |
| `scripts/validate_processing.py` | compact-v4 指纹、scope、行跨度并集校验 | 只读 |
| `scripts/verify_apply_evidence.py` | evidence 预检、dry-run、原子写回 | 需确认 |
| `scripts/audit_repo.py` | 只读结构、字段、链接、状态审计 | 只读 |
| `scripts/write_health.py` | 生成健康快照 | 派生写回 |
| `scripts/skill_registry.py` | Skill 注册表派生快照 | 派生写回 |
| `scripts/build_runtime_index.py` | 生成运行批次索引 | 派生写回 |
| `scripts/build_knowledge_graph_data.py` | 生成图谱数据 | 派生写回 |
| `scripts/evidence_batch_runner.py` | evidence 批次机械编排 | 需确认 |
| `scripts/run_sync_closure.py` | 生成投影 closure / `--check-generated` | 需确认 |

### 明确不做

- 不做自动类型裁决、自动关系选择、自动层级挂载、通用语义 writer。
- 不复制其余脚本；真实需求出现时再写。

### 测试

```text
tests/test_validate_knowledge_unit.py
tests/test_check_evidence_log.py
tests/test_verify_apply_evidence.py
tests/test_audit_repo.py
tests/test_write_health.py
tests/test_derived_generators.py       （派生生成器冒烟，当前覆盖 build_output_index）
tests/test_validate_processing.py      （随按需脚本 validate_processing 落地）
```

测试用标准库 `unittest` 编写（本机未装 pytest，不为此引入安装动作）；`python -m unittest discover -s tests -v` 运行。

### 待办（2026-11-17 增列）

- 评估本地 / 离线 OCR 方案（MinerU 本地版或其他），敏感材料不再上传第三方服务。来源 2 曾用 mineru.net 云端 API 解析，外传记录见其 `citation.md`。
- 实现 mention 池跨来源聚合脚本（按 `object_key` 统计条数与去重 `doc-id` 数，产出复核清单，只读不回写）。
- `validate_knowledge_unit.py` 门禁化：**先确认契约是否变更**，变更在前、门禁化在后，不做两次（契约最终未动，故只做一次）。门禁化时一并修复两个校验盲点——①「要点每条带标记」在 0 条 bullet 时空真通过（`all([])`）；②「全文标记 ≥3」只认 `[S#, L#]`，属记法绑定，不识别其他引用写法。
- 门禁化同时加一条日志完整性检查（K11 根因）：每条例 `applied` 的 evidence 必须在 `verification-log.md` 有对应日志行，缺行即判失败。
- 外部核验记录（T7 + T24 前半）已于 2026-11-17 落地：只扩 `verification-log.md` 的「外部核验记录」节，未新增 frontmatter 字段；压测结论 `partial`、未晋级。落地记录见 `06-runtime/governance/2026-11-17-external-verification-draft.md` §八。

### 验收

- `python -m unittest discover -s tests -v` 全绿。
- 每个写回脚本都有 dry-run 和失败回滚测试。
- 空仓库也能生成健康快照，不引用不存在的文件。
- `no_delta` 有真实可达路径。**落实情况（2026-11-17）**：派生层已可达——`write_health.py` 的 `generated_at` 不参与差异判定，重算不写盘（`test_generated_at_alone_is_not_a_difference`）；候选层的 `no_delta` 状态目前没有自动化写回脚本，属 Skill 流程态，**未做机器验证**，不声称已覆盖。该项在 `docs/step4-plan.md` §七 挂账，触发条件＝候选层出现自动化写回时补测。

---

## 八、Step 5 — 客户端适配与 Hook（已取消，2026-11-17）

> **状态：已取消**。理由：不接线客户端，`agent_guard.py` 就没有落地场景。`AGENTS.md` 与 `CLAUDE.md` 的薄适配语义仍然有效（`.agents/skills/` 是唯一语义根，不复制 Skill 正文）；只是不再单独开一步做发现链接与 Hook。
> 恢复条件：真要接客户端时，把 `agent_guard.py`、`.claude/settings.json`、`.codex/hooks.json` 作为一次独立施工重开，按下文清单执行。

### Claude Code

- `.claude/skills/<name>` 使用目录链接（Windows 可用 junction）指向 `.agents/skills/...`。
- `.claude/settings.json` 的 Hook 使用目标机器可执行的解释器，例如：

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash|Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python \"${CLAUDE_PROJECT_DIR}/scripts/agent_guard.py\"",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

### Codex

- `.codex/hooks.json` 不使用 `/usr/bin/python3`，改为目标机器可执行的 `python`。
- 不依赖 `$(git rev-parse --show-toplevel)` 的 POSIX 子 shell；路径由 Hook 环境变量或相对路径提供。

### 验证

- 只读事件能正常放行。
- 模拟 `git reset`、`git rm`、`rm -rf`、写 `02-sources/` 的事件被拒绝。
- 在客户端实际确认 Hook 已加载并被信任；只在配置文件中存在不算生效。

---

## 九、Step 6 — 复盘与 v1.0 定稿（已并入 Step 4 收尾，2026-11-17）

> **状态：已并入 Step 4 收尾**，不单独开步。执行方式：复盘写一页进 `06-runtime/`，`docs/rebuild-plan.md` 版本标 v1.0。下文验收标准不变，作为收尾的一部分。

### 目标

复盘 Step 3 的跑通记录与卡点，裁剪无用能力，定稿 v1.0。

### 产物

- 复盘报告、遗留卡点、v1.0 验收清单。
- 未解决项明确 blocked 或 deferred；不把运行信号当作知识裁决。

### 验收

- 跑通记录与卡点清单闭环。
- 未解决项有明确归属，不静默丢弃。
- 只按实际证据声明能力，不声称发布就绪。

---

## 十、COPYS 已知问题与对应修复

| COPYS 问题 | My-Agent 处理 |
|---|---|
| `05-outputs/index/index.md` 无生成器，首次 closure 失败 | `build_output_gallery.py` 同时生成骨架，或先不引入 gallery |
| `current-health.json` 缺失但被文档当作事实入口 | Step 4 的 `write_health.py` 首次运行即生成；文档只引用生成后的文件 |
| `claim-registry.yml` 缺 `# total: 0`，checker 必然报错 | 初始化即写入 `# total: 0` 与 `claims: []` |
| `knowledge-graph-2d-manifest.json` 被要求但未提供 | 引入图谱时同时生成 manifest |
| `no_delta` 因 version/日期自增而不可达 | Step 4 单独测试“无实质变化”路径，禁止无意义自增 |
| `agent_guard` 只拦截 Write/Edit，Bash 可绕过 `02-sources` | Step 4 增加 Bash 重定向/`sed -i`/`mv` 检测，并明确它不是沙箱 |
| `--check-generated` 不检测未跟踪文件 | 改用 `git status --porcelain` + 内容哈希 |
| `.claude/skills` 是文本占位，不是链接 | Step 5 用 junction / symlink 恢复，并验证客户端发现 |
| Codex Hook 依赖 POSIX `/usr/bin/python3` | Step 5 改为 Windows 可执行命令 |
| 页面仍展示源项目品牌和虚构统计 | 去掉源项目品牌；输出从真实知识生成 |
| 测试套件依赖源项目 Theme/Topic | 测试只用 My-Agent 自己的 fixtures |
| `01-domain/index.md` 写死本机绝对路径 | 不写死路径；命令由 README 提供 |
| Skill frontmatter 混入无关 `od:` 块 | 每个 SKILL.md 只保留 name/kind/triggers/description |
| 文档示例统计仍是源项目数字 | 所有示例明确标注“示例”，或从当前状态生成 |

---

## 十一、非目标（v1.0 前）

- 不做多用户、多租户、权限系统。
- 不做“无人值守长跑”；所有正式写回仍需 Agent 或用户确认。
- 不复制 COPYS 的 41 个脚本；只保留核心执行器。
- 不预建源项目的 33 个 Theme 与领域专属 taxonomy。
- 不继承源项目品牌、虚构统计与历史验收状态。

---

## 十二、每一步的完成标准

1. 新文件存在且被 `AGENTS.md` 或上一级文档引用。
2. 没有指向不存在文件的活跃引用。
3. 新增执行器有最小测试和 dry-run。
4. 状态文件由脚本生成，不手写伪造。
5. 完成后更新本文件的步骤状态。
