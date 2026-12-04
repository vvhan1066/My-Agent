# My-Agent — 个人知识蒸馏系统总纲 v1.0

本文件是系统唯一权威入口，只保留定位、对象模型、原则、规则分发和执行优先级。
流程细节、字段清单、模板与异常分支下沉到最近的 Skill、reference 或 `01-domain/`。

---

## 一、系统定位

My-Agent 是一个面向个人长期使用的知识蒸馏系统。

```text
输入：网页、PDF、书籍、笔记、对话记录、已有知识
处理：登记来源 -> 完整阅读 -> 覆盖证明 -> 语义单元 -> 候选 -> 证据 -> 类型化写回
输出：可查询、可引用、可追溯的个人知识库，以及写作、报告、清单等产物
```

边界：

- 语义判断由 Agent 完成；脚本只做确定性索引、校验、dry-run 和已批准的机械写回。
- 系统不是自动爬虫，也不是通用聊天机器人。
- 系统不追求“自动长出知识”，而追求“每条知识都能回到来源和证据”。

### v1.0 完整能力

保留 COPYS 的 18 个 leaf Skill，按通用个人知识库重写语义：

| 分组 | Skill |
|---|---|
| `00-coordination` | `system-upgrade` |
| `01-intake` | `ingest` |
| `03-verification` | `verify` |
| `05-quality` | `audit-confidence`、`lint`、`reconcile` |
| `06-growth` | `build-hierarchy`、`enrich`、`evolve-hierarchy`、`synthesize` |
| `07-output` | `compose`、`query`、`retrospect` |
| `08-inspection` | `encoding-check`、`inspector`、`read-full`、`system-review` |
| `09-display` | `knowledge-graph` |

执行器只保留真正重复、可测试的确定性机械工作（约 8–10 个核心脚本），其余按真实需求增加，不照搬 41 个。

---

## 二、对象模型

### Layer 3 — 结构节点

完整五级主轴，中间层级按需启用：

```text
domain -> dimension -> theme -> topic -> KU
目录：04-knowledge/structure/
```

- `domain`：知识库的总问题域，一个库可以只有一个 domain。
- `dimension`：跨 theme 的分析维度，按需启用。
- `theme`：多个 topic 的稳定问题群，按需启用。
- `topic`：可研究、可回答的具体问题，是 KU 的默认组织单位。
- 最小实例可只用 `domain -> topic -> KU`；dimension / theme 只在知识规模确实需要时启用，不预设空层级。

### Layer 2a — 知识元

默认 16 类核心 + 2 类按需：

| 目录 | type | 角色 |
|---|---|---|
| `units/persons/` | `person` | 自然人行动者 |
| `units/families/` | `family` | 家族、支系、世系等亲属群体 |
| `units/institutions/` | `institution` | 组织、机构、公司、社群（不含国家等政治实体） |
| `units/polities/` | `polity` | 政治实体：国家、帝国、王国、城邦、殖民地 |
| `units/buildings/` | `building` | 单体建筑、建筑群、纪念碑等人工建成结构 |
| `units/places/` | `place` | 地理、城市、区域、遗址、自然地理、开放空间 |
| `units/works/` | `work` | 创作、设计、媒体、视觉对象 |
| `units/publications/` | `publication` | 已出版的书籍、论文、报告等书目文本 |
| `units/archives/` | `archive` | 未刊手稿、书信、档案卷宗、档案集合 |
| `units/terms/` | `term` | 术语、概念、理论、指标名称 |
| `units/procedures/` | `procedure` | 方法、流程、工艺、技能 |
| `units/events/` | `event` | 时点性发生项 |
| `units/projects/` | `project` | 有目标、周期和产出的行动 |
| `units/tools/` | `tool` | 软件、框架、平台、设备、仪器 |
| `units/datasets/` | `dataset` | 结构化数据、语料、数据库 |
| `units/models/` | `model` | 可计算或形式化的模型、算法 |
| `units/standards/` | `standard` | 规范、法规、协议、接口标准（按需） |
| `units/agents/` | `agent` | 自主软件行动者（按需） |

新对象优先用 `sub_type` 表达差异；确需新类型时先进入 taxonomy 候选，不直接扩正式类型。
类型判定、歧义裁决和专有字段见 `01-domain/taxonomy-registry.md`。

