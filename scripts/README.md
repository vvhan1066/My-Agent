# Scripts — 受控机械执行器

本目录只承载确定性索引、校验、证据分流和经授权写回。Agent 与 Skill 契约负责语义阅读和裁决。

Step 4 精选核心执行器（方案见 `docs/step4-plan.md`），其余按需增加：

| 脚本 | 状态 | 职责 | 风险 |
|---|---|---|---|
| `validate_knowledge_unit.py` | 已建（P0 门禁） | 单卡 KU 契约校验 | 只读 |
| `check_evidence_log.py` | 已建（P0 门禁） | `applied` evidence ⇄ 日志行一一对应（K11 根因） | 只读 |
| `write_health.py` | 已建（两段式） | 生成 health 快照；默认只报告差异，`--fix` 才写 | 派生写回（`--fix`） |
| `audit_repo.py` | 已建（M3） | 只读结构、字段、链接、状态审计（13 项；原件缺件＝warning、坏件＝blocking） | 只读 |
| `verify_apply_evidence.py` | 已建（M3） | evidence 预检、dry-run、原子写回（证据 + 日志同事务，K11） | 需确认（`--apply`） |
| `build_output_index.py` | 已建（M4，P3） | 生成输出索引（K9）；生成内容不含时间戳，二次运行幂等 | 派生写回（`--fix`） |
| `build_knowledge_graph_data.py` | 已建（2026-11-20，原 §3.2 第 11 项） | 从 KU + `relations.yml` 生成图谱数据与只读页面（`05-outputs/graph/`）；未批准谓词与悬空边只记缺口不画 | 派生写回（`--fix`） |
| `agent_guard.py`、`validate_processing.py`、`skill_registry.py`、`build_runtime_index.py`、`evidence_batch_runner.py`、`run_sync_closure.py` | 按需 | 见 `docs/step4-plan.md` §3.2（各有触发条件） | 只读 / 派生写回 / 需确认 |

权限边界：

- `audit_*` / `validate_*`：只读，不修改知识或来源。
- `build_*` / `index_*` / `write_*`：只写明确声明的派生投影；统一两段式——默认只报告差异，加 `--fix` 才写。
- `verify_apply_evidence.py`：必须显式 `--apply`，失败回滚。
- 任何脚本都不得选择 KU 类型、裁决 claim 真伪、自动提升验证状态、创建分支或推送。
