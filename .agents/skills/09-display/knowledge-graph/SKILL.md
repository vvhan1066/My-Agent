---
name: knowledge-graph
kind: leaf
triggers:
  - 知识图谱
  - 关系展示
  - 图谱页面
description: 从 KU、关系与结构生成只读图谱数据与页面；展示既有事实，不推断缺失关系、不写回知识。
---

# knowledge-graph — 知识图谱展示

## 一、定位

把 `04-knowledge/` 的对象与关系渲染成可浏览的图。展示层是投影，不是知识权威。

边界：

- 节点与边只来自卡片、`relations.yml`、结构节点；
- 不为了图形完整而补边、补节点；
- 展示产物放 `05-outputs/`，不改知识文件。

## 二、输入

| 输入 | 用途 |
|---|---|
| `04-knowledge/units/**` | 节点、类型、状态 |
| `04-knowledge/quality/relations.yml` | 边与谓词 |
| `04-knowledge/structure/` | 层级分组 |
| `04-knowledge/quality/claim-registry.yml` | 可选：断言层视图 |

## 三、步骤

### 1. 抽取节点

每个 KU 一个节点：ID、标题、类型、`verification_status`。可按类型或 topic 分组。

### 2. 抽取边

只取 `relations.yml` 中已批准的谓词；边标注谓词与 `confidence`。无关系记录的对象只显示节点。

### 3. 展示设计

- 类型用形状或颜色区分，状态用边框或透明度区分；
- 单来源、未验证对象要有视觉标识；
- 谓词图例必须与 `predicates.yml` 一致，不另造简称。

### 4. 生成数据与页面

产物：`graph.json`（节点、边、元数据）+ 一个只读页面；在 `05-outputs/` 下新建 `graph` 子目录存放。数据文件记录生成时点与来源计数。

### 5. 说明

页面或附录写明：数据来自哪些文件、哪些对象没有关系、哪些状态是 `source_backed_only`；不把图解读成“知识已确认”。

## 四、输出

- `05-outputs/` 下 `graph/graph.json`
- 只读页面（可附 manifest）
- 生成说明与缺口清单

## 五、阻断与失败

1. 关系谓词未批准——不画该边；
2. 只有 mention / `other/` 记录——不画节点；
3. 用户要求按推测补边——拒绝并说明；
4. 数据量过大导致页面不可用——按类型/topic 分批，不删数据。

## 六、验收

- 每个节点/边可回查源文件；
- 图例与词表一致；
- 状态标识真实；
- 未修改知识库。

## 七、引用

- `01-domain/rules/predicates.yml`
- `04-knowledge/units/`、`relations.yml`、`structure/`
- `05-outputs/`
- `.agents/pipeline.md` 第一节（展示属输出层）
