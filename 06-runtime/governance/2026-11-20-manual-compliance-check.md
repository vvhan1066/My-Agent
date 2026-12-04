# 《知识蒸馏系统搭建手册》× My-Agent v1.0 核对报告

- 日期：2026-11-20
- 性质：只读核对。**未改**契约、taxonomy、predicates、现有卡与 relations；未做 git 操作。
- 手册版本：`D:/微信来的/.../2026-11/知识蒸馏系统搭建手册(1).md`（45,518 字节，1091 行，15 类版）
- 被核对对象：`MyAgent-vvhan` @ `521a05a`（v1.0，169 个受版本控制文件，54 个 unittest 全绿，`audit_repo.py` 13 项检查）
- 与既有文档的关系：`2026-11-17-contract-diff.md` 对的是**老师的知识元分析包（18 张成品卡 + 写作说明）**；本报告对的是**手册（系统规格）**。两份互补，不互相替代。

---

## 0. 一句话结论

**骨架同源，接口不同。** 手册的七步搭建顺序、Agent/脚本分工、来源只读、状态派生、单源封顶、进池不删除这几条硬骨头，My-Agent 都落到了；但凡是「会被老师拿尺子量」的地方——类型清单、判定顺序、元数据 14 项、正文五节、证据 9 列、谓词表——两边是**两套口径**，不是措辞差异。按手册验收，现有卡过不了；按现有契约验收，手册的例子也过不了。

---

## 1. 结论计数

| 判定 | 数量 | 含义 |
|---|---:|---|
| ✅ 一致 / 等价改写 | 12 | 要求达到，落点或名称不同 |
| ⚠ 偏离 | 8 | 有意为之，需向老师说明理由 |
| ❌ 缺失 | 7 | 手册有明确要求，仓库无对应机制 |
| ⛔ 硬冲突 | 5 | 两边不可能同时成立，必须裁决 |

---

## 2. 五项硬冲突（需先裁决，再谈修改）

### K1 类型集合与判定顺序

| | 手册 | My-Agent |
|---|---|---|
| 类型 | 15 类（人物/家族/机构/政治主体/**文明**/**文化**/地点/建筑/作品/出版物/档案/术语/**观念**/事件/工序） | 18 类（16 核心 + 2 按需）：person family institution polity building place work publication archive term procedure event project tool dataset model standard agent |
| 观念 | 独立第 13 类，「需一个以上术语才能说清的思想整体」 | **降为 `term` 的 `sub_type`**（concept / theory / principle），并明令禁止 `concepts/`、`ideas/` 目录（AGENTS.md L103、契约 §7.5） |
| 文明 / 文化 | 独立第 5、6 类 | **无对应**，只能塞进 polity / institution / term 的 `sub_type` |
| 判定顺序 | **知识种类优先**：①术语 → ②观念 → ③工序 → ④事件 → ⑤集体 → ⑥地点 → ⑦建筑 → ⑧作品 → ⑨文本 → ⑩人物（手册 L236–253） | **对象种类优先**：①person → ②family → ③institution → ④polity → ⑤building → ⑥place → ⑦event → …（taxonomy §七） |

**后果**：同一段文本会判出不同类型。例：手册里「统计图解法」先问「一个词可下定义？→ 术语」，仓库里先问「是自然人/家族/机构？」，落到 procedure 或 work。**这不是精度问题，是分类学路线不同。**

### K2 谓词表与 `associated_with` 禁令

| | 手册 | My-Agent |
|---|---|---|
| 规模 | **44 个正向谓词**，未列入不得使用 | **5 个已批准**：`instantiates`、`named_after`、`associated_with`、`successor_of`、`depends_on` |
| 泛关联词 | `related_to`、`associated_with` **一律禁止**（手册 L451） | `associated_with` **已批准并实际使用**（rel-20261117-003 等） |

**后果**：仓库里现有的弱关联边，在手册口径下是非法边。要么删/降级，要么在报告里写明「本地扩展并说明强度差异」——predicates.yml 里已有 `local_extension_reason`，可直接引用来向老师交代。

### K3 证据记录 9 列 vs 9 字段

