# 领域配置总入口

本目录保存当前知识库的可替换配置。通用规则以 `AGENTS.md` 为权威；本目录只定义 My-Agent 这一实例的类型、层级、命名与覆盖规则。

目录分工：根目录放**规范正文**（字段契约、命名规范、taxonomy、层级覆盖等需要阅读解释的规则）；`rules/` 只放**机器可读受控表**（关系谓词等枚举型词表），不写解释性长文。

## 一、当前领域

- **领域名称**：通用个人知识库
- **核心对象**：用户长期积累的人物、家族、机构、政治实体、建筑、地点、作品、出版物、档案、术语、方法、事件、项目、工具、数据集与模型
- **当前层级版本**：v0.2
- **核心类型覆盖**：16/16；按需类型：2 类已预留（尚未有实例）；未归类池：0 条（不计入类型）
- **完整结构主轴**：`domain -> dimension -> theme -> topic -> KU`（dimension / theme 按需启用）

这一领域是通用起点，不是永久限制。新主题、新类型和新层级按本目录规则演化。

## 二、配置文件

| 文件 | 职责 |
|---|---|
| `taxonomy-registry.md` | 16 类核心 + 2 类按需知识元、结构节点、断言与证据层、类型晋升规则 |
| `knowledge-unit-field-contract.md` | KU frontmatter 字段、枚举、存储、正文五节、值形式规则与类型专有字段表 |
| `examples/` | `person` 可运行样例与反例清单（非真实 KU） |
| `workflow-overrides.md` | 当前领域的对象、候选、层级演化与状态诚实覆盖规则 |
| `naming-conventions.md` | 来源、KU、topic、claim、evidence 的命名与编码规则 |
| `type-candidates.yml` | 类型候选队列；候选经确认后才晋升为正式类型 |
| `rules/predicates.yml` | 关系谓词受控词表；`relations.yml` 的 `predicate` 取值唯一事实源 |

## 三、当前执行约束

1. 不直接新增正式类型。新类型先进入 `type-candidates.yml` 候选队列。
2. 不预建空 theme / dimension；能由 topic 承载的问题不升级为层级。
3. 能作为 `sub_type` 解决的问题，不晋升为新 `type`。
4. 类型或层级晋升必须写明 evidence、边界测试、迁移影响与未解决项。
5. 若通用 Skill 与本领域配置出现可复现冲突，按 `AGENTS.md` 的优先级解释，并记录到 `06-runtime/governance/`。

## 四、状态快照

当前来源与知识规模以 `06-runtime/state/current-health.json` 为准（由 `scripts/write_health.py` 生成）；本文件不手写数字。

- **当前知识规模**：以 `current-health.json` 为准
- **阶段**：Step 1–4 已完成（2026-11-17 收尾，版本 v1.0）；Step 5 已取消、Step 6 已并入 Step 4 收尾；**2026-11-17 20:25 起暂停施工，不再开新任务**（暂停点见 `docs/step4-plan.md` §九）

## 五、初始化记录

- 2026-11-11：建立通用个人知识库配置；从 COPYS 收敛为 3 级默认结构、16 类核心 + 2 类按需 KU 和 4 个核心 Skill；建立 `04-knowledge/other/` 未归类池。
- 2026-11-17：按完整版方向修订：恢复 18 个 leaf Skill、完整五级主轴与完整治理能力，脚本改为按需保留。
