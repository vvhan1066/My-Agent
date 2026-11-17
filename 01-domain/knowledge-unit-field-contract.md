# Knowledge Unit 字段契约 v1.1

本文件是 `04-knowledge/units/**/*.md` 的 frontmatter 字段、枚举、存储、正文五节与值形式的唯一权威。
类型集合与类型专有字段见 `01-domain/taxonomy-registry.md`；本文件不重复类型表，只定义字段结构、取值、正文与形式规则。
验证状态只能由 `verify` Skill 的 apply 阶段改变；脚本、机械检查与 collect 阶段不得自动晋级。

---

## 一、适用范围

- 适用于全部 18 类 KU：`person`、`family`、`institution`、`polity`、`building`、`place`、`work`、`publication`、`archive`、`term`、`procedure`、`event`、`project`、`tool`、`dataset`、`model`、`standard`、`agent`。
- `04-knowledge/other/` 未归类池不是 KU，不适用本契约，见 `04-knowledge/other/README.md`。
- structure node（domain / dimension / theme / topic）、claim、relation、evidence 不使用 KU 的 `type`。
- 可运行样例见 `01-domain/examples/geoffrey-hinton.md`；反例见 `01-domain/examples/person-counter-examples.md`。

---

## 二、文件与存储

- 路径：`04-knowledge/units/<type-plural>/<slug>.md`
- `<slug>`：小写 `kebab-case`，取对象英文名或稳定标识；中文名写入 `title`。
- 一个 KU 一个文件；`id` 中的 slug 部分必须与文件名一致。
- UTF-8 无 BOM、LF 换行；一个文件只有一组起止 `---` frontmatter。
- 同一对象的译名、别名、缩写写入 `aliases`，不新建文件。

type → 目录对照：

| type | 目录 | type | 目录 |
|---|---|---|---|
| `person` | `units/persons/` | `publication` | `units/publications/` |
| `family` | `units/families/` | `archive` | `units/archives/` |
| `institution` | `units/institutions/` | `term` | `units/terms/` |
| `polity` | `units/polities/` | `procedure` | `units/procedures/` |
| `building` | `units/buildings/` | `event` | `units/events/` |
| `place` | `units/places/` | `project` | `units/projects/` |
| `work` | `units/works/` | `tool` | `units/tools/` |
| `standard` | `units/standards/` | `dataset` | `units/datasets/` |
| `agent` | `units/agents/` | `model` | `units/models/` |

---

## 三、字段总览

### 3.1 必有键（key 必须存在）

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | `ku-<type>-<slug>`，全局唯一，一经发布不复用 |
| `title` | string | 主标题，中文优先；不得为空 |
| `type` | enum | 18 类之一，必须与所在目录一致 |
| `sub_type` | string \| null | 子类；优先用现有 `sub_type` 表达差异，可为 `null` |
| `summary` | string | 一句话语义摘要，回答“这是什么”；不得为空 |
| `aliases` | list[string] | 别名 / 译名 / 缩写；无则 `[]` |
| `topic_memberships` | list[object] | KU 挂载的 topic，多对多；无则 `[]` |
| `source_refs` | list[string] | 来源定位；无来源不得建 KU |
| `verification_status` | enum | 见 4.1 |
| `created` | date | `YYYY-MM-DD` |
| `updated` | date | `YYYY-MM-DD` |
| `missing_fields` | list[string] | 来源未提供的字段名；无则 `[]` |
| `field_notes` | map[string,string] | 缺失 / 不确定原因；无则 `{}` |

外加 `taxonomy-registry.md` 规定的“类型专有必填字段”（key 必须存在，来源未提供时值为 `null`，见 4.7）。

### 3.2 推荐字段（有真实内容才写，不写空占位）

| 字段 | 类型 | 说明 |
|---|---|---|
| `source_count` | int | 去重后的 `doc_id` 数，必须与 `source_refs` 一致 |
| `semantic_unit_refs` | list[string] | 对应 `semantic-units.jsonl` 的单元 ID |
| `last_verified` | date | 最近一次成功验证日 |
| `verification_flags` | list[enum] | 见 4.2 |
| `notes` | string | 补充说明；不得只写“待补” |

### 3.3 明确不放进 frontmatter 的字段

| 内容 | 唯一权威位置 |
|---|---|
| `relation` | `04-knowledge/quality/relations.yml` |
| `claim` | `04-knowledge/quality/claim-registry.yml` |
| `evidence` | `04-knowledge/quality/evidence/` |
| 验证日志 | `04-knowledge/quality/verification-log.md` |