| 手册 9 列（L376） | My-Agent 9 字段（契约 §11） | 差异 |
|---|---|---|
| `evidence_id` | `evidence_id` | ✅ |
| `ku_id` | — | 缺（靠 location 与 source_refs 对齐，契约 §11 规则 3） |
| `field` | — | **缺**（无法按字段统计证据覆盖） |
| `source_id` | `source_ref` | 等价 |
| `source_span` | `location {start,end}` | 行号化，更机械；手册允许「章/印刷页/小节」 |
| `original_quote` | `quote` | 仓库要求**一律逐字子串**；手册允许外部网页「按需摘引」 |
| `claim_scope` | — | **缺**（entity_identity_only / basic_fact / bibliographic_fact / source_claim / interpretive_claim） |
| `independence_group` | — | **缺**（独立性只在 `02-sources/_catalog.md` 的 g1/g2 上） |
| `accessed_date` | — | 缺 |
| — | `interpretation`、`status`、`collected_at`、`collected_by`、`claim_id` | 手册没有 |

**后果**：「单源一律封顶 source_backed」这条规则，仓库只能靠 `verify` apply 人工把关，**机器算不出来**，因为缺 `claim_scope` 与 `independence_group` 两个输入。

### K4 准入四问 + 认识论角色

| | 手册 | My-Agent |
|---|---|---|
| 四问 | 断言问 / 端点问 / 区分问 / **角色问（硬闸门）** | 对象性 A1 / 可写性 A2 / 字段完备性 A3 / 断言性质 A4（契约 §12.2） |
| 角色层 | 7 个角色：`subject` `actor` `context` `source_document`（可建卡）/ `mention_only` `subject_matter` `apparatus`（一律 reject） | **无角色层**；`person.roles` 是职业角色（researcher/professor），语义不同 |

**后果**：手册第 4 问是「不看内容只看角色」的一刀切闸门；仓库把角色问题拆进了 A1（对象性）和 A4（断言性质），判定路径更长，且**没有「作品题材 / 学术装置」这两个拒收口径**。

### K5 元数据封闭性

| | 手册 | My-Agent |
|---|---|---|
| 项数 | **14 项，全局统一** | **13 个必有键** |
| 硬规则 | 「任何类型不得新增元数据字段；类型专有信息写内容」（L324） | 自行新增 `summary`、`topic_memberships`、`missing_fields`、`field_notes` 4 个键 |

逐项差异：

| 手册字段 | My-Agent | 说明 |
|---|---|---|
| `title` / `name_en` | `title`（`中文名（English）` 合一） | 等价，但拆/合不同 |
| `type` / `sub_type` / `aliases` | 同名 | ✅ |
| `sources`（citation/location/doc_id） | `source_refs`（路径 + `#L`） | 结构不同 |
| `created` / `updated`（updated 是**列表**：日期+摘要） | `created` / `updated`（单日期） | 仓库丢了更新摘要 |
| `status`（active / superseded） | **无** | 缺生命周期，卡片废弃无出口 |
| `conflicts`（异文与依据） | **无**（散在 `## 未解决项` / `field_notes`） | 缺结构化冲突位 |
| `evidence_status`（派生） | `verification_status` | 等价，取值体系不同（见 B3） |
| `confidence`（派生，low/medium/high） | **无** | ⚠ `relations.yml` 把 `source_backed_only` 填进了 `confidence` 字段，属字段误用 |
| `links`（Wikidata/Wikipedia/权威库） | **无** | 外部锚点无处存 |
| `location`（粗粒度所在地） | 只在部分类型专有字段里有 | 不统一 |

---

## 3. 八项偏离（可解释，但要在报告里交代）

