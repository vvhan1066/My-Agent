# 老师知识元分析包 × 本项目 v1.1 契约差异清单

- 日期：2026-11-17
- 性质：只读对照与校验记录；不改契约、taxonomy、现有卡、relations、predicates；不做 git 操作。
- 结论范围：只回答「两边字段/格式差在哪、18 张卡能否通过现有校验器」，不裁决最终采纳方案。

---

## 1. 材料与口径

### 1.1 本次读取的文件

**老师知识元分析包（只读）**

| 简称 | 路径 | 规模 |
|---|---|---|
| INFO | `D:/微信来的/xwechat_files/wxid_26vkrqn78ztt22_58b8/msg/file/2026-11/知识元分析(1)/INFO-KU/知识元内容与字段详细说明.md` | 515 行，八类完整写作示范 + 全部字段字典 |
| GUIDE | `D:/微信来的/xwechat_files/wxid_26vkrqn78ztt22_58b8/msg/file/2026-11/知识元分析(1)/PNP-KU/knowledge-unit-writing-guide.md` | 533 行，九类写作格式与现有示例 |
| CARDS | `.../PNP-KU/知识元/*.md` | 18 张成品卡（person×2、family×2、institution×2、place×2、work×2、archive×2、term×2、procedure×2、event×2） |

> 2026-11-17 补记：上述老师包已另有**只读副本**在 `docs/references/知识元分析/`（39/39 文件 SHA-256 一致，原微信目录不动），后续引用以仓库内副本为准；副本性质见该目录 `README.md`（外部参照材料，不是来源、不摄入、不建卡）。

**本项目基准（只读）**

| 简称 | 路径 | 版本/规模 |
|---|---|---|
| CONTRACT | `01-domain/knowledge-unit-field-contract.md` | v1.1，461 行，含 §7 类型专有字段、§11 evidence、§12 mention |
| TAXONOMY | `01-domain/taxonomy-registry.md` | v0.5，172 行，18 类与 sub_type |
| NAMING | `01-domain/naming-conventions.md` | v0.1，104 行 |
| UNITS | `04-knowledge/units/**/*.md` | 现有 14 张卡 |
| VALIDATOR | `scripts/validate_knowledge_unit.py` | Step 2 封版校验脚本 |

### 1.2 口径

1. 老师包**不登记为来源**：不写入 `02-sources/_catalog.md`，不复制进 `02-sources/`，不作为摄入数据，不参与 KU / 类型覆盖统计。本轮只读。
2. 对照基准固定为 CONTRACT v1.1 与 TAXONOMY v0.5。老师包的 INFO §11（第 499–506 行）自述其字段依据是另一仓库的 `knowledge-unit-field-contract.md v2.2`；GUIDE 开头（第 3–5 行）也自述「权威规则仍在原文件，本说明不另立规范」。因此这是**两条契约线的对照**，不是同一个 v1.x 的措辞差异。
3. 「老师有」指老师包明文规定或 18 卡实际出现的字段/结构；「v1.1 有」指 CONTRACT/TAXONOMY 明文规定或 14 张现有卡实际采用的字段/结构。每条都给出两边出处。
4. 建议栏只用「采纳 / 不采纳 / 待定」：采纳 = 建议本项目吸收；不采纳 = 建议不进入 v1.1；待定 = 现有材料不足或需产品/流程裁决，**不猜**。
5. 校验命令（全程 `-I` 隔离模式，UTF-8 环境变量）：

```bash
PYTHONUTF8=1 PYTHONIOENCODING=utf-8 \
C:/Users/Meaooy/.workbuddy/binaries/python/versions/3.13.12/python.exe \
-I scripts/validate_knowledge_unit.py "<卡的绝对路径>"
```

6. 校验器基线：对现有 14 张卡运行，**14/14 全部通过**（person 卡 26/26，其余 23/23）。这证明「18 卡失败」不是脚本对所有卡都判失败，而是老师卡与本项目卡确实不同构。

---

## 2. 老师有、v1.1 没有的条目

> 出处写法：`INFO §4.2（L95）` 表示 INFO 第 95 行；`GUIDE §2.1（L26）` 同理；`CARD18 frontmatter` 表示 18 卡 frontmatter。