KU 正文可写“关系”作为导航，但不得覆盖 `relations.yml` 的权威口径。

---

## 四、字段取值

### 4.1 verification_status

强度有序（低 → 高）：`unverified` < `model_supported` < `source_backed_only` < `tentative` < `externally_verified` < `confirmed`；`disputed` 为正交状态。

| 值 | 含义 | 允许的初始 / 变更 |
|---|---|---|
| `unverified` | 新建，未做验证 | 默认初值 |
| `model_supported` | 仅模型知识支持 | 由 Agent 标注；不得当作外部证据 |
| `source_backed_only` | 有来源证据，无外部交叉 | 单来源常见 |
| `tentative` | 暂定，证据不足以晋级 | 需附 `verification_flags` |
| `externally_verified` | 外部来源交叉验证 | 至少 2 个独立外部来源 |
| `confirmed` | 多来源确认并通过验证裁决 | 只能由 `verify` apply 写入 |
| `disputed` | 存在可复现冲突，未解决 | 附冲突引用 |

晋级 / 降级规则：

1. 只有 `verify` 的 apply 阶段能改 `verification_status`；collect、脚本与机械检查不得改。
2. 新 KU 不得初始写为 `confirmed` 或 `externally_verified`。
3. 单来源、单一 QID、脚本分数、模型知识不得自动晋级。
4. 证据不足用 `tentative` / `model_supported` + `verification_flags`，不得用 `confirmed` 掩盖。

### 4.2 verification_flags

`.agents/guards/state-honesty.md` 的 8 个标记分两类，不重复：

- **状态型**（进入 `verification_status`）：`model_supported`、`source_backed_only`、`tentative`。
- **缺口型**（进入 `verification_flags`，解释“为什么没到更高状态”）：`needs_evidence`、`weak_inference`、`external_not_found`、`unresolved`、`deferred`。

### 4.3 type / sub_type

- `type` 取值与目录映射见第二节；`type` 与目录不一致属于结构错误。
- `sub_type` 优先取 taxonomy 表中的“典型 `sub_type`”；可扩展，但新增 `sub_type` 不等于新增 `type`。
- 能用 `sub_type` 表达的差异，不晋升为新 `type`；新类型须走 taxonomy §九晋升流程。

### 4.4 topic_memberships

```yaml
topic_memberships:
  - topic: "structure/topics/<slug>.md"
    role: primary | supporting | mentioned
```

- 一个 KU 可挂多个 topic（多对多），不复制知识元。
- `role` 语义：`primary` = 主题核心材料；`supporting` = 支撑材料；`mentioned` = 顺带提及。
- 挂载必须有真实 topic 文件；不为“好看”预建空 topic。

### 4.5 source_refs

字符串形式，定位到具体来源：

```text
02-sources/<doc-id>/<source_file>#<location>
```

```yaml
source_refs:
  - "02-sources/2024-smith-agent-memory/original.md#L120-L180"
  - "02-sources/2024-smith-agent-memory/citation.md"
```

- `doc_id` 必须在 `02-sources/` 真实存在。
- `source_file` 只能是真实路径，不假设固定 `original.md`。
- 无法精确定位时写 doc 级引用，并在 `field_notes` 标注 `needs_precise_source_ref`，不伪造路径。
- `source_count` = `source_refs` 中去重后的 `doc_id` 数。

### 4.6 title / summary / aliases

- `title`：主标题，中文优先，不放排版标记。
- `summary`：一句话，回答“这是什么”，不写验证结论。
- `aliases`：别名、译名、缩写；不把类型名当别名。

### 4.7 missing_fields / field_notes

类型专有必填字段来源未提供时：

1. 字段值写 `null`，不编造、不推断、不从模型记忆补齐；
2. 字段名写入 `missing_fields`；
3. `field_notes` 写明原因，如 `"identifier": "来源未提供 ISBN/DOI"`。

`missing_fields` 非空不阻止建立 KU，但会限制其验证状态，不得标记为 `confirmed`。

---

## 五、正文五节（正式定义）

每个 KU 的正文固定五节，顺序不变；节标题使用 `##`。缺内容时写“无”，不得省略整节。

