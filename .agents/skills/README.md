# Skills

本目录是 My-Agent 的唯一语义 Skill 权威根。

v0.2 计划 18 个 leaf Skill（完整版），按功能分组：

| 分组 | Skill | 触发 | 主要产物 |
|---|---|---|---|
| `00-coordination` | `system-upgrade` | 系统规则升级 | 升级计划与验收 |
| `01-intake` | `ingest` | 新来源、摄入 | 覆盖证明、semantic units、candidate ledger |
| `03-verification` | `verify` | 验证、补证 | evidence JSONL、apply plan |
| `05-quality` | `audit-confidence` | 置信度审计 | 置信度报告 |
| `05-quality` | `lint` | 质量/规则检查 | 治理待办 |
| `05-quality` | `reconcile` | 冲突或重复裁决 | 冲突裁决与合并计划 |
| `06-growth` | `build-hierarchy` | 构建层级 | 层级计划 |
| `06-growth` | `enrich` | 知识补写与关联扩展 | 补写 payload、relation 候选 |
| `06-growth` | `evolve-hierarchy` | 层级演化 | 迁移影响与演化计划 |
| `06-growth` | `synthesize` | 跨对象综合 | 综合候选与草稿 |
| `07-output` | `compose` | 写作、报告、清单 | output bundle + metadata |
| `07-output` | `query` | 查询知识库 | 带证据边界的答案 |
| `07-output` | `retrospect` | 回顾与复盘 | 复盘结论、待办 |
| `08-inspection` | `encoding-check` | 编码/文本完整性检查 | 编码问题清单 |
| `08-inspection` | `inspector` | 配置与状态检查 | 检查结论 |
| `08-inspection` | `read-full` | 完整阅读覆盖检查 | 阅读覆盖结论 |
| `08-inspection` | `system-review` | 系统规则审查 | 审查结论 |
| `09-display` | `knowledge-graph` | 知识图谱展示 | 图谱数据与页面 |

约束：

- 每个 Skill 是一个目录，包含 `SKILL.md`；需要长篇契约时才使用 `references/`。
- 不建立聚合 router Skill；分类由 `.agents/pipeline.md` 负责。
- 活跃规则阅读深度最多为 `AGENTS -> SKILL -> direct reference`。
- 本 README 只是导航，不是可执行 Skill。
- 当前已创建 18 个（全部）：第一批 `ingest`、`verify`、`query`、`compose`；第二批 `audit-confidence`、`lint`、`reconcile`、`build-hierarchy`、`enrich`、`evolve-hierarchy`、`synthesize`、`encoding-check`、`inspector`、`read-full`、`system-review`、`knowledge-graph`；第三批 `system-upgrade`、`retrospect`（均 2026-11-17 建，第三批待用户复核）。
