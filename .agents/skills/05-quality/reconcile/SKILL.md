---
name: reconcile
kind: leaf
triggers:
  - 冲突裁决
  - 重复对象
  - 关系矛盾
description: 裁决重复、冲突与不一致，产出 exact change-set；合并、拆分或降级都必须先获批，不自动改知识。
---

# reconcile — 冲突与重复裁决

## 一、定位

处理三类问题：同一对象多张卡、claim 之间冲突、关系或层级互相矛盾。裁决结果是计划，不是自动执行。

边界：

- 冲突不等于错误；先分清“来源不同”还是“同一来源内矛盾”；
- 不为了消除冲突而删证据；
- 合并涉及历史与引用，属高风险写回，必须人工批准 exact plan。

## 二、输入

| 输入 | 用途 |
|---|---|
| 冲突报告 | 来自 `lint`、`audit-confidence`、query 回流或用户 |
| 相关 KU / claim / relation | 冲突双方 |
| `04-knowledge/quality/evidence/*.jsonl` | 双方证据 |
| `02-sources/<doc-id>/full.md` | 回原文核对 |
| `03-processing/*/candidate-ledger.jsonl` | 历史裁决记录 |

## 三、步骤

### 1. 定性

| 类型 | 判据 | 典型处置 |
|---|---|---|
| 重复对象 | 同一实体两个 slug | 合并，保留一个 ID，另一个记别名与历史 |
| 事实冲突 | 同一字段两个值 | 比较来源等级与独立性，保留并标注分歧 |
| 断言冲突 | 两条 claim 互斥 | 分别保留，标 `disputed`，不选边 |
| 关系冲突 | 同一对对象谓词矛盾 | 回原文核对，删除无据一方或降级 |
| 层级错位 | 对象挂在错误 topic | 交 `evolve-hierarchy` |

### 2. 回原文

双方都要落到 `[S#, L#]`。只有卡片说法、没有原文的，按“无据”处理。

### 3. 写裁决计划

exact change-set 必须列出：改哪个文件、哪一行、改成什么、影响哪些 `source_refs` / `relations` / `topic_memberships`、历史记录如何保留。

### 4. 批准与执行

- 计划经用户批准后才写；
- 合并保留旧 ID 的历史记录，不复用 ID；
- 执行后在 `04-knowledge/quality/verification-log.md` 或 work package 记录裁决理由。

## 四、输出

- 裁决记录（冲突、证据、结论、批准状态）
- 获批后的 exact change-set 与执行结果
- 必要时新增候选（`candidate_type: ku / claim / relation / structure`）

## 五、阻断与失败

1. 双方都无原文依据——不裁决，标 `blocked`；
2. 需要删除用户既有文件——先获当次授权；
3. 冲突涉及结构变更——转 `evolve-hierarchy`；
4. 无法判断来源独立性——保留分歧，不强行统一。

## 六、验收

- 每个裁决能回到原文与候选记录；
- 没有未批准的合并或删除；
- 历史 ID 与理由可追溯。

## 七、引用

- `01-domain/knowledge-unit-field-contract.md`
- `04-knowledge/quality/`（claim、relation、evidence、verification log）
- `.agents/pipeline.md` 第三、四、五节
- `AGENTS.md` 原则 13（外部状态变更必须授权）
