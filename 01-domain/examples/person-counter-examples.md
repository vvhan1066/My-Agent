# person 反例清单

本文件逐条列出被 `knowledge-unit-field-contract.md` 禁止的写法，并给出正确形式。
用途：证明契约可执行——每个反例都能映射到具体条款与 `geoffrey-hinton.md` 的正确写法。

## 一、反例对照表

| # | 反例（禁止） | 违反 | 为什么禁止 | 正确写法 |
|---|---|---|---|---|
| 1 | `person_info: "Geoffrey Hinton，1947 年生，多伦多大学教授"` | §3.1 字段分离 | 多个语义挤进一个字段，不可校验、不可查询 | 拆成 `title`、`birth_date`、`affiliations` 等独立字段 |
| 2 | `field_notes: {active_period: "待补"}` | §6.5 禁止 2 | “待补”是占位符，不是缺失原因 | `"来源仅给出任职与获奖时点，未提供明确的活跃起止年份"` |
| 3 | `birth_date: "1947-01-01"`（来源只有 1947） | §6.1 禁止补全精度 | 把年补成日，制造了来源没有的确定性 | `birth_date: "1947"`；或 `null` + `missing_fields` |
| 4 | 正文 `- 长期任教于多伦多大学。` 无 `[S#, L#]` | §5 / §6.4 | 陈述无定位，无法反查来源 | `- 长期任教于多伦多大学。[S2, L20-L24]` |
| 5 | `source_refs: ["02-sources/2023-hinton-profile/original.md"]` 无 `#L..` | §4.5 / §6.4 | 只有文件级引用，定位不到具体段落 | `"02-sources/2023-hinton-profile/original.md#L20-L30"` |
| 6 | `active_period: ""` 或 `active_period: 0` | §6.5 禁止 2 | 空串/0 冒充未知，混淆“没有值”和“值为空” | `active_period: null` + `missing_fields: [active_period]` + `field_notes` |
| 7 | 来源未给英文名，仍写 `name_en: Geoffrey Hinton` | §6.2 禁止推断 | 凭 slug 反推英文名，来源不支持 | 来源给出才写；否则省略或在 `field_notes` 写明转写依据 |
| 8 | `relations: [{target: "institution:google", type: "affiliated_with"}]` 写进 frontmatter | §3.3 | 建立第二套关系权威，与 `relations.yml` 冲突 | 关系写 `## 关系` 导航，正式关系入 `relations.yml` |
| 9 | 来源未提国籍，仍写 `nationality: [加拿大]` | §6.5 禁止 3 | 用模型记忆补齐 | 不写；或 `null` + `missing_fields` |
| 10 | `medium: "120"` 或 `medium: "大约一米二"` | §6.3 | 裸数字无单位、口语化不可校验 | `medium: "120 cm"` |
| 11 | `aliases: [person, researcher]` | §4.6 | 把类型名当别名 | 只写真实译名/缩写，如 `Geoffrey Everest Hinton` |
| 12 | 五节缺 `## 未解决项`，或写“无数据，略” | §5 | 五节固定不可省，无内容写“无” | 保留五节；无未解决项时写“无” |

## 二、样例自检

`geoffrey-hinton.md` 逐项通过：

- [x] 13 个必有键全部出现：`id`、`title`、`type`、`sub_type`、`summary`、`aliases`、`topic_memberships`、`source_refs`、`verification_status`、`created`、`updated`、`missing_fields`、`field_notes`。
- [x] 演示 1 个 `null`：`active_period: null`，并配 `missing_fields: [active_period]` 与 `field_notes`。
- [x] 正文五节齐全：概述 / 要点 / 关系 / 来源 / 未解决项。
- [x] 带 `[S#, L#]` 的陈述 ≥ 3 条（要点 4 条 + 概述 1 条）。
- [x] 关系区按宾语类型分组：机构 / 作品 / 人物。
- [x] 派生字段只写派生值：`source_count: 2`，不写“由 2 个 doc_id 去重得到”。
- [x] 类型专有必填字段齐全：`roles`、`affiliations`、`active_period`。

## 三、说明

- 反例 1–12 互不重叠，分别覆盖字段合并、占位符、日期精度、证据定位、空值、推断、关系权威、单位与五节完整性。
- 任一反例若出现，均属结构错误，应在 `lint` 或 `audit` 阶段阻断，不得以“内容已写”放行。
