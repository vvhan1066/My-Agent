# Taxonomy Registry — 类型体系 v0.5

本文件定义 My-Agent 的知识元类型、结构节点、断言与证据层，以及类型晋升规则。

## 一、设计原则

1. **核心 16 类 + 按需 2 类**：16 类覆盖个人知识库的常见对象；`standard`、`agent` 按需启用。
2. **类型必须通过五问**：稳定身份、独立字段、独立关系、跨主题复用、无法由 `sub_type` 表达。
3. **发现优先于预设**：新类型必须来自摄入、查询或审查中的反复结构性需求。
4. **迁移可恢复**：新增、合并、弃用类型须保留映射记录。
5. **领域可替换**：换领域时优先调整本文件和 `01-domain/workflow-overrides.md`，不要先改脚本。

## 二、类型判定五问

一个对象值得成为独立类型，至少应同时满足：

1. 它能被稳定命名、引用和检索吗？
2. 它有不同于现有类型的必填字段吗？
3. 它参与不同的关系类型吗？
4. 它会在多个 topic 中反复出现吗？
5. 它真的不能用现有类型的 `sub_type` 表达吗？

五问中有“否”，优先使用现有类型 + `sub_type`。

### 字段缺失政策

表中的“专有必填字段”指**键必须存在**，不表示来源一定给出了值。来源未提供时：

1. 字段值写 `null`，不得编造、推断或从模型记忆补齐；
2. 在 KU 的 `missing_fields` 中列出该字段；
3. 在 `field_notes` 中写明缺失原因，例如 `identifier: "来源未提供 ISBN/DOI"`；
4. `missing_fields` 非空不阻止建立 KU，但会限制其验证状态，不得标记为 `confirmed`。

通用字段（`id`、`title`、`type`、`sub_type`、`summary`、`aliases`、`topic_memberships`、`source_refs`、`verification_status`、`created`、`updated`）及 `missing_fields`、`field_notes` 由 `01-domain/knowledge-unit-field-contract.md` 统一定义，不在本表重复。

## 三、核心 Knowledge Units（16 类）

| 目录 | type | 角色 | 典型 `sub_type` | 专有必填字段 |
|---|---|---|---|---|
| `units/persons/` | `person` | 自然人行动者 | researcher / practitioner / author | `roles`、`affiliations`、`active_period` |
| `units/families/` | `family` | 家族、支系、世系等亲属群体 | family / lineage / branch / clan | `family_type`、`origin_place`、`active_period`、`members`、`marriages` |
| `units/institutions/` | `institution` | 组织、机构、公司、社群（不含国家等政治实体） | company / lab / university / community | `org_type`、`founded`、`location` |
| `units/polities/` | `polity` | 政治实体：国家、帝国、王国、城邦、殖民地等 | country / empire / kingdom / city-state / colony / protectorate | `polity_type`、`existence_period`、`capital`、`territorial_scope`、`sovereignty_status` |
| `units/buildings/` | `building` | 单体建筑、建筑群、纪念碑等人工建成结构 | palace / religious / civic / residential / memorial / complex | `building_type`、`location`、`construction_period`、`current_status`、`architect`、`commissioned_by` |
| `units/places/` | `place` | 地理、城市、区域、遗址、自然地理、开放空间 | city / site / region / landscape | `place_type`、`region` |
| `units/works/` | `work` | 创作、设计、媒体、视觉对象 | artwork / film / design / collection | `creator`、`work_type`、`medium`、`date` |
| `units/publications/` | `publication` | 已出版的书目身份文本 | book / paper / report / article | `authors`、`publication_type`、`published_date`、`identifier` |
| `units/archives/` | `archive` | 未刊手稿、书信、档案卷宗、档案集合 | correspondence / manuscript / record-series / collection / document | `archive_type`、`custodian`、`reference_code`、`date_range`、`extent`、`access_conditions` |
| `units/terms/` | `term` | 术语、概念、理论、指标名称 | concept / theory / metric / principle | `definition`、`domain`、`synonyms` |
| `units/procedures/` | `procedure` | 方法、流程、工艺、技能 | workflow / protocol / technique / prompt | `purpose`、`steps`、`inputs`、`outputs` |
| `units/events/` | `event` | 时点性发生项 | conference / release / incident | `date`、`location`、`participants`、`outcome` |
| `units/projects/` | `project` | 有目标、周期和产出的行动 | research / product / initiative | `goal`、`status`、`start_date`、`end_date`、`outputs` |
| `units/tools/` | `tool` | 软件、框架、平台、设备、仪器 | library / framework / platform / device | `tool_type`、`platform`、`version`、`license` |
| `units/datasets/` | `dataset` | 结构化数据、语料、数据库 | corpus / benchmark / database | `format`、`size`、`license`、`source`、`fields` |
| `units/models/` | `model` | 可计算或形式化的模型、算法 | language-model / statistical-model / formal-model | `model_type`、`architecture`、`training_data`、`performance` |

