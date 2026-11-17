---
id: ku-term-empty-key-points
title: 空要点夹具
type: term
sub_type: concept
summary: 「要点」节没有 bullet 时，不得让「每条带标记」空真通过。
aliases:
  - 空要点术语
topic_memberships: []
source_refs:
  - "02-sources/fixture-doc/full.md#L1-L10"
source_count: 1
verification_status: source_backed_only
created: 2026-11-17
updated: 2026-11-17
missing_fields: []
field_notes: {}
---

## 概述

本节故意保留三处标记，使「全文标记 ≥3」成立，从而把缺陷隔离在「要点」两项检查上。[S1, L1] 第二处标记。[S1, L2] 第三处标记。[S1, L3]

## 要点

（本节故意没有任何 bullet，用于复现「空真通过」缺陷。）

## 关系

### 术语

- 与占位术语构成样例关系（`rel-fixture-002`，`associated_with`）。[S1, L6]

## 来源

- [S1] `02-sources/fixture-doc/full.md#L1-L10` —— 合成夹具来源，非真实文件。

## 未解决项

- 无（合成夹具，仅用于测试）。
