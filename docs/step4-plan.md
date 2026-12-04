# Step 4 施工方案 — 脚本与测试

- 日期：2026-11-17
- 状态：**已批准，已完成（2026-11-17）**；进度与结论见 §八，复盘见 `06-runtime/governance/retrospect-2026-11-17.md`。
- 变更记录：
  - 2026-11-17 批准版：必做 7 个、按需 6 个，`agent_guard.py` 列入必做。
  - 2026-11-17 **计划变更**（用户宣布，非施工事故）：**Step 5（客户端适配与 Hook）取消**，**Step 6（复盘与 v1.0 定稿）并入 Step 4 收尾**。不接线就没有落地场景，`agent_guard.py` 由必做降为**按需/后置**（触发条件＝将来真要接客户端）。同步调整：§3.1 必做 7→6、§3.2 新增 `agent_guard` 条目、§四 放行链去掉该分支、§五 去掉 `test_agent_guard`、§八 M4 去掉该脚本。
  - 2026-11-17 **收尾追加检查**（用户裁决）：`audit_repo.py` 增加原件两档判定——**缺件＝warning**（第三方材料有意排除，计入 warning 汇总，不阻断，退出码仍 0）、**坏件＝blocking**（原件在但 SHA-256 与 manifest 不符，证据链已断，判失败）。配套 2 个用例（缺件仍退出 0、坏件必须 FAIL，均在临时副本上做）。`docs/EXCLUDED-THIRD-PARTY.md` 的后果表述由「不会发生」改为「报 warning 级缺件提示，不阻断」。
- 前置：Step 3 已关账（2026-11-17）。契约最终未动，故 `validate_knowledge_unit.py` **门禁化只做一次**，不做两遍。
- 母计划：`docs/rebuild-plan.md` §七。本文件是其施工级展开；冲突时以母计划为准。

---

## 一、范围

把 Step 3 验证过、真正重复且确定性的机械工作固化为脚本，配测试与门禁。**不追求脚本数量**：本轮必做 6 个，按需/后置 7 个，共 13 个；不照搬 COPYS 的 41 个。

---

## 二、三条设计标准

### 2.1 脚本分层铁律：Agent 做语义，脚本做机械

每个脚本的职责描述必须能还原成**格式、计数、对应关系**三类断言之一。凡描述里出现「判断内容对错 / 判类型 / 判关系方向 / 判证据是否成立」，说明职责划错，本轮**没有**这类脚本；有四个脚本最容易越界，见 §3.3 的四条禁令。

自查结果：

| 脚本 | 机械性归类 | 是否越界 |
|---|---|---|
| `validate_knowledge_unit.py` | 格式 + 计数 | 否 |
| `check_evidence_log.py` | 对应关系 | 否 |
| `verify_apply_evidence.py` | 格式 + 对应关系 | 否（禁判「证据是否支持断言」，见禁令 1） |
| `audit_repo.py` | 对应关系（路径/引用） | 否（禁评知识质量，见禁令 2） |
| `write_health.py` | 计数 | 否 |
| `build_knowledge_graph_data.py` | 对应关系（照抄 `relations.yml`） | 否（禁推断关系，见禁令 3） |
| `agent_guard.py`（本轮后置） | 格式（路径与命令模式） | 否（禁判断意图，见禁令 4） |
| 派生/编排类（§3.2） | 计数 + 调度 | 否 |

**没有职责划错、需要单独说明的脚本。** 若将来出现「自动类型裁决」「自动关系选择」「自动层级挂载」「通用语义 writer」，一律不写——它们不是脚本职责划分问题，是系统原则禁止。

### 2.2 派生回写两段式

凡会回写**派生数据**（状态快照、索引、图谱）的脚本，一律实现 `--fix` 模式：

- 默认（不带 `--fix`）：只报告差异，**不写任何文件**，退出码仅表示「有无差异」；
- 带 `--fix`：才写回，且写前打印将被改动的文件清单。

需要此模式的脚本：`write_health.py`、`skill_registry.py`、`build_runtime_index.py`、`build_knowledge_graph_data.py`、`build_output_index.py`、`run_sync_closure.py`。

**不需要**此模式的两类：

- 只读脚本（`validate_knowledge_unit.py`、`check_evidence_log.py`、`audit_repo.py`、`validate_processing.py`、`agent_guard.py`）——它们根本不写；
- `verify_apply_evidence.py`——它写的是**知识本体**而不是派生数据，走的是更严格的「dry-run + 显式 apply + 已批准 change-set」，`--fix` 那种一键写回对它不安全，故不适用。

