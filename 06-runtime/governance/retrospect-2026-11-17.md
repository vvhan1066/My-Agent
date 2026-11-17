# 阶段复盘 — Step 4（脚本与测试）

- 日期：2026-11-17
- 复盘对象：Step 4 全部施工（M1 → M2 → 检查点 → M3 → M4 → 收尾），含同日并入的 Step 6（复盘与 v1.0 定稿）
- 依据：`docs/step4-plan.md`、`docs/rebuild-plan.md`、`06-runtime/state/current-health.json`、`scripts/`、`tests/`、git 记录
- 声明：**本复盘不构成验收通过、健康分或发布就绪**。脚本与测试全绿只代表机械通过，语义正确仍由 Agent / 人审。

---

## 一、范围

覆盖：脚本层的 6 个必做执行器、测试套件、本地版本控制、私有远程推送、第三方材料排除、文档状态同步。

不覆盖：知识内容是否正确（Step 3 已关账，不在本轮）、客户端 Hook（Step 5 已取消）、其余 7 个按需脚本（未动工）。

---

## 二、事实（只抄事实，不先评价）

| 事实 | 出处 |
|---|---|
| 必做 6 个脚本全部落地：`validate_knowledge_unit.py`、`check_evidence_log.py`、`verify_apply_evidence.py`、`write_health.py`、`audit_repo.py`、`build_output_index.py` | `scripts/` 目录；`scripts/README.md` 状态列 |
| 测试 54 个，`python -m unittest discover -s tests` 全绿（1.4–1.6 s） | 2026-11-17 运行输出；`tests/` 6 个测试文件 |
| 14 张卡全过单卡门禁：13 张 24/24，`persons/feng-baifan.md` 因类型专有必填键为 27/27 | 2026-11-17 运行输出 |
| 证据日志 10/10 通过：15 条 evidence ↔ 15 行日志 | `scripts/check_evidence_log.py` 运行输出 |
| 仓库只读审计 13/13 通过、本机 0 warning（结构、路径、引用、谓词、Skill、快照口径、原件缺件/坏件两档） | `scripts/audit_repo.py` 运行输出 |
| health 快照与磁盘一致：2 个已登记来源 / 2 个独立组 / 14 KU / 3 claim / 8 relation / 15 evidence | `06-runtime/state/current-health.json` |
| 输出索引由脚本生成，二次运行逐字节幂等 | `05-outputs/index/index.md`；`scripts/build_output_index.py` |
| 本地 git 建立（基线 199 文件），后按授权建私有远程 `vvhan1066/My-Agent`，推送时 164 个受控文件 | git log；`docs/EXCLUDED-THIRD-PARTY.md` |
| 排除两类第三方材料后重写历史，远程不含 `original.pdf` 与 `docs/references/知识元分析/` | `docs/EXCLUDED-THIRD-PARTY.md`；远程验收输出 |

---

## 三、计划与实际对账

