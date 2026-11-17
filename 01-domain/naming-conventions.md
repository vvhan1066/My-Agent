# Naming Conventions — 命名与编码规则 v0.1

## 一、通用编码

- 仓库文本统一使用 UTF-8 无 BOM、LF 换行。
- 文件名使用小写 `kebab-case`，不使用空格、中文文件名或大小写混用。
- 路径中不出现 `:`、`*`、`?`、`"`、`<`、`>`、`|` 等跨平台不友好字符。
- 同一对象只保留一个 canonical 路径；别名写入正文或 `aliases` 字段，不复制文件。

## 二、来源（02-sources）

```text
02-sources/<doc-id>/
  original.*           原始文件或网页快照
  citation.md          书目信息与访问信息
  manifest.json        来源指纹、语言、资产列表
```

`doc-id`：

- 书籍/论文/网页：`YYYY-author-keyword`，例如 `2024-smith-agent-memory`
- 网页捕获：`web-YYYY-keyword`，例如 `web-2026-agent-tools`
- 无日期：`undated-author-keyword`

来源目录只追加；修正信息写新文件或 `notes.md`，不覆盖原文。

## 三、处理包（03-processing）

```text
03-processing/<doc-id>/
  source-map.jsonl
  semantic-units.jsonl
  candidate-ledger.jsonl
  defects.md
  figures.md
  manifest.json
  summary.md
```

- `defects.md`：来源缺陷登记（跨页截断、段首残句、无行内引用、版权行错位、格式不一致等），逐条给行号、性质、约束与处置。它是缺陷权威记录，不改写来源正文。
- `figures.md`：图版字段记录，按 `work` 候选字段逐图登记，标注 `missing_fields` 与契约缺项。它是处理记录，不是 KU 卡，不得直接抄作知识。
- `defects.md` 与 `figures.md` 不进入 `04-knowledge/`，不参与 query / compose 的知识结果。

- 处理包目录名与来源 `doc-id` 一致。
- 分片时使用 `source-map.part-01.jsonl` 这类后缀，manifest 记录顺序和哈希。
- 不为每章固定生成 Markdown 文件。

## 四、知识元（04-knowledge/units）

- 路径：`04-knowledge/units/<type-plural>/<slug>.md`
- KU id 格式：`ku-<type>-<slug>`，slug 部分与文件名一致；字段契约见 `knowledge-unit-field-contract.md`。
- `<slug>` 使用对象英文名或稳定标识的 `kebab-case`；中文名写入 `title`。
- 例：`units/persons/geoffrey-hinton.md`、`units/terms/retrieval-augmented-generation.md`
- 同一对象的不同译名写入 `aliases`，不新建文件。

## 五、结构节点（04-knowledge/structure）

- domain：`structure/domains/<slug>.md`
- topic：`structure/topics/<slug>.md`
- 启用 theme 后：`structure/themes/<code>-<slug>.md`（目录按需创建）
- 启用 dimension 后：`structure/dimensions/<code>-<slug>.md`（目录按需创建）

topic 必须有 `parent_domain`；启用 theme 后 topic 必须有 `parent_theme`。

## 六、断言与证据

- claim id：`clm-YYYYMMDD-###`，例如 `clm-20261111-001`
- relation id：`rel-YYYYMMDD-###`
- evidence id：`ev-<16位哈希>` 或 `ev-YYYYMMDD-###`
- evidence 文件：`04-knowledge/quality/evidence/<doc-id>.jsonl`
- 验证日志：`04-knowledge/quality/verification-log.md`

ID 一经发布不复用；删除对象时保留历史记录和指向。

## 七、输出（05-outputs）

```text
05-outputs/drafts/<YYYY-MM-DD>-<slug>.md
05-outputs/exports/<YYYY-MM-DD>-<slug>.<ext>
05-outputs/index/index.md
```

输出必须登记 `output_id`、使用对象、证据边界与 file-back 状态。输出不是知识权威源。

## 八、状态与运行（06-runtime）

- 派生状态：`06-runtime/state/*.json`
- 治理记录：`06-runtime/governance/*.md`
- 工作包：`06-runtime/automation/<work-package-id>/`
- 评测集：`06-runtime/eval/*.jsonl`

work-package-id 使用 `YYYYMMDD-<goal-slug>`，一个用户目标一个包。

## 九、未归类池（other）

- 路径：`04-knowledge/other/ledger.jsonl`
- id：`oth-YYYYMMDD-###`
- `record_kind: unclassified_candidate`
- 不写 `type`、`sub_type`、`verification_status`；不得使用 `type: other` 或 `sub_type: other`
- 状态：`parked` / `needs_context` / `type_candidate` / `resolved` / `rejected`
- 涌现层：达到阈值（25 个同类项，或 23 个独立来源）触发判断，结果为 `new_type` / `new_subtype` / `merged_existing` / `stay_pooled`，写入可选 `emergence` 字段，不覆盖 `status`
- `resolved` 时保留记录，写 `resolved_to` 指向重新归类的 KU 路径
- 该池不计入类型覆盖，不参与 KU 查询
