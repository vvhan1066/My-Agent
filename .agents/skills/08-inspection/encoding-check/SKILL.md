---
name: encoding-check
kind: leaf
triggers:
  - 编码检查
  - 文本完整性
  - 乱码排查
description: 检查文件的编码、换行、不可见字符与哈希一致性，产出问题清单；只报告与建议，不改来源正文。
---

# encoding-check — 编码与文本完整性

## 一、定位

确定性的字节层检查。它回答“文件有没有坏”，不回答“内容对不对”。

边界：

- `02-sources/` 只追加，发现编码问题也只能报告，不得直接修复；
- 修复中间产物前先确认能由来源重算；
- 哈希不一致是阻断项，不是风格问题。

## 二、输入

| 范围 | 重点 |
|---|---|
| `02-sources/<doc-id>/` | `full.md` 哈希、编码、换行 |
| `03-processing/` | JSONL 可解析、行数、重复键 |
| `04-knowledge/` | YAML / Markdown 可解析、异常字符 |
| `.agents/skills/` | frontmatter 可解析 |

## 三、步骤

### 1. 字节层

检查：UTF-8 是否可解码、有无 BOM、换行是 LF 还是 CRLF、有无 NUL 与替换字符 U+FFFD。

### 2. 不可见与异常字符

检查零宽字符、全角/半角混用导致的解析差异、Markdown 表格断行、未闭合代码块。

### 3. 结构层

- JSONL：每行可 `json.loads`，键集合一致；
- YAML：可解析，缩进合法；
- Markdown：frontmatter 首尾 `---` 配对。

### 4. 哈希与记录

对 `full.md` 重算 SHA-256，与 `manifest.json` 的 `body_sha256` 比对；不一致时同时核对原件与 OCR 输出，不得改 manifest 迁就文件。

### 5. 报告

按文件列：问题、严重度（`blocking` / `warning`）、建议动作、是否可以自动重算。

## 四、输出

- `06-runtime/governance/encoding-report-<YYYY-MM-DD>.md`
- 修复建议（不直接执行）

## 五、阻断与失败

1. 来源哈希不符——阻断，报告并等待用户决定；
2. JSONL 有不可解析行——报告行号，不跳过；
3. 需要改写来源才能修——拒绝，改为报告；
4. 修复会改变历史产物——先备份方案获批。

## 六、验收

- 每个问题可复现到文件与行；
- 来源文件未被修改；
- 哈希结论基于重算而非引用旧记录。

## 七、引用

- `02-sources/_catalog.md`（登记口径）
- `02-sources/<doc-id>/manifest.json`（哈希来源）
- `AGENTS.md` 原则 3（来源只读）
