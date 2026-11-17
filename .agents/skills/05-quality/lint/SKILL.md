---
name: lint
kind: leaf
triggers:
  - 规则检查
  - 质量检查
  - 一致性检查
description: 跑机械与规则层检查（字段、引用、词表、命名、计数），产出治理待办；不做语义裁决、不自动修复。
---

# lint — 规则检查

## 一、定位

确定性的规则检查：能用脚本判定的，全部交给脚本；判定不了的，列为人工待办。

边界：

- 不判断知识真假、不裁决类型、不改证据等级；
- 修复默认不自动执行；用户批准的机械修复才写入；
- 检查结果只是运行信号，不等于验收通过。

## 二、输入

仓库当前 checkout。检查对象：

- `01-domain/` 契约、taxonomy、词表、命名规范；
- `02-sources/` 登记与哈希；
- `03-processing/` 中间产物；
- `04-knowledge/` 卡片、关系、claim、证据、结构；
- `.agents/skills/` 与路由。

## 三、步骤

### 1. 结构与字段

1. 每张卡 13 必有键齐全，`type` 与目录一致；
2. `id = ku-<type>-<slug>`，与文件名一致且全局唯一；
3. 正文五节顺序正确，要点 ≥3 且带 `[S#, L#]`；
4. `missing_fields` 与 `field_notes` 一一对应。

入口：`scripts/validate_knowledge_unit.py`（只读校验）。

### 2. 引用完整性

1. `source_refs` 指向已登记来源且行号在文件范围内；
2. 文档中提到的路径真实存在；
3. `relations.yml` 的 subject / object 都是现有 KU；
4. 谓词在 `01-domain/rules/predicates.yml` 中已批准，且类型约束覆盖两端；
5. evidence ID 在 `relations.yml` / `claim-registry.yml` 中可解析。

### 3. 命名与目录

按 `01-domain/naming-conventions.md` 检查 slug、目录、编号；不允许同一 slug 出现在两个目录。

### 4. 计数与投影

1. `relations.yml` / `claim-registry.yml` 的 `# total` 与条目数一致；
2. `_catalog.md` 行与 `02-sources/` 目录一一对应；
3. `06-runtime/state/current-health.json` 可重算（运行 `scripts/write_health.py` 比对，不手改）。

### 5. 报告

按严重度分组：`blocking`（契约违反）/ `warning`（漂移、缺日志）/ `note`。每条给文件、行、规则、建议动作。

## 四、输出

- `06-runtime/governance/lint-report-<YYYY-MM-DD>.md`
- 治理待办清单（可进入 work package）

## 五、阻断与失败

1. 检查器自身报错——先修检查器，不用“通过”掩盖；
2. 规则本身有歧义——记为契约待办，不自行解释成新规则；
3. 需要语义判断才能定的项——列人工待办，不冒充机械结论。

## 六、验收

- 每条问题可复现（命令或文件行号）；
- 没有静默修复；
- 报告区分“违反契约”与“风格建议”。

## 七、引用

- `01-domain/knowledge-unit-field-contract.md`
- `01-domain/taxonomy-registry.md`
- `01-domain/naming-conventions.md`
- `01-domain/rules/predicates.yml`
- `scripts/validate_knowledge_unit.py`、`scripts/write_health.py`
- `.agents/pipeline.md` 第八节
