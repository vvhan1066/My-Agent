---
name: retrospect
kind: leaf
triggers:
  - 回顾
  - 复盘
  - 阶段复盘
  - 经验沉淀
description: 对一个 work package 或阶段做复盘：以候选账本、证据、卡点与健康快照为事实源，产复盘结论、判例与待办；不升级知识状态，不把运行信号当知识裁决。
---

# retrospect — 回顾与复盘

## 一、定位

把已经跑过的一段工作重新看一遍：计划了什么、实际做了什么、差在哪、下次怎么少犯错。产物是结论、判例与待办，不是新的知识。

边界：

- 与 `system-review` 分工：review 查规则是否自洽，retrospect 查这一轮工作做得怎样；
- 与 `synthesize` 分工：synthesize 跨对象找模式，retrospect 跨步骤找问题；
- 不改 `verification_status`，不写 claim，不把复盘结论当知识事实；
- 复盘只能依据记录，不依据记忆；记录缺失就先补生成。

## 二、输入

| 输入 | 用途 |
|---|---|
| work package（`manifest.json`、`candidate-ledger.jsonl`、`summary.md`） | 计划与实际对账 |
| `06-runtime/state/current-health.json` | 规模与独立组数（数字只引用不手写） |
| `04-knowledge/quality/` 下的证据、关系、验证日志 | 验证进度与缺口 |
| 缺陷与卡点清单（`defects.md`、卡点表） | 未解决的问题 |
| `05-outputs/` 与 file-back 记录 | 输出闭环情况 |

## 三、步骤

### 1. 定范围

明确复盘对象（哪个包、哪个阶段）、起止时间与覆盖范围；未覆盖的部分显式写出，不冒充全局结论。

### 2. 收集事实

只抄事实与出处，不先下评价。计数一律引用生成文件，不手写；候选状态按 `candidate` 至 `blocked` 的原始记录统计，不合并口径。

### 3. 计划与实际对账

逐项比对：目标项、实际产出、差异、差异原因。原因只归四类——契约缺项、流程设计问题、执行不到位、外部阻塞；理由不足的标待定，不猜。

### 4. 沉淀判例

把可复用的定式写成判例，每条给：适用条件 / 当时的决定 / 依据 / 可复用结论。判例是**经验**，不是规则；要变成规则须走 `system-upgrade`。

### 5. 待办与归属

待办分类：契约 / 流程 / 脚本 / Skill / 文档 / 无处置。每条给责任方（用户裁决或 Agent 执行）、状态（open / blocked / deferred），以及触发条件（什么情况下重启）。

### 6. 输出与回流

包内复盘写该 work package 目录的 `retrospect.md`；阶段级或跨包复盘写 `06-runtime/governance/retrospect-<YYYY-MM-DD>.md`。复盘中发现的知识缺口或新对象，回流候选账本，不直接写卡。

## 四、输出

- 复盘记录（范围 / 事实 / 对账 / 判例 / 待办）
- 治理待办清单
- 可复用判例条目

## 五、阻断与失败

1. 记录不全（缺账本、缺健康快照）——先补生成，不凭记忆写复盘；
2. 复盘结论被要求写成 claim 或改进 KU——拒绝，走候选流程；
3. 发现 `deferred` / `blocked` 被记成完成——就地纠正并记入复盘；
4. 评价对象是人而非记录——只对事与记录，不做主观归因；
5. 复盘被当成验收仪式——明确写出「不构成验收通过或发布就绪」。

## 六、验收

- 每条事实都有出处（文件 + 行或字段），计数来自生成文件；
- 计划与实际逐项对账，无遗漏、无静默跳过；
- 判例有适用条件与依据，未越级当作规则；
- 待办有分类、责任方、状态与重启条件；
- 没有改动知识文件与验证状态，也没有自称验收通过。

## 七、引用

- `.agents/pipeline.md`（§三 候选状态、§六 work package、§八 验收）
- `.agents/guards/state-honesty.md`
- `06-runtime/state/current-health.json`
- `06-runtime/automation/`、`06-runtime/governance/`
- `04-knowledge/quality/verification-log.md`
- `docs/rebuild-plan.md`