未归类对象不设 `other` 类型。逐类尝试 16 个核心 + 2 个按需类型后仍无法归入的对象，进入 `04-knowledge/other/` 积累池；该池不是 KU 类型、不计入类型覆盖、不参与知识查询；达到阈值（25 个同类项，或 23 个独立来源）触发一次类型涌现判断。契约见 `04-knowledge/other/README.md`。

### Layer 2b — 断言与证据

| 元素 | 存储 |
|---|---|
| `claim` | `04-knowledge/quality/claim-registry.yml` |
| `relation` | `04-knowledge/quality/relations.yml` |
| `evidence` | `04-knowledge/quality/evidence/` |
| `verification log` | `04-knowledge/quality/verification-log.md` |

判断边界：

- 能自然容纳多个 KU 的对象属于 structure node。
- `claim` 属于断言与证据层，不是 KU 类型。
- 不使用 `concepts/`、`ideas/`、`propositions/`、`arguments/`、`techniques/`、`cases/` 作为 KU 目录。

---

## 三、系统原则

1. **中文优先**。正式报告、审查结论、治理记录与交付总结默认使用中文；仅代码、路径、字段名和无可靠译名的术语保留英文。
2. **workflow-first**。中心是 Agent + Skill 契约 + 事件路由 + 状态诚实，不是脚本集合。
3. **来源只读**。`02-sources/` 只追加，不改写、不删除。
4. **摄入必须保留覆盖证明**。禁止用脚本替代语义阅读，禁止用固定行数切块冒充语义单元。
5. **enrich 以语义补写为核心**。外部链接只是导航锚点，不是完成标准。
6. **验证两阶段**。`collect -> evidence JSONL -> dry-run -> apply`；collect 只产证据，apply 才写状态。
7. **证据不足保留不确定**。不得把推测、单来源、模型知识包装成 `confirmed` 或 `externally_verified`。
8. **health、backlog、测试通过只是运行信号**，不是知识裁决本体。
9. **`AGENTS.md` 与 `README.md` 必须与磁盘事实同步**。未生成的状态不假装存在。
10. **最小改动、先读后写、显式验证**。改代码前先读目标文件；改完必须给出可复现的验证命令。
11. **单主线 Git**。默认只保留 `main`；不创建功能分支或额外 worktree。
12. **一个用户目标一个 work package**。checkpoint 留在包内，不建微批次。
13. **外部状态变更必须授权**。commit、push、删除、覆盖用户文件都需要当次明确授权；Skill 和历史惯例不能替代授权。
14. **按需披露**。活跃规则的最大阅读深度为 `AGENTS -> SKILL -> direct reference`，不允许 reference 再引出未登记的必读 reference。
15. **客户端薄适配**。`.agents/skills/` 是唯一语义权威根；`.claude/`、`.codex/` 只做发现链接和 Hook，不另存语义规则。

---

## 四、规则分发

| 规则主题 | 权威落点 |
|---|---|
| 事件路由与全局不变量 | `.agents/pipeline.md` |
| 摄入流程与覆盖证明 | `.agents/skills/01-intake/ingest/SKILL.md`（Step 2） |
| 验证与写回 | `.agents/skills/03-verification/verify/SKILL.md`（Step 2） |
| 查询边界 | `.agents/skills/07-output/query/SKILL.md`（Step 2） |
| 写作与输出 | `.agents/skills/07-output/compose/SKILL.md`（Step 2） |
| 回顾与复盘 | `.agents/skills/07-output/retrospect/SKILL.md`（2026-11-17） |
| 质量治理与置信度 | `.agents/skills/05-quality/{lint,audit-confidence,reconcile}/SKILL.md`（Step 2） |
| 知识成长与层级 | `.agents/skills/06-growth/{enrich,build-hierarchy,evolve-hierarchy,synthesize}/SKILL.md`（Step 2） |
| 检查与审查 | `.agents/skills/08-inspection/*/SKILL.md`（Step 2） |
| 知识图谱展示 | `.agents/skills/09-display/knowledge-graph/SKILL.md`（Step 2） |
| 知识图谱投影产物 | `scripts/build_knowledge_graph_data.py`（两段式）→ `05-outputs/graph/` |
| 系统规则升级 | `.agents/skills/00-coordination/system-upgrade/SKILL.md`（Step 2） |
| 类型体系 | `01-domain/taxonomy-registry.md` |
| KU 字段契约（含 evidence JSONL 结构） | `01-domain/knowledge-unit-field-contract.md` |
| 关系谓词词表 | `01-domain/rules/predicates.yml` |
| 层级与领域覆盖 | `01-domain/workflow-overrides.md` |
| 命名规则 | `01-domain/naming-conventions.md` |
| 状态诚实 | `.agents/guards/state-honesty.md` |
| 客户端硬门禁 | `scripts/agent_guard.py`；`.claude/settings.json`；`.codex/hooks.json`（**均未创建**，Step 5 已取消，转按需） |
| 运行状态 | `06-runtime/README.md` |
| 重建计划与设计取舍 | `docs/rebuild-plan.md` |

