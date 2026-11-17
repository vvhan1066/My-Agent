@AGENTS.md

# Claude Code adapter

- `.agents/skills/` 是唯一语义 Skill 权威根；`.claude/skills/` 只放指向权威目录的发现链接，不复制 Skill 正文。
- `.claude/settings.json` 与 `.codex/hooks.json` 都调用 `scripts/agent_guard.py`——三者**均未创建**：Step 5（客户端适配与 Hook）已于 2026-11-17 取消，`agent_guard.py` 转按需，将来真要接客户端时再一并做。Markdown guard 解释策略，不替代可执行门禁。
- 用户级指令和自动记忆是非权威背景；可变事实必须回到当前 checkout、实时文件检查和带时间戳的运行状态。
- Step 3 已于 2026-11-17 关账（两个来源跑通、18/18 Skill 建完并校验、契约对照已裁决、外部核验方案落地、K11 日志回补）。Step 4 已于 2026-11-17 收尾完成（6 个必做执行器 + 54 个 unittest 用例 + 复盘，版本标 v1.0），方案见 `docs/step4-plan.md`。其余 7 个执行器按需待建——不把计划中的文件当成已存在的事实，尤其 `agent_guard.py`、`.claude/settings.json`、`.codex/hooks.json` 至今不存在。**2026-11-17 20:25 起暂停施工，不再开新任务**（暂停点见 `docs/step4-plan.md` §九）。
