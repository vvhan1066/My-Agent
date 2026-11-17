# 跑通记录 — Step 3 调试工作流

日期：2026-11-17
来源：`prehistory-ch01`
状态：**Step 3 已关账（2026-11-17，用户核定）**。前半与来源 2 边界测试均已验收；Skill 18/18 建完并通过复核；契约对照清单已裁决且立项方案落地（0 字段变更）；K11 日志已回补。关账指阶段结束，**不等于**声称知识已验证、验收通过或发布就绪。

## 一、逐步记录

| # | 步骤 | 输入 | 输出 | 卡点 |
|---|---|---|---|---|
| 1 | 完整阅读 | `02-sources/prehistory-ch01/full.md`（145 行） | 63 块逐块读取，无未读块 | 无 |
| 2 | source-map | 145 行 | `source-map.jsonl` 63 条，含 span/类型/连续性/排除理由 | 块粒度=非空行，与用户「63 段」口径一致 |
| 3 | semantic-units | source-map | `semantic-units.jsonl` 21 条 | 跨节语义单元需人工判断边界，无脚本可替代 |
| 4 | 候选决策 | semantic-units | `candidate-ledger.jsonl` 20 条（applied 15 / deferred 2 / candidate 3） | 见 K5、K6 |
| 5 | 建卡 | 候选 | 7 张 KU，`validate_knowledge_unit.py` 各 23/23 | 见 K5（work 表缺图版字段） |
| 6 | 证据 | 卡片要点 | `evidence/prehistory-ch01.jsonl` 5 条，引文子串校验全部命中 | 见 K7 |
| 7 | 状态派生 | 证据 | 7 KU + 3 claim 全部 `source_backed_only` + `needs_evidence` | 无 |
| 8 | query | 库内知识 | 4 次查询，含 1 次「来源不足」、1 次「库内无卡」 | 见 K8 |
| 9 | compose | 库内知识 | `05-outputs/drafts/2026-11-17-prehistory-stone-tools-brief.md` | 见 K9 |
| 10 | 健康快照 | 磁盘事实 | `06-runtime/state/current-health.json`：1 来源 / 1 独立组 / 7 KU / 3 claim / 5 relation / 5 evidence | 无 |

## 二、query 记录（4 次）

### Q1 奥杜韦文化怎么得名、谁在哪发现的？——可答

- 得名于坦桑尼亚的奥杜韦峡谷；利基 20 世纪 30 年代在该峡谷发现第一批此类工具。
- 依据：`clm-20261117-001`、`ev-20261117-001`、`ku-place-olduvai-gorge`、`full.md#L38`。
- 证据边界：`source_backed_only`，单一来源。

### Q2 图1.01 的砍斫器是什么年代、什么材质、藏在哪里？——**来源不足**

- **来源不足**：`date`、`medium`、`collection` 三项在来源中均无表述，已记入 `missing_fields`，不做推断。
- 可答部分：出土地为埃塞俄比亚玛卡龚杜雷，器物类型为奥杜韦文化砍斫器（`full.md#L56`）。
- 说明：版权行署名 Didier Descouens 只表明图像权利人，不能反推收藏单位（缺陷 D3）。

### Q3 勒瓦卢瓦技术与莫斯特类型、穴居人是什么关系？——可答

- Mode 3 即莫斯特类型，由阿舍利石器演变而来，其特点是用勒瓦卢瓦技术的复杂工序；该技术与穴居人相关。
- 依据：`clm-20261117-003`、`rel-20261117-003`、`ev-20261117-004`、`full.md#L75`。

### Q4 三时代体系是谁提出的？——**库内无卡，来源有述**

- 知识库暂无对应 KU。
- 来源有述：托姆森（1788—1865）于 19 世纪初系统总结三个时代；威尔逊（1816—1892）依此排列古器，并于 1851 年向英语读者介绍「史前」一词（`full.md#L81`）。
- 与 Q2 的区别：这是「来源有、库内没建」，可进候选账本；不是「来源不足」。
- 已按 pipeline 不变量 5 回流候选账本：`cand-20261117-018`（person 托姆森）、`cand-20261117-019`（person 威尔逊）、`cand-20261117-020`（term 三时代体系），状态均为 `candidate`，本轮不建卡。

## 三、卡点

### 契约没写清（回补契约）