| 节 | 标题 | 定义 | 硬约束 |
|---|---|---|---|
| 1 | `## 概述` | 一段话说明对象是什么、为何值得记录 | 不写验证结论；关键事实带证据标记 |
| 2 | `## 要点` | 结构化要点陈述，一件事一条 | 至少 3 条；每条至少一个 `[S#, L#]` |
| 3 | `## 关系` | 与其它 KU 的导航关系 | 按宾语类型分组；不是 relation 权威 |
| 4 | `## 来源` | 本文件引用的来源清单 | `S#` 编号与 `source_refs` / 正文标记对应 |
| 5 | `## 未解决项` | 未解决、存疑、待证据的问题 | 无则写“无”；禁止写“待补” |

补充规则：

- `## 关系` 只做导航，正式关系以 `04-knowledge/quality/relations.yml` 为准；正文与索引冲突时以索引为准。
- `## 来源` 中每个 `S#` 必须能反查到 `source_refs` 的真实条目；不得出现无对应来源的编号。
- `## 未解决项` 与 `verification_flags`、`missing_fields` 互相呼应，不掩盖不确定性。

---

## 六、值的形式规则

本节约束所有字段与正文的取值写法。违反任一规则视为契约错误。

### 6.1 日期

- 完整日期：`YYYY-MM-DD`；年月：`YYYY-MM`；仅年：`YYYY`。
- **禁止补全精度**：只知道年份时不得写成 `1947-01-01` 或 `1947-01`。
- 区间：`period: {start: ..., end: ...}`，或两个字段；开放区间一端写 `null` 并在 `field_notes` 说明。
- 约值：字符串 `ca. 1856`，并在 `field_notes` 说明“来源表述为约”。
- 禁止把 `2024/01/01`、`Jan 2024` 之类原文格式直接塞进结构化日期字段；原文可留在 `notes`。

### 6.2 人名

- 统一格式：`中文名（Original Name）`；或分字段 `name_zh` / `name_original`。
- 保留来源拼写；**禁止仅凭 slug 推断英文名或转写**。
- 多译名、别名、缩写写入 `aliases`，不新建文件。
- 不确定的转写必须写入 `field_notes` 说明依据。

### 6.3 尺寸

- 格式：`数值 + 空格 + 单位`，如 `120 cm`、`12.5 m`、`340 g`。
- 区间用 en dash：`12–15 m`。
- 约值前置 `ca.`：`ca. 120 cm`。
- 禁止裸数字、禁止混用单位、禁止口语化表述（如“大约一米二”）。

### 6.4 证据标记

- 格式：`[S#, L#]`；`S#` 对应“来源”节编号（`S1`、`S2`…），`L#` 为行号、页码或 span。
- 范围：`L12-L18`；单点：`L12`；页码：`p.12`。
- 多条并列：`[S1, L12][S2, L5]`。
- `## 要点` 的每条陈述至少一个标记；`## 概述` 的关键事实也应带标记。
- 标记引用的 `S#` 必须能在“来源”节找到对应条目。

### 6.5 未知三选一

一个值未知时，只允许以下三种写法之一：

1. **来源未提供** → `null`，并把字段名写入 `missing_fields`，在 `field_notes` 写原因。
2. **来源明确表示未知 / 不适用** → 写字符串 `"unknown"`，并在 `field_notes` 说明依据。
3. **可选字段且不适用** → 不写该字段（省略），不占位。

**三条禁止**：

1. 禁止编造、推断或按常识补齐。
2. 禁止用空字符串 `""`、`0`、`"N/A"`、`"待补"`、`"?"` 等占位符冒充未知。
3. 禁止用模型记忆或跨库推测填补。

### 6.6 考古学年代

用于来源以「公元前 / 约公元前」表述的考古学、史前史年代。`date` 字段的合法写法只有两种：

- **约值**：`约公元前 X 年`，例如 `约公元前 5000 年`。来源写明「约」才可加「约」。
- **区间**：`公元前 X–Y 年间`，例如 `公元前 500000–公元前 300000 年间`，用 en dash `–`。

约值与区间同时出现时写 `约公元前 X–Y 年间`，不拆成两个字段。

规则：

1. **只有区间时不拆成单年**，不得取中点、下限或上限冒充具体年代。
2. **无原文依据时保留 `待定`**，禁止推断补全；`待定` 仅限 `date` 在考古学年代语境下使用，且必须在 `field_notes` 写明缺哪份原文依据。其它字段禁用 `待定`。
3. 原文的数字分位写法（如 `500,000`）在结构化值中不加千分位，原文写法留在 `notes`。
4. 公元后年代仍按 §6.1 处理，不套用本节。

