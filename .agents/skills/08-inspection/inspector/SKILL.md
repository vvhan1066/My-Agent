---
name: inspector
kind: leaf
triggers:
  - 状态检查
  - 配置检查
  - 目录一致性
description: 检查仓库结构与运行状态是否与文档声明一致（目录、清单、健康快照、Skill 路由），只报告不改写。
---

# inspector — 配置与状态检查

## 一、定位

回答“文档说的和磁盘上的是不是一回事”。检查对象是结构、登记、状态投影，不是知识内容。

边界：

- 只读；发现不一致时报告，不自动修；
- health 与文档都是投影，权威是磁盘；
- 不把“检查通过”当成知识验收。

## 二、输入

| 对象 | 检查点 |
|---|---|
| `AGENTS.md` 目录索引 | 列出的目录是否都存在 |
| `02-sources/_catalog.md` | 行 ↔ 目录 ↔ manifest 是否一一对应 |
| `03-processing/*/manifest.json` | 产物文件与计数是否存在 |
| `06-runtime/state/current-health.json` | 是否可由磁盘重算 |
| `.agents/skills/` | 路由表中 Skill 是否都已创建 |
| `06-runtime/automation/*/manifest.json` | 声明的工件是否存在 |

## 三、步骤

### 1. 结构盘点

遍历顶层目录与关键子目录，和 `AGENTS.md` 第六节逐项比对；缺目录、多目录都记。

### 2. 登记一致性

`_catalog.md` 每一行：目录存在、`manifest.json` 存在、`full.md` 哈希一致；反向也要查——目录有而目录未登记。

### 3. 状态投影

运行 `scripts/write_health.py` 重算，与现有 `current-health.json` 比对；不一致时以重算结果为准，报告差异。

### 4. Skill 路由

`.agents/pipeline.md` 与 `.agents/skills/README.md` 提到的 Skill，逐个检查目录与 `SKILL.md`；未创建的标“计划中”，不写成已存在。

### 5. 报告

按 `blocking` / `warning` / `note` 分组，每条给路径与差异。

## 四、输出

- `06-runtime/governance/inspector-report-<YYYY-MM-DD>.md`
- 状态差异清单与建议动作

## 五、阻断与失败

1. 重算脚本失败——报告脚本错误，不沿用旧快照冒充；
2. 声明了不存在的文件——记为 `blocking`；
3. 修复需要改用户文件——先获授权。

## 六、验收

- 每条差异可指到具体路径；
- 未修改任何知识或来源文件；
- “计划中”与“已存在”分清。

## 七、引用

- `AGENTS.md` 第六、七节
- `06-runtime/README.md`
- `06-runtime/state/current-health.json`
- `scripts/write_health.py`
- `.agents/skills/README.md`