| # | 计划项 | 实际产出 | 差异 | 原因归类 |
|---|---|---|---|---|
| 1 | M1 修两个盲点 + 门禁化 | 空「要点」不再空真通过；异体标记显式报「记法不识别」；单卡校验必须显式传路径（缺参退出码 2） | 无。修复前缺陷已用回归用例复现（22/23、23/23），修复后转绿 | — |
| 2 | M2 `check_evidence_log.py` | 10 项机械对应检查，只读；真实仓库 15↔15 | 无。缺行副本能判失败并点名缺失 id | — |
| 3 | M3 三个脚本 | `verify_apply_evidence.py`（预检 13 项、证据+日志同事务、失败回滚）、`write_health.py` 两段式、`audit_repo.py` 11 项 | 无 | — |
| 4 | M4 派生生成器 + K9 | `build_output_index.py` 落地；`tests/test_derived_generators.py` 10 个用例 | 计划 §五 把派生类测试合并为一个文件，当前只覆盖输出索引（其余生成器未建，正常） | 计划设计 |
| 5 | 收尾：全量回归 + 复盘 + v1.0 | 52 测试全绿；本文件；`docs/rebuild-plan.md` 标 v1.0 | 无 | — |
| 6 | 计划变更：Step 5 取消、Step 6 并入 Step 4 | 已同步 `docs/step4-plan.md`、`docs/rebuild-plan.md`、`AGENTS.md`、`README.md`、`CLAUDE.md`、`01-domain/index.md`，方案头部有日期化变更记录 | 无 | 用户裁决（流程设计） |
| 7 | 本地版本控制 + 私有远程 | 基线提交、M3 提交、排除清单提交、历史重写、推送成功 | 推送失败两次后恢复 | 外部阻塞（网络） |
| 8 | 第三方材料排除 | 两条路径从全部历史剔除，工作区文件保留，SHA-256 核对通过 | 历史重写最后一步 `reset --hard` 清空工作区中的排除文件，由事前备份恢复 | 执行不到位（已兜底） |
| 9 | 排除后果说明 | `docs/EXCLUDED-THIRD-PARTY.md` | 与用户预设表述不同：机械校验**不会**因缺原件变红（脚本锚在 `full.md`）。按真实行为写，并登记可选的 `original_sha256` 检查 | 流程设计问题（文档预设与脚本能力脱节） |
| 10 | 跑法约定 | 本地脚本可直接运行；`-I` 隔离运行会屏蔽 `PYTHONUTF8` / `PYTHONIOENCODING`，Windows 控制台显示乱码 | 输出文件本身 UTF-8 正确，无数据损失 | 执行不到位 |
| 11 | 契约里写「Step 4 脚本化时定稿」的 mention 复核触发线与聚合脚本 | 未做 | 契约第 458 / 460 行仍把定稿时间挂在 Step 4，实际 Step 4 未覆盖；契约不动，登记为挂账 | 流程设计问题（计划外溢，未及时降级） |
| 12 | 收尾追加：`audit_repo` 原件两档检查（用户裁决） | 缺件＝warning（退出码 0、计入 warning 汇总）、坏件＝blocking（SHA-256 不符判失败）；2 个用例均在临时副本上做 | 无。本机原件在位且哈希相符，13/13 通过、0 warning | — |

---

## 四、判例（经验，不是规则）

**J1 空真不算通过**
- 适用条件：任何「每条 X 都满足 Y」式的计数断言。
- 当时的决定：`要点每条带 [S#, L#]` 增加「要点非空」前提，空集合显式报「空真不算通过」。
- 依据：修复前 `empty-key-points.md` 得 22/23 且该项 PASS，是有卡也检不出的漏洞。
- 可复用结论：计数类断言必须先断言输入非空；修盲点先写失败用例复现缺陷，再看转绿。

**J2 静默计 0 是最坏失败**
- 适用条件：用正则白名单统计结构标记（`[S#, L#]` 之类）。
- 当时的决定：除白名单外，全文扫「像标记」的结构，异体记法显式报「记法不识别」并打印原文。
- 依据：`foreign-marker.md` 的 `[S1 §6]` 修复前被静默忽略，卡片 23/23 全绿。
- 可复用结论：白名单只证明「合法项数达标」，不证明「没有非法项」；两种断言都要写。

**J3 证据与日志行必须同事务（K11 根因）**
- 适用条件：任何会产生 `applied` 证据的写回。
- 当时的决定：`verify_apply_evidence.py` 一次提交写证据文件与日志行，异常时按字节备份回滚；`check_evidence_log.py` 跨 evidence / 日志 / 卡片三方比对。
- 依据：K11 的实际形态是「有 applied 证据、无日志行」，单看任一方都发现不了。
- 可复用结论：跨方一致性只能在三方都落地后比对；原子性靠同事务 + 回滚测试证明，不靠评审。

**J4 后果声明写真实行为，不写期望行为**
- 适用条件：写「缺某文件会怎样」一类文档。
- 当时的决定：文档如实写「克隆后机械校验仍绿，能力缺口在无法重 OCR / 无法核对原件」，并把「加 `original_sha256` 检查」登记为待裁决。
- 依据：`write_health.py` 与 `audit_repo.py` 校验的是 `full.md` 与 `manifest.body_sha256`，`full.md` 在仓库内。
- 可复用结论：文档描述能力前先跑一遍脚本核对；发现与预设不符时改文档而不是改预期，也不顺手加脚本。