### 2.3 门禁顺序对齐放行链，且不得替代语义审

放行链：`来源 → 准入与建卡 → 证据 → 状态 → 关系与结构 → 回归`。每个门禁在链上的位置见 §4。

**硬声明**：脚本全绿只代表**机械通过**（格式合法、计数达标、引用可解析、对应关系成立）。语义是否正确——类型判得对不对、关系谓词是否恰当、证据是否真的支持该断言——**仍由 Agent 或人审**。任何脚本的退出码都不得被当作语义审的替代品，也不得据此写「已验证」。

---

## 三、脚本清单

### 3.1 本轮必做（6 个）

| # | 脚本 | 职责（一句话，机械） | 输入 | 输出 | 门禁 | 优先级 |
|---|---|---|---|---|---|---|
| 1 | `scripts/validate_knowledge_unit.py` | 校验单张 KU：13 必填键与取值、正文五节与顺序、要点条数与标记计数、类型专有必填键存在性 | 一张卡的路径 | stdout 结论 + 退出码 | **是**（建卡、改卡） | P0 |
| 2 | `scripts/check_evidence_log.py`（新） | 仓库级：`applied` 的 evidence 与 `verification-log.md` 日志行一一对应；卡片/关系里引用的 evidence id 均可解析 | `04-knowledge/quality/`、`04-knowledge/units/` | 报告 + 退出码 | **是**（证据/状态写回后） | P0 |
| 3 | `scripts/verify_apply_evidence.py` | 按已批准的 change-set 做预检、dry-run、原子写回（含失败回滚） | apply-plan + evidence JSONL | 写回结果与日志行 | 是（apply 路径，非默认执行） | P1 |
| 4 | `scripts/write_health.py` | 生成 `06-runtime/state/current-health.json`（来源数、独立组数、KU/claim/relation/evidence 计数） | 磁盘事实 | `06-runtime/state/current-health.json` | 否（派生，`--fix`） | P1 |
| 5 | `scripts/audit_repo.py` | 只读审计：路径存在、frontmatter 可解析、Skill 引用、文档状态与快照口径、原件缺件/坏件两档 | 全仓库 | 报告 + 退出码（0 可含 warning） | 否（回归用） | P1 |
| 6 | `scripts/build_output_index.py`（新，K9） | 从 `05-outputs/` 元数据生成 `05-outputs/index/index.md` | 输出目录与草稿头部元数据 | `05-outputs/index/index.md` | 否（派生，`--fix`） | **P3（最低）** |

> K9 说明：生成器落地前，`05-outputs/index/` 若出现手工登记的索引文件，**文件头必须标注「手工登记，可能滞后」**。当前该目录只有 `.gitkeep`，无需标注。

### 3.2 按需 / 后置（7 个）

| # | 脚本 | 职责 | 何时做 |
|---|---|---|---|
| 7 | `scripts/agent_guard.py` | 客户端 PreToolUse 硬门禁：拦截对 `02-sources/` 的改写、`git reset`/`rm -rf`/`sed -i` 等破坏性命令（明确不是沙箱） | **将来真要接客户端时**（Step 5 已取消，不再是独立步骤） |
| 8 | `scripts/validate_processing.py` | compact-v4 指纹、scope、行跨度并集校验（孤儿行/重叠行） | 下一次摄入前 |
| 9 | `scripts/skill_registry.py` | 从 18 个 `SKILL.md` frontmatter 派生注册表快照 | 需要机器可读 Skill 清单时 |
| 10 | `scripts/build_runtime_index.py` | 生成 `06-runtime/automation/` 批次索引 | 第二批 work package 出现时 |
| 11 | `scripts/build_knowledge_graph_data.py` | 照抄 `relations.yml` 生成图谱数据 | **已建**（2026-11-20，触发＝展示层需要；同时产出只读页面 `05-outputs/graph/graph.html`） |
| 12 | `scripts/evidence_batch_runner.py` | 批次机械编排（collect → dry-run → apply） | 单批 evidence 超 20 条时 |
| 13 | `scripts/run_sync_closure.py` | 生成投影 closure / `--check-generated` | 发布投影前 |

### 3.3 四条禁令（写在脚本头注释里）

