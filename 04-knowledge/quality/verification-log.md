# 验证日志

> 只记录成功提交的 evidence 写回；阻断和失败留在 work package 状态与 summary。

| timestamp | evidence_id | target | claim_scope | verification_level | outcome | reviewer | evidence_file |
|---|---|---|---|---|---|---|---|
| 2026-11-17 | ev-20261117-001 | ku-term-oldowan / ku-place-olduvai-gorge / clm-20261117-001 / rel-20261117-002 | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/prehistory-ch01.jsonl |
| 2026-11-17 | ev-20261117-002 | ku-term-acheulean / clm-20261117-002 / rel-20261117-004 | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/prehistory-ch01.jsonl |
| 2026-11-17 | ev-20261117-003 | ku-work-oldowan-chopper / rel-20261117-001 | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/prehistory-ch01.jsonl |
| 2026-11-17 | ev-20261117-004 | ku-procedure-levallois-technique / clm-20261117-003 / rel-20261117-003 | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/prehistory-ch01.jsonl |
| 2026-11-17 | ev-20261117-005 | ku-work-jomon-pottery / ku-term-jomon-culture | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/prehistory-ch01.jsonl |

> 以下 10 行为 2026-11-17 回补——原始写回发生于当日，verify 的 apply 步骤当时未写日志行，属漏记（卡点 K11）。

| timestamp | evidence_id | target | claim_scope | verification_level | outcome | reviewer | evidence_file |
|---|---|---|---|---|---|---|---|
| 2026-11-17 | ev-20261117-006 | ku-term-token / ku-term-llm / rel-20261117-006 | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/design-history-lec01.jsonl |
| 2026-11-17 | ev-20261117-007 | ku-standard-model-context-protocol / rel-20261117-008 | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/design-history-lec01.jsonl |
| 2026-11-17 | ev-20261117-008 | ku-tool-claude-code / ku-model-deepseek-r1 / rel-20261117-007 | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/design-history-lec01.jsonl |
| 2026-11-17 | ev-20261117-009 | ku-term-llm | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/design-history-lec01.jsonl |
| 2026-11-17 | ev-20261117-010 | ku-term-token | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/design-history-lec01.jsonl |
| 2026-11-17 | ev-20261117-011 | ku-procedure-retrieval-augmented-generation | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/design-history-lec01.jsonl |
| 2026-11-17 | ev-20261117-012 | ku-model-deepseek-r1 | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/design-history-lec01.jsonl |
| 2026-11-17 | ev-20261117-013 | ku-tool-claude-code | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/design-history-lec01.jsonl |
| 2026-11-17 | ev-20261117-014 | ku-procedure-retrieval-augmented-generation | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/design-history-lec01.jsonl |
| 2026-11-17 | ev-20261117-015 | ku-person-feng-baifan | single_source | source_backed_only | applied | agent | 04-knowledge/quality/evidence/design-history-lec01.jsonl |

## 外部核验记录

> 外部网页**不是来源**：不登记到 `02-sources/`，不写 `source_refs`，不产生 evidence 记录。本表只记录「核验过什么、核到什么程度」，`effect` 列仅声明是否具备晋级资格，真正的状态变更仍由 `verify` 的 apply 步骤执行。只追加，不改历史行。

| timestamp | target | anchor_type | anchor_value | source_url | checked_scope | hit | miss | conclusion | effect | reviewer |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-17 | ku-term-llm | null | null | https://en.wikipedia.org/wiki/Large_language_model | 定义与架构：是否基于 Transformer、是否经大规模语料预训练、是否以概率方式生成；仅取得搜索引擎返回的公开摘要，未抓取全文 | 基于 Transformer、依赖大规模预训练、按 token 概率生成，与卡片 `definition` 及要点前三项方向一致 | 「高维概率推理与语义理解网络」的措辞、「非静态事实百科」的定位、史论写作用途三项，外部摘要无对应表述 | partial | none | agent |

### 取值说明

- `conclusion`：`consistent`（外部支持 checked_scope 内的全部项）／`partial`（部分支持）／`inconsistent`（外部与库内表述矛盾）／`not_found`（另有可依据的外部来源，但未找到对应表述）。
- `effect`：`none`／`upgrade_to_externally_verified`。只有 `consistent` **且** `checked_scope` 覆盖该卡全部要点时，才可申请晋级；`partial` 保持原状态并视情况加 `verification_flags`。
- 网络不可达、检索无结果等**技术性失败**不算 `not_found`，应记为核验未完成，不写本表。
