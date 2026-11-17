# Workflow Router — 完整版 v0.2

> 本文件只定义跨 Skill 路由、状态边界和全局不变量。
> Skill 负责阶段内部流程，Agent 负责语义判断，脚本负责确定性重复工作。
> 这不是线性状态机，不要求每个任务依次经过全部阶段。

---

## 一、三条工作循环

```text
生产循环：source -> semantic processing -> candidate decision -> typed write-back -> knowledge
成长循环：knowledge / output / external signal -> discovery -> candidate -> typed write-back
治理循环：targeted check -> risk gate -> final closeout
```

治理循环是侧面控制，不是每个知识步骤都要进入的生产阶段。

---

## 二、事件路由

| 输入事件 | 主 Skill | 主要产物 | 下一路由 |
|---|---|---|---|
| 新来源或未处理来源包 | `ingest` | 覆盖证明、semantic units、candidate ledger | 验证、晋升或 defer |
| 已有 KU 需要验证或补证 | `verify` | evidence JSONL、apply plan | 类型化写回 |
| 查询知识库 | `query` | 带证据边界的答案 | 结束，或产生 file-back 候选 |
| 写作、报告、清单、展示请求 | `compose` | output bundle + metadata | file-back 候选或结束 |
| 质量审查与置信度审计 | `lint`、`audit-confidence` | 治理待办、置信度报告 | 修复或明确 blocked |
| 冲突或重复需要裁决 | `reconcile` | 冲突裁决与合并计划 | 类型化写回或 defer |
| 知识补写与关联扩展 | `enrich` | 补写 payload、relation 候选 | 类型化写回 |
| 层级构建与演化 | `build-hierarchy`、`evolve-hierarchy` | 层级计划、迁移影响 | 人工批准后写回 |
| 跨对象综合 | `synthesize` | 综合候选与草稿 | 输出或 file-back |
| 回顾与复盘 | `retrospect` | 复盘结论、待办 | 治理 |
| 编码与文本完整性检查 | `encoding-check` | 编码问题清单 | 修复 |
| 阅读覆盖与系统审查 | `read-full`、`inspector`、`system-review` | 检查结论 | 修复或 blocked |
| 知识图谱展示 | `knowledge-graph` | 图谱数据与页面 | 只读展示 |
| 系统规则升级 | `system-upgrade` | 升级计划与验收 | 人工批准 |

18 个 leaf Skill 按事件进入相关 Skill；不要求依次跑完固定阶段。

---

## 三、统一候选边界

来源内发现、库内发现、输出回流都先进入候选账本。候选状态：

```text
candidate
needs_evidence
ready_for_review
approved
applied
no_delta
deferred
rejected
blocked
```

候选不得直接等同于正式 KU、claim、relation 或层级变更。

每个候选必须记录：

- `candidate_id`
- `candidate_type`（ku / claim / relation / evidence / structure）
- `origin_type` / `origin_ref`
- `payload`
- `evidence_refs`
- `state`
- `decision`（status / reason / decided_by / decided_at）
- `knowledge_match`（novel / existing_target / potential_duplicate / potential_conflict / undetermined）
- `created_at` / `updated_at`

`undetermined` 不得直接写回。

---

## 四、类型化写回

| 目标状态 | 权威入口 |
|---|---|
| source 追加 | `ingest`，仅追加到 `02-sources/` |
| KU create / merge | `ingest` 的已批准 exact change-set |
| claim | `04-knowledge/quality/claim-registry.yml`，已批准 exact change-set |
| relation | `04-knowledge/quality/relations.yml`，已批准 exact change-set |
| verification 字段与正文验证状态 | `verify -> scripts/verify_apply_evidence.py` |
| topic / dimension / theme / hierarchy | `build-hierarchy` / `evolve-hierarchy` 生成 exact plan，人工批准后写回；不自动演化 |
| output | `05-outputs/`，不是知识权威源 |

不得建立“自动决定语义”的通用 writer。高频机械写回可以使用 map-driven 执行器，但决策必须先完成。

验证写回必须整批预检、原子提交知识与成功日志；失败或阻断不产生 completed 状态。

---

## 五、自动化与风险

```text
L0 机械检查/索引：允许全量自动化
L1 已批准的低风险现有对象写回：dry-run 后允许受控批量 apply
L2 语义审查：自动收集和整理，Agent 决策
L3 冲突、建模和结构变化：专项审查，不自动 apply
```

允许并发：网络 collect、只读扫描、互不依赖的审计。
必须串行：同一文件写回、正式 relation/hierarchy 变更、生成投影发布。

---

## 六、Work Package

一个用户目标原则上对应一个 work package。最小工件按需使用：

```text
manifest.json
candidate-ledger.jsonl
evidence.jsonl
apply-plan.jsonl
summary.md
runner-state.json   # 仅长任务或可恢复写回
```

中间步骤运行最近邻定向检查；生成投影和完整 closure 每个工作包最多执行一次。

---

## 七、全局不变量

1. `02-sources/` 只追加，不改写、不删除。
2. collect 只产出 evidence，不直接写知识事实。
3. 证据不足必须保留不确定状态。
4. 脚本不得裁决 KU 类型、claim、relation、topic 归属或知识成熟度。
5. output 不是知识权威源；新发现必须先回到候选账本。
6. health、backlog、Hook 和脚本结果只是运行信号。
7. Git 提交与推送不属于知识批次 runner 的职责，且必须有用户当次明确授权。
8. 用户级指令和自动记忆不属于项目权威状态；可变事实以当前 checkout 和实时检查为准。
9. 未登记为 Skill 的规则不能成为隐藏的必读步骤。

---

## 八、验收

- 路由目标 Skill 均存在且名称唯一。
- 活跃执行阅读深度最多为 `AGENTS -> SKILL -> direct reference`。
- 正式写回能反查 candidate、decision、evidence 和 apply 结果。
- `deferred` 候选仅在输入或证据变化后重新进入队列。
- 零候选输出使用 `reviewed_no_candidates`，不得标记为已写回。
- 空模板不声称已摄入、已验证或已发布。

---

## 九、版本

当前版本：v0.2（2026-11-17）。与 `AGENTS.md` 同步修订，完整版方向。
