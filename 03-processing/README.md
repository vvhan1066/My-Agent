# 处理层

本目录保存摄入过程的覆盖证明与语义中间产物，不保存最终知识元。

```text
03-processing/<doc-id>/
  source-map.jsonl
  semantic-units.jsonl
  candidate-ledger.jsonl
  mentions.jsonl
  manifest.json
  summary.md
```

- `source-map.jsonl`：逐段记录 span、类型、阅读状态、连续性与排除理由；每条记录带 `mapping_granularity`（来源 1 = `line-block`，来源 2 = `slide-block`，降级原因见各来源 summary）。
- `semantic-units.jsonl`：跨页、跨段压缩后的语义单元，必须反查 source block。
- `candidate-ledger.jsonl`：KU / claim / relation / evidence / structure 候选。
- `mentions.jsonl`：可建卡对象之外的提及记录（角色、泛称、仅出现一次的对象等），**append-only**，不进 `04-knowledge/`；字段与聚合口径见字段契约 §十二。人读版 `mentions.md` 按需生成。
- `manifest.json`：来源指纹、处理范围、输出哈希和声明状态。
- `summary.md`：覆盖、候选、apply / no-delta / defer 与未解决项。

覆盖率、候选决策和语义验收必须分开记录；机械校验通过不等于语义阅读已完成。

## 历史 payload 的谓词词形

`prehistory-ch01` 的候选账本在谓词改名（`instance_of` → `instantiates`、`succeeds` → `successor_of`）之前写入，payload 保留旧词形。**历史不改写**，机读按 `01-domain/rules/predicates.yml` 的 `renamed_from` 解析：遇到 `instance_of` 视为 `instantiates`，遇到 `succeeds` 视为 `successor_of`。新写入的账本一律用现行词形。
