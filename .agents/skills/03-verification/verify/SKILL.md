---
name: verify
kind: leaf
triggers:
  - 验证知识
  - 补充证据
  - 状态升级
description: 为已有 KU / claim 收集证据、做引文核对，并只在证据充分时按受控写回提升验证状态；collect 与 apply 严格分离。
---

# verify — 验证

## 一、定位

处理“已有知识需要补证或核对”的事件。两阶段固定：`collect -> evidence JSONL -> dry-run -> apply`。

边界：

- collect 只产证据，不改知识状态；
- apply 才写 `verification_status` / `updated` / 验证日志；
- 脚本不得判断证据是否成立，只做子串、行号、字段与状态检查；
- 证据不足时保留不确定，不用模型知识补齐。

## 二、输入与前置

| 输入 | 来源 |
|---|---|
| 待验证对象 | `04-knowledge/units/**`、`04-knowledge/quality/claim-registry.yml` |
| 证据位置 | 对象 `source_refs` 指向的 `02-sources/<doc-id>/full.md` |
| 现有证据 | `04-knowledge/quality/evidence/<doc-id>.jsonl` |

前置：确认对象当前状态与缺口（`missing_fields`、`verification_flags`、未解决项），再决定收集范围。

## 三、步骤

### 1. 确定验证目标

逐条列出要回答的问题，并标明它属于哪一类：

- 字段缺据（`missing_fields` 里的项）；
- 断言缺证（claim 或卡片要点）；
- 状态不实（写了高于来源的等级）。

### 2. collect

按契约第十一节写 evidence 记录，9 字段固定不变：

- `quote` 必须是 `location` 覆盖行的逐字子串；
- `interpretation` 写“支持什么 / 不支持什么”，两条都要有；
- `status: collected`，不在这一步写 `applied`。

禁止把概括、拼接、翻译写成 `quote`；图表/图片内容不能直接当文字证据。

### 3. dry-run 校验

逐条检查：

1. 9 字段齐全且取值合法；
2. `quote` 在 `location` 行段内命中；
3. `source_ref` 指向已登记来源；
4. `evidence_id` 全局唯一、不复用；
5. 每条都有边界说明。

脚本入口：`scripts/verify_apply_evidence.py`（2026-11-17 落地，Step 4）。它只做上述机械预检与原子写回（证据 + 日志行同事务，失败回滚），**不判断证据是否支持断言**——语义仍由 Agent / 人审。必须凭已批准的 change-set 运行，不允许无批准直接写。

### 4. apply

仅对校验通过的记录：

- 置 `status: applied`；
- 更新对象 `verification_status` 与 `updated`；
- 在 `04-knowledge/quality/verification-log.md` 记一条：对象、证据 ID、结论、日期、操作者。

**硬规则**：每次 evidence 写回必须同步追加一行日志。写回与记日志是同一动作的两半，只做一半算未完成——历史漏记见卡点 K11。

状态只能按梯子逐级提升：`unverified < model_supported < source_backed_only < tentative < externally_verified < confirmed`。`disputed` 与梯子正交，单独标记。

**外部核验**走另一种记法：只写 `verification-log.md` 的「外部核验记录」节（外部地址、身份锚点、核对范围、命中与否、结论），不产生 evidence、不改 `source_refs`、不把外部网页登记为来源；`effect` 列只声明是否具备晋级资格，状态仍由本步骤写。

### 5. 阻断回退

证据不足以支撑任何提升时：

- 保留原状态；
- 在对象「未解决项」写明缺什么；
- 日志记 `blocked` 及原因；
- 不写 `confirmed`、不删既有反证。

## 四、输出

- `04-knowledge/quality/evidence/<doc-id>.jsonl` 新增记录
- `04-knowledge/quality/verification-log.md` 一条日志
- 更新后的对象状态（仅在 apply 成功时）

## 五、阻断与失败

1. 引文不能逐字命中——该条不得 applied；
2. 只有单一来源却要写 `externally_verified` / `confirmed`；
3. 证据只支持部分字段，却整卡升级；
4. 历史 evidence 记录字段不合契约——先迁移，不混用。

## 六、验收

- 每条 applied 证据可回原文逐字核对；
- 状态变化与日志一一对应；
- 被阻断的对象保留原状态且有原因；
- 不存在绕过 collect 直接改状态的情况。

## 七、引用

- `01-domain/knowledge-unit-field-contract.md` 第六、八、十一节
- `04-knowledge/quality/verification-log.md`（日志格式）
- `AGENTS.md` 原则 6、7
- `.agents/pipeline.md` 第二、四、五节