| # | 手册 | My-Agent | 影响 |
|---|---|---|---|
| B1 | 正文五节：**描述 / 知识主体 / 来源语境 / 评价与争议 / 关系** | **概述 / 要点 / 关系 / 来源 / 未解决项**（契约 §五） | 两边「五节」不同名不同义。仓库的「要点≥3 条且每条带证据」是手册没有的硬约束；手册的「来源语境」「评价与争议」仓库没有 |
| B2 | 状态 4 级：unverified → source_backed → partially_verified → externally_verified | 6 级 + disputed：unverified < model_supported < source_backed_only < tentative < externally_verified < confirmed | 仓库更细，但**没有 partially_verified**（≥2 独立分组）这一档，导致「部分核实」无处表达 |
| B3 | 类型专有字段：人物 21 / 机构 12 / 作品 20 / 术语 13 / 观念 18 | 人物 8 / 机构 7 / 作品 10 / 术语 8 / 概念 5 | 字段覆盖度约为手册的 40–60%，是「调试字段」最容易被追问的地方 |
| B4 | 发现五层全序 KU→Topic→Theme→Dimension→Domain，多对多网状 | 同样五层，但默认只跑 `domain → topic → KU`，dimension/theme「按需启用，不预设空层级」 | 层级集合一致，启用策略不同 |
| B5 | 脚本 23 个（validate/status/index/graph/structure_build/check_pipeline/verify_fullmd/semantic_review…） | 9 个（validate_knowledge_unit、check_evidence_log、audit_repo、write_health、build_output_index、build_knowledge_graph_data、verify_apply_evidence、link_client_skills + 测试） | 用户已定「脚本按需，不照搬 41 个」。仓库多出 6 个门禁脚本；`graph` 投影生成器 2026-11-20 已补（原属按需第 11 项），`status` 由 `write_health` 承担 |
| B6 | 五个语义任务：阅读提炼 / 补足 / 验证 / 发现 / 呈现 | 18 个 leaf Skill 承载（ingest / enrich / verify / build+evolve-hierarchy+synthesize / query+compose+knowledge-graph） | 需要一张映射表，否则老师会认为「没有工作流」 |
| B7 | 补足要标 `origin: external`，与原书来源分开 | 无 `origin` 字段 | 外部补写与原文证据混在同一个 evidence JSONL 里 |
| B8 | 证据标记 `[S1，L338]`（全角逗号）、`[S1，L338–340]` | `[S1, L12]`（半角） | 纯格式，改起来最便宜 |

---

## 4. 七项缺失

| # | 手册要求 | 现状 | 后果 |
|---|---|---|---|
| C1 | 认识论角色层（7 角色，4 拒收） | 无 | 准入判定少一刀，`mention_only / subject_matter / apparatus` 只能靠 A1/A4 间接挡 |
| C2 | `claim_scope` 五级 | 无 | 单源封顶无法机器核算（见 K3） |
| C3 | 关系门禁 `_relation_reviews.jsonl`：`verdict` + `reviewed` + 断言指纹 | 无；`audit_repo` 只查「谓词已登记且 approved」 | 关系一旦写了就是正式边，无「pending」状态 |
| C4 | `confidence` low/medium/high（派生） | 无字段；`relations.yml` 拿状态值顶替 | 置信度与证据状态混为一谈 |
| C5 | 新增/修改 KU 攒够 **20 个**触发增量发现；structure 有 dormant → revived 生命周期 | 无 20 KU 阈值；类型涌现阈值是 **25 同类 / 23 独立来源**；无休眠态 | 「什么时候该做知识发现」没有触发线 |
| C6 | 独立性分组 **6 组**枚举（wikimedia / book_<doc_id> / authority_record / scholarly_independent / archive_original / independent_web） | 只有 `_catalog.md` 的 g1/g2 抽象分组 + health 口径一句「同组多章节不构成独立佐证」 | 「同组不算独立第二来源」这条规则没有可校验的载体 |
| C7 | 检查两档：`check_pipeline.py --semantic`（支持未核准也非零）/ `--transcription`（转写疑点） | `audit_repo.py` 13 项 + `check_evidence_log.py`（K11）+ `write_health.py` | 机械检查有了，**语义核准档**没有对应命令 |

---

## 5. 十二项一致或等价（这些不用改，可作向老师汇报的底稿）

| # | 要求 | 落点 |
|---|---|---|
| A1 | 铁律：Agent 做语义，脚本做机械 | AGENTS.md 原则 1–2；scripts/README.md |
| A2 | 来源只读、只追加 | 原则 3；`02-sources/` 契约 |
| A3 | 先分类后建卡，过准入才建 | 契约 §12.2；`04-knowledge/other/` 规则 |
| A4 | 证据状态派生，不手填 | 契约 §4.1 规则 1（只有 `verify` apply 能改） |
| A5 | 单源封顶 | `source_backed_only` 对应手册 `source_backed` |
| A6 | `externally_verified` 仅人工 | 契约 §4.1 规则 2（新卡不得初始写高状态） |
| A7 | 不删除、进池、可复活 | `other` 池 + `mentions.jsonl` append-only |
| A8 | 类型不预设，按阈值涌现 | taxonomy §三、§九（25/23 阈值，四选一结论） |
| A9 | 关系 domain/range 强制 | `predicates.yml` 的 `subject_types` / `object_types`；`audit_repo` 校验未登记谓词 |
| A10 | 值形式：日期不补精度、未知三选一、尺寸格式 | 契约 §6.1–6.5；**另加** §6.6 考古学年代规则（比手册更严） |
| A11 | 独立性分组思想 | `_catalog.md` g1/g2 + health 口径 |
| A12 | 六区分离（源 / 处理 / 知识 / 脚本） | 目录映射见下 |