## 四、按需 Knowledge Units（2 类）

| 目录 | type | 启用条件 | 专有必填字段 |
|---|---|---|---|
| `units/standards/` | `standard` | 需要记录规范、法规、协议、接口标准的权威版本与适用范围 | `issuer`、`version`、`effective_date`、`scope`、`status` |
| `units/agents/` | `agent` | 需要把自主软件行动者作为一等对象，而不是普通工具 | `agent_type`、`capabilities`、`tools`、`memory`、`policy` |

未启用的类型目录可以保留为空，也可以删除；不因为目录存在就声称该类型已启用。

### 未归类池（`other`，不是类型）

`04-knowledge/other/` 是语义分析后的积累池，**不是第 19 类，也不是任何类型的 `sub_type`**。对象必须逐类尝试 16 个核心类型 + 2 个按需类型后仍无法归入，才可收录；不得写入 `type: other` 或 `sub_type: other`。

- 该池不计入类型覆盖，不进入 KU 查询，也不是 `units/` 下的目录。
- 每个对象必须记录来源、语义单元、`types_tried`、最接近的类型和拒绝理由。
- 达到阈值（**25 个同类项**，或 **23 个独立来源**）后触发一次类型涌现判断；结果为「新增类型 / 新增子类 / 并入现有类型 / 继续留池（写明理由）」四选一。未达阈值只积累，不做类型判断。
- 涌现结果写入记录的可选 `emergence` 字段，不覆盖单对象 `status`；契约见 `04-knowledge/other/README.md`。

## 五、Structure Nodes

| 目录 | node_type | 层级 | 角色 | 判断规则 |
|---|---|---|---|---|
| `structure/domains/` | `domain` | Level 1（必需） | 总问题域 | 一个知识库通常只有一个 domain |
| `structure/dimensions/`（按需创建） | `dimension` | Level 2（可选） | 分析维度 | 多个 theme 需要更高层组织时启用 |
| `structure/themes/`（按需创建） | `theme` | Level 3（可选） | 稳定问题群 | 多个 topic 长期共享问题域时启用 |
| `structure/topics/` | `topic` | Level 4（默认） | 可研究的具体问题 | KU 通过 `topic_memberships` 多对多提供材料 |

约束：

- structure node 不是 knowledge unit；能容纳多个 KU 的对象才提升为 structure node。
- `topic` 是默认组织单位；不要为了“好看”预建空 theme 或 dimension。
- 层级主轴为 `domain -> dimension -> theme -> topic`，中间层级按需跳过；结构变更由 `build-hierarchy` / `evolve-hierarchy` 生成 exact plan，人工批准后写回，不自动演化。

## 六、Assertion & Evidence 层

| 元素 | 存储 | 说明 |
|---|---|---|
| `claim` | `quality/claim-registry.yml` | 可被证据支持的断言 |
| `relation` | `quality/relations.yml` | KU 之间、KU 与 structure 之间的受控关系 |
| `evidence` | `quality/evidence/` | JSONL 或 JSON，记录来源、范围、匹配质量 |
| `verification` | `quality/verification-log.md` | 成功写回记录 |

`claim` 不是 knowledge unit。旧式 `concepts/`、`ideas/`、`propositions/`、`arguments/`、`techniques/`、`cases/` 不作为 KU 目录。

## 七、类型判定决策树

按顺序判断，命中即停：

```text
1. 是自然人？                                   -> person
2. 是家族、支系、世系等亲属群体？                 -> family
3. 是组织、机构、公司或社群（不含政治实体）？     -> institution
4. 是政治实体（国家、帝国、王国、城邦、殖民地等）？ -> polity
5. 是单体建筑、建筑群、纪念碑等人工建成结构？     -> building
6. 是地理/空间位置（城市、区域、遗址、自然地理）？ -> place
7. 是时点性发生项？                              -> event
8. 是有目标、周期和产出的持续行动？               -> project
9. 是规范、法规、协议或接口标准？                 -> standard（按需）
10. 是未刊手稿、书信、档案卷宗或档案集合？         -> archive
11. 是已出版的书目文本（书、论文、报告、文章）？   -> publication
12. 是不以执行任务为主要用途的创作/设计/媒体作品？ -> work
13. 是用于执行任务的软件、框架、平台、设备或仪器？ -> tool
14. 是结构化数据、语料或数据库？                  -> dataset
15. 是可运行/可计算、有参数或训练过程的模型/算法？ -> model
16. 是自主软件行动者？                            -> agent（按需）
17. 是可操作方法、流程、工艺或技能？               -> procedure
18. 是术语、概念、理论或指标名称？                 -> term
19. 仍无法归入？                                  -> 进入 04-knowledge/other/ 积累池；不设 type: other，不强行归类
```

## 八、歧义裁决

