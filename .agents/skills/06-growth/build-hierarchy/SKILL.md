---
name: build-hierarchy
kind: leaf
triggers:
  - 构建层级
  - 建 topic
  - 结构节点
description: 为已有 KU 提议 domain / dimension / theme / topic 层级并给出 exact plan；人工批准后才写结构，不自动建空节点。
---

# build-hierarchy — 构建层级

## 一、定位

把零散 KU 组织成可回答问题的层级。结构是导航，不是新知识；节点不产生事实。

边界：

- 最小实例允许 `domain -> topic -> KU`，dimension / theme 只在确有需要时启用；
- 不预建空层级，不为“看起来完整”凑节点；
- 结构变更属高风险写回，必须人工批准 exact plan。

## 二、输入

| 输入 | 用途 |
|---|---|
| KU 清单 | 现有对象与 `topic_memberships` |
| `04-knowledge/structure/` | 现有节点 |
| 候选账本中的 structure 候选 | 已提出的 topic 草案 |
| 用户目标 | 层级要回答什么问题 |

## 三、步骤

### 1. 盘点

按对象语义分组，不按文件目录分组。记录每组：包含哪些 KU、共同问题是什么、哪些对象不属任何组。

### 2. 定层级

- `domain`：库的总问题域；
- `topic`：可研究、可回答的具体问题；
- `dimension` / `theme`：仅当跨 topic 的分析维度或稳定问题群已经出现时才建。

每个节点写：标题、范围、纳入标准、排除标准。

### 3. 检查归入

1. 一个 KU 可以属于多个 topic，但每个归属都要有理由；
2. 语义不同的对象不强行同组（如人物行动者与工具链对象）；
3. 没有适配 topic 的 KU 允许留空，并在卡内注明。

### 4. exact plan

逐项列出：新建/修改的节点文件、`topic_memberships` 变更、受影响的卡、迁移与回滚方式。计划提交用户批准后才执行。

### 5. 写回

批准后写 `04-knowledge/structure/` 与卡片的 `topic_memberships`，同步更新层级索引；不删除历史节点，迁移要留记录。

## 四、输出

- 层级草案与 exact plan
- 获批后的结构文件与 KU 归属
- 未归入对象的清单与理由

## 五、阻断与失败

1. 无批准——不写结构；
2. 只有 1–2 个对象却要建多层——建议先用 topic；
3. 归入理由只能靠猜测——留空并记 `deferred`；
4. 需要改变已有节点语义——转 `evolve-hierarchy`。

## 六、验收

- 每个节点有范围与纳入标准；
- 每个归属可解释；
- 未归入对象有记录；
- 没有空层级与无理由节点。

## 七、引用

- `AGENTS.md` 对象模型（Layer 3）
- `01-domain/workflow-overrides.md`（层级与领域覆盖）
- `04-knowledge/structure/`
- `.agents/pipeline.md` 第四节（topic 写回入口）
