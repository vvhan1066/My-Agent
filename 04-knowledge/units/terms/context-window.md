---
id: ku-term-context-window
title: 上下文窗口
type: term
sub_type: concept
summary: 语言模型一次处理或生成时可用的上下文容量，通常以令牌计量。
aliases:
- Context Window
topic_memberships: []
source_refs:
- 02-sources/design-history-lec01/full.md#L216
- 02-sources/web-2026-anthropic-context-windows/full.md#L1-L2
- 02-sources/2024-liu-lost-in-the-middle-abstract/full.md#L1-L2
source_count: 3
semantic_unit_refs:
- su-web-2026-anthropic-context-windows-01
- su-2024-liu-lost-in-the-middle-abstract-01
verification_status: source_backed_only
verification_flags:
- unresolved
created: '2026-12-04'
updated: '2026-12-04'
missing_fields: []
field_notes: {}
definition: 语言模型在一次处理和生成中可使用的上下文容量上限，通常以令牌计量。[S1, L216] [S2, L1-L2]
domain: 自然语言处理 / 大语言模型
synonyms: []
term_original: Context Window
---

## 概述

语言模型在一次处理和生成中可使用的上下文容量上限，通常以令牌计量。[S1, L216] [S2, L1-L2]

## 要点

- 讲义以“上下文”指当前可用信息，以“上下文窗口”指其容量上限。[S1, L216]
- Anthropic 的接口说明将传入的会话历史及本轮输出计入窗口。具体预算以所用模型和接口文档为准。[S2, L1-L2]
- 原研究在多文档问答和键值检索中观察到，当相关信息位于长输入中部时，所测模型的表现可能下降。[S3, L1-L2]

## 关系

### 术语

- 令牌（`ku-term-token`）用于计量窗口容量。[S2, L2]

## 来源

- [S1] `02-sources/design-history-lec01/full.md#L216`，《设计史论·第一讲》讲义定义。证据 ev-20261204-027。
- [S2] `02-sources/web-2026-anthropic-context-windows/full.md#L1-L2`，Anthropic 技术说明。证据 ev-20261204-028, ev-20261204-029。
- [S3] `02-sources/2024-liu-lost-in-the-middle-abstract/full.md#L1-L2`，Liu 等 TACL 论文摘要。证据 ev-20261204-030, ev-20261204-031。

## 未解决项

- 具体容量、输出上限和截断机制随实现与版本而异，应用时按目标平台说明核对。
- 讲义L220的“彻底避免长文阶段性遗忘”属于待检验的效果说法。史论材料在指定检索与对读任务中的表现需单独测量。
