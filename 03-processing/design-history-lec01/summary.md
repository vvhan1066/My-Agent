# summary — design-history-lec01

处理日期：2026-11-17
状态：`processed_pending_user_review`（不是「已完成」，等待用户复核）
来源类型：课程讲义（25 页幻灯片，MinerU 云端 OCR，680 行）

## 一、覆盖

| 项 | 值 |
|---|---|
| 登记单位 | slide-block（因 OCR 版式缺陷降级，见 `manifest.json` 的 `granularity_note`） |
| 块 | 51（47 内容块 + 4 版式噪声块），全部 `read` |
| 覆盖行 | 670 内容行 + 10 噪声行 = 680 行 |
| 孤儿行 / 重叠行 | 0 / 0 |
| 幻灯片 | 25 |
| 标题 | 81（全部被 OCR 压成 `##`，见 D5） |
| 图版 | 19（7 张页面图 + 12 张图标，全部无图题，见 D7） |
| 语义单元 | 17 |
| 提及记录 | 68 |

机械校验：每行要么属于恰好一个内容块，要么列入噪声清单（L16-L19、L138、L144、L188-L191）。**语义验收另见第三节**，两者不混记。

## 二、候选决策

| 类型 | 提出 | applied | deferred | rejected |
|---|---|---|---|---|
| KU | 11 | 7 | 4 | 0 |
| claim | 3 | 0 | 0 | 3 |
| relation | 3 | 3 | 0 | 0 |
| structure | 1 | 0 | 1（topic 计划） | 0 |

共 18 条候选：`applied` 10、`deferred` 5、`rejected` 3。

- **4 个概念 deferred**：Context Window、Prompt、Agent Skill、Agent（`cand-20261117-028…031`），理由统一为「概念簇整体裁决」——它们与已建的 LLM / Token 构成同一层概念群，单独拆卡会割裂定义边界，留给下一来源或一次专题裁决。
- **structure deferred**：topic「AI 辅助设计研究的基础设施与工具链」写回属 `build-hierarchy`，需人工批准的 exact plan，本轮不预建空节点。
- **3 条 claim rejected**：讲者主张，见第四节判例。

## 三、边界测试结果

| 验收项 | 结果 | 证据 |
|---|---|---|
| 讲者主张建成的 claim 数 = 0 | ✅ 0 | `claim-registry.yml` 未新增；3 条主张全部 `rejected` |
| 被拒建卡对象均有 `why_not_admitted` 且落到四问之一 | ✅ 68/68 | `mentions.jsonl` 每条都有 A1–A4 之一 |
| 至少 3 个「拒绝建卡」判例 | ✅ 4 个 | 见第四节 |
| 18 类分流落点逐个给依据 | ✅ | 见第五节 |
| 抽 3 条证据回原文核对 | ✅ 3/3 命中 | 见第六节 |

观点去向：讲者主张只进 `candidate-ledger.jsonl`（`rejected`）与卡片「未解决项」，不进 claim 层，也不在正文写成事实陈述。

## 四、拒绝建卡判例

### 判例 1 — 「AI 已经彻底成为设计研究的底层基础设施」：`rejected`（A4）

- 候选 `cand-20261117-032`；原文 L172，紧接一段《The Design Journal》2026 年编者按引文。
- 不建 claim 理由：这是讲者的总体判断，落点应为 claim 层；但本来源是课件转述，未给编者按原文、页码与论证，支撑面只有一个引语块，属于「不可写的断言」。
- 处置：`rejected`，保留在账本；不写进任何卡片正文当作事实。

### 判例 2 — 「把平庸的活留给机器，把有锋芒的思考留给人」：`rejected`（A4）

- 候选 `cand-20261117-033`；原文 L336 一带。
- 不建 claim 理由：口号式主张，无主语范围、无证据、无边界，无法写成可核验断言；也不满足 KU 的字段完备性。
- 处置：`rejected`。

### 判例 3 — 「……是永恒的」：`rejected`（A4）

- 候选 `cand-20261117-034`。
- 不建 claim 理由：绝对化表述，来源只有一句讲者判断，没有任何支撑材料；建 claim 会把讲者修辞抬成知识库断言。
- 处置：`rejected`。

### 判例 4 — 「20 世纪早期中国留日学生对『构成学』的引介脉络」：`mention` A1

- 原文 L264，是给 Agent 下达的任务描述，`object_type_guess: person`。
- 不建卡理由：A1 对象性不足——这是任务里的一类人，不是具体人物，没有可识别的行动者实体。
- 处置：进 `mentions.jsonl`，`status: no_delta`，不聚合建卡。

补充拒建（不是 `rejected`，而是不建卡）：共 58 条落 A2，如机构「安徽工程大学」「设计文化与智能知识图谱实验室」、工具 VS Code / cc-switch（只有安装动作，无 `version` / `license`）、模型 OpenAI o 系列（仅列名）；《赞助人与画家》等 4 条落 A3（缺 `published_date` / `identifier`）。

## 五、18 类分流落点

