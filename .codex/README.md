# Codex 适配层

本目录只做 Codex 的 Hook 适配，不保存语义规则。

Step 4 计划：

1. 在 `.codex/hooks.json` 中配置 PreToolUse Hook，调用 `scripts/agent_guard.py`。
2. 使用目标机器可执行的 Python 命令，不依赖 POSIX 的 `/usr/bin/python3`。
3. 不依赖 `$(git rev-parse --show-toplevel)` 的子 shell；路径由 Hook 环境变量或项目根提供。
4. 在 Codex 客户端确认 Hook 被加载和信任。

当前为空；不声称 Codex 硬门禁已启用。
