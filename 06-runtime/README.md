# 运行层

本目录保存派生状态、治理记录、work package 与评测用例，不定义知识流程。

```text
06-runtime/
  state/          派生状态快照（current-health.json；由 scripts/write_health.py 生成，默认只报告、--fix 才写）
  governance/     治理 backlog、升级记录、迁移映射
  automation/     work package
  eval/           查询评测集
```

边界：

1. `state/` 是可重建投影；health、backlog 和索引不是语义裁决。
2. 长任务状态只位于当前 work package 的 `runner-state.json`。
3. 没有生成脚本产出的状态文件，不得手写伪造。
4. 一个用户目标原则上一个 work package。
5. 运行信号不能替代语义阅读、类型判断或冲突裁决。

当前状态：来源与知识规模以 `06-runtime/state/current-health.json` 为准（由 `scripts/write_health.py` 生成）。

口径：计入「已登记来源」须同时满足 `_catalog.md` 登记行、`manifest.json` 存在、`full.md` 的 SHA-256 与 manifest 一致三条；同组多章节不构成独立佐证；知识数字是文件级计数，不代表已验证知识。本 README 不手写数字。
