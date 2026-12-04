---
id: ku-tool-claude-code
title: Claude Code
type: tool
sub_type: cli_agent
summary: 命令行终端 AI 智能体工具；课件将其列为四阶工具链的集成环节，经 cc-switch 接入 DeepSeek API 后形成本地史料处理闭环。
aliases:
- Claude Code
topic_memberships:
- topic: structure/topics/ai-assisted-design-research.md
  role: primary
source_refs:
- 02-sources/design-history-lec01/full.md#L358
- 02-sources/design-history-lec01/full.md#L362
- 02-sources/design-history-lec01/full.md#L366-L368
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
- version
- license
field_notes:
  version: 课件未给具体版本号
  license: 课件未给授权方式与商业使用条件
  topic_status: 暂无已批准的 topic：cand-035（AI 辅助设计研究的基础设施与工具链）仍是 deferred 结构候选；未批准前不挂接，空值属合法状态
tool_type: 命令行终端 Agent（CLI）
platform: 终端；以 Node.js（LTS）为运行宿主，可与 VS Code 内置终端同屏使用
version: null
license: null
---

## 概述

Claude Code 是课件第三阶工具链的核心工具，被描述为终端 Agent。[S1, L366-L368] 课件将 Node.js 列为这套搭建流程的运行宿主，经 cc-switch 把请求重定向到国内模型，再接入 DeepSeek API 调用 R1，形成本地史料处理闭环。[S1, L358-L368]

## 要点

- 课件称其为「全球理解工程项目目录最深的终端 Agent 工具」——这是讲者评价，不是实测比较结论。[S1, L368]
- 课件建议安装 Node.js（LTS 稳定版）作为所述命令行工具链的运行宿主；未核对当前官方安装要求。[S1, L358]
- 通过 cc-switch 充当「智能转换插座」，把请求重定向至高性价比国内模型。[S1, L368]
- 接入 DeepSeek API、主力调用 DeepSeek-R1 后，形成「终端下达指令 → Agent 读取本地史料 → R1 深度推演 → 自动写入学术文档」的本地闭环。[S1, L368]
- 与 VS Code 内置终端配合，形成上方查看修改笔记、下方调起 Agent 的同屏作业界面。[S1, L362]

## 关系

### 模型

- 后端接入 DeepSeek-R1，经 DeepSeek API 调用（`rel-20261117-007`，`associated_with`）。[S1, L368]

### 工具

- 与 cc-switch 配合完成请求重定向；cc-switch 本来源未单独建卡，记入提及记录。[S1, L368]

## 来源

- [S1] `02-sources/design-history-lec01/full.md#L358`、`#L362`、`#L366-L368` —— 《设计史论·第一讲》，课程讲义，MinerU OCR，doc-id `design-history-lec01`。

## 未解决项

- 版本号、授权方式、系统要求与安装方式均未给出。
- 「理解工程项目目录最深」是讲者的比较性评价，本来源没有评测依据。
- 课件未说明在 Claude Code 中接入第三方模型是否受官方支持，只给了 cc-switch 这一路径。