| # | 条目 | 老师出处 | v1.1 现状 | 建议 | 理由 |
|---|---|---|---|---|---|
| T1 | `name_en` 英文/拉丁名独立字段 | INFO §4.1（L78）；GUIDE §2.1（L26）；18/18 卡 frontmatter 均有（如 CARD18 L3） | 无独立字段；§6.2 规定 `中文名（Original Name）` 或 `name_zh`/`name_original`，英文名并入 `title` 括注或 `aliases` | 待定 | 英文名对检索有价值，但 v1.1 已能用 `title` 括注 + `aliases` 承载；是否引入独立双语命名字段需先定命名体系，不宜单条采纳 |
| T2 | `evidence_status` 五值枚举（含 `partially_verified`） | INFO §4.2（L108）；GUIDE §2.2（L61） | 有 `verification_status` 七值（§4.1），无 `evidence_status` 字段，也无 `partially_verified` | 待定 | 字段职责与 `verification_status` 重叠，不应另建第二套状态；但 `partially_verified` 无精确对应（最接近 `tentative` 或 `source_backed_only`），映射落点需裁决，不能猜 |
| T3 | `sources` 结构化对象列表（每条含 citation / location / sentence_summary / original_quotes / evidence_ref） | INFO §5.1（L143–159）；GUIDE §2.1（L29–39）；18/18 卡 frontmatter | 只有 `source_refs: list[string]`（§4.5）承载路径定位；引文与证据放 §11 evidence JSONL；来源书目信息无字段 | 待定 | 这是**存储模型级**差异而非小字段：teacher 把来源书目、句意摘要、原文摘录都放在卡内，v1.1 把它们分散到 `source_refs` 与 §11。采哪套要整体裁决，不能只加一个 `sources` 键 |
| T4 | `sources[].sentence_summary` 句意摘要 | GUIDE §2.1（L32） | 无；§11 evidence 只有逐字 `quote` 与 `interpretation`，无句意摘要 | 不采纳 | 与 §11 `interpretation` 功能相近；摘要易与原文脱钩，v1.1 优先逐字引文 |
| T5 | `sources[].original_quotes[].source_span` / `.text` 原文摘录 | INFO §5.1（L152–155）；GUIDE §2.1（L33–35） | 无 frontmatter 引文；§11 evidence 用 `quote` + `location{start,end}` | 不采纳 | 原文引文应进 §11 evidence，避免同一事实在两处维护 |
| T6 | `sources[].evidence_ref` 嵌套定位（doc_id / source_file / chapter_id / chunk_id / line_start / line_end / source_file_status） | INFO §5.1（L150–155）；GUIDE §2.1（L36–39） | `source_refs` 用 `02-sources/<doc-id>/<file>#<loc>` 单字符串（§4.5）；§11 evidence 用 `source_ref` + `location{start,end}` | 不采纳 | 同一信息已有扁平路径 + 行号对象表达；再加嵌套结构会形成两套定位 |
| T7 | `sources[].url` 外部网页来源 | INFO §5.1（L149）；CARD14 L97–114（Wikipedia/Wikidata/Treccani/NGA 链接）；CARD14 L122/L124 正文（S1–S3、S8） | `source_refs` 只允许 `02-sources/` 真实路径（§4.5）；§11 `source_ref` 同；外部核验只体现在 `verification_status=externally_verified`，卡内无 URL 字段 | 待定 | v1.1 目前没有存放「外部核验 URL」的位置；但来源只读模型也不允许随意登记外部网页。需先定外部验证来源的落点 |
| T8 | `process_ref` 处理过程指针 | GUIDE §2.2（L49）；18/18 卡（如 CARD18 L39） | 无；§3.3 把验证日志、处理记录排除出 frontmatter | 不采纳 | 过程溯源归 `03-processing/`；INFO §7（L459）也主张操作记录不进知识卡。卡内存指针会把过程混入知识 |
| T9 | `tags` 检索标签 | INFO §4.2（L95）；GUIDE §2.2（L48） | 无；用 `topic_memberships` + `sub_type` 组织 | 不采纳 | 自由标签不受控，会与 taxonomy/topic 形成第二套分类；v1.1 原则是能用 `sub_type` 就不另造 |
| T10 | `confidence`（low/medium/high） | INFO §4.1（L83）；GUIDE §2.2（L50） | 无；用 `verification_status` 阶梯 + `verification_flags` | 不采纳 | 第二套「把握」刻度会与状态阶梯冲突；AGENTS 原则 7 要求状态诚实，不用单一分数代替证据 |
| T11 | `consensus`（tentative/confirmed/disputed） | INFO §4.1（L84）；GUIDE §2.2（L51） | 无；`tentative`/`confirmed`/`disputed` 已在 `verification_status` 内（§4.1） | 不采纳 | 完全被 `verification_status` 覆盖，另立会双写 |
| T12 | `review_due` 计划复核日期 | INFO §4.1（L87）；GUIDE §2.2（L54） | 无 | 待定 | 复核排期有治理价值，但 v1.1/verify 尚未定义复核周期与触发条件；先不写入，等流程定稿 |
| T13 | `version` 记录版本 | INFO §4.1（L88）；GUIDE §2.2（L56） | 无；用 `created`/`updated` + Git/验证日志追溯 | 不采纳 | GUIDE 自己也说「普通文档不强制填初稿版本」；v1.1 用 `updated` 与验证日志足够 |
| T14 | `verification_level` L1–L7 + `verification_methods` | INFO §4.2（L109–110）、§5.4（L195–209）；GUIDE §2.2（L52） | 无；只记 `verification_status`/`verification_flags`，方法细节预期进 `verification-log.md` | 待定 | L1–L7 是有用的核验方法分类，但 v1.1 尚未定义；且 INFO §5.4 自己强调「身份命中不能验证全部内容」，采纳前需先定口径 |
| T15 | 名称/译名扩展字段：`language_original`、`script_original`、`name_latinized`、`name_ascii`、`name_original_language`、`translation_status`、`translation_note`、`title_translation_*`、`academic_translation_status`、`avoid_translations`、`preferred_translation_note`、`term_zh_variants`、`name_confidence`、`name_review_note`、`authority_sources`、`disambiguation` | INFO §4.2（L96–107）、§4.3（L127–139） | 无这批字段；§6.2 只要求 `name_zh`/`name_original`，转写不确定写 `field_notes` | 不采纳 | 对个人知识库规模明显过度；译名确认流程尚未在 v1.1 定义，先由 `aliases` + `field_notes` 承载，避免字段爆炸 |
| T16 | `doc_id` 历史来源入口字段 | INFO §4.2（L97） | `doc_id` 已内嵌在 `source_refs` 路径（§4.5）与 §11 `source_ref` | 不采纳 | 已内嵌，单列会重复 |
| T17 | 层级编码字段：`primary_domain`、`secondary_domains`、`primary_dimension`、`secondary_dimensions`、`primary_theme`、`secondary_themes`、`role_in_theme`、`hierarchy_scope_note` | INFO §4.2（L111–119）、§5.3（L184–193） | 只有 `topic_memberships`；domain/theme 由 structure 层承载（AGENTS §二、TAXONOMY §五） | 不采纳 | 这些是 structure 层编码，不是 KU frontmatter 职责；v1.1 用 topic 路径聚合 |
| T18 | `topic_memberships` 子字段 `primary`（布尔）、`scope_note`，以及细分角色词表（key_person / key_institution / geographical_context / representative_work / source_publication / term_anchor / procedure / evidence_event / historical_context / boundary_case） | INFO §5.3（L188–192） | `topic_memberships[]` 只有 `topic` + `role ∈ {primary,supporting,mentioned}`（§4.4） | 不采纳 | `primary` 可由 `role=primary` 表达；`scope_note` 可写正文/`notes`。细分角色词表过宽，v1.1 的三值已够 |
| T19 | `relations` 内嵌 frontmatter（relation_type / target / evidence / evidence_ref / claim_id / confidence / relation_source / review_status / bidirectional_required / inverse_relation_type） | INFO §4.2（L120）、§5.2（L161–182）；GUIDE §2.2（L58）；8/18 卡仍有 `relations`（01/02/06/09/10/11/12/17） | 明确禁止：§3.3「`relation` 唯一权威位置是 `04-knowledge/quality/relations.yml`」，验收 §十；校验器检查 frontmatter 不含 relation/claim/evidence | 不采纳 | 与 v1.1 单事实源原则直接冲突；GUIDE 自己也把它标为「历史兼容字段，不是新写正式关系的入口」，属遗留而非应保留格式 |
| T20 | `weak_associations`（target / reason / confidence / evidence_gap） | INFO §4.2（L121）、§5.2（L177–180）；GUIDE §2.2（L59） | 无 | 待定 | 「弱联系」对研究线索有价值，但 v1.1 没有存放位置与验收口径；先放正文/`notes`，等关系层扩展再定 |
| T21 | `related` / `conflicts` 历史兼容字段 | INFO §4.2（L122–123） | 无；冲突用 `disputed` + `verification_flags` 表达（§4.1–4.2） | 不采纳 | INFO 自己标为历史兼容；v1.1 不引入第二套导航/冲突字段 |
| T22 | 双语正文（`**中文：**` / `**English:**` 成对描述） | GUIDE §3（L94–100）、§4 各类；18/18 卡均有（如 CARD18 L46–48） | §五只有中文五节，无双语要求；AGENTS 原则 1 为中文优先 | 不采纳 | 双语会翻倍维护成本，且两版容易漂移；英文名放 `title` 括注/`aliases` 即可 |
| T23 | `## 内容` 正文分区 + 字段表格（### 描述 / ### 名称 / ### 基本信息 / 类型条目组 / ### 本章相关内容） | GUIDE §3（L92–132）；18/18 卡（如 CARD18 L42–79、CARD14 L118–146） | §五固定五节：概述 / 要点 / 关系 / 来源 / 未解决项 | 不采纳（作为 v1.1 正文结构） | 与 v1.1 五节互斥；字段表格适合阅读，但不产生「一件事一条 + 行级证据」的可检索原子断言 |
| T24 | `## 关系与证据` 固定第二节（### 身份与外部链接 + ### 关系记录） | GUIDE §3（L117–127）、§6.1（L481–483）；18/18 卡（CARD18 L80–87、CARD14 L148–151） | 关系在 `## 关系`，来源在 `## 来源`；外部身份记录（QID/馆藏号/档号）无专用节 | 待定（仅「身份与外部链接」这一半） | v1.1 没有外部身份锚点字段；是否在 `## 关系` 内加身份子节需裁决；「关系记录」部分本身与 v1.1 `## 关系` 可对齐 |
| T25 | 每事实证据表格行（字段 / 内容 / 依据，S1 列） | GUIDE §3（L102–110）；CARD14 L128–136 | 行内证据标记 `[S#, L#]`（§6.4） | 不采纳 | 两种证据记法互斥；表格行会与 §11 evidence 重复，v1.1 选行内标记 |
| T26 | 卡内「验证状态 / 验证历史」正文小节 | INFO §3（L63–64）、§5.4（L195–209）；GUIDE §6.1 | 验证日志外置到 `04-knowledge/quality/verification-log.md`（§3.3） | 不采纳 | v1.1 已把验证日志定为唯一位置；卡内保留会形成第二记录源 |
| T27 | 9 类口径：building 并入 place 的 building 子类；institution 兼收「机构与政治实体」 | GUIDE 开头（L5）、§4 表（L158–170）；INFO 标题「八类」（L1） | 18 类；`building`、`polity` 为独立 type（§一、§七.6；TAXONOMY §三–四） | 不采纳 | v1.1 已给 building/polity 独立必填字段；把 building 降为 place 子类会丢 `construction_period`/`architect` 等字段，把 polity 并入 institution 会丢 `sovereignty_status` 等字段 |
| T28 | person 扩展字段：`birth_death`、`deathplace`、`period`、`domain`、`education`、`contribution_scope`、`major_contributions`、`key_publications`、`education_and_associations`、`awards`、`influenced_by`、`influences`、`family`、`research_boundary` | INFO §6.1（L219–241）；GUIDE §4.1（L176–187） | §7.1 只有 roles/affiliations/active_period 必填 + birth_date/birth_place/nationality/occupation/representative_works 推荐 | 待定 | 生卒（含卒年）、教育、奖项、影响、研究边界确有知识价值，但 v1.1 骨架未细化；需逐字段定，不能整包采纳 |
| T29 | institution 扩展字段：`functions`、`collections`、`representative_holdings`、`catalogue_identifiers`、`publishing_roles`、`access_conditions`、`digital_access`、`associated_persons`、`associated_works`、`preservation_role`、`geographic_boundary`、`academic_significance` | INFO §6.2（L249–271） | §7.2 为 org_type/founded/location 必填 + official_name/parent_institution/active_period/members 推荐 | 待定 | 馆藏、访问条件、保存角色对机构卡明显有用，但属专题细化；先不扩必填 |
| T30 | place 扩展字段：`modern_name`、`historical_names`、`country`、`coordinates`、`spatial_scope`、`administrative_context`、`subregions`、`historical_context`、`related_events`、`data_context`、`map_boundary`、`academic_significance` | INFO §6.3（L277–294） | §7.6 只有 place_type/region 骨架 | 待定 | 历史名称、坐标、行政语境价值高，但 v1.1 明说「骨架待专项细化」；且考古学年代值形式（§6.6）已另有限制 |
| T31 | work 扩展字段：`commissioner`、`year`、`dimensions`、`mass`、`current_location`、`visual_features`、`encoding`、`depicted_subject`、`intended_audience`、`cultural_context`、`design_analysis`、`critiques`、`instance_boundary` | INFO §6.4（L302–325） | §7.3 为 creator/work_type/medium/date 必填 + title_original/collection/format/image_assets/plate_no/credit 推荐 | 待定 | 图像分析字段与 v1.1 的 plate_no/credit 互补，但会显著扩大卡体；需专题定 |
| T32 | publication 扩展字段：`publisher`、`publication_place`、`edition`、`language`、`volume_issue`、`pages`、`doi`、`isbn`、`worldcat`、`contents`、`core_arguments`、`methodology`、`impact`、`citation_count`、`chicago_citation`、`apa_citation`、`chapter_contributor` | INFO §6.5（L333–360） | §7.6 为 authors/publication_type/published_date/identifier 骨架 | 待定 | 书目字段应细化，但 v1.1 尚无 publication 实例；等首个 publication 卡再定 |
| T33 | term 扩展字段：`characteristics`、`proposed_by`、`proposed_period`、`distinctions`、`examples`、`applications`、`theoretical_lineage`、`critiques`、`historical_context`、`reading_method`、`source_interpretation`、`term_zh`、`academic_translation_status` | INFO §6.6（L368–390） | §7.4 为 definition/domain/synonyms 必填 + term_original/scope_note/broader/narrower/related 推荐 | 待定 | `proposed_by`/`distinctions`/`examples` 对术语卡有用，但 v1.1 §7.5 已给观念子类少量字段，需合并裁决 |
| T34 | procedure 扩展字段：`operating_mechanism`、`constraints`、`quality_checks`、`materials_used`、`period_developed`、`developed_by`、`step_attribution`、`roles`、`example_works`、`predecessor_procedures`、`successor_procedures`、`significance` | INFO §6.7（L400–418） | §7.6 为 purpose/steps/inputs/outputs 骨架 | 待定 | INFO §6.7 明说 `operating_mechanism` 是 procedure 的核心知识；v1.1 骨架确实缺，但字段命名与 steps 结构需先统一 |
| T35 | event 扩展字段：`event_original`、`date_range`、`participant_roles`、`cause`、`process`、`key_dates`、`associated_works`、`associated_publications`、`source_basis`、`causation_boundary` | INFO §6.8（L428–444） | §7.6 为 date/location/participants/outcome 骨架 | 待定 | `cause`/`process`/`causation_boundary` 对事件卡价值高，也与 §11 evidence 边界呼应；但需先定 `date` vs `date_range` |
| T36 | archive 扩展条目：责任者、通信对象、成文时间/地点、版本、出版、保管、刊录与转引、相关研究 | GUIDE §4.6（L348–357） | §7.6 为 archive_type/custodian/reference_code/date_range/extent/access_conditions 骨架 | 待定 | 与 v1.1 骨架部分重叠；通信对象、版本、刊录等需专题细化 |
| T37 | family 扩展条目：称号与继承、赞助活动、财产与收藏、家族沿革 | GUIDE §4.2（L211–220） | §7.6 为 family_type/origin_place/active_period/members/marriages 骨架 | 待定 | 与 v1.1 骨架重叠度高；称号/赞助可先走 relations，不必都进字段 |
| T38 | `enrichment.jsonl` 内容表行机器记录（enrichment_id / ku_id / field / value / origin / evidence / occurrence_id / table_id / row_index / cells / unit_evidence_status 等） | GUIDE §6.3（L507–509） | 无；v1.1 用 `source_refs` + §11 evidence，不设内容表行机器记录 | 不采纳 | 这是 teacher 渲染字段表格的辅助机器数据，不是 KU frontmatter 职责；v1.1 不需要复制 |

