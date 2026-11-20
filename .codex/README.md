# Codex 适配层

本目录只做 Codex 的技能发现与（将来的）Hook 适配，不保存语义规则。

**唯一事实源**：`.agents/skills/`。本目录下的 `skills/` 全部是指向那里的**目录链接**，不含任何副本——改技能只改 `.agents/skills/`，链接自动生效。

## 当前状态（2026-11-20）

| 项 | 状态 |
|---|---|
| `.codex/skills/` 18 个技能链接 | ✅ 已建立并校验（`--check` 18/18），`codex doctor` 报 `startup warning skills 0` |
| `.codex/hooks.json` PreToolUse Hook | ❌ 未接入（Step 5 已取消；`agent_guard.py` 未创建） |

## 为什么需要拍平的链接

Codex 扫描技能只看两层目录、取一层叶子：

```text
<项目根>/.codex/skills/<skill-name>/SKILL.md   ← 只认这一层
~/.codex/skills/<skill-name>/SKILL.md          ← 用户级，同样只认一层
```

而本项目的技能按分组放在 `.agents/skills/<group>/<skill>/SKILL.md`（两层），所以用目录链接把每个技能拍平到 `.codex/skills/` 下。技能正文仍只有一份。

`skills/` 已加入 `.gitignore`：目录链接不能进版本控制，否则 git 会把链接目标的内容重复存一份。换机器或克隆后需重建：

```bash
python scripts/link_client_skills.py --client codex          # 只建本客户端
python scripts/link_client_skills.py --client codex --check  # 只检查
python scripts/link_client_skills.py --client codex --remove # 移除链接
```

不带 `--client` 时同时处理 Claude Code 与 Codex 两个适配层。Windows 用目录 junction（`mklink /J`），不需要管理员权限；其他平台用 symlink。

## 在 Codex 里怎么用

1. 用 Codex 打开本项目根目录（`MyAgent-vvhan`）。`AGENTS.md` 会自动作为项目指令加载，`.codex/skills/` 下的 18 个技能自动被发现。
2. 不需要命令前缀，直接说要做的事，Codex 会按技能 `description` 里的触发条件匹配；也可以直接点名，例如「按 ingest 技能摄入这个文件」。
3. 新建/删除技能后重跑一次 `link_client_skills.py`，已有技能改名或改内容无需重跑（链接指向目录，实时生效）。

## 未做的部分（原 Step 5，已取消）

1. ~~`.codex/hooks.json` 配置 PreToolUse Hook 调用 `agent_guard.py`~~：取消。门禁靠 Agent 遵守 SKILL.md 与人工审阅，不做客户端硬拦截。
2. 若将来要接：先创建 `scripts/agent_guard.py`，确认 Hook 被 Codex 加载并信任，再谈启用。

## 边界

本目录不写任何语义规则，不复制契约、不复制字段表。技能正文只在 `.agents/skills/` 一处。
