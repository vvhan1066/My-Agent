# Domain Workflow Overrides — 通用个人知识库 v0.2

本文件只保存“通用个人知识库”这一实例的领域级覆盖规则。通用 workflow、编码执行与 Git 规则由 `AGENTS.md` 和 `.agents/pipeline.md` 定义，不在这里复制。

## 一、对象与层级

1. 基础对象为 16 类核心 + 2 类按需 KU、完整 structure node（domain / dimension / theme / topic）与 assertion/evidence 层。
2. 完整层级主轴为 `domain -> dimension -> theme -> topic -> KU`。
3. `dimension` 和 `theme` 是按需启用的中间层级，不是初始化必需品；最小实例可只用 `domain -> topic -> KU`。
4. KU 可以通过多个 `topic_memberships` 支持多个 topic，不复制知识元。
5. 能用 `sub_type` 表达的差异，不晋升为新类型。
6. 新 KU 必须能映射完整的来源、类型、主题和验证字段。

## 二、候选与冲突

1. 新来源使用 compact-v4：`source-map.jsonl`、`semantic-units.jsonl`、`candidate-ledger.jsonl`、`manifest.json`、`summary.md`。
2. 每个候选必须检索现有 KU、claim、relation 和索引，识别既有目标、潜在重复与潜在冲突。
3. 重复/冲突筛查是候选决策的一部分；完整的冲突裁决只在出现可复现冲突信号时进行。
4. 无法归类的对象进入 type / topic 候选账本，不直接扩张正式 taxonomy。
5. 证据不足使用 `needs_evidence` 或 `deferred`；不得用 `approved` 掩盖。

## 三、结构演化

1. 先判断新知识能否由现有 topic 承载；再考虑新增 topic。
2. 多个 topic 形成稳定问题群时，才考虑新增 theme。
3. 多个 theme 需要更高层组织时，才考虑新增 dimension 或 domain。
4. 新层级必须有真实对象、边界测试、迁移影响与未解决项。
5. 结构变更由 `build-hierarchy` / `evolve-hierarchy` 生成计划，人工批准后写回；不自动演化。

## 四、状态诚实

1. health、backlog、hooks 与脚本输出只是运行信号，不替代语义阅读、类型判断、冲突裁决或层级挂载。
2. 覆盖证明、候选决策、正式写回、知识成熟度和 output file-back 必须分别记录。
3. 空目录、空 YAML 表和空输出不表示摄入、验证或发布完成。
4. 没有信任并加载的客户端 Hook，不得把配置文件存在解释为硬门禁已生效。

## 五、完整能力范围

v0.2 保留 COPYS 的完整链路（18 leaf Skill）：

```text
协调：system-upgrade
生产：ingest -> verify
治理：lint / audit-confidence / reconcile
成长：build-hierarchy / enrich / evolve-hierarchy / synthesize
输出：query / compose / retrospect
检查：encoding-check / read-full / inspector / system-review
展示：knowledge-graph
```

脚本按需：只保留核心确定性执行器；其余能力在真实需求出现时再补脚本，但不删 Skill 语义。

## 六、领域适配

换到新领域时，按顺序修改：

1. `01-domain/index.md` 的领域名称与对象；
2. `01-domain/taxonomy-registry.md` 的类型表；
3. `01-domain/workflow-overrides.md` 的层级与候选规则；
4. 对应 Skill 的字段契约与测试 fixture；
5. 最后才改 `scripts/` 中的常量。

不得只改项目名称而保留源领域假设。
