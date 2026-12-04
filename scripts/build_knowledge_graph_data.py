#!/usr/bin/env python3
"""从 KU 卡、relations.yml 与 predicates.yml 生成只读图谱数据与页面。

产出（默认写到 `05-outputs/graph/`）：

    graph.json   节点、边、图例、缺口清单
    graph.html   自包含只读页面（内嵌 JSON，无需联网、无外部依赖）

边界（对应 `09-display/knowledge-graph` Skill）：

1. 节点只来自 `04-knowledge/units/**/*.md`；`other/`、`mentions.jsonl` 不画。
2. 边只取 `relations.yml` 中谓词已 `approved` 且两端都能解析到 KU 的记录；
   未批准谓词、悬空边一律**丢弃并记入缺口**，不为图形完整补边。
3. 只读：不写 `04-knowledge/`，不改 relations，不提升任何验证状态。

用法（两段式，与 `build_output_index.py` 一致）：

    python scripts/build_knowledge_graph_data.py            # 只报告差异，不写盘（0＝一致，1＝有差异）
    python scripts/build_knowledge_graph_data.py --fix      # 才写 graph.json / graph.html

`generated_at` 不参与差异比较（比较时统一替换为占位符 `@AT@`），否则每次运行都会「有差异」。
`--now` 只为可复现测试保留；默认取当前 UTC 时间。
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import pathlib
import sys
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover - 环境缺依赖时给出明确提示
    sys.exit("需要 PyYAML：python -m pip install pyyaml")

SCHEMA = "knowledge-graph/v1"
GENERATOR = "scripts/build_knowledge_graph_data.py"
UNITS_GLOB = "04-knowledge/units/**/*.md"
RELATIONS = "04-knowledge/quality/relations.yml"
PREDICATES = "01-domain/rules/predicates.yml"
DEFAULT_OUT = "05-outputs/graph"

TYPE_ORDER = [    "person",
    "family",
    "institution",
    "polity",
    "building",
    "place",
    "work",
    "publication",
    "archive",
    "term",
    "procedure",
    "event",
    "project",
    "tool",
    "dataset",
    "model",
    "standard",
    "agent",
]

# 颜色与中文名是页面渲染的唯一来源（注入 HTML，不在模板里另写一份）
TYPE_COLORS = {
    "person": "#c8465a",
    "family": "#b08968",
    "institution": "#7c5cbf",
    "polity": "#a0522d",
    "building": "#8c6d46",
    "place": "#2a9d8f",
    "work": "#9b4f96",
    "publication": "#6a7fdb",
    "archive": "#8d7b68",
    "term": "#2f6db5",
    "procedure": "#e08a1e",
    "event": "#c2410c",
    "project": "#0f766e",
    "tool": "#7a6a58",
    "dataset": "#4d7c0f",
    "model": "#495057",
    "standard": "#4e8c4a",
    "agent": "#6d28d9",
    "unknown": "#9ca3af",
}

TYPE_ZH = {
    "person": "人物",
    "family": "家族",
    "institution": "机构",
    "polity": "政治主体",
    "building": "建筑",
    "place": "地点",
    "work": "作品",
    "publication": "出版物",
    "archive": "档案",
    "term": "术语",
    "procedure": "工序",
    "event": "事件",
    "project": "项目",
    "tool": "工具",
    "dataset": "数据集",
    "model": "模型",
    "standard": "标准",
    "agent": "智能体",
    "unknown": "未分类",
}


def load_yaml(path: pathlib.Path) -> Any:
    if not path.exists():
        return None
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def split_frontmatter(text: str) -> str | None:
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    return parts[1]


def read_units(root: pathlib.Path) -> list[dict[str, Any]]:
    nodes: list[dict[str, Any]] = []
    for path in sorted(root.glob(UNITS_GLOB)):
        raw = split_frontmatter(path.read_text(encoding="utf-8"))
        if raw is None:
            continue
        try:
            meta = yaml.safe_load(raw) or {}
        except yaml.YAMLError:
            continue
        if not isinstance(meta, dict) or not meta.get("id"):
            continue
        nodes.append(
            {
                "id": str(meta["id"]),
                "title": str(meta.get("title") or ""),
                "type": str(meta.get("type") or "unknown"),
                "sub_type": meta.get("sub_type"),
                "status": str(meta.get("verification_status") or "unverified"),
                "source_count": meta.get("source_count"),
                "aliases": meta.get("aliases") or [],
                "path": path.relative_to(root).as_posix(),
            }
        )
    return nodes


def read_predicates(root: pathlib.Path) -> dict[str, dict[str, Any]]:
    data = load_yaml(root / PREDICATES) or {}
    approved: dict[str, dict[str, Any]] = {}
    for item in data.get("predicates") or []:
        if not isinstance(item, dict):
            continue
        if str(item.get("status", "")).lower() != "approved":
            continue
        approved[str(item["id"])] = {
            "id": str(item["id"]),
            "label_zh": str(item.get("label_zh") or item["id"]),
            "definition": str(item.get("definition") or ""),
        }
    return approved


def read_relations(root: pathlib.Path) -> list[dict[str, Any]]:
    data = load_yaml(root / RELATIONS) or {}
    rows = data.get("relations") or []
    return [row for row in rows if isinstance(row, dict)]


def build(root: pathlib.Path, now: str | None = None) -> dict[str, Any]:
    nodes = read_units(root)
    approved = read_predicates(root)
    raw_relations = read_relations(root)

    by_id = {node["id"]: node for node in nodes}
    edges: list[dict[str, Any]] = []
    dropped: list[dict[str, str]] = []

    for row in raw_relations:
        rel_id = str(row.get("id") or "")
        predicate = str(row.get("predicate") or "")
        subject = str(row.get("subject") or "")
        obj = str(row.get("object") or "")
        if predicate not in approved:
            dropped.append(
                {"id": rel_id, "reason": "predicate_not_approved", "detail": predicate}
            )
            continue
        if subject not in by_id or obj not in by_id:
            missing = [side for side, value in (("subject", subject), ("object", obj)) if value not in by_id]
            dropped.append(
                {"id": rel_id, "reason": "dangling_endpoint", "detail": ",".join(missing)}
            )
            continue
        edges.append(
            {
                "id": rel_id,
                "subject": subject,
                "predicate": predicate,
                "predicate_zh": approved[predicate]["label_zh"],
                "object": obj,
                "confidence": str(row.get("confidence") or ""),
                "evidence_refs": row.get("evidence_refs") or [],
            }
        )

    degree: dict[str, int] = {node_id: 0 for node_id in by_id}
    for edge in edges:
        degree[edge["subject"]] += 1
        degree[edge["object"]] += 1
    for node in nodes:
        node["degree"] = degree[node["id"]]

    isolated = sorted(node["id"] for node in nodes if node["degree"] == 0)

    status_counts: dict[str, int] = {}
    type_counts: dict[str, int] = {}
    for node in nodes:
        status_counts[node["status"]] = status_counts.get(node["status"], 0) + 1
        type_counts[node["type"]] = type_counts.get(node["type"], 0) + 1

    types_with_edges = {edge["subject"] for edge in edges} | {edge["object"] for edge in edges}
    types_with_edges = {by_id[node_id]["type"] for node_id in types_with_edges if node_id in by_id}

    legend_counts: dict[str, int] = {}
    for edge in edges:
        legend_counts[edge["predicate"]] = legend_counts.get(edge["predicate"], 0) + 1
    legend = [
        {**meta, "edges": legend_counts.get(pid, 0)}
        for pid, meta in sorted(approved.items(), key=lambda kv: (-legend_counts.get(kv[0], 0), kv[0]))
    ]

    generated_at = now or _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat()

    return {
        "schema": SCHEMA,
        "generator": GENERATOR,
        "generated_at": generated_at,
        "source_files": {"units": UNITS_GLOB, "relations": RELATIONS, "predicates": PREDICATES},
        "counts": {
            "nodes": len(nodes),
            "edges": len(edges),
            "isolated": len(isolated),
            "types": len(type_counts),
            "dropped_edges": len(dropped),
        },
        "predicate_legend": legend,
        "type_order": TYPE_ORDER,
        "type_counts": type_counts,
        "status_counts": status_counts,
        "nodes": nodes,
        "edges": edges,
        "gaps": {
            "isolated_nodes": isolated,
            "dropped_edges": dropped,
            "types_without_edges": sorted(set(type_counts) - types_with_edges),
            "note": "节点与边只来自 KU 卡与 relations.yml 中谓词已批准的记录；图是投影，不是知识裁决。",
        },
    }


AT_PLACEHOLDER = "@AT@"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="生成只读知识图谱数据与页面（两段式）")
    parser.add_argument("--root", default=".", help="仓库根目录")
    parser.add_argument("--out-dir", default=DEFAULT_OUT, help="产出目录（相对仓库根）")
    parser.add_argument("--now", default=None, help="覆盖 generated_at（ISO 8601，测试用）")
    parser.add_argument("--fix", action="store_true", help="真正写盘；不带则只报告差异")
    args = parser.parse_args(argv)

    root = pathlib.Path(args.root).resolve()
    payload = build(root, AT_PLACEHOLDER)
    counts = payload["counts"]
    print(f"nodes={counts['nodes']} edges={counts['edges']} isolated={counts['isolated']} "
          f"dropped={counts['dropped_edges']}")

    out_dir = (root / args.out_dir).resolve()
    data_path = out_dir / "graph.json"
    page_path = out_dir / "graph.html"

    new_json = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    new_page = render_html(payload)

    diffs: list[str] = []
    for path, expected in ((data_path, new_json), (page_path, new_page)):
        actual = path.read_text(encoding="utf-8") if path.exists() else None
        if actual is None:
            diffs.append(f"缺失: {path.relative_to(root).as_posix()}")
            continue
        if normalize(actual) != normalize(expected):
            diffs.append(f"有差异: {path.relative_to(root).as_posix()}")

    if not diffs:
        print("[OK] 图谱产出与磁盘事实一致，未写盘")
        return 0

    for line in diffs:
        print(f"[DIFF] {line}")

    if not args.fix:
        print("两段式：加 --fix 才写盘")
        return 1

    stamp = args.now or _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat()
    out_dir.mkdir(parents=True, exist_ok=True)
    data_path.write_text(new_json.replace(AT_PLACEHOLDER, stamp), encoding="utf-8")
    page_path.write_text(new_page.replace(AT_PLACEHOLDER, stamp), encoding="utf-8")
    print(f"written: {data_path.relative_to(root).as_posix()}")
    print(f"written: {page_path.relative_to(root).as_posix()}")
    return 0


def normalize(text: str) -> str:
    """把任意 ISO 时间戳换成占位符，避免 generated_at 造成假差异。"""
    import re

    return re.sub(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\+00:00|Z)?", AT_PLACEHOLDER, text)


def render_html(payload: dict[str, Any]) -> str:
    payload_json = json.dumps(payload, ensure_ascii=False, indent=2)
    order = {name: idx for idx, name in enumerate(TYPE_ORDER)}
    rows = []
    for node in sorted(payload["nodes"], key=lambda n: (order.get(n["type"], 99), n["title"])):
        color = TYPE_COLORS.get(node["type"], TYPE_COLORS["unknown"])
        zh = TYPE_ZH.get(node["type"], node["type"])
        rows.append(
            f'<li class="nl" data-id="{node["id"]}">'
            f'<span class="dot" style="background:{color}"></span>'
            f'<span class="nt">{node["title"]}</span>'
            f'<span class="n">{zh} · {node["degree"]}</span></li>'
        )
    return (
        TEMPLATE
        .replace("__GRAPH_JSON__", payload_json)
        .replace("__COLORS__", json.dumps(TYPE_COLORS, ensure_ascii=False))
        .replace("__TYPE_ZH__", json.dumps(TYPE_ZH, ensure_ascii=False))
        .replace("__NODE_LIST__", "\n".join(rows))
    )


TEMPLATE = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>知识图谱 · My-Agent</title>
<style>
  :root{
    --bg:#f7f7f5; --panel:#ffffff; --ink:#1f2328; --muted:#6b7280; --line:#e3e3df;
    --accent:#2f6db5; --warn:#b45309; --shadow:0 1px 2px rgba(16,24,40,.06),0 8px 24px rgba(16,24,40,.06);
  }
  *{box-sizing:border-box}
  html,body{margin:0;height:100%}
  body{background:var(--bg);color:var(--ink);font:13px/1.6 "PingFang SC","Microsoft YaHei",-apple-system,system-ui,sans-serif}
  .wrap{display:grid;grid-template-columns:1fr 320px;grid-template-rows:auto 1fr;height:100vh}
  header{grid-column:1/-1;display:flex;align-items:baseline;gap:16px;padding:14px 20px;border-bottom:1px solid var(--line);background:var(--panel)}
  h1{font-size:15px;margin:0;font-weight:600;letter-spacing:.2px}
  .sub{color:var(--muted);font-size:12px}
  .chips{display:flex;gap:8px;margin-left:auto;flex-wrap:wrap}
  .chip{border:1px solid var(--line);border-radius:999px;padding:2px 10px;font-size:12px;color:var(--muted);background:#fbfbfa}
  .chip b{color:var(--ink);font-weight:600}
  main{position:relative;overflow:hidden}
  svg{display:block;width:100%;height:100%;cursor:grab;background:
     radial-gradient(circle at 30% 20%,#fff 0%,transparent 55%),var(--bg)}
  svg.dragging{cursor:grabbing}
  aside{border-left:1px solid var(--line);background:var(--panel);overflow:auto;padding:14px 16px 24px}
  h2{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:18px 0 8px;font-weight:600}
  h2:first-child{margin-top:0}
  .legend{display:flex;flex-direction:column;gap:2px}
  .lg{display:flex;align-items:center;gap:8px;padding:3px 6px;border-radius:6px;cursor:pointer;user-select:none}
  .lg:hover{background:#f3f4f2}
  .lg.off{opacity:.35}
  .dot{width:9px;height:9px;border-radius:50%;flex:0 0 auto}
  .lg .n{margin-left:auto;color:var(--muted);font-variant-numeric:tabular-nums}
  .card{border:1px solid var(--line);border-radius:10px;padding:10px 12px;background:#fcfcfb}
  .card .t{font-weight:600;margin-bottom:2px}
  .kv{display:grid;grid-template-columns:64px 1fr;gap:2px 8px;font-size:12px;color:var(--muted)}
  .kv b{color:var(--ink);font-weight:500}
  .rel{padding:6px 0;border-top:1px dashed var(--line);font-size:12px}
  .rel:first-child{border-top:0}
  .pred{color:var(--accent)}
  ul.gaps{margin:0;padding-left:16px;color:var(--muted);font-size:12px}
  .nodelist{list-style:none;margin:6px 0 0;padding:0;max-height:240px;overflow:auto;font-size:12px}
  .nl{display:flex;align-items:center;gap:6px;padding:2px 4px;border-radius:5px;cursor:pointer}
  .nl:hover{background:#f3f4f2}
  .nl .nt{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .nl .n{margin-left:auto;color:var(--muted);font-size:11px;white-space:nowrap}
  details summary{cursor:pointer}
  .note{font-size:11px;color:var(--muted);margin-top:10px;line-height:1.5}
  .toolbar{position:absolute;left:16px;top:14px;display:flex;gap:8px;align-items:center;background:rgba(255,255,255,.9);
    border:1px solid var(--line);border-radius:10px;padding:6px 8px;box-shadow:var(--shadow);backdrop-filter:blur(4px)}
  .toolbar input{border:1px solid var(--line);border-radius:6px;padding:4px 8px;font:inherit;width:150px;background:#fff}
  .toolbar label{display:flex;align-items:center;gap:5px;color:var(--muted);cursor:pointer;user-select:none}
  .hint{position:absolute;left:16px;bottom:14px;color:var(--muted);font-size:11px;background:rgba(255,255,255,.85);
    padding:4px 8px;border-radius:6px;border:1px solid var(--line)}
  text.lbl{font-size:10px;fill:#4b5563;paint-order:stroke;stroke:#fff;stroke-width:2.5px;stroke-linejoin:round;pointer-events:none}
  text.elbl{font-size:9px;fill:#6b7280;paint-order:stroke;stroke:#fff;stroke-width:2.5px}
  circle.node{cursor:pointer}
  .dim{opacity:.12}
  .edge{stroke:#b9bcc4;fill:none}
  .edge.hi{stroke:#2f6db5;stroke-width:2}
  @media (max-width:900px){.wrap{grid-template-columns:1fr;grid-template-rows:auto 1fr 280px}aside{border-left:0;border-top:1px solid var(--line)}}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>知识图谱</h1>
    <span class="sub" id="src"></span>
    <div class="chips" id="chips"></div>
  </header>
  <main>
    <div class="toolbar">
      <input id="q" placeholder="搜标题 / id">
      <label><input type="checkbox" id="onlyRel"> 只显示有关系的</label>
      <label><input type="checkbox" id="isoLabels"> 显示小点名</label>
    </div>
    <svg id="cv"></svg>
    <div class="hint">小圆点＝还没有关系的对象 · 拖动节点微调 · 点击查看详情 · 滚轮缩放</div>
  </main>
  <aside>
    <h2>选中对象</h2>
    <div id="detail" class="card"><span class="sub">点击左侧任一节点</span></div>
    <h2>类型分布</h2>
    <div class="legend" id="legend"></div>
    <h2>对象清单</h2>
    <details><summary class="sub">展开全部对象</summary>
      <ul class="nodelist">
__NODE_LIST__
      </ul>
    </details>
    <h2>缺口</h2>
    <ul class="gaps" id="gaps"></ul>
    <p class="note" id="note"></p>
  </aside>
</div>
<script>
const G = __GRAPH_JSON__;
const COLORS = __COLORS__;
const TYPE_ZH = __TYPE_ZH__;

const svg = document.getElementById("cv");
const NS = "http://www.w3.org/2000/svg";
const W = () => svg.clientWidth || 900, H = () => svg.clientHeight || 620;
let view = {x:0,y:0,k:1};
let selection = null, hovered = null;
const hidden = new Set();
let onlyRel = false, showIsoLabels = false, query = "";

const gRoot = el("g", {class:"root"}, svg);
const gEdges = el("g", {}, gRoot);
const gNodes = el("g", {}, gRoot);

function el(name, attrs, parent){
  const node = document.createElementNS(NS, name);
  for (const k in attrs) node.setAttribute(k, attrs[k]);
  if (parent) parent.appendChild(node);
  return node;
}

// ---- 布局：有关系节点在中心做力导向，孤立节点排外圈 ----
const nodes = G.nodes.map(n => ({...n, x:0, y:0, vx:0, vy:0}));
const byId = new Map(nodes.map(n => [n.id, n]));
const edgeObjs = G.edges.filter(e => byId.has(e.subject) && byId.has(e.object))
  .map(e => ({...e, s: byId.get(e.subject), t: byId.get(e.object)}));

const types = [...new Set(nodes.map(n => n.type))].sort(
  (a,b) => (G.type_counts[b]||0)-(G.type_counts[a]||0) || a.localeCompare(b));
const connected = nodes.filter(n => n.degree > 0);
const isolates = nodes.filter(n => n.degree === 0);

// 中心区：有关系节点，按类型给一个方位角做软锚点
const typeAngle = new Map(types.map((t,i) => [t, (i / Math.max(types.length,1)) * Math.PI * 2]));
connected.forEach((n, i) => {
  const a = (typeAngle.get(n.type) || 0) + (i % 3 - 1) * .22;
  const r = 96 + (i % 3) * 34;
  n.ax = Math.cos(a) * r; n.ay = Math.sin(a) * r * .72;
  n.x = n.ax; n.y = n.ay;
});

// 外圈：孤立节点，按类型聚成弧段，交错半径避免标签/点重叠
const RING = {rx: 430, ry: 262};
const step = (Math.PI * 2) / Math.max(isolates.length, 1);
isolates.forEach((n, i) => {
  const a = -Math.PI / 2 + i * step;
  const wob = (i % 2 ? 1.0 : 1.14);
  n.ax = Math.cos(a) * RING.rx * wob;
  n.ay = Math.sin(a) * RING.ry * wob;
  n.x = n.ax; n.y = n.ay;
});

function tick(){
  for (let i=0;i<connected.length;i++){
    const a = connected[i];
    for (let j=i+1;j<connected.length;j++){
      const b = connected[j];
      let dx = b.x-a.x, dy = b.y-a.y;
      const d2 = dx*dx+dy*dy || .01;
      const d = Math.sqrt(d2);
      const f = 5200 / d2;
      const fx = dx/d*f, fy = dy/d*f;
      a.vx -= fx; a.vy -= fy; b.vx += fx; b.vy += fy;
    }
  }
  for (const e of edgeObjs){
    let dx = e.t.x-e.s.x, dy = e.t.y-e.s.y;
    const d = Math.sqrt(dx*dx+dy*dy) || .01;
    const f = (d-150) * .03;
    const fx = dx/d*f, fy = dy/d*f;
    e.s.vx += fx; e.s.vy += fy; e.t.vx -= fx; e.t.vy -= fy;
  }
  for (const n of connected){
    n.vx += (n.ax-n.x)*.02;
    n.vy += (n.ay-n.y)*.02;
    n.vx *= .82; n.vy *= .82;
    n.x += n.vx; n.y += n.vy;
  }
}

for (let k=0;k<600;k++) tick();

// ---- 绘制 ----
const defs = el("defs", {}, gRoot);
const marker = el("marker", {id:"arrow", viewBox:"0 0 10 10", refX:"9", refY:"5",
  markerWidth:"6", markerHeight:"6", orient:"auto-start-reverse"}, defs);
el("path", {d:"M 0 0 L 10 5 L 0 10 z", fill:"#c3c6cd"}, marker);

const edgeEls = new Map();
for (const e of edgeObjs){
  const line = el("line", {class:"edge", stroke:"#b9bcc4","stroke-width":"1.1","marker-end":"url(#arrow)"}, gEdges);
  el("title", {}, line).textContent = `${e.s.title} —${e.predicate_zh}→ ${e.t.title}`;
  const label = el("text", {class:"elbl", "text-anchor":"middle"}, gEdges);
  label.textContent = e.predicate;
  edgeEls.set(e.id, {line, label});
}

const nodeEls = new Map();
for (const n of nodes){
  const g = el("g", {}, gNodes);
  const iso = n.degree === 0;
  const r = iso ? 4.2 : 8 + Math.min(n.degree, 4) * 2.6;
  const c = el("circle", {class:"node", r, fill:COLORS[n.type]||COLORS.unknown,
    "fill-opacity": iso ? "0.7" : "0.95", stroke:"#fff","stroke-width": iso ? "1" : "1.6"}, g);
  el("title", {}, c).textContent = `${n.title} · ${TYPE_ZH[n.type]||n.type} · ${n.degree} 条关系`;
  const t = el("text", {class:"lbl", "text-anchor":"middle", y: r+11}, g);
  t.textContent = shortTitle(n.title);
  t.style.opacity = iso ? "0" : "1";
  nodeEls.set(n.id, {g, c, t, r, n, iso});
  c.addEventListener("pointerdown", ev => startDrag(ev, n));
  g.addEventListener("click", ev => { ev.stopPropagation(); select(n.id); });
  g.addEventListener("pointerenter", () => { hovered = n.id; paint(); });
  g.addEventListener("pointerleave", () => { hovered = null; paint(); });
}

function shortTitle(t){
  const s = (t||"").replace(/（.*?）/g,"").trim();
  return s.length > 11 ? s.slice(0,11)+"…" : s;
}

// 缩放/平移
let drag = null;
svg.addEventListener("wheel", ev => {
  ev.preventDefault();
  const k = Math.min(3, Math.max(.4, view.k * (ev.deltaY < 0 ? 1.1 : .9)));
  const rect = svg.getBoundingClientRect();
  const mx = ev.clientX-rect.left, my = ev.clientY-rect.top;
  view.x = mx - (mx - view.x) * (k/view.k);
  view.y = my - (my - view.y) * (k/view.k);
  view.k = k; applyView();
}, {passive:false});
svg.addEventListener("pointerdown", ev => {
  if (ev.target.closest("circle")) return;
  drag = {x:ev.clientX, y:ev.clientY, vx:view.x, vy:view.y};
  svg.classList.add("dragging");
});
window.addEventListener("pointermove", ev => {
  if (!drag) return;
  view.x = drag.vx + (ev.clientX-drag.x);
  view.y = drag.vy + (ev.clientY-drag.y);
  applyView();
});
window.addEventListener("pointerup", () => { drag = null; svg.classList.remove("dragging"); });

function startDrag(ev, n){
  ev.stopPropagation();
  const start = {x:ev.clientX, y:ev.clientY, nx:n.x, ny:n.y};
  const rect = svg.getBoundingClientRect();
  function move(e){
    n.x = start.nx + (e.clientX-start.x)/view.k;
    n.y = start.ny + (e.clientY-start.y)/view.k;
    n.ax = n.x; n.ay = n.y;
    paint();
  }
  function up(){
    window.removeEventListener("pointermove", move);
    window.removeEventListener("pointerup", up);
  }
  window.addEventListener("pointermove", move);
  window.addEventListener("pointerup", up);
}

function applyView(){
  const cx = W()/2, cy = H()/2;
  gRoot.setAttribute("transform", `translate(${cx+view.x},${cy+view.y}) scale(${view.k})`);
}

function fitView(){
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const n of nodes){
    const r = (nodeEls.get(n.id)?.r || 6) + 26;
    minx = Math.min(minx, n.x - r); maxx = Math.max(maxx, n.x + r);
    miny = Math.min(miny, n.y - r); maxy = Math.max(maxy, n.y + r);
  }
  const bw = Math.max(maxx - minx, 1), bh = Math.max(maxy - miny, 1);
  view.k = Math.min(1.05, (W()-56)/bw, (H()-64)/bh);
  view.x = -(minx + maxx)/2 * view.k;
  view.y = -(miny + maxy)/2 * view.k;
  applyView();
}

function neighbors(id){
  const s = new Set([id]);
  for (const e of edgeObjs){
    if (e.subject === id) s.add(e.object);
    if (e.object === id) s.add(e.subject);
  }
  return s;
}

function paint(){
  const focus = hovered || selection;
  const nb = focus ? neighbors(focus) : null;
  for (const n of nodes){
    const visible = !hidden.has(n.type) && (!onlyRel || n.degree > 0)
      && (!query || (n.title+n.id).toLowerCase().includes(query));
    const {g, t, iso} = nodeEls.get(n.id);
    let dim = !visible;
    if (focus && nb && !nb.has(n.id)) dim = true;
    g.style.opacity = dim ? ".08" : "1";
    g.style.pointerEvents = visible ? "auto" : "none";
    const labelOn = iso ? (!dim && (showIsoLabels || focus === n.id)) : !dim;
    t.style.opacity = labelOn ? "1" : "0";
  }
  for (const e of edgeObjs){
    const {line, label} = edgeEls.get(e.id);
    const touch = focus && (e.subject === focus || e.object === focus);
    const vis = !hidden.has(e.s.type) && !hidden.has(e.t.type);
    line.style.opacity = focus ? (touch ? ".95" : ".05") : String(vis ? ".5" : "0");
    label.style.opacity = focus ? (touch ? "1" : "0") : String(vis ? ".75" : "0");
    if (touch){ line.setAttribute("stroke", "#2f6db5"); line.setAttribute("stroke-width","2"); }
    else { line.setAttribute("stroke", "#b9bcc4"); line.setAttribute("stroke-width","1.1"); }
  }
  draw();
}

function draw(){
  for (const e of edgeObjs){
    const {line, label} = edgeEls.get(e.id);
    const dx = e.t.x - e.s.x, dy = e.t.y - e.s.y;
    const d = Math.hypot(dx, dy) || 1;
    const r1 = (nodeEls.get(e.subject)?.r || 6) + 2;
    const r2 = (nodeEls.get(e.object)?.r || 6) + 5;
    line.setAttribute("x1", e.s.x + dx/d*r1); line.setAttribute("y1", e.s.y + dy/d*r1);
    line.setAttribute("x2", e.t.x - dx/d*r2); line.setAttribute("y2", e.t.y - dy/d*r2);
    label.setAttribute("x", (e.s.x+e.t.x)/2);
    label.setAttribute("y", (e.s.y+e.t.y)/2 - 4);
  }
  for (const n of nodes){
    const {g, r} = nodeEls.get(n.id);
    g.setAttribute("transform", `translate(${n.x},${n.y})`);
    g.querySelector("circle").setAttribute("r", selection === n.id ? r+2.5 : r);
  }
}

function select(id){
  selection = id;
  const n = byId.get(id);
  const rels = edgeObjs.filter(e => e.subject === id || e.object === id);
  const detail = document.getElementById("detail");
  const rows = rels.map(e => {
    const other = e.subject === id ? e.t : e.s;
    const dir = e.subject === id ? "→" : "←";
    const otherId = other.id;
    return `<div class="rel">${dir} <span class="pred">${e.predicate}</span> · ${other.title}
      <button data-go="${otherId}" style="border:0;background:none;color:#2f6db5;cursor:pointer;padding:0 2px;font:inherit">打开</button></div>`;
  }).join("") || '<div class="rel" style="color:#6b7280">暂无已批准关系</div>';
  detail.innerHTML = `
    <div class="t">${n.title}</div>
    <div class="kv">
      <span>id</span><b style="font-weight:400;font-size:11px">${n.id}</b>
      <span>类型</span><b>${TYPE_ZH[n.type]||n.type}${n.sub_type? " · "+n.sub_type : ""}</b>
      <span>状态</span><b>${n.status}</b>
      <span>来源数</span><b>${n.source_count ?? "—"}</b>
      <span>关系</span><b>${n.degree} 条</b>
      <span>文件</span><b style="font-weight:400;font-size:11px">${n.path}</b>
    </div>
    <div style="margin-top:8px">${rows}</div>`;
  detail.querySelectorAll("button[data-go]").forEach(b => b.onclick = () => select(b.dataset.go));
  paint();
}

svg.addEventListener("click", () => { selection = null; document.getElementById("detail").innerHTML = '<span class="sub">点击左侧任一节点</span>'; paint(); });

// 侧栏
document.getElementById("chips").innerHTML =
  `<span class="chip"><b>${G.counts.nodes}</b> 节点</span>
   <span class="chip"><b>${G.counts.edges}</b> 关系</span>
   <span class="chip"><b>${G.counts.isolated}</b> 无关系</span>
   <span class="chip"><b>${G.counts.dropped_edges}</b> 丢弃边</span>`;
document.getElementById("src").textContent = `生成于 ${G.generated_at.replace("T"," ").replace("+00:00"," UTC")} · 数据：${G.source_files.units}、${G.source_files.relations}`;

const legend = document.getElementById("legend");
[...types].sort((a,b)=> (G.type_counts[b]||0)-(G.type_counts[a]||0)).forEach(t => {
  const row = document.createElement("div");
  row.className = "lg";
  row.innerHTML = `<span class="dot" style="background:${COLORS[t]||COLORS.unknown}"></span>${TYPE_ZH[t]||t}<span class="n">${G.type_counts[t]||0}</span>`;
  row.onclick = () => { hidden.has(t) ? hidden.delete(t) : hidden.add(t); row.classList.toggle("off"); paint(); };
  legend.appendChild(row);
});

document.querySelectorAll(".nl").forEach(li => {
  li.onclick = () => select(li.dataset.id);
});

const gapItems = [
  `${G.counts.isolated} / ${G.counts.nodes} 个对象没有任何已批准关系`,
  G.gaps.types_without_edges.length ? `完全无边的类型：${G.gaps.types_without_edges.map(t=>TYPE_ZH[t]||t).join("、")}` : "所有类型都至少有一条边",
  G.counts.dropped_edges ? `${G.counts.dropped_edges} 条边因谓词未批准或端点悬空被丢弃` : "没有丢弃边"
];
const statuses = Object.entries(G.status_counts).map(([k,v]) => `${k}：${v}`).join(" · ");
gapItems.push(`状态分布 ${statuses}`);
document.getElementById("gaps").innerHTML = gapItems.map(s=>`<li>${s}</li>`).join("");
document.getElementById("note").textContent = G.gaps.note;

document.getElementById("q").addEventListener("input", e => { query = e.target.value.trim().toLowerCase(); paint(); });
document.getElementById("onlyRel").addEventListener("change", e => { onlyRel = e.target.checked; paint(); });
document.getElementById("isoLabels").addEventListener("change", e => { showIsoLabels = e.target.checked; paint(); });

window.addEventListener("resize", () => { fitView(); });
fitView();
paint();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    raise SystemExit(main())
