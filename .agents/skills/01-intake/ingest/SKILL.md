---
name: ingest
kind: leaf
triggers:
  - 新来源
  - 未处理来源包
  - 来源补登记
description: 把来源读完并留下覆盖证明、语义单元、提及记录与候选账本；只按已批准的 change-set 写回知识，不直接决定知识事实。
---

# ingest — 摄入

## 一、定位

生产循环的第一段：`source -> semantic processing -> candidate decision -> typed write-back`。本 Skill 负责前三段与第四段的“已批准部分”，不负责查询与写作。

边界：

- `02-sources/` 只追加，不改写、不删除。
- 脚本只做覆盖校验、索引与 dry-run；类型判断、语义单元边界、候选裁决由 Agent 做。
- 没有覆盖证明的阅读不算读完；没有候选记录的写回不允许发生。

## 二、输入与前置

| 输入 | 要求 |
|---|---|
| 来源原件 | 用户提供，或已在 `02-sources/` 登记 |
| 来源标识 | `doc-id` 一经分配不复用 |
| 已有知识 | 建卡前先查重，结果写入候选的 `knowledge_match` |

前置检查：

1. 目标 `doc-id` 未被占用；
2. 若来源来自第三方解析（OCR、转换服务），外传已在 `citation.md` 留痕，且事前已获用户同意；
3. 本次是否涉及结构变更（topic / theme / dimension）——涉及则不由本 Skill 直接写。

## 三、步骤

### 1. 登记来源（只追加）

在 `02-sources/<doc-id>/` 放入 `original.*`、`full.md`、`manifest.json`、`citation.md`，并在 `02-sources/_catalog.md` 增加登记行与明细。

- `full.md` 必须与解析输出逐字节一致；不得手工修订正文。
- `manifest.json` 记录原件与正文的 SHA-256、行数、资产清单与独立性分组。
- 计入“已登记来源”的三条件见 `AGENTS.md` 第七节口径，不在这里复述。

### 2. 完整阅读与覆盖证明

产出 `03-processing/<doc-id>/source-map.jsonl`：

- 每条登记为行区间 `{start, end}`，不写无坐标的语义块；
- 每条标 `read_status`、`block_type`、`continuity`、`defects`、`exclude_from_evidence`；
- 写 `mapping_granularity`：`line-block` 或 `slide-block`；降级必须写明版式原因；
- 覆盖率必须机械校验：每一行要么属于恰好一个块，要么列入版式噪声清单；孤儿 0、重叠 0。

同时产出 `defects.md`：缺陷编号、行号、约束、处置。缺陷不改正文，只约束引用。

### 3. 语义单元

产出 `03-processing/<doc-id>/semantic-units.jsonl`：单元 ID、覆盖块、行区间、标签、要点、证据上限、排除理由。

单元边界由语义判断决定，禁止用固定行数切块冒充。

### 4. 提及池

产出 `03-processing/<doc-id>/mentions.jsonl`，字段与建卡四问按 `01-domain/knowledge-unit-field-contract.md` 第十二节执行。

- 只收“被提到但不能建卡”的对象；`status` 固定 `no_delta`；
- `why_not_admitted` 必须落到 A1–A4 中的一问，写不出就说明还没判完，不得入库；
- 本文件 append-only，跨来源聚合只产复核清单，不产建卡许可。

### 5. 候选裁决

产出 `03-processing/<doc-id>/candidate-ledger.jsonl`：

- 字段与状态取值见 `.agents/pipeline.md` 第三节；
- 每个候选必须有 `decision.reason`；`deferred` 要写清缺什么，`rejected` 要写清拒在哪一问；
- 落 `04-knowledge/other/` 的对象必须先过 `04-knowledge/other/README.md` 的进入条件（含逐类排除记录）。

### 6. 写回

只在候选状态为 `applied` 且用户或 Agent 已批准 exact change-set 时写：

| 目标 | 路径 |
|---|---|
| KU | `04-knowledge/units/<type>/`，字段按契约第七节 |
| 关系 | `04-knowledge/quality/relations.yml`，谓词必须已在 `01-domain/rules/predicates.yml` 批准 |
| 证据 | `04-knowledge/quality/evidence/<doc-id>.jsonl`，结构按契约第十一节 |
| claim | `04-knowledge/quality/claim-registry.yml`，只收可核验断言 |

写回后更新 `03-processing/<doc-id>/manifest.json` 的计数与产物 SHA-256。

## 四、输出

- `02-sources/<doc-id>/` 全套登记物 + `_catalog.md` 行
- `03-processing/<doc-id>/`：`source-map.jsonl`、`defects.md`、`semantic-units.jsonl`、`mentions.jsonl`、`candidate-ledger.jsonl`、`manifest.json`、`summary.md`
- 仅限已批准范围内的 KU / claim / relation / evidence

## 五、阻断与失败

必须停止并报告，不得标记完成：

1. 来源未登记、`full.md` 哈希与 manifest 不符；
2. 覆盖校验出现孤儿行或重叠行；
3. 存在未读块；
4. 候选缺少 `decision.reason`；
5. 要写的谓词、类型、字段不在已批准范围内；
6. 语义判断只能靠猜测、来源未给。

## 六、验收

- 覆盖数字（块数、覆盖行、噪声行）可复现；
- 每个 applied 候选能反查 `origin_ref` 与证据；
- 无 `confirmed` / `externally_verified`；
- 状态写 `processed_pending_user_review`，不写“已完成”。

## 七、引用

- `AGENTS.md`（对象模型、原则、口径）
- `01-domain/knowledge-unit-field-contract.md`（KU 字段、evidence、mention）
- `01-domain/taxonomy-registry.md`（类型判定与专有字段）
- `01-domain/rules/predicates.yml`（关系谓词）
- `.agents/pipeline.md`（候选边界、写回入口、全局不变量）
- `02-sources/_catalog.md`（登记格式）
- `04-knowledge/other/README.md`（未归类池条件）
