---
name: audit-confidence
kind: leaf
triggers:
  - 置信度审计
  - 验证状态检查
  - 证据强度评估
description: 审计 KU 与 claim 的验证状态是否被证据支撑，产出置信度报告与治理待办；只报告，不改状态。
---

# audit-confidence — 置信度审计

## 一、定位

检查“写在卡上的证据等级”与“实际证据”是否匹配。审计是读操作，不改 `verification_status`、不改 claim、不删证据。

边界：

- 状态梯子与 `disputed` 的语义以契约为准，本 Skill 不重新定义；
- 结论是“可疑/不匹配”，不是“知识为假”；
- 修复由 `verify` 执行，本 Skill 只出待办。

## 二、输入

| 输入 | 用途 |
|---|---|
| 审计范围 | 全库，或指定 type / doc-id / KU 列表 |
| `04-knowledge/units/**` | 卡片状态与 `missing_fields` |
| `04-knowledge/quality/claim-registry.yml` | claim 状态与证据 |
| `04-knowledge/quality/evidence/*.jsonl` | 证据条数与 `status` |
| `04-knowledge/quality/verification-log.md` | 状态变更是否留痕 |

## 三、步骤

### 1. 取样

明确范围与口径（按文件数还是按对象数），记录审计时点。

### 2. 逐项比对

对每个对象检查：

1. 状态是否高于证据能支撑的等级（如单来源写 `confirmed`）；
2. 引用的 evidence 是否存在、是否为 `applied`；
3. `quote` 能否回原文命中（抽检或全检，写明方法）；
4. `missing_fields` 是否与正文「未解决项」一致；
5. 状态变更是否在验证日志留痕；
6. claim 的 `evidence_refs` 是否覆盖其断言范围。

### 3. 分级

| 级别 | 含义 | 处置 |
|---|---|---|
| `mismatch` | 状态高于证据 | 治理待办，交 `verify` 降级或补证 |
| `unlogged` | 状态变更无日志 | 补日志 |
| `thin` | 证据存在但只支持部分要点 | 标注，不整卡降级 |
| `ok` | 一致 | 无 |

### 4. 汇总

按 type、按状态、按 doc-id 给分布；列出所有非 `ok` 项与建议动作。

## 四、输出

- `06-runtime/governance/confidence-report-<YYYY-MM-DD>.md`（或当前 work package 内的同名文件）
- 治理待办清单，每条含对象、问题、建议 Skill（`verify` / `lint`）

## 五、阻断与失败

1. 证据文件缺失或无法解析——停止审计并报告，不跳过；
2. 范围口径不清——先定义再跑；
3. 审计结论要求直接改状态——拒绝，交 `verify`。

## 六、验收

- 每个非 `ok` 项都能指到具体证据或缺失项；
- 报告不改动任何知识文件；
- 分布数字可复现。

## 七、引用

- `01-domain/knowledge-unit-field-contract.md` 第六、八、十一节
- `04-knowledge/quality/claim-registry.yml`、`evidence/`、`verification-log.md`
- `.agents/pipeline.md` 第二、五节