**老师有、v1.1 没有：38 条**（T1–T38）。

---

## 3. v1.1 有、老师没有的条目

| # | 条目 | v1.1 出处 | 老师现状 | 建议 | 理由 |
|---|---|---|---|---|---|
| V1 | `id` = `ku-<type>-<slug>`，全局唯一、不复用 | CONTRACT §3.1（L48）、§2（L21–22）、§十（L376）；NAMING §四（L51） | 18/18 卡**无 `id`**；GUIDE §2.1 最小字段表不含 id；用文件名/`process_ref` 定位 | 采纳 | 稳定引用与 relations/evidence 端点都依赖 id；无 id 无法与 v1.1 关系层对接 |
| V2 | 文件名 = slug（小写 kebab-case，无数字/类型前缀） | CONTRACT §2（L20–22）；NAMING §四（L50–52） | 文件名为 `NN-type-slug.md`（如 `18-event-cardinal-...md`） | 采纳 | 校验器按 stem 推 id；带前缀会使期望 id 变成 `ku-event-18-event-...`，与 canonical 对象名不一致 |
| V3 | `sub_type` 必有键（值可为 `null`） | CONTRACT §3.1（L51）、§4.3（L117–121） | 18/18 卡无 `sub_type`；GUIDE §2.2（L47）仅「按需启用」 | 采纳 | 即使 null 也要有键，供类型内细分与 taxonomy 演进 |
| V4 | `summary` 一句话摘要（非空） | CONTRACT §3.1（L52）、§4.6（L154–158） | 无 `summary`；用 `### 描述` 段落 | 采纳 | 查询/索引需要稳定一句话；描述段落不能替代 |
| V5 | `aliases` 必有键（无则 `[]`） | CONTRACT §3.1（L53）、§4.6（L154–158） | 无顶层 `aliases`（0/18） | 采纳 | 译名/别名检索所需；无则空数组，成本低 |
| V6 | `topic_memberships` 必有键，多对多，`role ∈ {primary,supporting,mentioned}` | CONTRACT §3.1（L54）、§4.4（L123–133） | 0/18 有；GUIDE §2.2（L57）说结构未形成时不填 | 采纳（空 `[]`） | v1.1 要求键存在；空数组表示暂未挂载，不妨碍后续挂载 |
| V7 | `source_refs` 必有且非空，`doc_id` 必须真实存在于 `02-sources/` | CONTRACT §3.1（L55）、§4.5（L135–152） | 0/18 有 `source_refs`；用结构化 `sources`，且含外部 URL | 采纳（字段存在性） | 校验器与来源只读规则要求；与 T3 的 `sources` 模型冲突需整体裁决，不能只留一侧 |
| V8 | `verification_status` 七值状态阶梯（unverified < model_supported < source_backed_only < tentative < externally_verified < confirmed；disputed 正交） | CONTRACT §4.1（L89–108） | 用 `evidence_status`（5 值）+ 可选 `consensus`；无 `source_backed_only`/`tentative` 完整阶梯 | 采纳 | 状态诚实核心；teacher 双字段需合并，`partially_verified` 映射见 T2 |
| V9 | `missing_fields` 缺项清单 | CONTRACT §3.1（L59）、§4.7（L160–168） | 无；用正文「未查/不适用」散文 | 采纳 | 机器可查的缺项清单；避免正文「待补」掩盖不确定性 |
| V10 | `field_notes` 缺失/不确定原因 | CONTRACT §3.1（L60）、§4.7（L160–168） | 无；原因散落正文与 `process_ref` | 采纳 | 与 `missing_fields` 一一对应；当前原因无法被校验/查询聚合 |
| V11 | `source_count`（推荐；去重 `doc_id` 数） | CONTRACT §3.2（L68）、§4.5（L152）、§十（L379） | INFO §4.1（L85）提到，但 GUIDE §2.2（L55）说可派生；18 卡实际无 | 采纳（推荐字段） | 低成本一致性检查，v1.1 已列入验收 |
| V12 | `semantic_unit_refs`（推荐） | CONTRACT §3.2（L69） | 无；用 `process_ref` 指向处理过程 | 待定 | 依赖 v1.1 的 `semantic-units.jsonl` 管线；teacher 的 `process_ref` 是另一套标识，需先统一处理层 |
| V13 | `verification_flags`（推荐；缺口型 5 值：needs_evidence / weak_inference / external_not_found / unresolved / deferred） | CONTRACT §3.2（L71）、§4.2（L110–115） | 无；teacher 的「证据边界」散文未结构化 | 采纳 | 专门解释「为什么没晋级」；与状态阶梯配套 |
| V14 | `notes`（推荐） | CONTRACT §3.2（L72） | 无 | 采纳（可选） | 承接无法归入结构化字段的补充说明 |
| V15 | 正文固定五节：概述 / 要点 / 关系 / 来源 / 未解决项（顺序不变） | CONTRACT §五（L172–188）、§十（L377） | 18/18 卡只有 `## 内容` + `## 关系与证据` 两节 | 采纳 | v1.1 五节与校验器/查询契约绑定；teacher 内容模型需映射 |
| V16 | `## 要点` ≥3 条，一件事一条 | CONTRACT §五（L179）、§十（L378） | 用 `### 描述` + 字段表格，无 bullet 要点 | 采纳 | 可检索的原子断言；字段表格适合阅读但不适合逐条证据 |
| V17 | 证据标记 `[S#, L#]`（§6.4） | CONTRACT §6.4（L218–225）；VALIDATOR `MARK`（L42） | 用 `（S1–S3、S8）` 与 `original_quotes`；0/18 有 `[S#, L#]` | 待定（记法） | 两种记法都能追溯，但 v1.1 校验器只认 `[S#, L#]`；teacher 的括号引用常到来源级、非行级。改记法需权衡，不能简单说「校验器太严」 |
| V18 | `## 来源` 节，`S#` 与 `source_refs` 对应 | CONTRACT §五（L181）、§6.4（L223–225） | 来源在 frontmatter `sources`，正文无「来源」节；2 张 family 卡正文引 S1 但无来源节 | 采纳 | 卡内可读来源清单；也是校验器「来源节 S# 覆盖」的失败点 |
| V19 | `## 未解决项` 节（无则写「无」） | CONTRACT §五（L182） | 无专节；散见「证据边界」「研究线索」 | 采纳 | 与 `verification_flags`/`missing_fields` 呼应，避免不确定性被正文淹没 |
| V20 | `## 关系` 按宾语类型分组（≥1 个 `###` 组） | CONTRACT §五（L180）；VALIDATOR L151–153 | `## 关系与证据` 有 `### 身份与外部链接`/`### 关系记录`，但不是按宾语类型分组 | 采纳（迁移时） | v1.1 关系导航口径；teacher 的 `###` 是「身份/证据」分组，不是宾语类型 |
| V21 | 另外 9 类独立建模：`polity`、`building`、`publication`、`project`、`tool`、`dataset`、`model`、`standard`、`agent` | CONTRACT §一（L11）、§七.6（L335–354）；TAXONOMY §三–四（L36–64） | 只覆盖 9 类；building 归 place，institution 含政治实体 | 采纳（v1.1 侧） | v1.1 已启用 18 类并有专有字段；teacher 口径会导致 polity/building 无法落卡 |
| V22 | `building` 独立专有字段（building_type / location / construction_period / current_status / architect / commissioned_by） | CONTRACT §7.6（L343）；TAXONOMY §三（L44） | building 是 place 子类；其「建筑基本信息/营建参与者」分散在 place 卡 | 采纳（v1.1） | v1.1 已定义；teacher 的建筑子类字段与 v1.1 高度重合，可做映射 |
| V23 | 类型专有必填字段「键必须存在，值可为 null」+ 缺项进 `missing_fields`/`field_notes` | CONTRACT §4.7（L160–168）、§七（L265）；TAXONOMY 字段缺失政策（L25–34） | GUIDE §4（L156）「不要求每张卡全部填满」，且无 `missing_fields` 机制 | 采纳 | 只「缺就不写字段」会让校验/查询缺键；v1.1 要求键在、值可空 |
| V24 | `evidence` JSONL 9 字段（evidence_id / claim_id / source_ref / location / quote / interpretation / status / collected_at / collected_by） | CONTRACT §十一（L387–409） | 无该文件体系；原文摘录放在 `sources[].original_quotes` | 采纳（v1.1 侧） | v1.1 已把证据做成独立 append-only 层；两套并存会成第二事实源 |
| V25 | `mention` JSONL 9 字段（object_key / object_type_guess / source_ref / location / quote / role / why_not_admitted / status / created_at）+ 建卡四问 | CONTRACT §十二（L411–460） | 无对应文件/字段；teacher 用「候选定位」「关系候选入口」 | 采纳（v1.1 侧） | v1.1 已有 mention 池与四问；teacher 的候选记录不进入 KU，但需映射到 mentions.jsonl 口径 |
| V26 | work 专有 `work_type`（必填）、`plate_no`、`credit` | CONTRACT §7.3（L293–308） | INFO §6.4 有「作品类型」内容项与 `image_assets`，但无顶层 `work_type`/`plate_no`/`credit` | 采纳 | v1.1 必填与图版/版权规则已定；teacher 内容项可映射 |
| V27 | term 专有 `synonyms`（必填；无则 `[]`） | CONTRACT §7.4（L314–321） | INFO §6.6 有 `aliases`/`term_zh_variants`，无必填 `synonyms` | 采纳 | 必填键；无则空数组，成本低 |
| V28 | term 观念子类字段：`sub_type: concept/theory/principle` + `proponents`、`key_claims`、`counter_views` | CONTRACT §7.5（L323–333） | 无观念子类字段 | 待定 | v1.1 §7.5 为推荐字段；本轮老师 18 卡（altarpiece、caparra）不是观念卡，暂不适用，待出现观念卡再定 |

