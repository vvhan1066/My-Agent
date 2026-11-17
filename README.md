# My-Agent

面向个人长期使用的知识蒸馏系统。它把网页、PDF、书籍、笔记和对话记录转化为可查询、可引用、可追溯的个人知识库。

> 当前版本：v1.0（2026-11-17，Step 4 收尾定稿；Step 5 已取消、Step 6 并入）
> 当前阶段：Step 1–4 已完成；v1.0 指规则、Skill、脚本与测试齐备，不代表知识已验证或发布就绪；**2026-11-17 20:25 起暂停施工，不再开新任务**（暂停点见 [docs/step4-plan.md](docs/step4-plan.md) §九）
> 来源与知识规模：以 `06-runtime/state/current-health.json` 为准（由 `scripts/write_health.py` 生成）
> 重建计划：[docs/rebuild-plan.md](docs/rebuild-plan.md)

---

## 它和普通笔记库的区别

普通笔记库保存文本；My-Agent 保存**带来源、证据和状态的知识单元**。

```text
来源（只读）
  -> 完整阅读与覆盖证明
  -> 语义单元
  -> 候选账本
  -> 证据
  -> 类型化写回
  -> 可查询的知识元 / claim / relation
```

每条知识都必须能回答三个问题：

1. 它来自哪里？
2. 它现在处于什么验证状态？
3. 它是 Agent 判断、外部证据，还是仍然存疑？

---

## 快速开始

规则层、18 个 Skill、6 个必做执行器与测试套件已就位（v1.0）。其余执行器按需增加。

```powershell
# 查看系统总纲
Get-Content AGENTS.md

# 查看当前重建进度与复盘
Get-Content docs/rebuild-plan.md
Get-Content 06-runtime/governance/retrospect-2026-11-17.md
```

常用命令（本机解释器示例，测试用标准库 `unittest`，不需要 pytest）：

```powershell
# 全量回归
python -m unittest discover -s tests -v

# 单卡契约门禁（必须显式给出卡片路径）
python scripts/validate_knowledge_unit.py 04-knowledge/units/terms/oldowan.md

# 证据日志门禁（K11）
python scripts/check_evidence_log.py

# 健康快照：默认只报告差异，--fix 才写
python scripts/write_health.py

# 仓库结构审计（只读）
python scripts/audit_repo.py

# 输出索引：默认只报告差异，--fix 才写
python scripts/build_output_index.py
```

---

## 目录结构

```text
AGENTS.md                 权威总纲
CLAUDE.md                 Claude Code 薄适配入口
README.md                 本文件
.agents/                  事件路由、guards、唯一 Skill 语义根
.claude/                  Claude Code 发现链接与 Hook
.codex/                   Codex Hook
01-domain/                类型、层级、命名与领域覆盖
02-sources/               只读来源（只追加）
03-processing/            摄入覆盖证明与语义中间产物
04-knowledge/
  units/                  16 类核心 + 2 类按需知识元
  structure/              domain / dimension / theme / topic（dimension / theme 按需）
  quality/                claim、relation、evidence、验证日志
  other/                  未归类池（不是 KU 类型，不计入类型覆盖）
05-outputs/               查询、写作与导出产物
06-runtime/               状态、治理、work package 与评测
scripts/                  受控机械执行器
tests/                    回归测试
docs/                     重建计划与设计记录
```

---

## v1.0 范围

保留 COPYS 的 18 个 leaf Skill（完整流程）：

| 分组 | Skill |
|---|---|
| 协调 | `system-upgrade` |
| 摄入 | `ingest` |
| 验证 | `verify` |
| 质量 | `audit-confidence`、`lint`、`reconcile` |
| 成长 | `build-hierarchy`、`enrich`、`evolve-hierarchy`、`synthesize` |
| 输出 | `compose`、`query`、`retrospect` |
| 检查 | `encoding-check`、`inspector`、`read-full`、`system-review` |
| 展示 | `knowledge-graph` |

脚本不照搬 41 个，只保留约 8–10 个真正重复、可测试的确定性执行器，其余按真实需求增加。理由见 [docs/rebuild-plan.md](docs/rebuild-plan.md)。

---

## 设计取舍

相对 COPYS 的完整工作流，My-Agent 保留完整流程，只做五处“归属化”：

1. **通用领域**：不绑定信息图表史；16 类核心 + 2 类按需 KU 作为可替换默认值。
2. **完整五级主轴**：`domain -> dimension -> theme -> topic -> KU` 全支持；dimension / theme 按需启用，不预建 33 个 Theme。
3. **18 个 leaf Skill 全保留**：覆盖生产、验证、质量、成长、输出、检查、展示、协调完整链路。
4. **脚本按需**：不照搬 41 个脚本，只保留核心确定性执行器，其余按需求增加。
5. **双客户端薄适配**：`.agents/skills/` 是唯一语义根；Claude Code 和 Codex 只做发现链接与 Hook。

---

## 状态诚实

- 空目录不等于“已摄入”，空 claim 表不等于“已验证”。
- health、backlog、测试通过只是运行信号，不是知识成立。
- 证据不足必须保留 `needs_evidence`、`tentative`、`model_supported` 等状态。
- 未经用户当次授权，不 commit、不 push、不删除用户文件。
