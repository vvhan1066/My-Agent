# Claude Code 适配层

本目录只做 Claude Code 的发现与 Hook 适配，不保存语义规则。

Step 4 计划：

1. 将 `.claude/skills/<name>` 恢复为指向 `../../.agents/skills/<path>` 的目录链接。
2. 在 `.claude/settings.json` 中配置 PreToolUse Hook，调用 `scripts/agent_guard.py`。
3. 在目标机器确认 Hook 被加载、被信任，并能实际拒绝危险操作。

当前为空；`.claude/skills/` 尚无链接，不声称 Claude 已发现任何 Skill。