---

## 五、执行优先级

1. `AGENTS.md`
2. `01-domain/taxonomy-registry.md`
3. `01-domain/workflow-overrides.md`
4. `01-domain/naming-conventions.md`
5. `.agents/guards/`
6. `scripts/agent_guard.py` 的确定性阻断（**按需，未创建**；Step 5 已取消，接客户端时再做）
7. 对应 Skill 的 `SKILL.md`
8. 对应 Skill 的 `references/*.md`
9. `README.md` 与其他导航文档

---

## 六、目录索引

```text
AGENTS.md                 权威总纲
CLAUDE.md                 Claude Code 薄适配入口
README.md                 项目说明与快速开始
.agents/                  事件路由、guards、唯一 Skill 语义根
.claude/                  Claude Code 发现链接与 Hook
.codex/                   Codex Hook
01-domain/                类型、层级、命名、领域覆盖与跨类型受控词表（`rules/`）
02-sources/               只读来源（只追加）
03-processing/            摄入覆盖证明与语义中间产物
04-knowledge/             units、structure、quality、other（未归类池）
05-outputs/               查询、写作与导出产物
06-runtime/               状态、治理、work package 与评测
scripts/                  受控机械执行器
tests/                    回归测试
docs/                     重建计划与设计记录；references/ 为外部参照区（非来源、不摄入）
```

---

## 七、当前状态

- 版本：v1.0（2026-11-17，Step 4 收尾定稿）
- 阶段：Step 1–4 已完成，Step 4 于 2026-11-17 收尾（6 个必做脚本、54 个 unittest 用例全绿、复盘见 `06-runtime/governance/retrospect-2026-11-17.md`）；Step 5（客户端适配与 Hook）已取消，Step 6（复盘与 v1.0 定稿）已并入 Step 4 收尾完成；**2026-11-17 20:25 起暂停施工，不再开新任务**（暂停点见 `docs/step4-plan.md` §九）
- 来源与知识规模：以 `06-runtime/state/current-health.json` 为准（由 `scripts/write_health.py` 生成）
- 口径：计入「已登记来源」须同时满足 `_catalog.md` 登记行、`manifest.json` 存在、`full.md` 的 SHA-256 与 manifest 一致三条；同组多章节不构成独立佐证；知识数字是文件级计数，不代表已验证知识
- 未完成（均为按需 / 挂账，各有触发条件，见 `docs/step4-plan.md` §3.2 与 §七）：其余 7 个按需执行器（含 `agent_guard.py`）、`no_delta` 的机器验证、`associated_with` 谓词门禁、语义判读三件套；pytest 未安装（测试用标准库 `unittest`）
- Skill 正文：18/18 已建并结构校验（第一批 4 个、第二批 12 个、第三批 `system-upgrade` / `retrospect` 2 个，均 2026-11-17；第三批待用户复核）
- 2026-11-20 增量：新增 `scripts/build_knowledge_graph_data.py`（只读图谱投影 + 自包含页面，两段式，加 `--fix` 才写），测试 54 → 62 个用例全绿；产物 `05-outputs/graph/graph.json`、`graph.html`，当前 46 节点 / 8 条边 / 34 个无关系对象，无边可补（不推断关系）。

当前状态以本文件和 `docs/rebuild-plan.md` 为准；不声称健康分、验收或发布就绪。