**v1.1 有、老师没有：28 条**（V1–V28）。

---

## 4. 18 张成品卡校验结果

### 4.1 总览

- 校验器：`scripts/validate_knowledge_unit.py`（只读）。
- 结果：**通过 0 张，失败 18 张**（0/18 全量通过）。
- 对照：现有 14 张项目卡 **14/14 通过**（person 26/26，其余 23/23），说明失败不是「脚本一律判错」，而是两种格式不同构。
- 失败项编号（下表用）：

| 代号 | 失败检查 | 含义 |
|---|---|---|
| A | 13 必有键齐全 | 缺 `id`、`sub_type`、`summary`、`aliases`、`topic_memberships`、`source_refs`、`verification_status`、`missing_fields`、`field_notes`（9 项，18/18 卡） |
| B | id = ku-\<type\>-\<slug\> 且 slug 与文件名一致 | 无 `id`；且文件带 `NN-type-` 前缀 |
| C | summary 非空 | 无 `summary` |
| D | verification_status 合法 | 无 `verification_status`（只有 `evidence_status`） |
| E | source_refs 非空 | 无 `source_refs`（只有 `sources`） |
| F | source_count = 去重 doc_id 数 | 无 `source_count`，无法与 0 个 doc_id 对上 |
| G | 正文五节齐且顺序正确 | 只有 `内容`、`关系与证据` 两节 |
| H | 要点 ≥3 条 | 无 `## 要点`，0 条 bullet |
| I | 全文标记 ≥3 | 无 `[S#, L#]` 标记，0 个 |
| J | 关系按宾语类型分组（≥1 个 `###` 组） | 无 `## 关系` 节，0 个分组 |
| K | frontmatter 不含 relation/claim/evidence | 8 张卡仍有 `relations` |
| L | person 专有必填存在：roles/affiliations/active_period | 2 张 person 卡三项全缺 |
| M | 来源节 S# 覆盖正文用到的 S# | 2 张 family 卡正文引 S1，但无「来源」节 |

