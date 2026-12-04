---
id: ku-term-token
title: Token（词元）
type: term
sub_type: concept
summary: 大模型进行输入与输出计算的最基本信息碎片；文本被分词切片为 Token 后再做高维向量映射。
aliases:
- Token
- 词元
topic_memberships:
- topic: structure/topics/ai-assisted-design-research.md
  role: primary
source_refs:
- 02-sources/design-history-lec01/full.md#L204-L210
source_count: 1
semantic_unit_refs:
- su-04
verification_status: source_backed_only
verification_flags:
- needs_evidence
created: 2026-11-17
updated: '2026-12-04'
missing_fields: []
field_notes:
  topic_status: 暂无已批准的 topic：cand-035（AI 辅助设计研究的基础设施与工具链）仍是 deferred 结构候选；未批准前不挂接，空值属合法状态
definition: 大模型进行输入与输出计算的最基本信息碎片；模型不直接识读汉字或单词，而是把文本分词切片为 Token 进行高维向量映射。[S1, L206]
domain: 人工智能 / 大模型计量
synonyms:
- 词元
term_original: Token
scope_note: 仅指大模型输入输出的计量与计算单位；不指语言学意义上的词或字。
related_terms:
- ku-term-llm
---

## 概述

课件将Token（词元）介绍为大模型计算与计量的基本信息碎片。模型不直接识读文字，而是先把文本分词切片成 Token，再做高维向量映射。[S1, L206] 它和 LLM 一起构成课件所说的「底层核心推理引擎」。[S1, L176-L208]

## 要点

- 模型不直接识读汉字或单词，而是把文本分词切片为 Token 后进行高维向量映射。[S1, L206]
- 课件估算英文换算约为 1 Token ≈ 0.75 单词。[S1, L208]
- 课件称中文因分词算法（如 BPE），1 个汉字通常占用 1 至 2 个 Token。[S1, L208]
- 课件举例一本 20 万字专著折合约 30 万 Token。[S1, L210]
- 理解 Token 是精准把控 API 算力开销、网络吞吐限制与模型性能边界的前提。[S1, L210]

## 关系

### 术语

- 从属于 LLM 的输入输出计量：LLM 是推理主体，Token 是其计算单位（`rel-20261117-006`，`associated_with`）。[S1, L176-L208]

## 来源

- [S1] `02-sources/design-history-lec01/full.md#L204-L210` —— 《设计史论·第一讲》，课程讲义，MinerU OCR，doc-id `design-history-lec01`。

## 未解决项

- 换算系数为课件的近似表述，未注明所用分词器与模型版本；不同分词器结果会有差异。
- 「20 万字专著约 30 万 Token」是课件举例，未给计算口径。
