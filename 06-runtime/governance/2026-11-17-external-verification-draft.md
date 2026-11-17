# 外部核验来源与身份锚点 — 最小方案草案

- 日期：2026-11-17
- 状态：**已批准并于 2026-11-17 落地**；未改契约、未改任何卡片（frontmatter 字段变更 0 个）。
- 来源：差异清单 C 类立项（T7 + T24 前半），见 `06-runtime/governance/2026-11-17-contract-diff.md` §6.2、§7。

---

## 一、要解决的问题

| # | 现状缺口 |
|---|---|
| T7 | `verification_status` 可以取 `externally_verified`，但**没有任何地方记录「核验了哪个外部来源、核到了什么程度」**。状态与依据脱节，事后无法复核，也无法区分「真的查过」与「声称查过」。 |
| T24 前半 | QID、馆藏号、档号这类**外部身份锚点**在 v1.1 里没有存放位置：写进 `field_notes` 会变成散文，写进正文无法聚合，写进 `source_refs` 又会违反「只指 `02-sources/` 真实路径」的规则。 |

**约束（用户已定）**：优先复用现有 verification log，**不新增 frontmatter 字段**；若论证后确需卡级字段，走 `system-upgrade`。

---

## 二、方案：在 `verification-log.md` 增一节「外部核验记录」

不新增文件、不改卡片、不改契约。只在既有治理日志里加一张固定列的表。

### 2.1 表结构

```markdown
## 外部核验记录

| timestamp | target | anchor_type | anchor_value | source_url | checked_scope | hit | miss | conclusion | effect | reviewer |
|---|---|---|---|---|---|---|---|---|---|---|
```

| 列 | 取值 | 说明 |
|---|---|---|
| `timestamp` | `YYYY-MM-DD` | 核验发生日，不是记录整理日 |
| `target` | `ku-*` / `clm-*` / `rel-*` | 一次核验对应一个目标；一条记录不混装多目标 |
| `anchor_type` | `qid` / `wikidata` / `collection_no` / `archive_no` / `catalog_url` / `null` | 身份锚点类别；纯事实核对可写 `null` |
| `anchor_value` | 任意字符串 / `null` | 具体锚点值（如 `Q12345`、馆藏号） |
| `source_url` | `https://…` | 核验所依据的外部地址；**不是来源**，不进 `02-sources/` |
| `checked_scope` | 自由文本 | 这次核对了目标的哪些属性（如「生卒年 + 任职机构」），必须写具体，不许写「全部」 |
| `hit` | 自由文本 | 外部来源**支持**的项，逐项列 |
| `miss` | 自由文本 / `无` | 外部来源**未提及或不支持**的项；不允许留空 |
| `conclusion` | `consistent` / `partial` / `inconsistent` / `not_found` | 四值，见 2.2 |
| `effect` | `none` / `upgrade_to_externally_verified` | 本次核验是否触发状态晋级 |
| `reviewer` | `agent` / 用户名 | 执行者 |

### 2.2 什么情况下允许晋级

| conclusion | 允许的动作 |
|---|---|
| `consistent` **且** `checked_scope` 覆盖该卡全部要点 | 可申请 `upgrade_to_externally_verified`；仍走 `verify` 的 collect → apply 两阶段，日志本身不写状态 |
| `partial` | 只能保持原状态，另加 `verification_flags` 项 `external_not_found` 或 `unresolved`（按未命中性质选） |
| `inconsistent` | 只能保持原状态并标 `verification_flags: [unresolved]`，同时记入 `## 冲突` 交 `reconcile` |
| `not_found` | 状态不变，flag 记 `external_not_found` |

关键点：**日志是记录，不是写回器**。`effect` 列只声明「本次核验是否具备晋级资格」，真正的 `verification_status` 变更仍由 `verify` 的 apply 步骤执行，且必须有 evidence 或本条核验记录作为依据。

### 2.3 与既有概念的分工

| 概念 | 位置 | 本方案的处置 |
|---|---|---|
| 来源陈述 | `02-sources/` + `## 来源` 节 | 不变；外部网页**不登记为来源** |
| 逐字证据 | `04-knowledge/quality/evidence/*.jsonl` | 不变；`quote` 仍必须是 `02-sources/` 内逐字子串，外部核验**不产生 evidence 记录** |
| 验证状态 | KU frontmatter `verification_status` | 取值与语义不变；本方案只补「依据」 |
| 身份锚点 | 无（缺口） | 落在 `anchor_type` / `anchor_value`，按 `target` 关联到卡；**卡内不出现** |
| 验证日志 | `04-knowledge/quality/verification-log.md` | 扩一节；原表不动，**只追加** |

### 2.4 影响面