**目录映射**

| 手册 | My-Agent |
|---|---|
| `01-rules/`（25 个文件） | `01-domain/`（7 个文件 + `rules/predicates.yml`） |
| `02-sources/` | `02-sources/`（一致） |
| `03-knowledge/` | `04-knowledge/` |
| `04-processing/` | `03-processing/` |
| `05-scripts/` | `scripts/` |
| `06-ui-preview/` | 无（由 `09-display/knowledge-graph` skill + `05-outputs/` 承担） |
| — | `05-outputs/`、`06-runtime/`、`.agents/skills/`（手册没有的三块） |

---

## 6. 对老师两步验收的直接影响

**Step 2「调试知识元的具体内容和字段」**——老师大概率拿手册第五章当尺子（14 项元数据 / 五节 / 四类字段组 / 值形式）。现在的卡是 13 键 + 另一套五节，人物字段 8 项对 21 项。**会直接判「字段没调」**，除非先给一张「手册 ↔ 本库」字段映射表。

**Step 3「调试工作流」**——手册第八章是 5 个语义任务 + 9 步闭环 + 6 条改完必做命令；仓库是 18 个 Skill + `audit_repo`/`write_health`。结构能对上，但**名字全不一样**，需要映射表，否则看起来像「没做工作流」。

**边界审查与发现**——手册第九章给了 20 KU 触发线 + 休眠/复活；仓库没有触发线。演示「知识发现」时会卡在「凭什么现在发现」。

---

## 7. 建议动作（三档，成本递增，均待授权）

**第一档 · 只补不改（半天，不动契约结构）**
1. 给 `evidence` JSONL 加 `claim_scope`、`independence_group`、`accessed_date` 三个字段（追加，不破坏现有 9 字段校验）。
2. 加 `confidence`（low/medium/high）独立字段，把 `relations.yml` 里误填的 `source_backed_only` 迁出。
3. `associated_with` 降为 candidate，或写明豁免理由（predicates.yml 已有 `local_extension_reason` 可直接引用）。
4. 出两份映射表：**18 Skill → 5 语义任务**、**13 键 → 14 项元数据**。

**第二档 · 调契约（1–2 天，需重跑 54 测试 + 14 张卡）**
5. 元数据补齐 `status`、`conflicts`、`links`、`location`、`name_en`（或明确写「合并入 title」的映射）。
6. 正文五节改名对齐，或在卡首加「手册五节」映射注释。
7. 人物 / 机构 / 作品 / 术语的专有字段补到手册数量（21 / 12 / 20 / 13）。
8. 补 `_relation_reviews.jsonl` 门禁（`verdict` + `reviewed` + 指纹）。

**第三档 · 动结构（需老师确认后再做）**
9. 15 类收口：文明、文化建类；观念从 `term` 子类升为独立 type。
10. 判定顺序改为「知识种类优先（①–④ 先于 ⑤–⑩）」。
11. 建认识论角色层，准入第 4 问改为角色硬闸门。

> 第 9–11 项会连带改 18 个 Skill 的正文与校验器，不建议在老师没点头前动手。

---

## 8. 本次未核对的

- 手册第十二章 10 条提示词模板的措辞是否被 Skill 完整吸收（只核对了「有无对应任务」，未逐条比对措辞）。
- 手册第十六章 12 条故障排查在本库的可复现性（未逐条造错验证）。
- 老师 18 张成品卡与本库字段的逐字段差异（见 `2026-11-17-contract-diff.md`，66 条）。
- 手册的 `06-ui-preview/` 与本库 `knowledge-graph` skill 的产物差异。
