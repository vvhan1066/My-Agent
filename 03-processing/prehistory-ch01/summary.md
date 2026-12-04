# summary — prehistory-ch01

处理日期：2026-11-17
状态：`processed_pending_user_review`（不是“已完成”，等待用户复核）

## 一、覆盖

| 项 | 值 |
|---|---|
| 非空块 | 63（b01–b63），全部 `read` |
| 已读 | 63 / 63，无未读块 |
| 节 | 6（`## 文献综述` 计入参考文献块） |
| 图版 | 6 |
| 语义单元 | 21 |
| 证据排除块 | b01、b06、b13、b24、b52、b55、b58–b63 及全部版权行 |

覆盖率是机械口径：块全部登记并读取。**语义验收另见下节**，两者不混记。

## 二、候选决策

| 类型 | 提出 | applied | deferred | candidate | rejected |
|---|---|---|---|---|---|
| KU | 11 | 7 | 1（路易斯·利基） | 3（托姆森 / 威尔逊 / 三时代体系） | 0 |
| claim | 3 | 3 | 0 | 0 | 0 |
| relation | 5 | 5 | 0 | 0 | 0 |
| structure | 1 | 0 | 1（topic 计划） | 0 | 0 |

后 3 个 KU 候选是 query 阶段发现、按不变量 5 回流账本的，本轮不建卡。

- **路易斯·利基 deferred**：全来源只有一句提及，无法满足 §5 要点 ≥3 条且每条带证据标记；person 专有必填字段 `roles` / `affiliations` / `active_period` 全部无据。
- **structure deferred**：topic 写回属 `build-hierarchy`，需人工批准的 exact plan；本次不预建空节点，7 个 KU 的 `topic_memberships` 均为 `[]`。

## 三、落地结果

| 对象 | 路径 |
|---|---|
| term 奥杜韦文化 | `04-knowledge/units/terms/oldowan.md` |
| term 阿舍利文化 | `04-knowledge/units/terms/acheulean.md` |
| term 绳文文化 | `04-knowledge/units/terms/jomon-culture.md` |
| work 奥杜韦砍斫器（图1.01） | `04-knowledge/units/works/oldowan-chopper.md` |
| work 绳文陶制炊具（图1.05） | `04-knowledge/units/works/jomon-pottery.md` |
| procedure 勒瓦卢瓦技术 | `04-knowledge/units/procedures/levallois-technique.md` |
| place 奥杜韦峡谷 | `04-knowledge/units/places/olduvai-gorge.md` |

- 7 张卡全部通过 `scripts/validate_knowledge_unit.py`，各 23/23。
- claim 3 条、relation 5 条、evidence 5 条；5 条 evidence 的引文均已做子串校验，全部落在声明行段内。
- 所有知识状态为 `source_backed_only` + `needs_evidence`，无一例晋级。

## 四、未解决项

1. 无结构节点，KU 未挂 topic；下一次 `build-hierarchy` 时才处理。
2. 7 张卡的「关系」节是导航，权威关系在 `relations.yml`。
3. 图1.02、图1.03、图1.04 与无图号首图未单独建卡，等有需要时再建。
4. 来源为二次综述且无行内引用，全部证据等级封顶 `source_backed_only`。


## 2026年12月3日定向复核增量

原候选cand-20261117-020现已建为三时代系统术语卡；新增2条逐字证据并同步日志，未新建正式关系。此前表格保留为2026年11月17日历史快照，当前增量以本节及候选账本为准。人物候选托姆森、威尔逊本次未晋升。新卡保留source_backed_only；工作包：06-runtime/automation/20261203-three-age-review。状态为processed_pending_user_review，不表示全章所有候选已处理。


## 2026-12-03 复核收尾增量

本章相关证据已逐字校验并以来源转述范围应用；卡片验证等级不提升。候选的最新裁决以candidate-ledger及`06-runtime/automation/20261203-backlog-resolution`为准；旧统计保留为历史快照。未观察原图、不确认效果因果或历史首创；剩余暂缓仍不进入知识元。


## 2026-12-04 暂缓条目复核

相关候选已逐项回读；最新状态及原因见candidate-ledger与`06-runtime/automation/20261204-remaining-review`。旧统计为历史快照。外核只覆盖指定命题，未提升整卡等级；未修改原文或重新视觉核验图片。
