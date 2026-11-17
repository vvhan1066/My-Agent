---
name: query
kind: leaf
triggers:
  - 查询知识库
  - 知识问答
  - 找依据
description: 只依据库内 KU、claim、relation 与 evidence 作答，逐条给出可回查依据与证据边界；答不了时明确区分“来源不足”与“库内无卡”。
---

# query — 查询

## 一、定位

按问题检索知识库，返回带证据边界的答案。不是聊天，不从模型记忆补答案。

边界：

- 只答库内已有的知识；库外知识必须显式标注“库外”并说明未入库；
- 答案中的每个事实句都要能落到 KU ID、claim ID 或 `[S#, L#]`；
- 查询本身不改知识；发现缺口走回流，不顺手建卡。

## 二、输入与前置

| 输入 | 用途 |
|---|---|
| 用户问题 | 明确对象、时间、范围 |
| `04-knowledge/units/**` | 卡片事实与 `verification_status` |
| `04-knowledge/structure/` | 层级导航（若已建） |
| `04-knowledge/quality/relations.yml` | 对象间关系 |
| `04-knowledge/quality/claim-registry.yml` | 断言及其证据 |
| `04-knowledge/quality/evidence/*.jsonl` | 原文引文与行号 |
| `03-processing/*/mentions.jsonl` | 判断“来源提过但未建卡” |

## 三、步骤

### 1. 解析问题

拆出：问的是哪个对象、哪个字段/关系、需要多深的证据。问题含多个对象时拆成子问题逐个检索。

### 2. 检索

按顺序查：精确 `title` / `aliases` → `semantic_unit_refs` → 关系与 claim → 全文 `full.md` 定向检索。

命中候选后按类型过滤，不把 `other/` 池与 mention 池的内容当作知识。

### 3. 判定可答性

三档，必须分开说：

| 档位 | 判据 | 处置 |
|---|---|---|
| 可答 | 有 KU 或 claim，且有证据 | 正常作答，标状态与来源 |
| 来源不足 | 来源有提及，但字段/证据不够 | 说清缺哪几项，不推断 |
| 库内无卡 | 来源有述、库内没建 | 按不变量 5 回流候选账本，答案里不当作知识陈述 |

### 4. 作答

- 每个事实句后给依据：KU ID / `rel-*` / `clm-*` / `[S#, L#]`；
- 标注证据等级（`source_backed_only` 等）与来源数；
- 单来源结论必须写“单一来源，未交叉验证”；
- 卡片「未解决项」里的空白要在答案里体现，不替来源补。

### 5. 回流

发现“来源有、库内没建”或“库内冲突”时，写入对应 `candidate-ledger.jsonl` 并说明 `origin_type: query`；本轮不建卡。

## 四、输出

```text
答案：<结论，逐句带依据>
依据：<KU / claim / relation / [S#, L#]>
边界：<证据等级、来源数、缺什么>
缺口：<来源不足 / 库内无卡 / 无>
```

## 五、阻断与失败

1. 只有模型记忆、没有库内依据——不答；
2. 只有 mention 或 `other/` 记录——不作为答案依据；
3. 证据等级与来源数不匹配（如单来源称 confirmed）——先报告状态问题；
4. 问题涉及结构层级但层级未建——说明未建，不用推测补层级。

## 六、验收

- 每个事实句可回查；
- 三档可答性表述正确；
- 缺口有去向（候选账本或明确 blocked）；
- 没有把库外知识写成本库结论。

## 七、引用

- `01-domain/knowledge-unit-field-contract.md`（字段、证据、提及）
- `04-knowledge/quality/relations.yml`、`claim-registry.yml`、`evidence/`
- `.agents/pipeline.md` 第二、三、七节（路由、候选边界、不变量 5）
- `AGENTS.md` 原则 7（证据不足保留不确定）