### 4.2 逐卡结果

| # | 文件 | type | 通过/总数 | 失败项摘要 |
|---:|---|---|---|---|
| 01 | `01-person-francis-haskell.md` | person | 12/26 | A B C D E F G H I J K L×3 |
| 02 | `02-person-caravaggio.md` | person | 12/26 | A B C D E F G H I J K L×3 |
| 03 | `03-family-aldobrandini-family.md` | family | 12/23 | A B C D E F G H I J M |
| 04 | `04-family-borghese-family.md` | family | 12/23 | A B C D E F G H I J M |
| 05 | `05-institution-accademia-di-san-luca.md` | institution | 13/23 | A B C D E F G H I J |
| 06 | `06-institution-museo-correr.md` | institution | 12/23 | A B C D E F G H I J K |
| 07 | `07-place-rome.md` | place | 13/23 | A B C D E F G H I J |
| 08 | `08-place-venice.md` | place | 13/23 | A B C D E F G H I J |
| 09 | `09-work-monument-to-doge-giovanni-pesaro.md` | work | 12/23 | A B C D E F G H I J K |
| 10 | `10-work-van-dyck-cardinal-bentivoglio.md` | work | 12/23 | A B C D E F G H I J K |
| 11 | `11-archive-patrons-and-painters.md` | archive | 12/23 | A B C D E F G H I J K |
| 12 | `12-archive-montaiglon-academy-correspondence.md` | archive | 12/23 | A B C D E F G H I J K |
| 13 | `13-term-altarpiece.md` | term | 13/23 | A B C D E F G H I J |
| 14 | `14-term-caparra.md` | term | 13/23 | A B C D E F G H I J |
| 15 | `15-procedure-commission-contracting.md` | procedure | 13/23 | A B C D E F G H I J |
| 16 | `16-procedure-commission-payment.md` | procedure | 13/23 | A B C D E F G H I J |
| 17 | `17-event-guercino-iconography-query-1665.md` | event | 12/23 | A B C D E F G H I J K |
| 18 | `18-event-cardinal-antonio-medieval-joust-piazza-navona-1634.md` | event | 13/23 | A B C D E F G H I J |

