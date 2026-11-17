# 未归类池 `other`

`04-knowledge/other/` 是语义分析后的积累池。

它**不是第 19 类知识元**，**不是任何类型的 `sub_type`**，也不得写入 `type: other`。它的作用是暂存“逐类尝试 16 个核心类型 + 2 个按需类型后，仍无法合理归入”的对象，避免为了归档而强行误分类。

## 一、定位

1. **不是 KU**：不进入 `04-knowledge/units/`，不参与 KU 计数，不作为 query / compose 的知识结果。
2. **不是垃圾桶**：必须有来源、语义摘要和逐类尝试记录，否则不收录。
3. **不是类型候选池**：达到阈值（25 个同类项，或 23 个独立来源）才触发一次类型涌现判断；未达阈值只积累，不评估类型。
4. **不是永久归宿**：每个对象都要有 `status`，并能被重新分类、晋升候选、拒绝或继续搁置。

## 二、进入条件

同时满足才可收录：

1. 已完成语义分析，有 `source_refs` 和 `semantic_unit_refs`；
2. `types_tried` 列出全部 16 个核心类型与 2 个按需类型；
3. 无法用现有类型的 `sub_type` 表达；
4. 记录了最接近的类型与具体拒绝理由；`type_rejections` 必须写明**已试过哪几类、逐类为何排除**，缺排除过程的不得收录；
5. 没有为了“先入库”而伪造类型或字段。

## 三、存储

`ledger.jsonl` 一行一个对象。字段如下：

| 字段 | 要求 |
|---|---|
| `other_id` | `oth-YYYYMMDD-###`，一经分配不复用 |
| `record_kind` | 固定为 `unclassified_candidate` |
| `working_title` | 工作标题，不是正式 KU 标题 |
| `summary` | 语义分析后的对象摘要 |
| `source_refs` | 具体文献/论文来源（哪本书、哪篇）与定位，指向 `02-sources/<doc-id>/citation.md` |
| `semantic_unit_refs` | 对应 `semantic-units.jsonl` 的语义单元 ID |
| `types_tried` | 18 个类型名的完整列表 |
| `type_rejections` | 至少对最接近的 2–3 个类型写具体拒绝理由 |
| `closest_types` | 最接近的 1–3 个类型 |
| `why_unclassified` | 为什么现有类型和 `sub_type` 都不成立 |
| `proposed_type_candidate` | 有明确类型候选时写名称，否则 `null` |
| `status` | `parked` / `needs_context` / `type_candidate` / `resolved` / `rejected` |
| `resolved_to` | `resolved` 时写重新归类后的 KU 路径，否则 `null` |
| `created` / `updated` | `YYYY-MM-DD` |
| `notes` | 补充说明；不得写“待补充”作为唯一内容 |
| `emergence` | 涌现判断结果；未裁决时为 `null`，见第四节 |

示例：

```json
{
  "other_id": "oth-20261111-001",
  "record_kind": "unclassified_candidate",
  "working_title": "示例对象",
  "summary": "语义分析后的对象摘要。",
  "source_refs": ["02-sources/example/original.md#L10-L20"],
  "semantic_unit_refs": ["su001"],
  "types_tried": ["person", "family", "institution", "polity", "building", "place", "work", "publication", "archive", "term", "procedure", "event", "project", "tool", "dataset", "model", "standard", "agent"],
  "type_rejections": {
    "term": "不是可定义的概念名称。",
    "procedure": "不是可复用的操作流程。"
  },
  "closest_types": ["term", "procedure"],
  "why_unclassified": "对象的语义角色超出当前 18 类及其 sub_type。",
  "proposed_type_candidate": null,
  "status": "parked",
  "resolved_to": null,
  "created": "2026-11-11",
  "updated": "2026-11-11",
  "notes": "未达涌现阈值，继续留池积累同类对象。",
  "emergence": null
}
```

## 四、状态与退出

| 状态 | 含义 | 下一步 |
|---|---|---|
| `parked` | 已分析，暂不归类 | 继续积累同类对象 |
| `needs_context` | 语义信息不足 | 补充来源或语义单元 |
| `type_candidate` | 已提出类型候选 | 等待组内达到涌现阈值；判断为 `new_type` 后才写入 `01-domain/type-candidates.yml` |
| `resolved` | 已重新归入现有类型 | 写 `resolved_to`，保留本记录作历史 |
| `rejected` | 不是知识对象、重复或没有保留价值 | 写拒绝理由 |

`resolved` 后不删除记录；池是历史，不是临时目录。

### 涌现层（独立于 `status`）

阈值触发的是整组判断，不覆盖单对象 `status`；结果写入每条记录的 `emergence` 字段。

**阈值**（满足其一即触发）：

- **≥ 25 个同类项**：指向同一潜在缺口的对象达到 25 个。分组键取 `proposed_type_candidate`；为空时按 `closest_types` + `why_unclassified` 的相同模式分组。
- **≥ 23 个独立来源**：该组对象的 `source_refs` 去重后达到 23 个不同 `doc-id`。

**判断结果**（四选一，写入 `emergence.outcome`）：

| outcome | 含义 | 去向 |
|---|---|---|
| `new_type` | 新增类型 | 写入 `01-domain/type-candidates.yml`，走 taxonomy §九晋升流程 |
| `new_subtype` | 新增子类 | 不新建类型，在 taxonomy 现有类型行补 `sub_type` |
| `merged_existing` | 并入现有类型 | 整组重新归类，对象置 `status: resolved` 并写 `resolved_to` |
| `stay_pooled` | 继续留池 | 写明理由，继续积累 |

`emergence` 结构：

```json
{
  "group_key": "候选类型名或缺口关键词",
  "outcome": "new_type | new_subtype | merged_existing | stay_pooled",
  "reason": "判断理由（stay_pooled 时必填）",
  "judged_on": "YYYY-MM-DD"
}
```

## 五、禁止

1. 禁止 `type: other`。
2. 禁止 `sub_type: other`。
3. 禁止把池内摘要当作已验证知识。
4. 禁止无来源收录。
5. 禁止把“分类失败”当成“类型表必须扩张”的自动理由。
6. 禁止未达阈值就提前做类型涌现判断或改动类型表。
7. 禁止涌现判断不写 `outcome` 与 `reason`；`stay_pooled` 不得以“以后再说”代替理由。