**J5 隔离模式会吞掉编码环境变量**
- 适用条件：Windows 下用 `python -I` 跑脚本。
- 当时的决定：读取不可信外部数据时仍用 `-I`；本地自研脚本直接运行，靠 `PYTHONUTF8=1` / `PYTHONIOENCODING=utf-8` 保证输出。
- 依据：`-I` 隐含 `-E`，忽略全部 `PYTHON*` 环境变量，控制台按本地代码页输出。
- 可复用结论：隔离与编码是两件事，别指望一个开关同时解决。

**J6 缺件可能是政策，坏件永远是事故**
- 适用条件：校验一个「manifest 声明过、但可能不在仓库里」的外部依赖（原件、附件、外部数据）。
- 当时的决定：同一字段拆成两档——文件不在＝warning（不阻断，消息点名第三方材料排除政策并指回说明文件）；文件在但哈希不符＝blocking（证据链已断）。两档各自报告，互不掩盖。
- 依据：缺件可能是有意排除（本库的讲义原件），坏件只可能是替换或损坏；用同一严重度处理二者，要么让干净克隆恒红，要么放过真正的损坏。
- 可复用结论：判定严重度时看「失败是否可能是有意为之」，而不是看「失败看起来多像」。

---

## 五、待办与归属

| # | 待办 | 分类 | 责任方 | 状态 | 触发条件 |
|---|---|---|---|---|---|
| 1 | `audit_repo` 原件两档检查（缺件 warning / 坏件 blocking） | 脚本 | 用户裁决 → Agent 执行 | **已完成**（2026-11-17） | 缺件不阻断、坏件判失败；2 个用例覆盖 |
| 2 | `agent_guard.py` + 客户端 Hook | 脚本 | Agent | deferred | 真要接客户端时（Step 5 已取消） |
| 3 | `associated_with` 的 `predicate_note` 门禁 | 流程 | Agent | deferred | 修改 `predicates.yml`，或出现第二条无 note 的 `associated_with` |
| 4 | 语义判读三件套（逐证据 / 逐陈述 / 组合支撑账） | 流程 | 用户裁决 | deferred | 判读记录覆盖失效，或卡量 >100 |
| 5 | 外部核验记录自动检查 | 脚本 | Agent | deferred | 外部核验记录 >20 行，或首次 `upgrade_to_externally_verified` |
| 6 | deferred 概念簇裁决（LLM / Token 之外是否建卡） | 流程 | 用户裁决 | deferred | `term` 卡达 3 张，或再出现 2 个独立 `doc-id` 提及同一概念 |
| 7 | 关系层 / 结构层校验脚本 | 脚本 | Agent | deferred | 关系 >20 条，或首次 topic 挂载 |
| 8 | 其余按需生成器（`skill_registry` / `build_runtime_index` / `build_knowledge_graph_data` / `evidence_batch_runner` / `run_sync_closure` / `validate_processing`） | 脚本 | Agent | deferred | 各自触发条件见 `docs/step4-plan.md` §3.2 |
| 9 | pytest | 依赖 | 用户授权 | blocked | 用户单独授权安装；当前全部用 `unittest` |
| 10 | 自动类型裁决 / 自动关系选择 / 自动层级挂载 / 通用语义 writer | 原则 | — | 永不做 | 无（系统原则禁止） |
| 11 | mention 池跨来源聚合脚本 + 复核触发线定稿（契约第 458 / 460 行指向「Step 4 脚本化」） | 脚本 / 契约 | Agent（脚本）；用户裁决（触发线定稿） | deferred | 下一次摄入前，或同一 `object_key` 出现在第 3 个 `doc-id` 时；定稿须走契约修订，不在脚本里改口径 |

无「无处置」项。

---

## 六、回流

本轮无新知识缺口需要回流候选账本：复盘只处理工程与流程，未产生 claim、未改卡片、未改验证状态。
