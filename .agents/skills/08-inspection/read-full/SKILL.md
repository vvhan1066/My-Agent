---
name: read-full
kind: leaf
triggers:
  - 阅读覆盖检查
  - 覆盖证明
  - 未读块
description: 校验某个来源是否被完整阅读——块覆盖、行覆盖、噪声排除、未读块为零；只判定覆盖，不判定理解质量。
---

# read-full — 阅读覆盖检查

## 一、定位

对 `03-processing/<doc-id>/source-map.jsonl` 做机械校验：每一行有归属，每个块有读取状态。

边界：

- 覆盖证明只证明“都读过”，不证明“读懂了”；
- 语义单元质量由 `ingest` 与人工复核负责；
- 覆盖不合格时不得声称该来源已处理。

## 二、输入

| 输入 | 用途 |
|---|---|
| `02-sources/<doc-id>/full.md` | 行数与哈希 |
| `03-processing/<doc-id>/source-map.jsonl` | 块、span、read_status |
| `03-processing/<doc-id>/manifest.json` | 声明的覆盖数字 |
| `03-processing/<doc-id>/semantic-units.jsonl` | 单元覆盖的块 |

## 三、步骤

### 1. 基础一致性

`full.md` 行数与 manifest 一致；`source-map` 的 `mapping_granularity` 已声明。

### 2. 逐块检查

1. 每条有 `span.start` / `span.end`，且 `1 <= start <= end <= 行数`；
2. `read_status` 全部为已读；
3. `block_type` 为 `layout_noise` 的块列出理由；
4. 内容块与噪声块合计覆盖全部行。

### 3. 覆盖断言

构造行号集合：每行必须属于恰好一个块，或列入噪声清单。

- 孤儿行：无块覆盖；
- 重叠行：两个块同时覆盖；
- 两者都必须为 0。

### 4. 语义单元抽查

每个内容块至少被一个语义单元引用（或明确标“不进入语义单元”）；单元 span 不越界。

### 5. 结论

给出：块数、内容行、噪声行、孤儿数、重叠数、未读块数；任一项不合格即 `blocking`。

## 四、输出

- 覆盖结论（可附在 `03-processing/<doc-id>/summary.md` 或 work package）
- 不合格项清单

## 五、阻断与失败

1. 哈希不符——先停，来源可能不是同一份；
2. 存在孤儿/重叠——阻断，要求修 `source-map`；
3. 未读块——阻断，不得标记 processed；
4. 用固定行数切块冒充语义单元——报告为流程违规。

## 六、验收

- 覆盖数字可复现；
- 噪声行有分类依据；
- 结论只描述覆盖，不评价语义。

## 七、引用

- `03-processing/README.md`（`mapping_granularity` 约定）
- `02-sources/<doc-id>/manifest.json`
- `AGENTS.md` 原则 4（覆盖证明）