---

## 七、类型专有字段表

本节细化各类型的专有字段。**不新增或删除类型**；`观念` 不是独立 type，而是 `term` 的 `sub_type`（`concept` / `theory` / `principle`）。其余类型先给骨架，待专项细化。

图例：`必填` = key 必须存在（值可为 null）；`推荐` = 有内容才写。

### 7.1 person（人物）

| 字段 | 级别 | 类型 | 说明 |
|---|---|---|---|
| `roles` | 必填 | list[string] | 角色，如 researcher / professor / author |
| `affiliations` | 必填 | list[string] | 所属机构引用，如 `institution:<slug>` |
| `active_period` | 必填 | period \| null | 活跃期；不知则 null + missing_fields |
| `birth_date` | 推荐 | date | 出生日期；遵守 6.1，不补精度 |
| `birth_place` | 推荐 | string | 出生地 |
| `nationality` | 推荐 | list[string] | 国籍 |
| `occupation` | 推荐 | list[string] | 职业 |
| `representative_works` | 推荐 | list[string] | 代表作引用，如 `work:<slug>` |

### 7.2 institution（机构）

| 字段 | 级别 | 类型 | 说明 |
|---|---|---|---|
| `org_type` | 必填 | string | company / lab / university / community 等 |
| `founded` | 必填 | date \| null | 成立时间；遵守 6.1 |
| `location` | 必填 | string \| null | 所在地，引用 `place:<slug>` 或地名 |
| `official_name` | 推荐 | string | 正式名称 |
| `parent_institution` | 推荐 | string | 上级机构引用 |
| `active_period` | 推荐 | period | 存续期 |
| `members` | 推荐 | list[string] | 关键成员引用（逐条有据，不批量推断） |

### 7.3 work（作品）

| 字段 | 级别 | 类型 | 说明 |
|---|---|---|---|
| `creator` | 必填 | list[string] | 创作者引用，如 `person:<slug>` |
| `work_type` | 必填 | string | artwork / film / design / collection 等 |
| `medium` | 必填 | string \| null | 介质 |
| `date` | 必填 | date \| null | 创作时间；遵守 6.1 |
| `title_original` | 推荐 | string | 原文标题 |
| `collection` | 推荐 | string | 收藏/归属 |
| `format` | 推荐 | string | 形制 |
| `image_assets` | 推荐 | list[string] | 图像资产路径 |
| `plate_no` | 推荐 | string \| null | 图版号，如 `图1.01`；无图号则 null |
| `credit` | 推荐 | string \| null | 图像版权行原文，如 `Didier Descouens / Wikimedia Commons` |

`credit` 与 `plate_no` 的使用约束：

1. `credit` 只作作品卡的来源信息，**不构成学术文献证据**，不参与任何 claim 的证据等级判定。
2. **不得由 `credit` 反推 `collection`**；收藏单位必须由题注或正文明确给出，否则 `collection: null` 并记入 `missing_fields`。
3. `plate_no` 取来源图号原文；图号写法不一致时（如 `图 1.04` 带空格），卡内按来源原样书写，索引层再做规范化。

### 7.4 term（术语）

| 字段 | 级别 | 类型 | 说明 |
|---|---|---|---|
| `definition` | 必填 | string | 定义；可带 `[S#, L#]` |
| `domain` | 必填 | string | 所属领域 |
| `synonyms` | 必填 | list[string] | 同义词；无则 `[]` |
| `term_original` | 推荐 | string | 原文术语 |
| `scope_note` | 推荐 | string | 适用范围与边界 |
| `broader_terms` | 推荐 | list[string] | 上位术语引用 |
| `narrower_terms` | 推荐 | list[string] | 下位术语引用 |
| `related_terms` | 推荐 | list[string] | 相关术语引用 |

### 7.5 观念（term 子类：`sub_type: concept | theory | principle`）

`观念` 不是独立 KU type，禁止新建 `concepts/`、`ideas/` 目录。它以 `term` 建档，`sub_type` 取 `concept` / `theory` / `principle`，并追加以下推荐字段：

| 字段 | 级别 | 类型 | 说明 |
|---|---|---|---|
| `proponents` | 推荐 | list[string] | 该观念的提出/代表人物引用 |
| `key_claims` | 推荐 | list[string] | 核心主张（每条可带 `[S#, L#]`） |
| `counter_views` | 推荐 | list[string] | 主要反对或竞争观点引用 |
| `scope_note` | 推荐 | string | 适用边界（继承 term） |
| `related_terms` | 推荐 | list[string] | 相关术语/观念引用 |

