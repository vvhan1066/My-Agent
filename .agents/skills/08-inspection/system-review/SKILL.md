---
name: system-review
kind: leaf
triggers:
  - 系统审查
  - 规则一致性
  - 状态诚实检查
description: 审查规则层自身是否一致、引用是否悬挂、状态声明是否与磁盘相符；产审查结论，不直接改规则。
---

# system-review — 系统规则审查

## 一、定位

检查 `AGENTS.md`、契约、taxonomy、pipeline、Skill 之间是否互相矛盾，以及文档有没有声称未完成的事。

边界：

- 审查对象是规则与状态，不是知识内容；
- 发现规则冲突时提出选项，由用户裁决；
- 不自动改契约或删除规则。

## 二、输入

| 对象 | 检查点 |
|---|---|
| `AGENTS.md` | 与下位文档是否一致 |
| `01-domain/` | 契约、taxonomy、命名、词表互相引用 |
| `.agents/pipeline.md` | 路由与候选边界 |
| `.agents/skills/` | 正文是否复制契约、是否引用不存在文件 |
| `README.md` / `CLAUDE.md` | 阶段与状态是否同步 |
| `docs/rebuild-plan.md` | 已完成/未完成是否与磁盘相符 |

## 三、步骤

### 1. 引用完整性

所有文档中的路径、Skill 名、脚本名逐个解析；不存在即记 `blocking`，计划中的要显式标“尚未创建”。

### 2. 规则一致性

- 类型数、字段数、状态取值在不同文档是否一致；
- 路由表与 Skill 目录是否一致；
- 优先级顺序是否有环或冲突；
- 同一规则是否出现两个权威源。

### 3. 状态诚实

- 文档中的阶段、计数、验收说法与 `current-health.json`、work package 是否相符；
- 有没有把计划、空模板、脚本通过写成“已完成”；
- `deferred` / `blocked` 是否被记成完成。

### 4. 报告

按 `blocking` / `warning` / `note` 分组；每条给两处出处（哪份文档 vs 哪份事实）。

## 四、输出

- `06-runtime/governance/system-review-<YYYY-MM-DD>.md`
- 规则修订建议（不改正文）

## 五、阻断与失败

1. 审查需要理解业务语义且无据——标待定，不猜；
2. 发现规则冲突但用户未定——并列选项；
3. 修复需改权威文档——先获授权。

## 六、验收

- 每条结论有两处出处；
- 区分“规则冲突”与“表述风格”；
- 没有静默修改任何规则文件。

## 七、引用

- `AGENTS.md`（总纲与优先级）
- `01-domain/knowledge-unit-field-contract.md`
- `.agents/pipeline.md`
- `.agents/guards/state-honesty.md`
- `docs/rebuild-plan.md`