| # | 卡点 | 处理 |
|---|---|---|
| K5 | `work` 表无图版专用字段（`plate_no`、`credit`） | ✅ 已回补契约 §7.3（2026-11-17） |
| K6 | `relations.yml` 的 `predicate` 无受控词表 | ✅ 已立 `01-domain/rules/predicates.yml`，初版 4 个已用谓词，COPYS 词形；2026-11-17 批准 `depends_on`，现 5 个 |
| K7 | `evidence` JSONL 字段结构未定义 | ✅ 已回补契约 §十一，9 字段定死，5 条记录已迁移（2026-11-17） |

### 流程设计需要调整

| # | 卡点 | 处理 |
|---|---|---|
| K8 | 18 个 SKILL.md 尚未创建，query / compose 只能按 `AGENTS.md` 的语义手工执行 | 属预期内，Step 3 的结论之一 |
| K9 | `05-outputs/index/index.md` 无生成器，本次未建索引，输出元数据写在草稿头部 | 与 rebuild-plan 已记录的 COPYS 问题同源 |
| K10 | `06-runtime/README.md` 仍写「尚未生成健康快照；0 来源」 | ✅ 已改为引用式口径（2026-11-17） |

## 四、判例（本轮定式）

### 判例 1 — 路易斯·利基：`deferred`，不降标准建卡

- 候选：`cand-20261117-007`（person，louis-leakey）。
- 事实基础：全来源只有一句（`full.md#L38`，1930 年代在奥杜韦峡谷发现首批奥杜韦工具）。
- 不建卡理由：无法满足 §5「要点 ≥3 条且每条带证据标记」；person 专有必填字段（`roles` / `affiliations` / `active_period`）在来源中无据。
- 处置：状态 `deferred`，写入候选账本保留；**不补写、不推断、不把模型知识当来源**。
- 定式：来源提及 ≠ 可建卡。证据不够就留在账本里等下一个来源，不为了凑数建空壳卡。

### 判例 2 — Q4 回流：来源有述、库内无卡，走候选而不是编答案

- 见 §二 Q4：托姆森、威尔逊、三时代体系回流为 `cand-20261117-018/019/020`，状态 `candidate`。
- 定式：query 发现「来源有、库内没建」的新对象，按 pipeline 不变量 5 回流候选账本，不在回答里直接当知识陈述。

## 五、来源 2 边界测试（design-history-lec01）

登记：`02-sources/design-history-lec01/`（original.pdf 8,289,546 B / 25 页，full.md 680 行，SHA-256 与 manifest 一致），`_catalog.md` 已登记。处理产物在 `03-processing/design-history-lec01/`。

| # | 步骤 | 输出 | 结果 |
|---|---|---|---|
| 11 | 完整阅读 | 51 块全部 `read` | 47 内容块 + 4 版式噪声块 |
| 12 | source-map | `source-map.jsonl` 51 条，`mapping_granularity: slide-block` | 覆盖 680 行：670 内容 + 10 噪声；孤儿 0、重叠 0 |
| 13 | 缺陷登记 | `defects.md` D1–D7 | 模板装饰、空标题、多栏乱序、符号丢失、标题压平、引号不配对、图版无题 |
| 14 | semantic-units | `semantic-units.jsonl` 17 条 | 每单元带 block / span / key_points |
| 15 | 提及池 | `mentions.jsonl` 68 条 | A2 58 / A4 5 / A3 4 / A1 1；角色：学术装置 56 / 仅提及 7 / 作品题材 5 |
| 16 | 候选裁决 | `candidate-ledger.jsonl` 18 条 | applied 10 / deferred 5 / rejected 3 |
| 17 | 建卡 | 7 张 KU | person 26/26，其余各 23/23 |
| 18 | 证据与关系 | `evidence/design-history-lec01.jsonl` 10 条；relation +3 | 引文子串 10/10 命中 |

**PASS 判据逐项**（用户 §15）：

| 判据 | 结果 |
|---|---|
| 讲者主张建成的 claim 数 = 0 | ✅ 0 条；3 条主张全部 `rejected`（A4） |
| 每个被拒建卡对象有 `why_not_admitted` 且落到四问之一 | ✅ 68/68 |
| 至少 3 个「拒绝建卡」判例 | ✅ 4 个（3 条 claim + 1 条 A1 mention） |
| 18 类分流落点逐个给依据 | ✅ 见 `03-processing/design-history-lec01/summary.md` 第五节 |
| 抽 3 条证据回原文核对 | ✅ `ev-006/007/008` 另加 `ev-009/010/012`，行区间逐字命中 |

判例细节与 18 类分流表不在此重复，权威记录在 `03-processing/design-history-lec01/summary.md` 第三至六节。

### 概念簇 deferred 的裁决条件（2026-11-17 拍板）