### 7.6 其余类型（骨架）

以下类型暂给骨架：专有必填字段沿用 `taxonomy-registry.md`，字段级细化待专项落地。

| type | 目录 | 专有必填字段（骨架） |
|---|---|---|
| `family` | `units/families/` | `family_type`、`origin_place`、`active_period`、`members`、`marriages` |
| `polity` | `units/polities/` | `polity_type`、`existence_period`、`capital`、`territorial_scope`、`sovereignty_status` |
| `building` | `units/buildings/` | `building_type`、`location`、`construction_period`、`current_status`、`architect`、`commissioned_by` |
| `place` | `units/places/` | `place_type`、`region` |
| `publication` | `units/publications/` | `authors`、`publication_type`、`published_date`、`identifier` |
| `archive` | `units/archives/` | `archive_type`、`custodian`、`reference_code`、`date_range`、`extent`、`access_conditions` |
| `procedure` | `units/procedures/` | `purpose`、`steps`、`inputs`、`outputs` |
| `event` | `units/events/` | `date`、`location`、`participants`、`outcome` |
| `project` | `units/projects/` | `goal`、`status`、`start_date`、`end_date`、`outputs` |
| `tool` | `units/tools/` | `tool_type`、`platform`、`version`、`license` |
| `dataset` | `units/datasets/` | `format`、`size`、`license`、`source`、`fields` |
| `model` | `units/models/` | `model_type`、`architecture`、`training_data`、`performance` |
| `standard` | `units/standards/` | `issuer`、`version`、`effective_date`、`scope`、`status` |
| `agent` | `units/agents/` | `agent_type`、`capabilities`、`tools`、`memory`、`policy` |

---

## 八、初始状态与状态诚实

- 新建 KU 推荐：有来源时 `verification_status: source_backed_only`；仅占位时 `unverified` 并立即补来源。
- 证据不足：`tentative` / `model_supported` + `verification_flags`；不写 `confirmed`。
- 空目录、空表、脚本通过都不是“已验证”；health、backlog 与测试通过只是运行信号。

---

## 九、示例与反例

- 可运行样例：`01-domain/examples/geoffrey-hinton.md`
- 反例清单：`01-domain/examples/person-counter-examples.md`

---

## 十、验收

- 每个 KU 的 13 个必有键齐全，`type` 与目录一致。
- `id` 与文件名 slug 一致，且全局唯一、不复用。
- 正文五节齐全（概述 / 要点 / 关系 / 来源 / 未解决项）。
- `## 要点` 至少 3 条且每条带 `[S#, L#]`；`## 关系` 按宾语类型分组。
- `source_refs` 指向真实来源；`source_count` 与去重 `doc_id` 数一致。
- 日期、人名、尺寸、证据标记、未知值均符合第六节。
- 不存在未经 `verify` apply 的 `confirmed` / `externally_verified`。
- `missing_fields` 与 `field_notes` 一一对应；无编造补齐。
- 字段顺序不做无语义重排。

---

## 十一、证据记录（evidence JSONL）

本节是 `04-knowledge/quality/evidence/<doc-id>.jsonl` 的**唯一事实源**。每行一个 JSON 对象，字段固定为以下 9 个；新增字段须先改本节。

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `evidence_id` | 是 | string | `ev-YYYYMMDD-###`，全局唯一，不复用 |
| `claim_id` | 是 | string \| null | 该证据支撑的 claim；KU 级证据无对应 claim 时写 `null` |
| `source_ref` | 是 | string | 来源路径，`02-sources/<doc-id>/<source_file>`，不带 `#` 片段 |
| `location` | 是 | object | `{start: int, end: int}`，行号区间；单行时 start = end |
| `quote` | 是 | string | 原文引文，必须是对应行的**逐字子串**；不得改写、概括或拼接 |
| `interpretation` | 是 | string | 判读：这条证据支持什么、**不支持什么**；不得写成结论 |
| `status` | 是 | enum | `collected` / `applied` / `rejected` / `blocked` |
| `collected_at` | 是 | date | `YYYY-MM-DD` |
| `collected_by` | 是 | string | 采集者，`agent` 或用户名 |

规则：