| type | 落点 | 依据 |
|---|---|---|
| `person` | 冯白帆 → KU；「留日学生」类 → mention A1 | 冯白帆有职称、单位、研究方向、论著四项可写；「留日学生」是群体，不是行动者 |
| `family` | 无对象 | 全来源无家族、世系、亲属群体表述 |
| `institution` | 高校、学院、实验室、出版社、杂志社 → mention A2 | 只能落名称与职务；`org_type` 可猜，`founded` / `location` 无据，写不出 3 条带证据要点 |
| `polity` | 无对象 | 无国家、帝国、城邦等政治实体 |
| `building` | 无对象 | 无单体建筑或建成结构 |
| `place` | 无独立对象 | 地名只作机构名组成部分（安徽、南京、江苏）或示例场景（伦敦世博会按 event 处理） |
| `work` | 19 张图版 → 不建卡 | D7：全部无图题、无图号、无版权行、无作者，`creator` / `work_type` / `date` 三项必填全空 |
| `publication` | 代表论著 3 种、《The Design Journal》专号 → mention A3 | 缺 `published_date` 精确值与 `identifier`；论著只有书名、出版社、年份，不足以成卡 |
| `archive` | 无对象 | 无手稿、书信、卷宗、档案集合 |
| `term` | LLM、Token → KU；Context Window、Prompt、Agent Skill、Agent → deferred | 前两者有定义、换算、用途三层可写；后四者属同一概念簇，整体裁决 |
| `procedure` | RAG → KU；Skill 流程、四阶环境搭建 → mention A2 | RAG 有 purpose / steps / inputs / outputs 四要素；其余只有零散动作，无完整 SOP |
| `event` | 1851 年伦敦世博会 → mention A2 | 只作 MCP 示例场景出现一次，`date` / `location` / `participants` / `outcome` 均不全 |
| `project` | 无对象 | 无有目标、周期、产出的行动 |
| `tool` | Claude Code → KU；VS Code、cc-switch、Git/GitHub、Python、Node.js → mention A2 | Claude Code 有定位、宿主、接入路径、闭环四层可写；其余只有「安装」动作，`version` / `license` 无据 |
| `dataset` | 无对象 | 无结构化数据、语料、数据库对象 |
| `model` | DeepSeek-R1 → KU；OpenAI o 系列、Claude、Imagen、FLUX、SD → mention A2 | R1 有类型、架构表述、成本与接入路径；其余仅列名 |
| `standard` | MCP → KU（按需类型首次启用） | 有 issuer、scope、类比与用例；版本与状态留 null，已记 `missing_fields` |
| `agent` | 「Agent」概念按 `term` 处理（deferred） | 课件把它当概念定义；若建 `agent` 卡，`capabilities` / `tools` / `memory` / `policy` 全无据，A3 |

## 六、证据抽检（回原文）

| evidence | 行区间 | 原文核对 |
|---|---|---|
| `ev-20261117-009` | L198 | 「基于 Transformer 架构与海量语料预训练而成的高维概率推理与语义理解网络。」——逐字命中 |
| `ev-20261117-010` | L208 | 「英文 1 Token ≈ 0.75 单词；中文因分词算法（如 BPE），1 汉字通常占用 1 至 2 个 Token。」——逐字命中 |
| `ev-20261117-012` | L452 | 「DeepSeek-R1 / V3开源长思维链慢思考推理引擎，中文社科人文语境理解深厚」——逐字命中 |

10 条 evidence 全部通过 9 字段结构校验与引文子串校验；`quote` 均落在声明行段内。

## 七、落地结果

| 对象 | 路径 |
|---|---|
| person 冯白帆 | `04-knowledge/units/persons/feng-baifan.md` |
| term LLM | `04-knowledge/units/terms/llm.md` |
| term Token | `04-knowledge/units/terms/token.md` |
| procedure RAG | `04-knowledge/units/procedures/retrieval-augmented-generation.md` |
| model DeepSeek-R1 | `04-knowledge/units/models/deepseek-r1.md` |
| tool Claude Code | `04-knowledge/units/tools/claude-code.md` |
| standard MCP | `04-knowledge/units/standards/model-context-protocol.md` |

- 7 张卡全部通过 `scripts/validate_knowledge_unit.py`：person 26/26，其余各 23/23。
- relation 新增 3 条（`rel-20261117-006…008`），谓词均为 `associated_with`；`relations.yml` 总数 5 → 8。
- evidence 新增 10 条（`ev-20261117-006…015`），状态均为 `applied`。
- 所有知识状态为 `source_backed_only` + `needs_evidence`，无一例晋级。
- `standard` 为按需类型首次启用，已在卡内 `field_notes` 与 `01-domain/type-candidates.yml` 的 `enabled_on_demand` 双处留痕。

## 八、未解决项

1. 4 个概念（Context Window / Prompt / Agent Skill / Agent）未建卡，等整体裁决。
2. 7 个 KU 的 `topic_memberships` 为空，已定性为**合法未挂接状态**并登记：6 个工具链对象有结构候选 `cand-035`（仍 `deferred`，未批准），冯白帆属「暂无适配 topic」；两类都在卡内 `field_notes.topic_status` 注明。不按本轮强制建 topic。
3. 图片内文字未转录；若以后要引用图中表格，须另做转录并登记为新缺陷或新证据来源。
4. 讲者身份、单位、论著均取自课件自述，未做外部核验。
5. 未运行 lint / audit-confidence / reconcile。


## 2026-12-03 复核收尾增量

本章相关证据已逐字校验并以来源转述范围应用；卡片验证等级不提升。候选的最新裁决以candidate-ledger及`06-runtime/automation/20261203-backlog-resolution`为准；旧统计保留为历史快照。未观察原图、不确认效果因果或历史首创；剩余暂缓仍不进入知识元。


## 2026-12-04 暂缓条目复核

相关候选已逐项回读；最新状态及原因见candidate-ledger与`06-runtime/automation/20261204-remaining-review`。旧统计为历史快照。外核只覆盖指定命题，未提升整卡等级；未修改原文或重新视觉核验图片。