| 项 | 内容 |
|---|---|
| a) 触发条件 | 同类 `term` 卡在库内达到 **3 张**（现为 LLM、Token 2 张）；或再出现 **2 个独立来源**（`doc-id` 去重）提及同一概念。先到者触发一次概念簇裁决。 |
| b) 核心问题 | 该概念是**研究对象**还是**工作装置**？研究对象（可独立定义、会被查询）→ 建 `term` 卡；工作装置（只解释工具怎么用）→ 进 mention 池，或并入宿主卡的 `scope_note`，不单独立卡。 |

**为什么 LLM / Token 过了断言问，另外四个没有**：

| 概念 | 判定 | 依据 |
|---|---|---|
| LLM | ✅ 建卡 | 有技术本质（架构 + 预训练）、系统定位、史论用途三层陈述，`definition` 可独立成立，能写 ≥3 条带证据要点 |
| Token | ✅ 建卡 | 有定义、中英文换算规则、成本边界三层陈述，且换算规则是独立可引用的知识 |
| Context Window | ❌ 未建 | 只有类比（桌面面积）与操作建议；「1M–2M+ 上下文」是能力描述，不是定义性断言；与 LLM 卡的 `scope_note` 重叠 |
| Prompt | ❌ 未建 | 只有初级 / 专业两段示例，示例是演示而非断言；技术本质一句话，撑不起三节 |
| Agent Skill | ❌ 未建 | 是课件对「工具能力」的分类名，脱离 LLM / MCP 语境无独立定义；建卡会与 Agent 卡定义循环 |
| Agent | ❌ 未建 | 同上，且 `agent` 类型要求的 capabilities / tools / memory / policy 在本来源全无据（A3） |

一句话差异：**前两者是课件要解释的对象，后四者是课件解释工具时用的装置名**。判据不是「出现次数」，而是「有没有超出名字的、可独立引用的陈述」。

### 复查教训（2026-11-17）：先写关系、后改约束

- 现象：`rel-006/007/008` 先按 `associated_with` 写入，写入后才发现该谓词的 `subject_types` / `object_types` 是从来源 1 的首次用法反推出来的，不覆盖 `term` / `tool` / `standard` / `model`。
- 正确顺序：**先确认谓词的类型约束覆盖本次关系，再写 `relations.yml`**；约束不足时先走谓词变更流程，不先写后补。
- 已立规矩（写入 `01-domain/rules/predicates.yml` 的 `policy`）：`subject_types` / `object_types` 变更与新增谓词同待遇——先登记 `candidates`，批准后生效，不得边用边改。
- 后续：`depends_on` 候选于同日批准，`rel-20261117-007` 由 `associated_with` 升级为 `depends_on`。

## 六、两类来源对比

| 项 | 来源 1 `prehistory-ch01` | 来源 2 `design-history-lec01` |
|---|---|---|
| 来源形态 | 考古通史章节，145 行连续正文 | 课程讲义，25 页幻灯片，680 行 OCR |
| 块粒度 | `line-block`：63 个非空块 | `slide-block`：51 块（47 内容 + 4 噪声）；因 OCR 版式缺陷降级 |
| 覆盖校验 | 63/63 块已读 | 670 内容行 + 10 噪声行 = 680；孤儿 0、重叠 0 |
| 证据等级上限 | `source_backed_only` | `source_backed_only`；另因讲者主张，claim 层 0 建成 |
| 建卡率（候选→卡） | 7/11 = 64% | 7/11 = 64% |
| 建卡率（提及→卡） | 无提及池 | 7/68 = 10% |
| 拒建理由分布 | 无 mention 池；1 个 person `deferred`（证据不足） | A2 58 / A4 5 / A3 4 / A1 1 |
| 主要卡点 | 跨页截断、段首残句 | 版式噪声、栏序错乱、符号丢失 |

结论：两类来源的「候选→卡」比率相同，但来源 2 的「提及→卡」只有 10%，说明 mention 池把大量「只可点名、不可立卡」的对象挡住了；这也是边界测试要验证的点。块粒度不能统一，只能按来源版式分别登记，`mapping_granularity` 必须逐来源写死。

## 七、Skill 第一批（2026-11-17）

已建 4 个 leaf Skill，只引用契约与词表，不复制正文：

| Skill | 路径 | 行数 |
|---|---|---|
| `ingest` | `.agents/skills/01-intake/ingest/SKILL.md` | 125 |
| `verify` | `.agents/skills/03-verification/verify/SKILL.md` | 110 |
| `query` | `.agents/skills/07-output/query/SKILL.md` | 96 |
| `compose` | `.agents/skills/07-output/compose/SKILL.md` | 110 |