1. `quote` 必须能通过子串校验命中 `location` 覆盖的行；校验不过的记录不得进入 `applied`。
2. `status` 只描述证据本身的流转，**不描述知识真伪**；知识等级记在 claim / KU 上。
3. KU 级证据与 KU 的关联靠 `location` 与 KU 卡 `source_refs` 对齐，evidence 内不再存 KU 列表，避免第二套事实源。
4. `interpretation` 必须写明边界；无边界可写的证据视为未判读，`status` 不得为 `applied`。
5. 本契约不继承任何历史 evidence 字段（`supports`、`level`、`notes` 等），旧记录须迁移到本节字段。

## 十二、提及记录（mention JSONL）

### 12.1 定位

`03-processing/<doc-id>/mentions.jsonl` 是**处理层**记录，append-only，每行一个 JSON 对象。它记录「来源中出现、但不应建成 KU 卡」的对象，不进入 `04-knowledge/`，不计入 KU / 类型覆盖，不参与 query / compose 的知识结果。

它与 `04-knowledge/other/` 的区别：`other` 池收的是「18 类都装不下的对象」，mention 池收的是「类型能装、但不值得建卡或证据不够」的对象。

### 12.2 建卡四问

任何候选对象在决定建卡前必须通过以下四问；未通过者写入 `mentions.jsonl`，并在 `why_not_admitted` 写明失败的是哪一问。

| 编号 | 问题 | 不通过的典型情形 |
|---|---|---|
| `A1` | 对象性：能否给出独立的 canonical 对象（稳定名称 + 18 类之一）？ | 角色、身份、泛称、修辞、类比、页面元素、装饰文字 |
| `A2` | 可写性：来源是否提供足够内容填满正文五节，且「要点」≥3 条、每条能挂证据标记？ | 只有一句提及、只有并列名称、内容不足以分条 |
| `A3` | 字段完备性：该类型专有必填字段能否由来源支撑，而不是整排 `null`？ | 关键专有字段（如 person 的 roles / active_period）无据 |
| `A4` | 断言性质：内容是否属于来源的事实陈述，而不是讲者观点、评价、类比或预测？ | 观点、排名、最优/首个等评价性表述 |

四问按 A1 → A4 顺序判断，`why_not_admitted` 记**第一问失败**的编号；多问同时失败时记最靠前的一条，其余写进 `note`（可选字段，不参与聚合）。

### 12.3 字段

每行固定 9 个字段，新增字段须先改本节。

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `object_key` | 是 | string | 对象主名，跨来源聚合键；用规范化主名（英文对象用原名，中文对象用规范中文名），不写行号或编号 |
| `object_type_guess` | 是 | string | 最接近的类型名（18 类之一）；完全无法归类时写 `other`，并另外按 `other` 池流程处理 |
| `source_ref` | 是 | string | 来源路径，`02-sources/<doc-id>/<source_file>`，不带 `#` 片段 |
| `location` | 是 | object | `{start: int, end: int}`，行号区间 |
| `quote` | 是 | string | 原文引文，必须是 `location` 行的逐字子串，不改写、不拼接 |
| `role` | 是 | enum | `仅提及` / `作品题材` / `学术装置` |
| `why_not_admitted` | 是 | enum | `A1` / `A2` / `A3` / `A4`，见 12.2 |
| `status` | 是 | enum | 固定 `no_delta`；本文件不记录建卡、升格或批准 |
| `created_at` | 是 | date | `YYYY-MM-DD` |

### 12.4 规则

1. **append-only**：已写入的记录不改写、不删除；对象后来建卡时，在原记录旁新增建卡候选，不改原行。
2. `quote` 必须通过子串校验命中 `location` 覆盖的行；校验不过的不得写入。
3. `object_key` 必须稳定：同一对象跨来源、跨写法使用同一键；译名与别名在聚合时合并，不新建键。
4. 观点、评价、类比一律不得写入 claim；若它们指向某个对象，只可写入 mention，且 `why_not_admitted` 为 `A4`。

### 12.5 跨来源聚合与复核口径

1. 聚合键 = `object_key`；同一键的 mention 数量与去重 `doc-id` 数量都要能统计。
2. 复核触发线（暂定，Step 4 脚本化时定稿）：**同一 `object_key` 出现在 ≥3 个不同 `doc-id`，或累计 ≥5 条 mention**，进入「复核清单」。
3. 聚合只产生复核清单，**不产生建卡许可**；是否建卡仍按四问重新判断，频率高不等于够格。
4. 复核清单是查询视图，不是新存储；Step 4 的脚本只读 `mentions.jsonl` 计算，不回写。
