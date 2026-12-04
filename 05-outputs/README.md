# 输出层

本目录保存查询、写作、报告、清单和导出产物。

```text
05-outputs/
  drafts/      Markdown 草稿与报告
  exports/     导出文件
  index/       输出导航与登记
  graph/       知识图谱只读投影（graph.json + graph.html，由 scripts/build_knowledge_graph_data.py 生成）
```

规则：

- 输出不是知识权威源；新发现必须回到候选账本。
- 每份输出登记 `output_id`、使用对象、证据边界和 file-back 状态。
- 不把候选、未验证关系或模型推测写成确定事实。
- 知识图谱属于只读展示层（`09-display/knowledge-graph`），数据从真实知识生成，不虚构统计。图谱产物在 `graph/`，两段式生成：`python scripts/build_knowledge_graph_data.py`（只报告差异）→ `--fix` 才写盘；边只取谓词已批准的 `relations.yml` 记录，不补边。

输出登记格式在 Step 2 的 `compose` Skill 中定义。
