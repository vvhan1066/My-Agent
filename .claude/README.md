# Claude Code 适配层

本目录只做 Claude Code 的发现与 Hook 适配，不保存语义规则。

**唯一事实源**：`.agents/skills/`。本目录下的 `skills/` 全部是指向那里的**目录链接**，不含任何副本——改技能只改 `.agents/skills/`，链接自动生效。

## 当前状态（2026-11-20）

| 项 | 状态 |
|---|---|
| `.claude/skills/` 18 个技能链接 | ✅ 已建立并校验（`--check` 18/18） |
| `scripts/agent_guard.py` PreToolUse Hook | ❌ 未接入（Step 5 已取消） |
| `.claude/settings.json` | ❌ 不存在 |

`skills/` 已加入 `.gitignore`：目录链接不能进版本控制，否则 git 会把链接目标的内容重复存一份。换机器或克隆后需重建：

```bash
python scripts/link_client_skills.py --client claude          # 只建本客户端
python scripts/link_client_skills.py --client claude --check  # 只检查
python scripts/link_client_skills.py --client claude --remove # 移除链接
```

不带 `--client` 时同时处理 Claude Code 与 Codex 两个适配层。

Windows 用目录 junction（`mklink /J`），不需要管理员权限；其他平台用 symlink。

## 未做的部分（原 Step 5，已取消）

1. ~~`.claude/settings.json` 配置 PreToolUse Hook 调用 `agent_guard.py`~~：取消。门禁靠 Agent 遵守 SKILL.md 与人工审阅，不做客户端硬拦截。
2. 若将来要接：`agent_guard.py` 脚本已在 `scripts/` 下保留（按需脚本），接入前需先确认 Hook 被加载并被信任。

## 边界

本目录不写任何语义规则，不复制契约、不复制字段表。技能正文只在 `.agents/skills/` 一处。