结构校验 4/4 通过：frontmatter 只含 `name` / `kind` / `triggers` / `description`；`name` 与目录名一致且唯一；触发词与描述非空；正文引用路径全部真实存在；未复制契约字段表。

第二批（`quality` / `growth` / `inspection` / `display`）复核通过。K9 仍留 Step 4。

### 第二批（2026-11-17，已复核通过）

| 分组 | Skill | 行数 |
|---|---|---|
| `05-quality` | `audit-confidence` | 82 |
| `05-quality` | `lint` | 78 |
| `05-quality` | `reconcile` | 79 |
| `06-growth` | `build-hierarchy` | 75 |
| `06-growth` | `enrich` | 75 |
| `06-growth` | `evolve-hierarchy` | 74 |
| `06-growth` | `synthesize` | 77 |
| `08-inspection` | `encoding-check` | 65 |
| `08-inspection` | `inspector` | 70 |
| `08-inspection` | `read-full` | 68 |
| `08-inspection` | `system-review` | 66 |
| `09-display` | `knowledge-graph` | 74 |

### 第三批（2026-11-17，用户复核前）

| 分组 | Skill | 行数 | 关键边界 |
|---|---|---|---|
| `00-coordination` | `system-upgrade` | 101 | 改规则必须先改约束再用数据；不自我批准；被阻断标 `blocked` 不标 `done` |
| `07-output` | `retrospect` | 90 | 只依据记录不依据记忆；判例是经验不是规则；不改验证状态、不自称验收通过 |

结构校验 **18/18 通过**（含前两批）：frontmatter 只含 `name` / `kind` / `triggers` / `description` 四键且顺序固定；`name` 与目录名一致且 18 个唯一；触发词与描述非空；正文 `##` 小节 ≥4 个；引用的具体路径全部存在；未复制契约字段表。K8 至此关闭。

## 八、Step 3 总览（关账件，同时作为 Step 4 脚本化输入）

### 8.1 两个来源的结果

| 项 | 来源 1 `prehistory-ch01` | 来源 2 `design-history-lec01` |
|---|---|---|
| 形态 | 考古通史章节，145 行 / 63 块 | 课程讲义，25 页 / 680 行 / 51 块（47 内容 + 4 噪声） |
| 覆盖证明 | 63/63 块已读，孤儿 0、重叠 0 | 670 内容行 + 10 噪声行 = 680，孤儿 0、重叠 0 |
| 中间产物 | 21 语义单元 → 20 候选 | 17 语义单元 → 68 提及 → 18 候选 |
| 落地产物 | 7 KU / 3 claim / 5 relation / 5 evidence | 7 KU / 0 claim / 3 relation / 10 evidence |
| 候选处置 | applied 15 / deferred 2 / candidate 3 | applied 10 / deferred 5 / rejected 3 |
| 证据等级上限 | `source_backed_only` | `source_backed_only`；claim 层 0 建成 |
| 判定 | 主链路跑通 | 边界测试 5 项判据全 PASS |
| 健康快照口径 | 2 个已登记来源 / 2 个独立组 / 14 KU / 3 claim / 8 relation / 15 evidence（以 `06-runtime/state/current-health.json` 为准） | 同左 |

### 8.2 K1–K11 处置结果

| # | 卡点 | 类型 | 处置 | 状态 |
|---|---|---|---|---|
| K1 | `naming-conventions.md` 未登记 `defects.md` / `figures.md` | 契约缺项 | 回补命名规则 | 已解决 |
| K2 | 契约无公元前区间写法 | 契约缺项 | 新增考古学年代写法 | 已解决 |
| K3 | （退役编号）曾指 `06-runtime/README.md` 未同步 | — | 该卡点现行编号为 **K10**，K3 停止使用 | 已退役（2026-11-17 统一口径） |
| K4 | `AGENTS.md` §七 手写数字 | 文档同步 | 改为引用 `current-health.json` | 已解决 |
| K5 | `work` 表缺图版字段 | 契约缺项 | 回补 `plate_no` / `credit` 及两条约束 | 已解决 |
| K6 | `predicate` 无受控词表 | 契约缺项 | 立 `predicates.yml`；现 5 个谓词（含批准后的 `depends_on`） | 已解决 |
| K7 | evidence JSONL 结构未定义 | 契约缺项 | 回补契约 §十一（9 字段），历史记录已迁移 | 已解决 |
| K8 | 18 个 SKILL.md 未创建 | 流程/Skill 缺口 | 分三批建完，18/18 结构校验通过 | 已解决 |
| K9 | `05-outputs/index/index.md` 无生成器 | 流程/脚本缺口 | 补生成器或取消索引 | 未解决，留 Step 4 |
| K10 | `06-runtime/README.md` 写「尚未生成健康快照；0 来源」 | 文档同步 | 改为引用 `current-health.json`（与 AGENTS §七 同款口径） | 已解决（原 rebuild-plan 侧编号 K3） |
| K11 | 来源 2 的 10 条 evidence 已写回，但 `verification-log.md` 没有对应日志行（apply 写回与记日志不原子） | 流程缺陷 | 已回补 10 行（历史 5 行一字未动）；根因修法写进 `verify`：写回与记日志是同一动作的两半，只做一半算未完成 | 已回补，根因待门禁化（Step 4 加日志完整性检查） |