1. `verify_apply_evidence.py` **不得**判断「证据是否支持断言」——只做 9 字段合法性、`quote` 是否为 `location` 覆盖行的逐字子串、状态迁移是否合法、change-set 是否已批准。
2. `audit_repo.py` **不得**评价知识质量、置信度或类型判定对错——只报告结构事实。
3. `build_knowledge_graph_data.py` **不得**推断关系——图上只出现 `relations.yml` 里已有的边。
4. `agent_guard.py`（后置）**不得**判断意图——只按路径与命令模式阻断，并明确它不是沙箱。

---

## 四、门禁顺序与理由

```text
来源
  └─ validate_processing    （摄入产物结构，按需；`agent_guard` 已转按需，见 §3.2）
准入与建卡
  └─ validate_knowledge_unit  [P0 门禁 1]
证据
  └─ verify_apply_evidence    （apply 路径，需批准）
状态
  └─ check_evidence_log       [P0 门禁 2]
关系与结构
  └─ （本轮无门禁；见 §7 挂账）
回归
  └─ audit_repo + 派生生成 + tests
```

顺序理由：

1. **单卡校验在前**——最便宜、失败最局部；坏卡不写进仓库，后面所有门禁都不必为它兜底。
2. **日志完整性居中**——它横跨 evidence、日志、卡片三方，必须在卡片与证据都落地之后才能比对；又必须在派生之前，因为派生消费的是「已一致」的状态。
3. **派生生成最后**——投影只能作为输出，不能反过来当输入。先跑派生，会把不一致固化进快照，等于给错误盖章。
4. **回归是横向的**——`audit_repo` 与 tests 不对单次写回做门禁，而是每批次收尾跑一次。

两个 P0 门禁与其余脚本的关系：**P0 决定「能不能写」，其余决定「写得整齐不整齐」**。后者失败只报 `warning`，不阻断写回。

---

## 五、测试范围

| 脚本 | 测试文件 | 必测用例 | 是否必配 |
|---|---|---|---|
| `validate_knowledge_unit.py` | `tests/test_validate_knowledge_unit.py` | 合法卡；**空「要点」不得空真通过**（盲点 1 回归）；**非 `[S#, L#]` 记法要明确报「记法不识别」而不是静默计 0**（盲点 2 回归）；缺键；五节顺序错 | 必配 |
| `check_evidence_log.py` | `tests/test_check_evidence_log.py` | 全对应；缺行（K11 场景）；多行（有日志无证据）；卡片引用悬空 id | 必配 |
| `verify_apply_evidence.py` | `tests/test_verify_apply_evidence.py` | dry-run 不写盘；原子写回；中途失败回滚；未批准 change-set 拒绝 | 必配 |
| `audit_repo.py` | `tests/test_audit_repo.py` | 悬挂引用识别；状态口径不一致识别 | 必配 |
| `write_health.py` | `tests/test_write_health.py` | 空仓库也能生成；`--fix` 前后 diff；无 `--fix` 不写盘 | 必配 |
| 派生类（skill_registry / runtime_index / graph_data / output_index） | `tests/test_derived_generators.py`（合并） | 冒烟：默认只报告、`--fix` 才写、二次运行幂等 | 冒烟 |
| `validate_processing.py` | `tests/test_validate_processing.py` | 孤儿行、重叠行、指纹不符 | 必配（随脚本 8） |
| `evidence_batch_runner.py`、`run_sync_closure.py` | 不配单元测试 | 靠集成回归 | 不配 |

测试夹具：`tests/fixtures/` 下放**合成的最小卡**（不是真实来源），按用例命名（`valid-card.md`、`empty-key-points.md`、`foreign-marker.md` 等）。夹具不得引用 `02-sources/` 真实文件。

## 六、跑法与工具链

本机解释器（绝对路径，写进测试说明与 CI 脚本）：

```text
C:\Users\Meaooy\.workbuddy\binaries\python\versions\3.13.12\python.exe
```

约定环境变量：`PYTHONUTF8=1`、`PYTHONIOENCODING=utf-8`；读外部文件的脚本用 `-I` 隔离模式运行。

**pytest 当前未安装**（`pyproject.toml` 已把它列为 `dev` 可选依赖）。为避免为跑测试引入安装动作，用例统一用**标准库 `unittest`** 编写——pytest 装了也能直接跑，不装也能跑：

```bash
# 全量
PYTHONUTF8=1 PYTHONIOENCODING=utf-8 \
  "C:/Users/Meaooy/.workbuddy/binaries/python/versions/3.13.12/python.exe" \
  -m unittest discover -s tests -v

# 单文件
PYTHONUTF8=1 PYTHONIOENCODING=utf-8 \
  "C:/Users/Meaooy/.workbuddy/binaries/python/versions/3.13.12/python.exe" \
  -m unittest tests.test_check_evidence_log -v
```