- frontmatter 字段：**0 个新增**；14 张现有卡：**0 处修改**。
- 契约：`01-domain/knowledge-unit-field-contract.md` **不改**（§4.1 状态阶梯、§11 evidence 均不动）。
- 需要改的文档：仅 `verification-log.md` 增节；`verify` SKILL 的写回步骤加一句「外部核验记录写日志，不写卡片」。
- 与 `externally_verified` 的现有用法不冲突：目前库内 0 张卡处于该状态，属首次启用。

---

## 三、落地步骤（批准后执行）

1. 在 `verification-log.md` 追加 `## 外部核验记录` 节与空表（含列说明与四值定义）。
2. 在 `verify` SKILL 的写回步骤补一条边界：「外部核验只写日志，不产生 evidence、不改 source_refs」。
3. 写一个只读检查（先手工、Step 4 脚本化）：`target` 必须能在 `04-knowledge/units/` 或 `quality/*.yml` 中找到；`source_url` 必须是 `https://`；`conclusion` / `effect` 取值合法；历史行不得修改（追加）
4. 全量重跑：14 张卡、8 条关系、15 条证据、18 个 Skill 引用。
5. 用一次真实核验做压测（选一张 `source_backed_only` 卡，记录 `partial` 或 `not_found` 的结果），验证「不晋级也能留痕」。

---

## 四、验收

- 状态晋级可反查：任一 `externally_verified` 卡都能找到对应的核验记录行。
- 核验未通过也能留痕（`partial` / `not_found` 有地方写）。
- 身份锚点可聚合查询（按 `anchor_value` 反查卡），且没进卡片字段。
- 没有任何「日志声称已核验、卡上状态却仍是旧值」的静默不一致。

## 五、待用户拍板的三处

| # | 选择 | 结论（2026-11-17 用户拍板） |
|---|---|---|
| 1 | 记录粒度：每目标一行，还是每次核验一行 | **每次核验一行**，用 `timestamp` 排序，不加序号列 |
| 2 | 身份锚点是否要在卡内可见 | **不需要**，保持 0 字段变更；将来需要卡内显示再走 `system-upgrade` |
| 3 | 表结构：Markdown 表 vs JSONL sidecar | **Markdown 表**；行数超过 ~200 再评估 JSONL |

## 六、不做的事

- 不把外部网页登记为 `02-sources/` 来源，不写 `source_refs`。
- 不新增 frontmatter 字段（若最终需要，单独走 `system-upgrade`）。
- 不改 `verification_status` 的取值集合，不引入 `partially_verified`（那是 T2 的另一件事，仍搁置）。
- 不批量核验、不自动抓取；每次核验仍由 Agent 或用户发起。

## 七、回滚

本方案只追加一节表格，无数据迁移。回滚 = 删除该节并移除 `verify` 中新增的一句；已写入的核验记录按「历史账本不改」保留，不追删。

---

## 八、落地记录（2026-11-17）

| 步 | 内容 | 结果 |
|---|---|---|
| 1 | `verification-log.md` 追加「外部核验记录」节（11 列 + 取值说明） | 已完成 |
| 2 | `verify` SKILL 写回步骤补边界：外部核验只写日志、不产 evidence、不改 `source_refs` | 已完成 |
| 3 | 只读检查（手工执行）：`target` 均能在 `04-knowledge/units/` 找到；`source_url` 为 `https://`；`conclusion` / `effect` 取值合法；历史行未修改 | 通过 |
| 4 | 全量重跑：14 张卡 / 8 条关系 / 15 条证据 / 18 个 Skill 引用 | 全绿 |
| 5 | 真实核验压测 | 见下 |

### 压测结果：`partial`，未晋级

- 对象：`ku-term-llm`（`source_backed_only`）。
- 锚点：`null`（纯事实核对，无外部身份编号）。
- 外部依据：`https://en.wikipedia.org/wiki/Large_language_model` 的公开摘要。
- 命中：基于 Transformer、依赖大规模预训练、按 token 概率生成，与卡片 `definition` 及要点前三项方向一致。
- 未命中：「高维概率推理与语义理解网络」的措辞、「非静态事实百科」的定位、史论写作用途——外部摘要无对应表述。
- 结论：`partial` → `effect: none`，卡片状态**保持 `source_backed_only`**；
- 本次实际约束：`WebFetch` 被网络策略阻断，只能取得搜索结果摘要，无法抓取全文——这本身印证了「身份/定义命中不等于内容已验证」，也说明该表记录的是**核验深度**而不只是核验动作。

> 2026-11-17 裁定并落地：`partial` 记 `external_not_found`——判据是「按未命中性质选」：本次未命中的性质是**外部来源未提及**，不是与库内冲突；`unresolved` 留给 `inconsistent` 场景。`ku-term-llm` 的 `verification_flags` 已补该项，卡片已重跑校验。
