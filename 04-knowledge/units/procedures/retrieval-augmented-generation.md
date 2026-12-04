---
id: ku-procedure-retrieval-augmented-generation
title: RAG（检索增强生成）
type: procedure
sub_type: research_method
summary: 先检索本地文献库或向量索引中的一手文献切片，再让模型基于原文作答的方法流程，用于抑制虚构引文。
aliases:
- RAG
- 检索增强生成
- Retrieval-Augmented Generation
topic_memberships:
- topic: structure/topics/ai-assisted-design-research.md
  role: primary
source_refs:
- 02-sources/design-history-lec01/full.md#L232-L238
source_count: 1
semantic_unit_refs:
- su-05
verification_status: source_backed_only
verification_flags:
- needs_evidence
created: 2026-11-17
updated: '2026-12-04'
missing_fields: []
field_notes:
  topic_status: 暂无已批准的 topic：cand-035（AI 辅助设计研究的基础设施与工具链）仍是 deferred 结构候选；未批准前不挂接，空值属合法状态
purpose: 在模型回答之前先取回一手文献原文，让回答有原文可依，从流程上降低虚构文献与引文的概率。[S1, L234-L238]
steps:
- 在外部经过严谨清洗的本地文献库或向量索引中，检索出与问题直接相关的一手文献切片（Chunks）。
- 把检索到的切片交由模型「开卷作答」，即先翻出原文再归纳，而不是凭模糊记忆作答。
- 要求模型严格基于所给原文回答、文末标注引文页码、严禁外推。
inputs:
- 经过清洗的本地文献库或向量索引
- 具体研究问题
outputs:
- 基于一手文献切片的回答
- 带页码的引文
---

## 概述

RAG（检索增强生成）是课件给出的「外部事实知识库」方法：回答前先从清洗过的本地文献库或向量索引中检索相关一手文献切片，再让模型基于原文作答。[S1, L234] 讲者把它称为史论研究的「防伪命脉」。[S1, L238]

## 要点

- 检索对象是外部经过严谨清洗的本地文献库或向量索引，检索结果是与问题直接相关的一手文献切片（Chunks）。[S1, L234]
- 检索之后才交由模型「开卷作答」，即先翻出原文再归纳，而不是凭模糊记忆猜答案。[S1, L234-L236]
- 史论场景的用法是把考订专著（如《赞助人与画家》）导入系统。[S1, L238]
- 配套约束是「严格基于所给原文回答，文末标注引文页码，严禁外推」。[S1, L238]
- 课件的判断是：这套流程从算法根源上处理虚构文献问题，而不是只靠提示词提醒。[S1, L238]

## 关系

### 术语

- 与 LLM 配合使用：LLM 负责组织表达，RAG 负责提供可回查的原文依据。[S1, L234-L236]
- 与 Token 无直接方法关系；本来源只在计量语境下同时出现。[S1, L208-L210]

## 来源

- [S1] `02-sources/design-history-lec01/full.md#L232-L238` —— 《设计史论·第一讲》，课程讲义，MinerU OCR，doc-id `design-history-lec01`。

## 未解决项

- 课件未给具体检索库、嵌入模型、切片长度与索引配置，步骤无法按本来源完整复现。
- 「从算法根源上彻底斩断虚构文献」是讲者的效果判断，本来源没有评测数据支撑。
- L238 原文引号不配对（缺陷 D6），引用时按原文保留，不补引号。