> 编号口径（2026-11-17 用户核定）：统一以本跑通记录 §三 的编号为准；§三 未列出的 K1、K2、K4 沿用原编号，K11 为本轮新增。合计 **10 个不同卡点**：K1、K2、K4、K5、K6、K7、K8、K9、K10、K11（编号带空号 K3，不前移）。rebuild-plan 侧的 `K3` 是同一卡点的旧编号，已停止使用，历史记录不回改。

### 8.3 Skill 清单（18/18，三批）

| 批 | 分组 | Skill |
|---|---|---|
| 一 | `01-intake` / `03-verification` / `07-output` | `ingest`、`verify`、`query`、`compose` |
| 二 | `05-quality` / `06-growth` / `08-inspection` / `09-display` | `audit-confidence`、`lint`、`reconcile`、`build-hierarchy`、`enrich`、`evolve-hierarchy`、`synthesize`、`encoding-check`、`inspector`、`read-full`、`system-review`、`knowledge-graph` |
| 三 | `00-coordination` / `07-output` | `system-upgrade`、`retrospect` |

导航见 `.agents/skills/README.md`；语义权威在该文件所列各 `SKILL.md`，本节不复制正文。

### 8.4 交给 Step 4 的输入

- **未解决卡点**：K9（输出索引生成器）、K11 根因（日志完整性检查），均留 Step 4。
- **契约事项**：`06-runtime/governance/2026-11-17-contract-diff.md` §7 已裁决——映射表正式化、18 张老师卡不迁移、T7 + T24（前半）立项、其余 5 条搁置并挂触发条件。外部核验方案已于 2026-11-17 落地（只扩 `verification-log.md`，0 字段变更），压测结论 `partial`、未晋级；见 `06-runtime/governance/2026-11-17-external-verification-draft.md` §八。
- **门禁化顺序提醒**：契约最终未动，`validate_knowledge_unit.py` 当前版本可直接门禁化，不做两次。
- **门禁化时一并修的三项检查**：①「要点每条带标记」在 0 条 bullet 时空真通过（`all([])`）；②「全文标记 ≥3」只认 `[S#, L#]`，属记法绑定；③ evidence 与 `verification-log.md` 日志行完整性（K11 根因）。
- **Skill 中明确「未创建」的执行器**：`verify` 的 apply 执行器、`knowledge-graph` 的图谱生成器——Step 4 之前按手工流程执行，不当作已存在。

## 九、结论

- 链路从「来源登记」到「短输出」可以走通，且每一步都能反查：63 块 → 21 语义单元 → 20 候选 → 7 KU / 3 claim / 5 relation / 5 evidence。
- 来源 2 把同一条链路在第二种版式上重跑成功：51 块 → 17 语义单元 → 68 提及 → 18 候选 → 7 KU / 0 claim / 3 relation / 10 evidence，边界测试 5 项判据全部 PASS。
- mention 池的拦截效果可量化：68 条提及只有 7 条建卡（10%），58 条停在 A2「只可点名、无可写断言」，没有为了凑数把机构、软件、出版物做成空壳卡。
- 共计 10 个真实卡点（现行编号 K1、K2、K4–K11）：5 个属契约缺项（K1、K2、K5、K6、K7）、1 个属 Skill 缺口（K8）、1 个属脚本缺口（K9）、2 个属文档同步（K4、K10）、1 个属流程缺陷（K11，apply 与记日志不原子）。截至 2026-11-17，K9 的输出索引生成器留 Step 4；K11 已回补 10 行日志，根因检查留 Step 4 门禁化。
- 来源 2 新增的待办（已记入 `docs/rebuild-plan.md` Step 4）：本地 / 离线 OCR 评估；提及聚合脚本（按 `object_key` 跨来源计数，只产复核清单）。
- **不写「已完成」**：没有外部交叉验证、没有结构层级、没有跑 lint / audit-confidence / reconcile，SKILL.md 未建。
