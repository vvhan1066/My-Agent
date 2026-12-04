#!/usr/bin/env python3
"""从 graph-with-topics.json 与 mentions.jsonl 生成自包含力导向图页面。

只读：不改 04-knowledge/，不改 relations.yml，不提升任何验证状态。
提及层仅作为展示用的次级节点（低亮度、虚线连到来源文献节点），
不改变「mentions 不建卡、不参与知识结果」的既定边界。

用法：
    python scripts/build_force_graph.py
    python scripts/build_force_graph.py --out <path>
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import pathlib
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
GRAPH_JSON = ROOT / "05-outputs/graph/graph-with-topics.json"
PROCESSING = ROOT / "03-processing"
DEFAULT_OUT = ROOT / "05-outputs/graph/graph-force.html"

TYPE_COLORS = {
    "domain": "#7c3aed",
    "topic": "#2563eb",
    "person": "#c2410c",
    "family": "#b08968",
    "institution": "#7c5cbf",
    "polity": "#a0522d",
    "building": "#8c6d46",
    "place": "#0f766e",
    "work": "#9b4f96",
    "publication": "#4f6ede",
    "archive": "#8d7b68",
    "term": "#1d6fb8",
    "procedure": "#d97706",
    "event": "#ea580c",
    "project": "#0f766e",
    "tool": "#78716c",
    "dataset": "#4d7c0f",
    "model": "#495057",
    "standard": "#4e8c4a",
    "agent": "#6d28d9",
    "unknown": "#94a3b8",
}

TYPE_ZH = {
    "domain": "领域", "topic": "主题", "person": "人物", "family": "家族",
    "institution": "机构", "polity": "政治主体", "building": "建筑", "place": "地点",
    "work": "作品", "publication": "文献", "archive": "档案", "term": "术语",
    "procedure": "工序", "event": "事件", "project": "项目", "tool": "工具",
    "dataset": "数据集", "model": "模型", "standard": "标准", "agent": "智能体",
    "unknown": "未分类",
}

WHY_ZH = {
    "A1": "对象性不足：不是独立对象",
    "A2": "可写性不足：来源内容不足以成卡",
    "A3": "字段不齐：专有字段无来源支撑",
    "A4": "断言性质：属观点/评价/类比",
}


def load_graph() -> dict:
    return json.loads(GRAPH_JSON.read_text(encoding="utf-8"))


def load_mentions() -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    if not PROCESSING.exists():
        return grouped
    for path in sorted(PROCESSING.glob("*/mentions.jsonl")):
        doc = path.parent.name
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            row["doc"] = doc
            grouped[row.get("object_key", "")].append(row)
    return grouped


def build_payload() -> dict:
    graph = load_graph()
    nodes: list[dict] = []
    links: list[dict] = []

    for n in graph["nodes"]:
        layer = "navigation" if n["type"] in ("topic", "domain") else "formal"
        nodes.append({
            "id": n["id"], "title": n["title"], "type": n["type"],
            "typeZh": TYPE_ZH.get(n["type"], n["type"]),
            "color": TYPE_COLORS.get(n["type"], TYPE_COLORS["unknown"]),
            "layer": layer, "status": n.get("status", ""),
            "path": n.get("path", ""), "question": n.get("question", ""),
        })

    for e in graph["edges"]:
        links.append({
            "s": e["subject"], "t": e["object"],
            "kind": "navigation" if e.get("kind") in ("primary", "supporting", "hierarchy", "topic") else "formal",
            "label": e.get("predicate_zh") or e.get("predicate") or "",
        })

    pub_by_doc = {
        n["path"].split("/")[-1][:-3]: n["id"]
        for n in graph["nodes"] if n["type"] == "publication" and n.get("path")
    }

    grouped = load_mentions()
    for key, rows in sorted(grouped.items()):
        if not key:
            continue
        docs = sorted({r["doc"] for r in rows})
        why = sorted({str(r.get("why_not_admitted", "")) for r in rows if r.get("why_not_admitted")})[0]
        roles = sorted({r.get("role", "") for r in rows if r.get("role")})
        quotes = []
        for r in rows:
            q = str(r.get("quote", "")).strip()
            if q and q not in quotes:
                quotes.append(q[:80])
        guess = rows[0].get("object_type_guess", "unknown")
        nodes.append({
            "id": "mention::" + key,
            "title": key,
            "type": guess,
            "typeZh": TYPE_ZH.get(guess, guess),
            "color": TYPE_COLORS.get(guess, TYPE_COLORS["unknown"]),
            "layer": "mention",
            "status": "提及层（非知识元）",
            "why": why, "whyZh": WHY_ZH.get(why, why),
            "role": "、".join(roles), "docs": docs,
            "mentionCount": len(rows), "quotes": quotes[:3],
        })
        for doc in docs:
            pub = pub_by_doc.get(doc)
            if pub:
                links.append({"s": "mention::" + key, "t": pub, "kind": "mention", "label": "提及"})

    degree = defaultdict(int)
    for l in links:
        degree[l["s"]] += 1
        degree[l["t"]] += 1
    for n in nodes:
        n["degree"] = degree[n["id"]]

    formal = sum(1 for n in nodes if n["layer"] == "formal")
    navigation = sum(1 for n in nodes if n["layer"] == "navigation")
    mention = sum(1 for n in nodes if n["layer"] == "mention")
    return {
        "meta": {
            "generatedAt": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
            "sourceGraph": str(GRAPH_JSON.relative_to(ROOT)).replace("\\", "/"),
            "counts": {"formal": formal, "navigation": navigation, "mention": mention,
                       "nodes": len(nodes), "links": len(links)},
        },
        "nodes": nodes, "links": links,
    }


HTML = r"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>知识图谱 · 力导向全景</title>
<style>
:root{--bg:#f5f7fb;--fg:#23334a;--muted:#64748b;--line:#dbe3ef;--panel:#fff;--chip:#eef2f8;--accent:#2563eb}
body.dark{--bg:#111c2e;--fg:#dfe8f5;--muted:#93a4bd;--line:#2b3b52;--panel:#17243a;--chip:#1e3049;--accent:#7db3ff}
*{box-sizing:border-box}html,body{margin:0;height:100%}body{background:var(--bg);color:var(--fg);font:13px/1.6 system-ui,"Microsoft Yahei",sans-serif;overflow:hidden}
header{height:96px;padding:14px 22px;border-bottom:1px solid var(--line);background:var(--panel)}
h1{margin:0;font-size:18px;font-weight:600}.sub{color:var(--muted);font-size:12px;margin-top:3px}
.bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:9px}
button,input[type=search]{font:inherit;color:var(--fg);background:var(--panel);border:1px solid var(--line);border-radius:7px;padding:5px 10px}
button{cursor:pointer}button:hover{border-color:var(--accent)}button.on{background:var(--chip);border-color:var(--accent)}
input[type=search]{width:210px}.chip{font-size:12px;color:var(--muted);background:var(--chip);border-radius:6px;padding:3px 8px}
#app{display:grid;grid-template-columns:minmax(0,1fr) 300px;height:calc(100% - 96px)}
#stage{position:relative;overflow:hidden}canvas{display:block;width:100%;height:100%;cursor:grab}canvas.drag{cursor:grabbing}
#tip{position:absolute;display:none;pointer-events:none;z-index:5;max-width:280px;padding:7px 10px;background:var(--panel);border:1px solid var(--line);border-radius:8px;box-shadow:0 4px 14px rgba(15,23,42,.12);font-size:12px}
#hud{position:absolute;left:12px;bottom:10px;color:var(--muted);font-size:11px;background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:3px 8px}
aside{background:var(--panel);border-left:1px solid var(--line);overflow:auto;padding:16px}
aside h2{font-size:14px;margin:0 0 8px}.muted{color:var(--muted)}
.kv{display:grid;grid-template-columns:66px 1fr;gap:4px 8px;font-size:12px;margin:10px 0}
.kv b{font-weight:500;color:var(--muted)}.q{font-size:12px;color:var(--muted);margin:6px 0;padding-left:10px;border-left:2px solid var(--line)}
.legend{margin-top:18px;border-top:1px solid var(--line);padding-top:12px;font-size:12px}
.legend div{display:flex;align-items:center;gap:7px;margin:5px 0}.dot{width:10px;height:10px;border-radius:50%;flex:none}
.hint{font-size:11px;color:var(--muted);margin-top:14px;line-height:1.7}
@media(max-width:760px){#app{grid-template-columns:1fr}aside{display:none}}
</style></head><body>
<header><h1>知识图谱 · 力导向全景</h1>
<div class="sub">__SUBTITLE__</div>
<div class="bar">
<input type="search" id="q" placeholder="搜索节点…">
<button id="bFormal" class="on">知识元</button><button id="bNav" class="on">主题导航</button><button id="bMention" class="on">提及层</button>
<button id="bLabel" class="on">标签</button><button id="bFreeze">冻结</button><button id="bReheat">重新布局</button><button id="bReset">复位视图</button><button id="bDark">深色</button>
<span class="chip" id="stat"></span>
</div></header>
<div id="app"><div id="stage"><canvas id="cv"></canvas><div id="tip"></div><div id="hud"></div></div>
<aside><h2 id="dTitle">节点详情</h2><div id="detail" class="muted">点击任意节点查看来源与准入状态。深色点=正式知识元，浅色小点=提及层。</div>
<div class="legend"><h2>图例</h2>
<div><span class="dot" style="background:#4f6ede"></span>正式知识元（可溯源、已建卡）</div>
<div><span class="dot" style="background:#2563eb"></span>主题 / 领域（导航层）</div>
<div><span class="dot" style="background:#94a3b8"></span>提及层（未建卡的细点）</div>
<div><span style="width:22px;border-top:2px solid #64748b;display:inline-block"></span>正式关系　<span style="width:22px;border-top:1px dashed #64748b;display:inline-block"></span>导航归属　<span style="width:22px;border-top:1px dotted #94a3b8;display:inline-block"></span>提及来源</div>
</div>
<div class="hint">滚轮缩放 · 空白处拖拽平移 · 拖动节点可固定 · 双击节点解除固定 · 悬停显示标签</div>
</aside></div>
<script>
const DATA=__DATA__;
const cv=document.getElementById('cv'),ctx=cv.getContext('2d'),tip=document.getElementById('tip');
const nodes=DATA.nodes.map(n=>({...n,vx:0,vy:0,fixed:false}));
const byId=new Map(nodes.map(n=>[n.id,n]));
const links=DATA.links.filter(l=>byId.has(l.s)&&byId.has(l.t));
let W=0,H=0,dpr=window.devicePixelRatio||1;
const view={x:0,y:0,k:1};
const opt={formal:true,nav:true,mention:true,labels:true,freeze:false,dark:false};
let alpha=1,hover=null,selected=null,dragging=null,panning=null,query='';
let visible=new Set();

function resize(){const r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr)}
function initPositions(){
 let i=0;const formal=nodes.filter(n=>n.layer!=='mention');
 formal.forEach((n,idx)=>{const a=idx/formal.length*Math.PI*2;const rad=n.layer==='formal'?230:110;n.x=W/2+Math.cos(a)*rad+(Math.random()-.5)*40;n.y=H/2+Math.sin(a)*rad+(Math.random()-.5)*40});
 nodes.filter(n=>n.layer==='mention').forEach(n=>{const hub=links.find(l=>l.s===n.id&&l.t);const anchor=hub?byId.get(hub.t):null;n.x=(anchor?anchor.x:W/2)+(Math.random()-.5)*150;n.y=(anchor?anchor.y:H/2)+(Math.random()-.5)*150});
 visible=new Set(nodes.map(n=>n.id));reheat();
}
function reheat(){alpha=1}
function applyFilter(){
 visible=new Set();const q=query.trim().toLowerCase();
 for(const n of nodes){
  const layerOk=n.layer==='formal'?opt.formal:n.layer==='navigation'?opt.nav:opt.mention;
  const qOk=!q||n.title.toLowerCase().includes(q)||(n.typeZh||'').includes(q);
  if(layerOk&&qOk)visible.add(n.id);
 }
 reheat();
}
function step(){
 if(alpha<0.004||opt.freeze)return;
 const act=[...visible].map(id=>byId.get(id));
 for(let i=0;i<act.length;i++){
  const a=act[i];
  for(let j=i+1;j<act.length;j++){
   const b=act[j];let dx=b.x-a.x,dy=b.y-a.y,d2=dx*dx+dy*dy;
   if(d2<1){dx=(Math.random()-.5);dy=(Math.random()-.5);d2=dx*dx+dy*dy}
   const d=Math.sqrt(d2),rep=2100/(d2+320);
   const fx=dx/d*rep,fy=dy/d*rep;
   a.vx-=fx;a.vy-=fy;b.vx+=fx;b.vy+=fy;
  }
 }
 for(const l of links){
  if(!visible.has(l.s)||!visible.has(l.t))continue;
  const a=byId.get(l.s),b=byId.get(l.t);let dx=b.x-a.x,dy=b.y-a.y,d=Math.hypot(dx,dy)||1;
  const target=l.kind==='mention'?46:l.kind==='navigation'?105:76;
  const k=l.kind==='mention'?0.05:l.kind==='navigation'?0.012:0.022;
  const f=(d-target)*k,fx=dx/d*f,fy=dy/d*f;
  a.vx+=fx;a.vy+=fy;b.vx-=fx;b.vy-=fy;
 }
 const cx=(W/2-view.x)/view.k,cy=(H/2-view.y)/view.k;
 for(const n of act){
  if(n.fixed){n.vx=n.vy=0;continue}
  n.vx+=(cx-n.x)*0.0016;n.vy+=(cy-n.y)*0.0016;
  n.vx*=0.84;n.vy*=0.84;n.x+=n.vx*alpha;n.y+=n.vy*alpha;
 }
 alpha*=0.996;
}
function radius(n){const base=n.layer==='mention'?2.6:n.layer==='navigation'?7:5;return base+Math.min(n.degree||0,10)*(n.layer==='mention'?0.18:0.55)}
function draw(){
 ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,W,H);
 ctx.setTransform(dpr*view.k,0,0,dpr*view.k,dpr*view.x,dpr*view.y);
 const dark=opt.dark;
 for(const l of links){
  if(!visible.has(l.s)||!visible.has(l.t))continue;
  const a=byId.get(l.s),b=byId.get(l.t);
  const hi=(selected&&(l.s===selected.id||l.t===selected.id))||(hover&&(l.s===hover.id||l.t===hover.id));
  ctx.strokeStyle=l.kind==='mention'?(dark?'#334762':'#cbd5e1'):l.kind==='navigation'?(dark?'#40577a':'#a9b9cf'):(dark?'#6b86ad':'#8598b4');
  ctx.globalAlpha=hi?0.95:(selected||hover)?0.14:l.kind==='mention'?0.5:0.75;
  ctx.lineWidth=(l.kind==='mention'?0.6:l.kind==='navigation'?0.9:1.4)/view.k;
  ctx.setLineDash(l.kind==='mention'?[2/view.k,3/view.k]:l.kind==='navigation'?[4/view.k,3/view.k]:[]);
  ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();
 }
 ctx.setLineDash([]);ctx.globalAlpha=1;
 for(const id of visible){
  const n=byId.get(id);const r=radius(n);
  const dim=(selected||hover)&&n!==selected&&n!==hover;
  ctx.globalAlpha=n.layer==='mention'?0.62:dim?0.35:1;
  ctx.beginPath();ctx.arc(n.x,n.y,r,0,Math.PI*2);
  ctx.fillStyle=n.layer==='mention'?n.color:n.color;ctx.fill();
  if(n===selected||n===hover){ctx.lineWidth=2/view.k;ctx.strokeStyle=dark?'#fff':'#111827';ctx.stroke()}
  ctx.globalAlpha=1;
 }
 if(opt.labels){
  ctx.font=`${12/view.k}px system-ui,"Microsoft Yahei",sans-serif`;
  ctx.textAlign='center';ctx.textBaseline='top';
  for(const id of visible){
   const n=byId.get(id);
   if(n.layer==='mention'&&view.k<1.5&&n!==hover&&n!==selected)continue;
   if(n.layer!=='mention'&&view.k<0.55&&n!==hover&&n!==selected)continue;
   const y=n.y+radius(n)+3/view.k;
   ctx.lineWidth=3.5/view.k;ctx.strokeStyle=dark?'#111c2e':'#f5f7fb';ctx.strokeText(n.title,n.x,y);
   ctx.fillStyle=n.layer==='mention'?(dark?'#a9b9cf':'#64748b'):(dark?'#e5eefb':'#1e293b');ctx.fillText(n.title,n.x,y);
  }
 }
 ctx.setTransform(dpr,0,0,dpr,0,0);
 document.getElementById('hud').textContent=`节点 ${visible.size}/${nodes.length} · 连线 ${links.length} · 缩放 ${view.k.toFixed(2)}×`;
}
function loop(){step();draw();requestAnimationFrame(loop)}
function screenToWorld(sx,sy){return{x:(sx-view.x)/view.k,y:(sy-view.y)/view.k}}
function hit(sx,sy){const p=screenToWorld(sx,sy);let best=null,bd=Infinity;
 for(const id of visible){const n=byId.get(id);const d=Math.hypot(n.x-p.x,n.y-p.y);const lim=radius(n)+6/view.k;if(d<lim&&d<bd){best=n;bd=d}}
 return best}
cv.addEventListener('mousemove',e=>{
 const r=cv.getBoundingClientRect(),sx=e.clientX-r.left,sy=e.clientY-r.top;
 if(dragging){const p=screenToWorld(sx,sy);dragging.x=p.x;dragging.y=p.y;dragging.vx=dragging.vy=0;reheat();return}
 if(panning){view.x+=sx-panning.x;view.y+=sy-panning.y;panning={x:sx,y:sy};return}
 const n=hit(sx,sy);hover=n;
 if(n){tip.style.display='block';tip.style.left=(sx+14)+'px';tip.style.top=(sy+14)+'px';
  tip.innerHTML=`<b>${esc(n.title)}</b><br><span class="muted">${esc(n.typeZh)} · ${n.layer==='mention'?'提及层':'知识元'} · 度 ${n.degree}</span>`;cv.style.cursor='pointer'}
 else{tip.style.display='none';cv.style.cursor='grab'}
});
cv.addEventListener('mousedown',e=>{
 const r=cv.getBoundingClientRect(),sx=e.clientX-r.left,sy=e.clientY-r.top;const n=hit(sx,sy);
 if(n){dragging=n;n.fixed=true;cv.classList.add('drag')}else panning={x:sx,y:sy};
});
window.addEventListener('mouseup',()=>{dragging=null;panning=null;cv.classList.remove('drag')});
cv.addEventListener('dblclick',e=>{const r=cv.getBoundingClientRect();const n=hit(e.clientX-r.left,e.clientY-r.top);if(n){n.fixed=false;reheat()}});
cv.addEventListener('click',e=>{const r=cv.getBoundingClientRect();const n=hit(e.clientX-r.left,e.clientY-r.top);if(n)select(n)});
cv.addEventListener('wheel',e=>{e.preventDefault();const r=cv.getBoundingClientRect(),sx=e.clientX-r.left,sy=e.clientY-r.top;
 const p=screenToWorld(sx,sy);view.k=Math.max(.22,Math.min(4,view.k*(e.deltaY<0?1.12:0.89)));
 view.x=sx-p.x*view.k;view.y=sy-p.y*view.k;reheat()},{passive:false});
function esc(s){return String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function select(n){selected=n;document.getElementById('dTitle').textContent=n.title;let h='';
 h+=`<div class="kv"><b>类型</b><span>${esc(n.typeZh)}</span><b>层级</b><span>${n.layer==='mention'?'提及层（未建卡）':n.layer==='navigation'?'主题导航':'正式知识元'}</span><b>连接度</b><span>${n.degree}</span></div>`;
 if(n.layer==='mention'){
  h+=`<div class="kv"><b>未准入</b><span>${esc(n.whyZh)}</span><b>角色</b><span>${esc(n.role)}</span><b>来源数</b><span>${n.docs.length} 篇 · ${n.mentionCount} 条提及</span></div>`;
  if(n.quotes.length)h+='<div class="muted">原文摘录</div>'+n.quotes.map(q=>`<div class="q">${esc(q)}</div>`).join('');
  h+=`<div class="q">${esc(n.docs.slice(0,4).join('、'))}${n.docs.length>4?' …':''}</div>`;
 }else{
  h+=`<div class="kv"><b>状态</b><span>${esc(n.status)}</span><b>路径</b><span>${esc(n.path)}</span></div>`;
  if(n.question)h+=`<div class="muted">引导问题</div><div class="q">${esc(n.question)}</div>`;
 }
 document.getElementById('detail').innerHTML=h;
}
function toggle(btn,key,label){const b=document.getElementById(btn);b.onclick=()=>{opt[key]=!opt[key];b.classList.toggle('on',opt[key]);document.body.classList.toggle('dark',opt.dark);if(key==='mention'||key==='formal'||key==='nav')applyFilter();reheat()}}
toggle('bFormal','formal');toggle('bNav','nav');toggle('bMention','mention');toggle('bLabel','labels');toggle('bDark','dark');
document.getElementById('bFreeze').onclick=e=>{opt.freeze=!opt.freeze;e.target.classList.toggle('on',opt.freeze);e.target.textContent=opt.freeze?'继续':'冻结'};
document.getElementById('bReheat').onclick=()=>reheat();
document.getElementById('bReset').onclick=()=>{view.x=0;view.y=0;view.k=1;reheat()};
document.getElementById('q').oninput=e=>{query=e.target.value;applyFilter()};
window.addEventListener('resize',()=>{resize();reheat()});
resize();initPositions();applyFilter();document.getElementById('stat').textContent=`知识元 ${DATA.meta.counts.formal} · 导航 ${DATA.meta.counts.navigation} · 提及 ${DATA.meta.counts.mention}`;
loop();
</script></body></html>"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=pathlib.Path, default=DEFAULT_OUT)
    args = ap.parse_args()
    payload = build_payload()
    data_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    c = payload["meta"]["counts"]
    subtitle = (f"{c['formal']} 个知识元 · {c['navigation']} 个导航节点 · {c['mention']} 个提及细点"
                f" · {c['links']} 条连线　|　提及层仅作展示，不参与知识结果")
    html = HTML.replace("__DATA__", data_json).replace("__SUBTITLE__", subtitle)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html, encoding="utf-8")
    print(f"已生成 {args.out}  ({len(html)} 字符)")
    print(f"节点 {c['nodes']}（知识元 {c['formal']} / 导航 {c['navigation']} / 提及 {c['mention']}），连线 {c['links']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
