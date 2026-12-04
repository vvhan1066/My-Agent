---
id: ku-standard-model-context-protocol
title: MCP（模型上下文协议）
type: standard
sub_type: interface_protocol
summary: 课件描述的「Anthropic 倡导的全球统一数据与工具接入标准」，目标是让模型跨软件即插即用地接入数据库、搜索器与渲染引擎。
aliases:
- MCP
- Model Context Protocol
- 模型上下文协议
topic_memberships:
- topic: structure/topics/ai-assisted-design-research.md
  role: primary
source_refs:
- 02-sources/design-history-lec01/full.md#L240-L246
source_count: 1
semantic_unit_refs:
- su-05
verification_status: source_backed_only
verification_flags:
- needs_evidence
created: 2026-11-17
updated: '2026-12-04'
missing_fields:
- version
- effective_date
- status
field_notes:
  version: 课件未给协议版本号
  effective_date: 课件未给发布或生效日期
  status: 课件未说明该协议的当前状态（草案、正式或已更新）
  type_enablement: 本卡为按需类型 `standard` 的首次启用（2026-11-17），已同步登记于 `01-domain/type-candidates.yml`
    的 enabled_on_demand
  topic_status: 暂无已批准的 topic：cand-035（AI 辅助设计研究的基础设施与工具链）仍是 deferred 结构候选；未批准前不挂接，空值属合法状态
issuer: Anthropic（课件表述）
version: null
effective_date: null
scope: 统一数据与工具接入标准，使模型可跨软件即插即用地调用外部数据与工具
status: null
---

## 概述

MCP（模型上下文协议）在课件中属于「知识外挂与外部手脚」层，被定义为 Anthropic 倡导的全球统一数据与工具接入标准，实现跨软件即插即用。[S1, L242] 它被类比为科技界的「Type-C 统一物理接口」。[S1, L244]

## 要点

- 课件把 MCP 定义为 Anthropic 倡导的全球统一数据与工具接入标准，目标是跨软件即插即用。[S1, L242]
- 与 Tool 的分工是：Tool 让模型输出调用外部计算器、浏览器或绘图脚本的参数，MCP 提供接入标准。[S1, L242]
- 类比为科技界的「Type-C 统一物理接口」，大脑可随时插上数据库、外部搜索器或三维渲染引擎。[S1, L244]
- 课件举的史论用例是分析 1851 年伦敦世博会各国展位面积，经 MCP 调用 Python 绘图工具生成信息可视化图表。[S1, L246]
- 在 Agent 定义中，MCP 与 Tools、Skills 并列为被整合的调用能力之一。[S1, L260]

## 关系

### 术语

- 为 LLM 提供外部工具与数据的接入方式（`rel-20261117-008`，`associated_with`）。[S1, L242]

### 工具

- 与 Tool 同属「外部手脚」层，但 Tool 是调用参数机制，MCP 是接入标准。[S1, L240-L242]

## 来源

- [S1] `02-sources/design-history-lec01/full.md#L240-L246` —— 《设计史论·第一讲》，课程讲义，MinerU OCR，doc-id `design-history-lec01`。

## 未解决项

- 协议版本、发布日期、当前状态与官方规范文本均未给出，`issuer` 也只有课件表述，未核验官方来源。
- 「全球统一」「即插即用」是讲者的定位描述，未给兼容性清单或实施案例。
- 本卡按需类型首次启用，类型账目见 `01-domain/type-candidates.yml`。