若后续要装 pytest，属于新增依赖，需单独授权。

## 七、明确不做（含挂账与触发条件）

| # | 不做的事 | 性质 | 触发条件 |
|---|---|---|---|
| 1 | `associated_with` 门禁化检查（无 `predicate_note` 的 `associated_with` 关系判失败） | **挂账** | 下次修改 `01-domain/rules/predicates.yml` 时一并做；若此期间出现第二条无 `predicate_note` 的 `associated_with`，提前触发 |
| 2 | 语义判读三件套（逐证据审阅账、逐陈述审阅账、组合支撑账） | **挂账** | 判读记录出现「覆盖失效」（某条审阅结论与实际证据脱钩），或卡量超过 100 张时重新评估 |
| 3 | 外部核验记录的自动检查（URL 合法性、结论枚举、状态与 `effect` 一致性） | **挂账** | 外部核验记录超过 20 行，或首次出现 `effect: upgrade_to_externally_verified` |
| 4 | deferred 概念簇裁决（LLM/Token 之外的概念是否建卡） | **挂账** | `term` 卡达 3 张，或再出现 2 个独立 `doc-id` 提及同一概念（沿用 2026-11-17 裁决） |
| 5 | 关系层与结构层校验脚本（谓词合法性、层级挂载一致性） | 本轮不做 | 关系数超过 20 条，或首次出现 topic 挂载 |
| 6 | 客户端 Hook 接入（`.claude/settings.json`、`.codex/hooks.json`）与 `agent_guard.py` 本体 | 本轮不做（Step 5 已取消） | 将来真要接客户端时，与 `agent_guard.py` 一并做 |
| 7 | 自动类型裁决、自动关系选择、自动层级挂载、通用语义 writer | **永久不做** | 无（系统原则禁止，不是挂账） |
| 8 | `no_delta` 的机器验证（母计划 §七 验收项） | **挂账** | 候选层出现自动化写回脚本时补测；派生层已可达（`write_health` 的 `generated_at` 不参与差异） |

## 八、实施顺序与验收

| 里程碑 | 内容 | 出口条件 |
|---|---|---|
| M1 | 修 `validate_knowledge_unit.py` 的两个盲点 + 门禁化 | 14 张卡仍全过；两个盲点的回归用例能复现原缺陷、修复后转绿 |
| M2 | `check_evidence_log.py` + 日志完整性用例（含 K11 场景） | 当前仓库 15 条证据 ↔ 15 行日志全对应；缺行用例能判失败 |
| M3 | `verify_apply_evidence.py`、`write_health.py`、`audit_repo.py` | dry-run/回滚/`--fix` 三组测试通过；健康快照可重建且与当前一致 |
| M4 | 派生生成器、K9 输出索引 | 冒烟测试过；`--fix` 幂等 |
| 收尾 | 全量回归 + 复盘与 v1.0 标记 | `unittest discover` 全绿；`audit_repo` 无 `blocking`；复盘一页写入 `06-runtime/`；`docs/rebuild-plan.md` 版本标 v1.0；文档状态与脚本能力一致 |

施工进度（2026-11-17）：**M1 完成、M2 完成（检查点已确认）；M3 完成；M4 完成；收尾完成**。

- M1：两个盲点已修（`要点每条带标记` 加非空前提；新增「标记记法可识别」检查，异体记法显式报错）；单卡门禁改为必须显式传路径（缺参退出码 2）。14 张卡全过（13 张 24/24，`persons/feng-baifan.md` 因类型专有必填键 27/27），示例卡 27/27，回归用例 10 个。
- M2：`scripts/check_evidence_log.py` 落地（10 项机械对应检查，只读）。当前仓库 15 条证据 ↔ 15 行日志全过；删掉一行日志的临时副本能判失败并点名缺失 id。回归用例 11 个。
- M3：`verify_apply_evidence.py`（预检 13 项，证据 + 日志同事务写回，失败回滚）、`write_health.py` 改为两段式（默认只报告差异，`--fix` 才写）、`audit_repo.py`（落地时 11 项只读审计，收尾追加原件两档后共 13 项）。
- M4：`build_output_index.py` 落地（K9，两段式；生成内容不含时间戳，二次运行逐字节幂等），`tests/test_derived_generators.py` 冒烟用例 10 个；真实仓库 `--fix` 生成 1 条输出条目，再次运行报「一致，未写盘」。
- 收尾：全量回归（54 测试、14 卡、15↔15 日志、audit 13/13 + 0 warning、health 一致、索引幂等）全绿；复盘一页写入 `06-runtime/governance/retrospect-2026-11-17.md`；`docs/rebuild-plan.md` 版本标 v1.0；按用户裁决追加 `audit_repo` 原件两档检查与 2 个用例。
- 测试合计 54 个，`python -m unittest discover -s tests` 全绿。

