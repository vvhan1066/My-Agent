---
id: ku-model-deepseek-r1
title: DeepSeek-R1
type: model
sub_type: reasoning_model
summary: 开源长思维链慢思考推理模型；课件将其列为低成本搭建本地学术中枢的算力首选，并称其中文社科语境理解深厚。
aliases:
- DeepSeek-R1
- DeepSeek V3
- R1
topic_memberships:
- topic: structure/topics/ai-assisted-design-research.md
  role: primary
source_refs:
- 02-sources/design-history-lec01/full.md#L366-L368
- 02-sources/design-history-lec01/full.md#L390
- 02-sources/design-history-lec01/full.md#L452
source_count: 1
semantic_unit_refs:
- su-11
- su-13
verification_status: source_backed_only
verification_flags:
- needs_evidence
created: 2026-11-17
updated: '2026-12-04'
missing_fields:
- training_data
field_notes:
  training_data: 课件未给训练数据构成、语料规模与截止时间
  topic_status: 暂无已批准的 topic：cand-035（AI 辅助设计研究的基础设施与工具链）仍是 deferred 结构候选；未批准前不挂接，空值属合法状态
model_type: 推理模型（长思维链慢思考）
architecture: 课件表述为「开源长思维链慢思考推理引擎」，R1 与 V3 并列提及，未区分二者架构差异。[S1, L452]
training_data: null
performance: 课件称其中文社科人文语境理解深厚、成本低、每万字仅需几分钱；均为讲者评述，无基准评测数据。[S1, L368-L452]
---

## 概述

DeepSeek-R1 是课件在工具链与模型图谱中反复提到的推理模型：被描述为开源长思维链慢思考推理引擎，中文社科人文语境理解深厚，成本低。[S1, L452] 它在四阶工具链中经 DeepSeek API 接入 Claude Code，作为主力调用模型。[S1, L368]

## 要点

- 课件描述 R1 / V3 为开源长思维链慢思考推理引擎。[S1, L452]
- 课件评述其中文社科人文语境理解深厚。[S1, L452]
- 因其低成本，被列为低成本搭建本地学术中枢的算力首选。[S1, L452]
- 在四阶工具链中经 DeepSeek API 接入，主力调用 DeepSeek-R1，课件称每万字仅需几分钱。[S1, L368]
- 与 OpenAI o 系列、Claude 同列为文本细读与深度推理引擎。[S1, L390]

## 关系

### 工具

- 作为 Claude Code 的后端模型接入，经 cc-switch 重定向调用（`rel-20261117-007`，`associated_with`）。[S1, L366-L368]

## 来源

- [S1] `02-sources/design-history-lec01/full.md#L366-L368`、`#L390`、`#L452` —— 《设计史论·第一讲》，课程讲义，MinerU OCR，doc-id `design-history-lec01`。

## 未解决项

- 参数规模、训练数据、上下文长度、基准分数均未给出，`training_data` 只能留 null。
- 「中文语境理解深厚」「算力首选」「每万字几分钱」都是讲者评价或价格印象，未给测试条件与计费口径。
- 课件把 R1 与 V3 并列写作「DeepSeek-R1 / V3」，两者是否为同一模型的不同版本，本来源未说明。