### 4.3 是「校验器太严」还是「格式确实不同」

**总判断：格式确实不同（契约级差异），不是校验器误报。** 依据如下：

1. **同一校验器对现有 14 张卡全通过**（person 26/26，其余 23/23）。若是「太严」，项目自己的卡也应失败。
2. 18/18 卡的失败项高度一致（A–J 为全员共有），且每一项都能在 CONTRACT 找到明文要求：必有键（§3.1）、id/slug（§2、§3.1）、五节（§五）、`[S#, L#]`（§6.4）、关系分组（§五）、不放 relations（§3.3）。不是边界误判，而是老师卡整体采用另一套 schema。
3. 老师卡自身是**合法 Markdown + 合法 YAML**：YAML 可解析、`type` 属 18 类、`title` 非空、`created`/`updated` 日期格式正确，这些检查全部 PASS。失败集中在字段名、正文结构、证据记法，不是文件损坏。

逐项归类：

| 失败项 | 归因 | 依据 |
|---|---|---|
| A 必有键 | **格式确实不同**（schema 不同） | 老师 GUIDE §2.1 最小字段只有 title/name_en/type/evidence_status/sources/created/updated；18 卡 frontmatter 键集合为 `{title,name_en,type,evidence_status,sources,created,updated,process_ref,relations}`，与 v1.1 的 13 键是两套字段表 |
| B id / slug | **命名/格式约定不同** | 老师用 `NN-type-slug.md` 且无 `id`；v1.1 §2 要求文件名即 slug、`id=ku-<type>-<slug>`。这不是校验器临时加严，是两种命名制度 |
| C/D/E/F summary、verification_status、source_refs、source_count | **格式确实不同**（schema 不同） | 老师用 `evidence_status`（INFO §4.2 L108）+ `sources`（INFO §5.1），v1.1 用 `verification_status` + `source_refs` + `source_count` |
| G 正文五节 | **格式确实不同**（正文模型不同） | 18/18 卡只有 `## 内容`、`## 关系与证据`（grep 唯一 h2 结果），对应 GUIDE §3；v1.1 §五要求五节 |
| H 要点 ≥3 | **格式确实不同** | 老师用 `### 描述` + 字段表格，不写 bullet 要点（GUIDE §3）；v1.1 §五要求「一件事一条」 |
| I `[S#, L#]` | **格式确实不同（记法不同），但校验器确有一处记法绑定** | 11 张卡用 `（S1–S3、S8）`，2 张用 `[S1]`，0 张用 `[S#, L#]`；老师证据放在 `original_quotes.source_span`。v1.1 §6.4 只认 `[S#, L#]`。说「太严」不准确——是两套记法，但校验器确实不识别老师记法，迁移需转写 |
| J 关系分组 | **格式确实不同** | 老师 `## 关系与证据` 下用 `### 身份与外部链接`/`### 关系记录`；v1.1 `## 关系` 要求按宾语类型分组 |
| K 含 relations | **契约口径冲突**（老师遗留字段） | 8/18 卡 frontmatter 仍有 `relations`；v1.1 §3.3 明确禁止。GUIDE §2.2（L58）自己也标为「历史兼容字段」，属遗留而非老师主张的新格式 |
| L person 专有字段 | **格式确实不同** | 老师 person 卡把身份/履历放正文 `### 姓名与身份`、`### 训练及职业履历`；v1.1 §7.1 要求顶层 `roles`/`affiliations`/`active_period` 键（值可 null）。2 张卡三项全缺 |
| M 来源节 S# | **格式确实不同 + 老师卡的内部不一致** | 03/04 卡正文用了 `[S1,` 式引用，但全文只有 `## 关系与证据`，没有 v1.1 的 `## 来源` 节；v1.1 需要来源节列出 S#。这是 teacher 正文引用风格与 v1.1 来源节制度不匹配 |