**特别注意**：M1 的验收只证明「机械检查更严了」，不证明任何一张卡的知识更可信。

---

## 九、暂停点（2026-11-17 20:25）

> 用户指令：暂停施工，不再开新任务；工作区回到已知状态。本节按该指令记录停点，**不删除任何已有记录**。
> 与指令表述的差异：指令预设「Step 4 进行中、M4 与推送未做」，实际在本暂停之前 M1–M4 + 收尾已全部完成并推送（见下）。因此本节如实写「已完成＋暂停」，不把已完成改写成进行中——否则会与 §八、`docs/rebuild-plan.md`、复盘记录互相矛盾。若确需把状态改为「进行中（暂停）」，请明确指示，我再改。

### 9.1 当前进度

Step 4 全部里程碑（M1 → M2 → 检查点 → M3 → M4 → 收尾）已完成；收尾含复盘一页与 v1.0 标记。暂停后未开任何新任务；无半成品，无历史重写中途状态。

### 9.2 已完成提交（`main`，均已推送到私有远程 `vvhan1066/My-Agent`）

| 哈希 | 说明 |
|---|---|
| `4fc0c02` | Step 1–4 基线（契约 v1.1、18 Skill、14 卡、15 证据、门禁脚本与测试），重写历史后的起点 |
| `c60816c` | M3：evidence 写回器、health 两段式、仓库审计与 21 个用例 |
| `49c973b` | 排除第三方版权材料：原件与老师参照包仅本地留存（历史剔除，工作区保留） |
| `35d6b5f` | Step 4 收尾：M4 输出索引、复盘一页与 v1.0 标记；含 `audit_repo` 原件两档检查（缺件 warning / 坏件 blocking）与 54 测试 |

远程验收（2026-11-17）：本地 HEAD == `origin/main` == `35d6b5f`；远程文件 168 == 本地追踪 168；排除路径命中 0；仓库 PRIVATE。

### 9.3 未提交改动

无。暂停时 `git status` 干净，`git stash list` 为空。本轮随后只追加了本节与四份状态文档的暂停标注，作为一个**本地提交**（不推送）。

### 9.4 下一步待办（按顺序）

指令列出的四步均已在暂停前完成，不重复做：

1. `audit_repo` warning 检查 —— **已完成**（缺件 warning / 坏件 blocking，2 个用例，见 `35d6b5f`）。
2. M4 派生生成器 + K9 索引 —— **已完成**（`scripts/build_output_index.py`，幂等演示通过）。
3. 收尾（全量回归、复盘一页、v1.0 标记）—— **已完成**（54 测试、复盘 `06-runtime/governance/retrospect-2026-11-17.md`、rebuild-plan v1.0）。
4. GitHub 私有库清理与推送 —— **已完成**（历史已剔除两类第三方材料，远程验收通过）。
5. Step 4 关账 —— **已完成**（§八 与 rebuild-plan 步骤总览均已标完成）。

真正剩余的（均为按需 / 挂账，各有触发条件，不是当前待办）：

- 按需脚本 6 个：`agent_guard.py`（含客户端 Hook，触发＝接客户端）、`validate_processing.py`、`skill_registry.py`、`build_runtime_index.py`、`evidence_batch_runner.py`、`run_sync_closure.py`。（`build_knowledge_graph_data.py` 已于 2026-11-20 落地，见 §3.2 第 11 项）
- 挂账：`no_delta` 机器验证、mention 池聚合脚本与复核触发线定稿、`associated_with` 的 `predicate_note` 门禁、语义判读三件套、外部核验自动检查、deferred 概念簇裁决。
- 待授权：pytest（当前 54 个用例全用 `unittest`，不需要它也能跑）。

### 9.5 恢复用语

恢复时可直接说：

- 「恢复 Step 4，从暂停点继续」——按 9.4 处理（当前无待办，我会先确认是否要开按需项）。
- 若要动具体一项，例如：「恢复 Step 4，做 `skill_registry.py`」，并给出触发理由。