- **building vs place**：单体建筑、建筑群、纪念碑等人工建成结构用 `building`；城市、区域、遗址、自然地理和开放空间用 `place`。建筑通过 `location` 关联所在 place，不把建筑本身当作 place。
- **building vs work**：建筑实体用 `building`；独立雕塑、装置、平面作品、建筑设计图或设计模型用 `work`。建筑设计图纸、合同、施工记录等文献用 `archive`。
- **building vs institution**：博物馆、大学、政府办公楼等建筑实体用 `building`；使用或管理它的机构用 `institution`，两者用 relation 关联。
- **building vs project / event**：建造工程用 `project`；开工、落成、毁坏、迁建等时点性发生用 `event`；建成后的结构实体用 `building`。
- **family vs person**：亲属群体用 `family`；单个人物用 `person`。同姓、同族称谓或一次联姻都不自动证明成员关系；成员必须逐条有据。
- **family vs institution**：家族、支系、世系用 `family`；公司、基金会、政党、大学等组织用 `institution`。家族经营的机构另建 `institution`，用 relation 关联，不把机构成员自动写成家族成员。
- **family vs polity**：王朝、王室家族等亲属群体用 `family`；其统治的国家、帝国或城邦用 `polity`。同一名称同时指家族与政权时拆分建档。
- **archive vs publication**：未刊手稿、书信、档案卷宗、档案集合用 `archive`；已出版的书、论文、报告、文章用 `publication`。已出版文献的某一档案副本或收藏实例用 `archive`，并通过 relation 指向 `publication`。
- **archive vs institution**：档案、卷宗、文献集合本身用 `archive`；保管档案的图书馆、档案馆、博物馆用 `institution`，通过 `custodian` 关联。
- **archive vs work**：艺术作品、设计对象用 `work`；围绕作品的通信、草稿、合同、修复记录等文献材料用 `archive`。
- **polity vs place**：有政府、主权或治权、政体与领土范围的国家、帝国、王国、城邦、殖民地为 `polity`；城市、区域、遗址、建筑空间和自然地理为 `place`。同一名称兼具两者时按卡片主题择一；需要同时记录时拆成 `polity` 与 `place` 两个 KU，再用 relation 关联。
- **polity vs institution**：国家、帝国、城邦本身是 `polity`；政府、部委、政党、军队、大学、公司是 `institution`。政权更迭不自动创建新 `polity`，除非国家身份或宪法秩序发生实质变化；变化用 `existence_period` 与 relation 表达。
- **polity vs event**：革命、战争、条约、建国、解体是 `event`；作为持续政治实体的国家是 `polity`。
- **polity vs standard / publication**：宪法、法律、条约文本是 `standard` 或 `publication`；文本所建立或约束的国家是 `polity`。
- **work vs tool**：创作、设计、媒体、视觉对象用 `work`；用来执行任务的软件、框架、平台、设备用 `tool`。一个对象两者兼具时，按主要使用方式择一，另一个用 relation 表达。
- **publication vs standard**：普通书目文本用 `publication`；具有发布机构、版本、生效日期和规范效力的文本用 `standard`。标准文档本身可另建 `publication` 并通过 `document_ref` 关联。
- **model vs term**：可运行、可计算、有参数或训练过程的模型用 `model`；仅作为名称、定义或理论概念用 `term`。
- **project vs event**：有目标、周期和产出的持续行动用 `project`；时点性发生用 `event`。
- **agent vs tool**：有自主决策、工具、记忆或策略的行动者用 `agent`；被动工具用 `tool`。
- **dataset vs publication**：数据集合用语料/数据库用 `dataset`；文本用 `publication`。
- **work vs publication**：视觉、设计、媒体作品用 `work`；有书目身份的文本用 `publication`。

## 九、类型晋升与弃用

新增类型候选先从 `04-knowledge/other/` 的反复缺口形成：达到涌现阈值（**25 个同类项**，或 **23 个独立来源**）且涌现判断结果为 `new_type`，才写入 `01-domain/type-candidates.yml`，并必须同时满足：

1. 对象已证明无法用现有 16+2 类 + `sub_type` 清晰表达；
2. 新类型有独立语义角色，不只是现有类型的同义词；
3. 有明确目录、字段差异、关系约束和查询价值；
4. 有迁移映射和至少一个真实对象作为样本；
5. 经用户确认后，才修改 `AGENTS.md`、Skill、脚本和测试。

涌现判断为「新增子类」或「并入现有类型」时不走本晋升流程：前者直接在现有类型行补 `sub_type`，后者直接将对象重新归类并置 `status: resolved`。

弃用类型必须保留旧路径映射；不复制对象，不静默删除历史。

## 十、当前状态

- 核心正式类型：16/16
- 按需类型：2 个目录已预留，尚未启用
- 结构节点：domain / topic 已启用；dimension / theme 按需预留（未启用）
- 类型候选：0
- 未归类池：0 条
- 知识实例：0