还需指出两个「不能当作内容质量结论」的校验假象：

- 「要点每条带 `[S#, L#]`」在 H 已为 0 条 bullet 的情况下**空真通过**（`all([])` 为真），不能解读为「老师证据合规」。
- 「全文标记 ≥3」只统计 `[S#, L#]`，老师 `（S1–S3）` 与 `original_quotes` 里的行段不计入；这是记法绑定，不是老师没有证据。

**小结**：18 张卡的内容并非空壳（有描述、字段表、原文摘录、来源书目），但**没有一张能通过 v1.1 校验器**；失败原因是 `id/文件名`、frontmatter 字段表、正文五节、证据记法四类制度差异，不能笼统归为「校验器太严」。

---

## 5. 结论与建议优先级（不改契约，只出清单）

### 5.1 条目数

- 老师有、v1.1 没有：**38 条**（T1–T38）。
- v1.1 有、老师没有：**28 条**（V1–V28）。
- 18 张卡：**通过 0，失败 18**。

### 5.2 最值得优先裁决的 5 条

1. **id / 文件名 / slug 规则（V1、V2）**——影响全部 18 卡，也影响 relations、evidence、mention 的端点引用。这是迁移的第一道门，且没有替代路径。
2. **来源存储模型：扁平 `source_refs`（V7）vs 结构化 `sources` + 卡内 `original_quotes`（T3–T7、V24）**——决定后续是「字段改名」还是「换存储层」。两套不能并存，否则形成第二事实源。
3. **正文模型与证据记法：五节 + `[S#, L#]`（V15–V20、T23–T25）vs 内容/关系与证据 + `（S#）` 引用**——直接决定校验器能否通过、查询能否逐条引用；也是 18 卡失败的最大共同面。
4. **类型体系：18 类（V21、V22）vs 9 类且 building 归 place、institution 含 polity（T27）**——决定 building/polity/publication 等对象能否按 v1.1 落卡；v1.1 已给独立专有字段，退回 9 类会丢字段。
5. **验证状态模型：`verification_status`+`verification_flags`（V8、V13）vs `evidence_status`+`consensus`+`verification_level`（T2、T11、T14）**——决定状态诚实口径与 `partially_verified` 的落点；涉及能否把老师已有核验记录无损映射。

### 5.3 把握不足、标为待定的条目

以下条目现有材料不足以裁决，本轮**不猜**：

- **T2** `evidence_status` / `partially_verified` 到 v1.1 七值阶梯的精确映射。
- **T3、V7** 来源存储模型（扁平 vs 结构化）——整体架构选择。
- **T7** 外部网页核验 URL 在 v1.1 中的存放位置。
- **T12** `review_due` 复核周期是否需要、放在哪层。
- **T14** `verification_level` L1–L7 与 `verification_methods` 是否进入 v1.1。
- **T15/T16** 名称/译名扩展字段是否值得单独建字段（本轮倾向不采纳，但保留待定观察）。
- **T20** `weak_associations` 的存放与验收口径。
- **T24** `## 关系与证据` 中「身份与外部链接」这一半是否需要在 v1.1 增子节。
- **T28–T37** 各类型扩展字段——多数有知识价值，但需要按类型专项细化，不能整包采纳。
- **V12** `semantic_unit_refs` vs teacher `process_ref` 的处理层标识统一。
- **V17** 证据记法 `[S#, L#]` vs `（S1–S3）` 的最终选择。
- **V28** 观念子类字段（proponents/key_claims/counter_views）是否适用于本轮非观念卡。

### 5.4 边界声明

- 本文件只出差异清单与校验记录，**未修改** CONTRACT、TAXONOMY、`04-knowledge/units/`、`relations`、`predicates`。
- 老师包未登记为来源、未复制进 `02-sources/`、未作为摄入数据。
- 18 卡的校验为只读运行；临时分析脚本在系统临时目录，未留在仓库。

---

## 6. 差异成因三分类（2026-11-17 补记）

> 第 2、3 节的「建议」列回答「要不要吸收」；本节回答另一个问题：「这条差异是**怎么来的**」。两者不能混用——把版本线与类目口径造成的差异当成「该采纳的格式差异」，会白改契约。

### 6.1 三类判据

| 类别 | 识别特征 | 正确处理 | 不构成 |
|---|---|---|---|
| **A. 版本演进 / 设计线差异** | 同一职责在两边都有，只是字段名、载体位置或正文分区不同（如状态字段、来源存储、证据记法、关系存放位置） | 写**映射表**：一条记录「对方 X ↔ 我方 Y」，迁移时转写 | 不构成契约变更理由，也不说明谁落后 |
| **B. 类目口径差异** | 源于类型覆盖范围或建模职责不同（9 类 vs 18 类、层级编码归属、各类型扩展字段的量级） | 明确「不兼容 + 映射边界」，或在专项细化时再议 | 不构成「我方漏了字段」 |
| **C. 真正该采纳的差异** | 我方确实缺、且与版本线、类目口径都无关；是**能力缺口**而非**表达差异** | 走 `system-upgrade` 候选 → 用户批准 → 生效 | 不构成「随手补字段」 |

**方向不可判定**：老师包自述依据另一仓库的 `knowledge-unit-field-contract.md` v2.2，与本文 v1.1 之间没有可查的共同版本历史。因此本节只按「职责是否相同」归类，**不判断哪一方更新**；把它说成「版本落后」没有依据。

### 6.2 逐条归类

**A 类 — 版本演进 / 设计线差异（40 条，处理＝映射，不改契约）**

