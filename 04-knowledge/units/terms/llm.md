---
id: ku-term-llm
title: LLM（大语言模型）
type: term
sub_type: concept
summary: 基于 Transformer 架构与海量语料预训练的高维概率推理与语义理解网络，在课件中被定位为科研基础设施的底层推理核心。
aliases:
- LLM
- 大语言模型
- 大模型
topic_memberships:
- topic: structure/topics/ai-assisted-design-research.md
  role: primary
source_refs:
- 02-sources/design-history-lec01/full.md#L176-L210
source_count: 1
semantic_unit_refs:
- su-04
verification_status: source_backed_only
verification_flags:
- needs_evidence
- external_not_found
created: 2026-11-17
updated: '2026-12-04'
missing_fields: []
field_notes:
  topic_status: 暂无已批准的 topic：cand-035（AI 辅助设计研究的基础设施与工具链）仍是 deferred 结构候选；未批准前不挂接，空值属合法状态
definition: 基于 Transformer 架构与海量语料预训练而成的高维概率推理与语义理解网络；它不是静态事实百科，而是通过概率预测重构逻辑的计算中枢。[S1,
  L198]
domain: 人工智能 / 设计研究基础设施
synonyms:
- 大语言模型
- 大模型
term_original: Large Language Model
scope_note: 本卡只记录课件给出的技术定义与系统定位；参数规模、训练语料、基准性能及具体版本均不在本来源范围内。
related_terms:
- ku-term-token
---

## 概述

LLM（大语言模型）在课件中被定义为基于 Transformer 架构与海量语料预训练的高维概率推理与语义理解网络，属于系统四层架构中的「底层核心推理引擎」。[S1, L176-L198] 它被比作整个系统的「大脑」，负责理解复杂研究任务。[S1, L200]

## 要点

- 技术本质是 Transformer 架构加海量语料预训练，产出的是高维概率推理与语义理解网络。[S1, L198]
- 它不是静态的事实百科，而是通过概率预测重构逻辑的计算中枢。[S1, L198]
- 课件把它比作高档餐厅里全能服务员的「大脑」，决定理解复杂研究任务的能力上限。[S1, L200]
- 史论视域下的用途是理解高度抽象的造物命题，并依据史学逻辑组织学术表达。[S1, L202]
- 与 Token 并列为「底层核心推理引擎」层仅有的两个概念。[S1, L176-L208]

## 关系

### 术语

- 与 Token 配合构成底层推理引擎：Token 是计量与计算单位，LLM 是推理主体（`rel-20261117-006`，`associated_with`）。[S1, L176-L208]

### 标准

- 通过 MCP 等接入标准连接外部工具与数据（`rel-20261117-008`，`associated_with`）。[S1, L242]

## 来源

- [S1] `02-sources/design-history-lec01/full.md#L176-L210` —— 《设计史论·第一讲》，课程讲义，MinerU OCR，doc-id `design-history-lec01`。

## 未解决项

- 课件未给模型参数规模、训练数据构成、基准评测与具体版本。
- 「大脑」「能力上限」属讲者的类比与评价，不是可核验的技术结论。
- 2026-11-17 做过一次外部核验（`verification-log.md` 外部核验记录）：外部公开摘要只支持「Transformer + 大规模预训练 + 按 token 概率生成」，不支持本卡关于课件的定位表述，结论 `partial`，未晋级；记 `external_not_found` 表示外部**未提及**这些说法（不是外部与之冲突）。
- 除上述一次 `partial` 核验外未做其他外部核验；状态维持 `source_backed_only`。