- T：T2、T3、T4、T5、T6、T8、T10、T11、T13、T16、T19、T21、T22、T23、T24（后半「关系记录」）、T25、T26、T38
- V：V1–V20、V24、V25
- 说明：这批是两套 schema 的对应关系——`evidence_status` ↔ `verification_status`、`sources`+`original_quotes` ↔ `source_refs`+§11 evidence、卡内 `relations` ↔ `relations.yml`、`内容/关系与证据` 两节 ↔ 五节、`（S#）` ↔ `[S#, L#]`。对应关系成立即可，不需要任何一方改契约；V1–V20 是**对方卡向我方格式迁移的目标清单**，不是待吸收的新特性。

**B 类 — 类目口径差异（21 条，处理＝明确不兼容或专项再议）**

- T：T9、T15、T17、T18、T27、T28–T37
- V：V21、V22、V23、V26、V27、V28
- 说明：`tags` 与细分角色词表属「分类口径」；`building` 归 place、`institution` 兼收政治实体属「9 类口径」；T28–T37 的字段量级是按其 9 类骨架铺开的，与 v1.1 的 18 类骨架不可逐条对齐。V21/V22/V26/V27 的方向是「v1.1 已定、对方需映射」，同样不改契约。

**C 类 — 真正该采纳的差异（6 条，均需先定口径，本轮全部保持待定）**

| # | 缺口 | 为什么属「能力缺口」而非「表达差异」 | 前置条件 |
|---|---|---|---|
| T7 | 外部核验 URL 无存放位置 | v1.1 只有 `externally_verified` 状态，没有记录「核验了哪个外部来源」的地方——这是信息丢失，不是换个字段名 | 先定「外部验证来源」是否允许登记、登记在哪层 |
| T12 | `review_due` 复核排期 | 两套体系都没有；属治理能力缺失 | 先定复核周期与触发条件 |
| T14 | `verification_level` L1–L7 + 核验方法 | 我方只有状态结果，没有方法分类；同一状态可能来自完全不同的核验强度 | 先定口径（INFO §5.4 自己已提醒「身份命中≠内容验证」） |
| T20 | `weak_associations` | 弱联系无处可放，只能写进正文散文，等于不可查询 | 先定关系层扩展方案与验收口径 |
| T1 | `name_en` 独立双语命名字段 | 现靠 `title` 括注 + `aliases`，检索与排序成本高 | 先定命名体系（与 T15 分开裁） |
| T24（前半） | 「身份与外部链接」子节 | QID / 馆藏号 / 档号这类外部身份锚点，v1.1 正文与字段都无位置 | 与 T7 合并裁决 |

> T24 按两半分别归入 A 类与 C 类，故条目数合计 67 个「半条目」对应 66 条差异。

### 6.3 对第 5.2 节「5 条优先项」的重新定位

- **V1、V2（id / 文件名 / slug）**→ A 类。这是**迁移要求**，不是契约变更：v1.1 侧规则已定，要裁决的是「是否要求对方卡迁移到本库」。
- **T3 / V7（来源存储模型）**→ A 类。要裁决的是「我方是否再提供结构化来源字段」这一设计线选择，与版本新旧无关；两套并存的成本才是真问题。
- **V15–V20 / T23–T25（正文与证据记法）**→ A 类。记法差异可通过转写消除，校验器只认 `[S#, L#]` 属实现约束，不属「对方格式不合法」。
- **T27（9 类 vs 18 类）**→ B 类。v1.1 已给 `building` / `polity` 独立字段，退回 9 类会丢字段；结论是「不兼容，按映射处理」。
- **T2 / V8 / T14（验证状态模型）**→ A 类（字段映射）+ C 类（L1–L7 是否引入）。两件事必须拆开裁：映射是转写工作，L1–L7 是能力扩展。

### 6.4 本轮含义

1. **没有任何一条差异需要立刻改契约。** A 类靠映射表解决，B 类明确不兼容，C 类 6 条都卡在「口径未定」，且都不影响现有 14 张卡与 18 张老师卡的可用性判断。
2. 给用户的裁决问题因此收敛为三类：**迁移策略**（对方卡要不要转写到 v1.1 格式）、**映射表确认**（A 类 40 条的对应关系是否成立）、**能力扩展**（C 类 6 条是否立项，以及先后顺序）。
3. 若将来采纳 C 类中的任一条，必须走 `system-upgrade`：先改契约 → 再用数据 → 全量重跑校验；不得先加字段后补校验。
4. 本节只增加分析视角，**未改动第 2、3 节的任何建议值，也未改动契约**。

---

## 7. 用户裁决（2026-11-17）

### 7.1 映射表正式化

6.2 节 A 类的对应关系**经用户确认成立**，作为正式「跨格式映射表」存档于本文件。今后凡涉及老师格式与本库格式的转写，一律照此表执行，**不再逐条重议**。新增条目须按 `system-upgrade` 流程补入后再使用。

### 7.2 迁移策略：不迁移

18 张老师卡保持只读参照，**不转写、不入库**。理由：

1. 外领域内容（欧洲艺术史）会冲淡现有 14 张卡的主题结构；
2. 老师卡引用的来源不在本项目 `02-sources/`，迁移必先登记底本，成本远超收益；
3. 格式价值已通过本清单收割完毕，卡的**内容**价值与本库主题无关。

将来若研究确需其中某个对象，走正规摄入流程（把对应底本登记为来源），**不搬卡**。

### 7.3 立项：外部核验来源与身份锚点的存放位置

T7 + T24（前半）合并立项，方案约束已定：优先复用 `verification-log.md`，不新增 frontmatter 字段。最小方案草案见 `06-runtime/governance/2026-11-17-external-verification-draft.md`，**已于 2026-11-17 批准并落地**（0 字段变更；压测结论 `partial`，未晋级）。

### 7.4 搁置与触发条件（观察清单）

以下 5 条本轮不立项，各自挂一个触发条件；触发条件满足时重新进入裁决，不自动实施。

| # | 条目 | 触发条件 |
|---|---|---|
| T12 | `review_due` 复核排期 | `verify` 定义复核周期时一并裁决 |
| T14 | `verification_level` L1–L7 与核验方法分类 | **首次真实执行外部核验时**（届时 `verification-log.md` 已有 `verification_level` 列，可作为落点基础） |
| T20 | `weak_associations` 弱联系 | 关系层出现**第二类**真实弱联系需求时 |
| T1 | `name_en` 独立双语命名字段 | 卡量超过 **50** 张、且 `aliases` 检索出现实际不便时 |
| T24 后半 | 「关系记录」子节 | 已随 7.1 映射表处理，不再单列 |

### 7.5 边界

本节只记录裁决结果，**未改动契约、taxonomy、卡片、关系与谓词**；T7 立项产物目前只是草案，未落地。
