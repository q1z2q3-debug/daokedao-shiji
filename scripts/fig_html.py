#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTML 交互图生成器（史记图法之 HTML 支）

用法：
    python3 scripts/fig_html.py            # 全量重生成
    python3 scripts/fig_html.py sh025     # 只生成某一支

产物：assets/fig/<key>.html
零外链：three.js／OrbitControls 由 assets/vendor 内联；字体走系统栈。
页面里用 {{fig:key.html|说明}} 引用，build_site.py 会套 iframe。
"""
import os, sys, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "assets", "fig")
VENDOR = os.path.join(ROOT, "assets", "vendor")

CSS = """
:root{--ink:#1B1A17;--dark:#3B3630;--light:#B9B1A3;--red:#8C2E23;--gold:#A8843C;--paper:#F7F4EE}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);
 font-family:"Songti SC","Source Han Serif SC","Noto Serif CJK SC",serif}
.wrap{padding:18px 22px 8px}
h1{font-size:22px;letter-spacing:5px;text-align:center;margin:6px 0 2px;font-weight:600}
.subline{text-align:center;font-size:12px;color:var(--dark);letter-spacing:1.5px;margin-bottom:10px}
hr{border:0;border-top:1px solid var(--gold);opacity:.45;margin:10px 0}
.tip{font-size:12.5px;color:var(--dark);letter-spacing:.5px}
"""


def page(title, sub, body, script="", extra_css="", height=470, tip=""):
    return f"""<!--h:{height}--><!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{CSS}{extra_css}</style></head>
<body><div class="wrap"><h1>{title}</h1><div class="subline">{sub}</div><hr>
{body}
<hr><div class="tip">{tip}</div></div>
<script>{script}</script></body></html>"""


# ── 一　三分损益十二律（2D 交互） ──────────────────────────────
def sh025_sunyi():
    names = ["黄钟", "林钟", "太簇", "南吕", "姑洗", "应钟", "蕤宾", "大吕", "夷则", "夹钟", "无射", "仲吕"]
    rows, v = [], 81.0
    for i, n in enumerate(names):
        op = "起点" if i == 0 else ("三分损一" if i % 2 else "三分益一")
        rows.append({"n": n, "v": round(v, 2), "op": op})
        v = v * (2 / 3 if (i + 1) % 2 else 4 / 3)

    body = """
<div id="chain" style="height:250px"></div>
<div id="panel" style="margin-top:4px;font-size:13px;line-height:1.9;min-height:76px;color:#1B1A17"></div>
"""
    script = f"""
const DATA = {json.dumps(rows, ensure_ascii=False)};
const NS = 'http://www.w3.org/2000/svg';
const W = 760, H = 250;
const svg = document.createElementNS(NS, 'svg');
svg.setAttribute('viewBox', `0 0 ${{W}} ${{H}}`);
svg.setAttribute('preserveAspectRatio', 'xMidYMid meet');
svg.style.width = '100%'; svg.style.height = '250px'; svg.style.display = 'block';
const X = i => 56 + i * 57.5, Y = i => (i % 2 === 0 ? 92 : 168);
function el(t, a, txt) {{ const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (txt !== undefined) e.textContent = txt; return e; }}

DATA.forEach((d, i) => {{
  if (i < 11) {{
    const y1 = Y(i) + (i % 2 === 0 ? 19 : -19), y2 = Y(i + 1) + (i % 2 === 0 ? 19 : -19);
    svg.appendChild(el('line', {{x1: X(i), y1: y1, x2: X(i + 1), y2: y2, stroke: '#B9B1A3', 'stroke-width': .7}}));
  }}
}});
DATA.forEach((d, i) => {{
  const c = el('circle', {{cx: X(i), cy: Y(i), r: 18, fill: i === 0 ? '#8C2E23' : 'none',
    'fill-opacity': i === 0 ? .10 : 0, stroke: i === 11 ? '#8C2E23' : '#1B1A17',
    'stroke-width': i === 11 ? 1.3 : .8}});
  c.dataset.i = i; c.style.cursor = 'pointer';
  svg.appendChild(c);
  svg.appendChild(el('text', {{x: X(i), y: Y(i) - 3, 'text-anchor': 'middle', 'font-size': 10.5, fill: '#1B1A17'}}, d.n));
  svg.appendChild(el('text', {{x: X(i), y: Y(i) + 10, 'text-anchor': 'middle', 'font-size': 8.6, fill: '#3B3630'}}, String(d.v)));
}});
svg.appendChild(el('path', {{d: `M 636 149 C 540 12, 130 12, 45 76`, fill: 'none', stroke: '#8C2E23',
  'stroke-width': .9, 'stroke-dasharray': '5 4', 'opacity': .9}}));
svg.appendChild(el('text', {{x: 340, y: 20, 'text-anchor': 'middle', 'font-size': 12, fill: '#8C2E23'}},
  '仲吕不能复生黄钟'));
svg.appendChild(el('text', {{x: 340, y: 234, 'text-anchor': 'middle', 'font-size': 10.5, fill: '#3B3630'}},
  '黄钟 81 起，三分损一（×2/3）与三分益一（×4/3）相间而生'));
document.getElementById('chain').appendChild(svg);

const panel = document.getElementById('panel');
function show(i) {{
  const d = DATA[i];
  const prev = i > 0 ? DATA[i - 1].n : '';
  let txt = `<b>${{d.n}}</b>　数 ${{d.v}}　` + (i === 0 ? '起于九九八十一，宫' : `自前瞻 ${{prev}} ${{d.op}}而生`);
  if (i === 11) txt += '<br><span style="color:#8C2E23">十二律至此生毕。仲吕再上生，得 39.96，非 81——故不能还生黄钟，此律吕还宫之难。</span>';
  panel.innerHTML = txt;
  [...svg.querySelectorAll('circle')].forEach((c, k) => {{
    c.setAttribute('stroke-width', k === i ? 2.2 : (k === 11 ? 1.3 : .8));
  }});
}}
svg.addEventListener('click', e => {{
  const t = e.target; if (t.dataset && t.dataset.i !== undefined) show(+t.dataset.i);
}});
show(0);
"""
    return page("三分损益十二律", "书三　律书　黄钟八十一　三分损一　三分益一", body, script,
                extra_css="svg text{font-family:inherit}", height=470,
                tip="黄钟八十一为宫，三分损一得五十四，三分益一得七十二；十二步而穷于仲吕")


# ── 二　编钟（3D 可旋转） ─────────────────────────────
THREE_HTML = r"""
<div id="stage" style="width:100%;height:470px;border:1px solid #B9B1A3;background:linear-gradient(#F3EFE7,#E8E2D6)"></div>
<div class="row" id="ctrl" style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:12.5px;color:#3B3630">
  <span>拖动旋转 · 滚轮缩放</span>
  <button id="btnA" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">平视</button>
  <button id="btnB" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">俯视</button>
  <span id="read" style="color:#8C2E23">点钟，见其律名</span>
</div>
"""

THREE_JS = r"""
const W = () => stage.clientWidth, H = () => 470;
const scene = new THREE.Scene();
scene.background = new THREE.Color(0xF3EFE7);
const camera = new THREE.PerspectiveCamera(38, W() / H(), 0.1, 200);
let renderer = null;
try {
  renderer = new THREE.WebGLRenderer({antialias: true, powerPreference: "low-power"});
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.setSize(W(), H());
  stage.appendChild(renderer.domElement);
} catch (e) { renderer = null; }
if (!renderer) {
  // 无 WebGL 时退为白描图，功能不减于「看得见」
  const ns = 'http://www.w3.org/2000/svg';
  const sv = document.createElementNS(ns, 'svg');
  sv.setAttribute('viewBox', '0 0 760 470');
  sv.style.width = '100%'; sv.style.height = '470px';
  const el = (t, a, txt) => { const n = document.createElementNS(ns, t); for (const k in a) n.setAttribute(k, a[k]); if (txt !== undefined) n.textContent = txt; return n; };
  sv.appendChild(el('rect', {x: 96, y: 92, width: 568, height: 20, fill: 'none', stroke: '#6B4A2F', 'stroke-width': 1.2}));
  [100, 660].forEach(x => sv.appendChild(el('line', {x1: x, y1: 100, x2: x, y2: 396, stroke: '#6B4A2F', 'stroke-width': 1.2})));
  const bells = [['黄钟', 226, 39, 150], ['太簇', 330, 35, 134], ['姑洗', 434, 31, 120],
                 ['蕤宾', 538, 27, 108], ['夷则', 642, 24, 98]];
  bells.forEach(([nm, x, hw, hh]) => {
    const top = 360 - hh;
    sv.appendChild(el('line', {x1: x, y1: 112, x2: x, y2: top - 6, stroke: '#1B1A17', 'stroke-width': .8}));
    sv.appendChild(el('path', {d: `M ${x - hw} 360 Q ${x - hw} ${top + hh * .35}, ${x - hw * .6} ${top} L ${x + hw * .6} ${top} Q ${x + hw} ${top + hh * .35}, ${x + hw} 360 Z`,
      fill: '#F7F4EE', stroke: '#8C6A3F', 'stroke-width': 1.1}));
    sv.appendChild(el('text', {x: x, y: 360 - hh * .28, 'text-anchor': 'middle', 'font-size': 10.5, fill: '#3B3630'}, nm));
  });
  sv.appendChild(el('text', {x: 380, y: 440, 'text-anchor': 'middle', 'font-size': 11, fill: '#8C2E23'},
    '此环境无 WebGL，退为白描；钟之大小即律之高下'));
  stage.appendChild(sv);
  btnA.disabled = btnB.disabled = true;
  btnA.style.opacity = btnB.style.opacity = .4;
}

scene.add(new THREE.AmbientLight(0xffffff, .72));
const dir = new THREE.DirectionalLight(0xffffff, .78); dir.position.set(6, 12, 8); scene.add(dir);
const dir2 = new THREE.DirectionalLight(0xffe9c9, .35); dir2.position.set(-8, 4, -6); scene.add(dir2);

const ink = 0x2A2824, wood = 0x6B4A2F, bronze = 0x8C6A3F;

// 木架：横梁 + 立柱
const beamGeo = new THREE.BoxGeometry(7.6, .38, .42);
const beam = new THREE.Mesh(beamGeo, new THREE.MeshStandardMaterial({color: wood, roughness: .8}));
beam.position.set(0, 4.3, 0); scene.add(beam);
[-3.3, 3.3].forEach(x => {
  const post = new THREE.Mesh(new THREE.BoxGeometry(.34, 4.7, .34),
    new THREE.MeshStandardMaterial({color: wood, roughness: .85}));
  post.position.set(x, 1.95, 0); scene.add(post);
  const base = new THREE.Mesh(new THREE.BoxGeometry(.8, .22, 1.1),
    new THREE.MeshStandardMaterial({color: wood, roughness: .9}));
  base.position.set(x, .11, 0); scene.add(base);
});

// 钟形：以轮廓线旋转
function bellProfile(h, w) {
  const pts = [];
  pts.push(new THREE.Vector2(0.005, 0));
  pts.push(new THREE.Vector2(w * .62, 0));
  pts.push(new THREE.Vector2(w * .70, h * .12));
  pts.push(new THREE.Vector2(w * .62, h * .42));
  pts.push(new THREE.Vector2(w * .52, h * .66));
  pts.push(new THREE.Vector2(w * .46, h * .86));
  pts.push(new THREE.Vector2(w * .30, h * .98));
  pts.push(new THREE.Vector2(w * .05, h));
  return pts;
}

const BELS = [
  {label: "黄钟", h: 1.72, w: .92, x: -2.4},
  {label: "大簇", h: 1.56, w: .84, x: -1.2},
  {label: "姑洗", h: 1.42, w: .78, x: 0},
  {label: "蕤宾", h: 1.30, w: .72, x: 1.2},
  {label: "夷则", h: 1.18, w: .66, x: 2.4},
];
const mat = new THREE.MeshStandardMaterial({color: bronze, metalness: .55, roughness: .42});
const group = new THREE.Group(); scene.add(group);
BELS.forEach(b => {
  const geo = new THREE.LatheGeometry(bellProfile(b.h, b.w), 36);
  const mesh = new THREE.Mesh(geo, mat);
  mesh.position.set(b.x, 2.55, 0);
  mesh.userData.label = b.label;
  group.add(mesh);
  // 钮
  const knob = new THREE.Mesh(new THREE.TorusGeometry(b.w * .18, .035, 8, 18), mat);
  knob.position.set(b.x, 2.55 + b.h + .02, 0);
  knob.rotation.x = Math.PI / 2;
  group.add(knob);
});

if (renderer) {
const controls = new THREE.OrbitControls(camera, renderer.domElement);
controls.target.set(0, 2.5, 0);
controls.enableDamping = true; controls.dampingFactor = .08;
controls.minDistance = 7; controls.maxDistance = 26;
controls.maxPolarAngle = Math.PI / 2 - .05;
camera.position.set(0, 4.2, 12.5);
controls.update();

const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
renderer.domElement.addEventListener('pointerdown', e => {
  const r = renderer.domElement.getBoundingClientRect();
  ndc.x = ((e.clientX - r.left) / r.width) * 2 - 1;
  ndc.y = -((e.clientY - r.top) / r.height) * 2 + 1;
  ray.setFromCamera(ndc, camera);
  const hit = ray.intersectObjects(group.children, false)[0];
  if (hit && hit.object.userData.label) {
    read.textContent = "所击之钟：" + hit.object.userData.label;
    read.style.color = "#1B1A17";
  }
});

btnA.onclick = () => { camera.position.set(0, 4.2, 12.5); controls.target.set(0, 2.5, 0); controls.update(); };
btnB.onclick = () => { camera.position.set(0, 11.5, 9.5); controls.target.set(0, 3.4, 0); controls.update(); };

function tick() { requestAnimationFrame(tick); controls.update(); renderer.render(scene, camera); }
tick();
addEventListener('resize', () => {
  camera.aspect = W() / H(); camera.updateProjectionMatrix(); renderer.setSize(W(), H());
});
}
"""


def sh025_bianzhong():
    three = open(os.path.join(VENDOR, "three.min.js"), encoding="utf-8").read()
    orbit = open(os.path.join(VENDOR, "OrbitControls.js"), encoding="utf-8").read()
    html = page("编钟五律", "书三　律书　钟为声之器　律为声之数", THREE_HTML, height=620,
                tip="钟体大小、壁厚厚薄，即律之高下；击之而声出，律乃可闻")
    html = html.replace("</body></html>",
                        "<script>" + three + "</script><script>" + orbit + "</script><script>" + THREE_JS + "</script></body></html>")
    return html




# ── 三　七十六年一蔀（2D 交互） ─────────────────────────────
def sh026_bu():
    body = """
<div id="disc" style="height:380px"></div>
<div id="panel" style="margin-top:2px;font-size:13px;line-height:1.9;min-height:56px"></div>
"""
    script = r"""
const NS='http://www.w3.org/2000/svg';
const W=760,H=380,CX=380,CY=190,R=138;
const LEAP=[2,5,8,10,13,16,18];
const DIRS=['正北','正西','正南','正东'];
const svg=document.createElementNS(NS,'svg');
svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.setAttribute('preserveAspectRatio','xMidYMid meet');
svg.style.width='100%';svg.style.height='380px';svg.style.display='block';
function el(t,a,txt){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;}
const rad=d=>(Math.PI/2+d*Math.PI/180);
const pos=(i,r)=>{const a=rad(i*(360/76));return [CX+r*Math.cos(a),CY-r*Math.sin(a)];};

// 四章
for(let c=0;c<4;c++){
  const a0=rad(c*19*360/76), a1=rad((c+1)*19*360/76);
  const x0=CX+R*Math.cos(a0),y0=CY-R*Math.sin(a0),x1=CX+R*Math.cos(a1),y1=CY-R*Math.sin(a1);
  svg.appendChild(el('path',{d:`M ${CX} ${CY} L ${x0} ${y0} A ${R} ${R} 0 0 0 ${x1} ${y1} Z`,
    fill: c%2? '#EFE9DE':'#F7F4EE', stroke:'#D8D1C3','stroke-width':.8}));
  const am=rad((c*19+9.5)*360/76);
  svg.appendChild(el('text',{x:CX+(R*0.63)*Math.cos(am),y:CY-(R*0.63)*Math.sin(am),'text-anchor':'middle',
    'font-size':11,fill:'#8C2E23'},`第${'一二三四'[c]}章`));
}
// 七十六年刻
for(let i=0;i<76;i++){
  const leap=LEAP.includes(i%19);
  const [x1,y1]=pos(i,R-6),[x2,y2]=pos(i,R);
  svg.appendChild(el('line',{x1,y1,x2,y2,stroke:leap?'#8C2E23':'#B9B1A3','stroke-width':leap?1.4:.7}));
  const [tx,ty]=pos(i,R+12);
  if(i%5===0 && i<75) svg.appendChild(el('text',{x:tx,y:ty+3,'text-anchor':'middle','font-size':8,'fill':'#3B3630'},String(i+1)));
}
// 四正方位
DIRS.forEach((d,c)=>{
  const i=c*19;const [x,y]=pos(i,R+34);
  svg.appendChild(el('text',{x,y:y+4,'text-anchor':'middle','font-size':11,fill:'#A8843C'},d));
});
// 内环
svg.appendChild(el('circle',{cx:CX,cy:CY,r:R-14,fill:'none',stroke:'#A8843C','stroke-opacity':.35,'stroke-width':.8}));
svg.appendChild(el('text',{x:CX,y:CY-30,'text-anchor':'middle','font-size':12,fill:'#1B1A17'},'一蔀七十六年'));
svg.appendChild(el('text',{x:CX,y:CY-6,'text-anchor':'middle','font-size':10.5,fill:'#3B3630'},'四章　一章十九年　七闰'));
svg.appendChild(el('text',{x:CX,y:CY+18,'text-anchor':'middle','font-size':9.5,fill:'#8C2E23'},'闰年朱刻'));
document.getElementById('disc').appendChild(svg);

const panel=document.getElementById('panel');
const CN='一二三四';
function show(i){
  const c=Math.floor(i/19), j=i%19+1, leap=LEAP.includes(i%19);
  panel.innerHTML=`<b>第 ${i+1} 年</b>　太初历第 ${c+1} 章　第 ${j} 年　`+
    (leap?'<span style="color:#8C2E23">闰年（十三月）</span>':'常岁（十二月）')+
    `　冬至方位 <b>${DIRS[c]}</b><br><span style="color:#3B3630">四章毕，方位一周，复归正北——此即一蔀。`+
    `历家以蔀为推步之界：蔀首必朔旦冬至甲子夜半，然后六十年甲子可循环而不乱。</span>`;
  [...svg.querySelectorAll('line')].forEach((l,k)=>{});
}
// 按角度判年：直接给每格一个不可见热区
for(let i=0;i<76;i++){
  const a0=rad(i*360/76), a1=rad((i+1)*360/76);
  const x0=CX+R*Math.cos(a0),y0=CY-R*Math.sin(a0),x1=CX+R*Math.cos(a1),y1=CY-R*Math.sin(a1);
  const hit=el('path',{d:`M ${CX} ${CY} L ${x0} ${y0} A ${R} ${R} 0 0 1 ${x1} ${y1} Z`,
    fill:'#000', 'fill-opacity':0, cursor:'pointer'});
  hit.dataset.i=i; svg.appendChild(hit);
}
svg.addEventListener('click',e=>{ if(e.target.dataset && e.target.dataset.i!==undefined) show(+e.target.dataset.i); });
show(0);
"""
    return page("七十六年一蔀", "书四　历书　历术甲子篇　十九年一章　四章一蔀", body, script,
                extra_css="svg text{font-family:inherit}", height=480,
                tip="一蔀七十六年，四章，一章十九年而七闰；点任一年，见其章次与冬至方位")


# ── 四　圭表测影（3D 可旋转） ─────────────────────────────
GB_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="stage" style="width:100%;height:430px;border:1px solid #B9B1A3;background:linear-gradient(#F3EFE7,#E6DFD2)"></div>
<div class="row" style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:12.5px;color:#3B3630">
  <span>拖动旋转 · 滚轮缩放</span>
  <button id="btnA" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">侧视</button>
  <button id="btnB" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">俯视</button>
  <span id="read" style="color:#8C2E23">点表、圭、影，各见其名</span>
</div>
</div>
"""

GB_JS = r"""
const W=()=>stage.clientWidth, H=()=>430;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0xF3EFE7);
const camera=new THREE.PerspectiveCamera(38, W()/H(), 0.1, 500);
let renderer=null;
try{
  renderer=new THREE.WebGLRenderer({antialias:true,powerPreference:"low-power"});
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));
  renderer.setSize(W(),H());
  stage.appendChild(renderer.domElement);
}catch(e){ renderer=null; }

if(!renderer){
  const ns='http://www.w3.org/2000/svg';
  const sv=document.createElementNS(ns,'svg');
  sv.setAttribute('viewBox','0 0 760 430'); sv.style.width='100%'; sv.style.height='430px';
  const el=(t,a,txt)=>{const n=document.createElementNS(ns,t);for(const k in a)n.setAttribute(k,a[k]);if(txt!==undefined)n.textContent=txt;return n;};
  sv.appendChild(el('line',{x1:150,y1:330,x2:612,y2:330,stroke:'#8C6A3F','stroke-width':1.2}));
  sv.appendChild(el('rect',{x:150,y:326,width:462,height:8,fill:'none',stroke:'#8C6A3F','stroke-width':1}));
  sv.appendChild(el('line',{x1:160,y1:330,x2:160,y2:126,stroke:'#1B1A17','stroke-width':3}));
  sv.appendChild(el('line',{x1:160,y1:126,x2:602,y2:330,stroke:'#8C2E23','stroke-width':1,'stroke-dasharray':'6 4'}));
  for(let k=1;k<=13;k++){const x=160+k*34; sv.appendChild(el('line',{x1:x,y1:324,x2:x,y2:336,stroke:'#B9B1A3'}));}
  sv.appendChild(el('text',{x:160,y:112,'text-anchor':'middle','font-size':11,fill:'#1B1A17'},'表　八尺'));
  sv.appendChild(el('text',{x:380,y:352,'text-anchor':'middle','font-size':11,fill:'#3B3630'},'圭　一丈三尺'));
  sv.appendChild(el('text',{x:420,y:300,'text-anchor':'middle','font-size':11,fill:'#8C2E23'},'冬至正午之影'));
  sv.appendChild(el('text',{x:380,y:404,'text-anchor':'middle','font-size':11,fill:'#8C2E23'},
    '此环境无 WebGL，退为侧视白描；影与圭齐，即冬至'));
  stage.appendChild(sv);
  btnA.disabled=btnB.disabled=true; btnA.style.opacity=btnB.style.opacity=.4;
}

if(renderer){
const ink=0x1B1A17, wood=0x6B4A2F, gold=0xA8843C;
const matWood=new THREE.MeshLambertMaterial({color:wood});
const matStone=new THREE.MeshLambertMaterial({color:0xD8D1C3});
const group=new THREE.Group(); scene.add(group);

// 圭：南北向石尺，长十三尺
const gui=new THREE.Mesh(new THREE.BoxGeometry(0.9,0.22,15),matStone);
gui.position.set(0,0.11,5.5); group.add(gui); gui.userData.label='圭 · 一丈三尺';
// 刻度
for(let k=1;k<=13;k++){
  const tick=new THREE.Mesh(new THREE.BoxGeometry(1.0,0.03,0.06),new THREE.MeshLambertMaterial({color:gold}));
  tick.position.set(0,0.24,-2+k); group.add(tick);
}
// 表：立于圭南端，高八尺
const biao=new THREE.Mesh(new THREE.BoxGeometry(0.3,8,0.3),matWood);
biao.position.set(0,4,-1.6); group.add(biao); biao.userData.label='表 · 八尺';
// 表座
const base=new THREE.Mesh(new THREE.BoxGeometry(1.4,0.5,1.4),matStone);
base.position.set(0,0.25,-1.6); group.add(base);
// 影：自表足北指，长十三尺，近冬至
const sh=new THREE.Mesh(new THREE.PlaneGeometry(0.9,13.4),
  new THREE.MeshBasicMaterial({color:0x8C2E23,transparent:true,opacity:0.28,side:THREE.DoubleSide}));
sh.rotation.x=-Math.PI/2; sh.position.set(0,0.26,-1.6+6.7); group.add(sh); sh.userData.label='冬至之影 · 长一丈三尺';
// 日光
const sun=new THREE.Line(new THREE.BufferGeometry().setFromPoints([
  new THREE.Vector3(0,8,-1.6), new THREE.Vector3(0,0.27,11.2)]),
  new THREE.LineBasicMaterial({color:0xA8843C,transparent:true,opacity:.55})); group.add(sun);

scene.add(new THREE.HemisphereLight(0xffffff,0xE8E2D6,0.9));
const dl=new THREE.DirectionalLight(0xffffff,0.55); dl.position.set(6,12,-8); scene.add(dl);

const controls=new THREE.OrbitControls(camera,renderer.domElement);
controls.target.set(0,3,4); controls.enableDamping=true; controls.dampingFactor=.08;
controls.minDistance=8; controls.maxDistance=40; controls.maxPolarAngle=Math.PI/2-.04;
camera.position.set(14,7,22); controls.update();

const ray=new THREE.Raycaster(), ndc=new THREE.Vector2();
renderer.domElement.addEventListener('pointerdown',e=>{
  const r=renderer.domElement.getBoundingClientRect();
  ndc.x=((e.clientX-r.left)/r.width)*2-1; ndc.y=-((e.clientY-r.top)/r.height)*2+1;
  ray.setFromCamera(ndc,camera);
  const hit=ray.intersectObjects(group.children,false)[0];
  if(hit && hit.object.userData.label){read.textContent=hit.object.userData.label;read.style.color='#1B1A17';}
});
btnA.onclick=()=>{camera.position.set(14,7,22);controls.target.set(0,3,4);controls.update();};
btnB.onclick=()=>{camera.position.set(0,22,10);controls.target.set(0,0,5);controls.update();};
function tick(){requestAnimationFrame(tick);controls.update();renderer.render(scene,camera);}
tick();
addEventListener('resize',()=>{camera.aspect=W()/H();camera.updateProjectionMatrix();renderer.setSize(W(),H());});
}
"""


def sh026_guibiao():
    three = open(os.path.join(VENDOR, "three.min.js"), encoding="utf-8").read()
    orbit = open(os.path.join(VENDOR, "OrbitControls.js"), encoding="utf-8").read()
    html = page("圭表测影", "书四　历书　表八尺　圭一丈三尺　影至则冬至至", GB_HTML, height=580,
                tip="冬至正午，八尺之表投影一丈三尺，与圭齐；影短则近夏至，影长则近冬至")
    html = html.replace("</body></html>",
                        "<script>" + three + "</script><script>" + orbit + "</script><script>" + GB_JS + "</script></body></html>")
    return html




# ── 五　二十八宿分野盘（2D 交互） ─────────────────────────
SU = [("角","苍龙","兖州"),("亢","苍龙","兖州"),("氐","苍龙","兖州"),("房","苍龙","豫州"),
      ("心","苍龙","豫州"),("尾","苍龙","幽州"),("箕","苍龙","幽州"),
      ("斗","玄武","江湖"),("牛","玄武","扬州"),("女","玄武","扬州"),("虚","玄武","青州"),
      ("危","玄武","青州"),("室","玄武","并州"),("壁","玄武","并州"),
      ("奎","咸池","徐州"),("娄","咸池","徐州"),("胃","咸池","徐州"),("昴","咸池","冀州"),
      ("毕","咸池","冀州"),("觜","咸池","益州"),("参","咸池","益州"),
      ("井","朱鸟","雍州"),("鬼","朱鸟","雍州"),("柳","朱鸟","三河"),("星","朱鸟","三河"),
      ("张","朱鸟","三河"),("翼","朱鸟","荆州"),("轸","朱鸟","荆州")]


def sh027_fenye():
    data = [{"s": a, "g": b, "z": c} for a, b, c in SU]
    body = """
<div style="max-width:820px;margin:0 auto">
<div id="disc" style="height:505px"></div>
<div id="panel" style="font-size:13px;line-height:1.9;min-height:58px;border-top:1px solid #D8D1C3;padding-top:8px"></div>
</div>
"""
    script = ("const DATA=" + json.dumps(data, ensure_ascii=False) + ";\n" + r"""
const NS='http://www.w3.org/2000/svg';
const W=540,H=400,CX=270,CY=200,R=150;
const svg=document.createElementNS(NS,'svg');
svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.setAttribute('preserveAspectRatio','xMidYMid meet');
svg.style.width='100%';svg.style.height='505px';svg.style.display='block';
function el(t,a,txt){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;}
const rad=d=>(Math.PI/2+d*Math.PI/180);
const pos=(i,r)=>{const a=rad(i*(360/28));return [CX+r*Math.cos(a),CY-r*Math.sin(a)];};

// 四宫底色
const GCOL={'苍龙':'#EFE9DE','玄武':'#F7F4EE','咸池':'#EFE9DE','朱鸟':'#F7F4EE'};
for(let c=0;c<4;c++){
  const a0=rad(c*7*360/28),a1=rad((c+1)*7*360/28);
  const x0=CX+R*Math.cos(a0),y0=CY-R*Math.sin(a0),x1=CX+R*Math.cos(a1),y1=CY-R*Math.sin(a1);
  svg.appendChild(el('path',{d:`M ${CX} ${CY} L ${x0} ${y0} A ${R} ${R} 0 0 0 ${x1} ${y1} Z`,
    fill:GCOL[DATA[c*7].g],stroke:'#D8D1C3','stroke-width':.8}));
}
// 二十八宿
DATA.forEach((d,i)=>{
  const [x1,y1]=pos(i,R-9),[x2,y2]=pos(i,R);
  svg.appendChild(el('line',{x1,y1,x2,y2,stroke:'#1B1A17','stroke-width':1.2}));
  const [tx,ty]=pos(i,R-24);
  svg.appendChild(el('text',{x:tx,y:ty+4,'text-anchor':'middle','font-size':13.5,fill:'#1B1A17'},d.s));
  const [zx,zy]=pos(i,R+17);
  svg.appendChild(el('text',{x:zx,y:zy+3,'text-anchor':'middle','font-size':8.8,fill:'#8C2E23'},d.z));
});
// 四宫名
['东宫苍龙','北宫玄武','西宫咸池','南宫朱鸟'].forEach((n,c)=>{
  const [x,y]=pos(c*7+3.5,R-58);
  svg.appendChild(el('text',{x,y:y+4,'text-anchor':'middle','font-size':10,fill:'#A8843C'},n));
});
svg.appendChild(el('text',{x:CX,y:CY-18,'text-anchor':'middle','font-size':12,fill:'#1B1A17'},'二十八宿'));
svg.appendChild(el('text',{x:CX,y:CY+2,'text-anchor':'middle','font-size':9.5,fill:'#3B3630'},'十二州分野'));
svg.appendChild(el('text',{x:CX,y:CY+22,'text-anchor':'middle','font-size':9,'fill':'#8C2E23'},'中宫北斗居中'));
document.getElementById('disc').appendChild(svg);

for(let i=0;i<28;i++){
  const a0=rad(i*360/28),a1=rad((i+1)*360/28);
  const x0=CX+R*Math.cos(a0),y0=CY-R*Math.sin(a0),x1=CX+R*Math.cos(a1),y1=CY-R*Math.sin(a1);
  const hit=el('path',{d:`M ${CX} ${CY} L ${x0} ${y0} A ${R} ${R} 0 0 0 ${x1} ${y1} Z`,
    fill:'#000','fill-opacity':0,cursor:'pointer'});
  hit.dataset.i=i; svg.appendChild(hit);
}
const mark=el('circle',{r:4.5,fill:'#8C2E23',stroke:'#F7F4EE','stroke-width':1.4});
mark.style.display='none';svg.appendChild(mark);
const panel=document.getElementById('panel');
function show(i){
  const [mx,my]=pos(i,R);mark.setAttribute('cx',mx);mark.setAttribute('cy',my);mark.style.display='';
  const d=DATA[i];
  panel.innerHTML=`<b>${d.s}宿</b>　${d.g}七宿之一　分野在 <b>${d.z}</b><br>`+
    `<span style="color:#3B3630">二十八宿环列周天，四宫各七；星宿之下，即地上之州。天有分域，地有封疆，占星者以此定吉凶所加。</span>`;
}
svg.addEventListener('click',e=>{ if(e.target.dataset && e.target.dataset.i!==undefined) show(+e.target.dataset.i); });
show(0);
""")
    return page("二十八宿分野", "书五　天官书　四宫各七　分野十二州", body, script,
                extra_css="svg text{font-family:inherit}", height=610,
                tip="四宫各七宿，环列周天；点一宿，见其宫与分野所在")


# ── 六　浑仪（3D 可旋转） ─────────────────────────────
HY_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="stage" style="width:100%;height:430px;border:1px solid #B9B1A3;background:linear-gradient(#F3EFE7,#E6DFD2)"></div>
<div class="row" style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:12.5px;color:#3B3630">
  <span>拖动旋转 · 滚轮缩放</span>
  <button id="btnA" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">正视</button>
  <button id="btnB" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">俯视</button>
  <span id="read" style="color:#8C2E23">点环与窥管，各见其名</span>
</div>
</div>
"""

HY_JS = r"""
const W=()=>stage.clientWidth, H=()=>430;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0xF3EFE7);
const camera=new THREE.PerspectiveCamera(38, W()/H(), 0.1, 500);
let renderer=null;
try{
  renderer=new THREE.WebGLRenderer({antialias:true,powerPreference:"low-power"});
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));
  renderer.setSize(W(),H());
  stage.appendChild(renderer.domElement);
}catch(e){ renderer=null; }

if(!renderer){
  const ns='http://www.w3.org/2000/svg';
  const sv=document.createElementNS(ns,'svg');
  sv.setAttribute('viewBox','0 0 760 430'); sv.style.width='100%'; sv.style.height='430px';
  const el=(t,a,txt)=>{const n=document.createElementNS(ns,t);for(const k in a)n.setAttribute(k,a[k]);if(txt!==undefined)n.textContent=txt;return n;};
  const cx=380,cy=205;
  sv.appendChild(el('ellipse',{cx,cy,rx:150,ry:150,fill:'none',stroke:'#8C6A3F','stroke-width':1.3}));
  sv.appendChild(el('ellipse',{cx,cy,rx:150,ry:52,fill:'none',stroke:'#A8843C','stroke-width':1.1}));
  sv.appendChild(el('ellipse',{cx,cy,rx:58,ry:150,fill:'none',stroke:'#A8843C','stroke-width':1.1,'stroke-dasharray':'5 4'}));
  sv.appendChild(el('ellipse',{cx,cy,rx:142,ry:92,fill:'none',stroke:'#8C2E23','stroke-width':1,'stroke-dasharray':'7 5'}));
  sv.appendChild(el('line',{x1:cx-46,y1:cy-60,x2:cx+46,y2:cy+60,stroke:'#1B1A17','stroke-width':4}));
  sv.appendChild(el('text',{x:cx,y:36,'text-anchor':'middle','font-size':11,fill:'#3B3630'},'赤道环'));
  sv.appendChild(el('text',{x:cx,y:396,'text-anchor':'middle','font-size':11,fill:'#3B3630'},'子午环　黄道环　窥管'));
  sv.appendChild(el('text',{x:cx,y:418,'text-anchor':'middle','font-size':11,fill:'#8C2E23'},'此环境无 WebGL，退为正视白描；三环相交，窥管居中'));
  stage.appendChild(sv);
  btnA.disabled=btnB.disabled=true; btnA.style.opacity=btnB.style.opacity=.4;
}

if(renderer){
const group=new THREE.Group(); scene.add(group);
const brass=new THREE.MeshLambertMaterial({color:0xA8843C});
const dark=new THREE.MeshLambertMaterial({color:0x1B1A17});
const wood=new THREE.MeshLambertMaterial({color:0x6B4A2F});
const add=(m,label)=>{m.userData.label=label;group.add(m);return m;};

// 赤道环（水平）
const eq=new THREE.Mesh(new THREE.TorusGeometry(3.2,0.075,10,80),brass);
eq.rotation.x=Math.PI/2; add(eq,'赤道环');
// 子午环（竖直，南北向）
const mer=new THREE.Mesh(new THREE.TorusGeometry(3.35,0.075,10,80),brass);
add(mer,'子午环');
// 黄道环（倾斜二十三度半）
const ec=new THREE.Mesh(new THREE.TorusGeometry(3.05,0.062,10,80),brass);
ec.rotation.x=Math.PI/2-0.41; add(ec,'黄道环');
// 窥管
const tube=new THREE.Mesh(new THREE.CylinderGeometry(0.16,0.16,7.2,18,1,true),dark);
tube.rotation.z=Math.PI/2-0.41; add(tube,'窥管 · 望筒');
// 极轴
const axis=new THREE.Mesh(new THREE.CylinderGeometry(0.09,0.09,7.6,12),dark);
axis.rotation.z=0.41; add(axis,'极轴');
// 支架
[-1,1].forEach(s=>{
  const leg=new THREE.Mesh(new THREE.BoxGeometry(0.28,2.4,0.28),wood);
  leg.position.set(0,-3.6,s*1.9); leg.rotation.x=s*0.35; group.add(leg);
});
const ringBase=new THREE.Mesh(new THREE.TorusGeometry(2.0,0.1,8,48),wood);
ringBase.rotation.x=Math.PI/2; ringBase.position.y=-4.4; group.add(ringBase);

scene.add(new THREE.HemisphereLight(0xffffff,0xE8E2D6,0.95));
const dl=new THREE.DirectionalLight(0xffffff,0.5); dl.position.set(5,9,7); scene.add(dl);

const controls=new THREE.OrbitControls(camera,renderer.domElement);
controls.target.set(0,0,0); controls.enableDamping=true; controls.dampingFactor=.08;
controls.minDistance=8; controls.maxDistance=30;
camera.position.set(7,5,11); controls.update();

const ray=new THREE.Raycaster(), ndc=new THREE.Vector2();
renderer.domElement.addEventListener('pointerdown',e=>{
  const r=renderer.domElement.getBoundingClientRect();
  ndc.x=((e.clientX-r.left)/r.width)*2-1; ndc.y=-((e.clientY-r.top)/r.height)*2+1;
  ray.setFromCamera(ndc,camera);
  const hit=ray.intersectObjects(group.children,true)[0];
  if(hit){ let o=hit.object; while(o && !o.userData.label) o=o.parent;
    if(o && o.userData.label){read.textContent=o.userData.label;read.style.color='#1B1A17';} }
});
btnA.onclick=()=>{camera.position.set(7,5,11);controls.target.set(0,0,0);controls.update();};
btnB.onclick=()=>{camera.position.set(0,13,0.1);controls.target.set(0,0,0);controls.update();};
function tick(){requestAnimationFrame(tick);controls.update();renderer.render(scene,camera);}
tick();
addEventListener('resize',()=>{camera.aspect=W()/H();camera.updateProjectionMatrix();renderer.setSize(W(),H());});
}
"""


def sh027_hunyi():
    three = open(os.path.join(VENDOR, "three.min.js"), encoding="utf-8").read()
    orbit = open(os.path.join(VENDOR, "OrbitControls.js"), encoding="utf-8").read()
    html = page("浑仪", "书五　天官书　三环相交　窥管居中　以望星辰", HY_HTML, height=580,
                tip="赤道、子午、黄道三环相交，窥管穿其中；转仪以望，星之去极、入宿皆可量")
    html = html.replace("</body></html>",
                        "<script>" + three + "</script><script>" + orbit + "</script><script>" + HY_JS + "</script></body></html>")
    return html


def sh028_fentan():
    three = open(os.path.join(VENDOR, "three.min.js"), encoding="utf-8").read()
    orbit = open(os.path.join(VENDOR, "OrbitControls.js"), encoding="utf-8").read()
    html = page("封禅坛", "书六　封禅书　封土为坛　禅地梁父　玉牒金泥", FT_HTML, height=580,
                tip="封土为坛以报天，禅于梁父以报地；三级之坛、玉牒金泥，皆封禅之器")
    html = html.replace("</body></html>",
                        "<script>" + three + "</script><script>" + orbit + "</script><script>" + FT_JS + "</script></body></html>")
    return html


def sh028_sici():
    data = [{"k": "鄜畤", "y": -762, "row": 0, "who": "秦文公", "god": "白帝",
             "say": "作鄜畤，用三牲郊祭白帝焉。"},
            {"k": "密畤", "y": -675, "row": 0, "who": "秦宣公", "god": "青帝",
             "say": "秦宣公作密畤於渭南，祭青帝。"},
            {"k": "吴阳上畤", "y": -422, "row": 0, "who": "秦灵公", "god": "黄帝",
             "say": "秦靈公作吳陽上畤，祭黃帝。"},
            {"k": "吴阳下畤", "y": -422, "row": 0, "who": "秦灵公", "god": "炎帝",
             "say": "作下畤，祭炎帝。"},
            {"k": "北畤", "y": -205, "row": 0, "who": "汉高祖", "god": "黑帝",
             "say": "乃立黑帝祠，命曰北畤。"},
            {"k": "后土祠", "y": -113, "row": 1, "who": "汉武帝", "god": "后土",
             "say": "始立后土祠汾陰脽丘，如寬舒等議。"},
            {"k": "泰畤", "y": -112, "row": 1, "who": "汉武帝", "god": "太一",
             "say": "令祠官寬舒等具太一祠壇，祠壇放薄忌太一罈。"},
            {"k": "封禅", "y": -110, "row": 1, "who": "汉武帝", "god": "天／地",
             "say": "上念諸儒及方士言封禪人人殊，不經，難施行。天子至梁父…"}]
    body = """
<div style="max-width:780px;margin:0 auto">
<div id="tl" style="height:430px"></div>
<div id="panel" style="font-size:13px;line-height:1.9;min-height:58px;border-top:1px solid #D8D1C3;padding-top:8px"></div>
</div>
"""
    script = ("const DATA=" + json.dumps(data, ensure_ascii=False) + ";\n" + SI_JS)
    return page("祠畤谱系", "书六　封禅书　秦四畤　汉五畤　泰畤后土　终于封禅", body, script,
                extra_css="svg text{font-family:inherit}", height=480,
                tip="秦之畤、汉之祠，一线相承；点任一祠，见其立者、所祭与原文")


FT_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="stage" style="width:100%;height:430px;border:1px solid #B9B1A3;background:linear-gradient(#F3EFE7,#E6DFD2)"></div>
<div class="row" style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:12.5px;color:#3B3630">
  <span>拖动旋转 · 滚轮缩放</span>
  <button id="btnA" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">正视</button>
  <button id="btnB" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">俯视</button>
  <span id="read" style="color:#8C2E23">点坛、牒、山，各见其名</span>
</div>
</div>
"""

FT_JS = r"""
const W=()=>stage.clientWidth,H=()=>430;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0xF3EFE7);
const camera=new THREE.PerspectiveCamera(38,W()/H(),0.1,500);
let renderer=null;
try{
  renderer=new THREE.WebGLRenderer({antialias:true,powerPreference:"low-power"});
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));
  renderer.setSize(W(),H()); stage.appendChild(renderer.domElement);
}catch(e){ renderer=null; }

if(!renderer){
  const ns='http://www.w3.org/2000/svg';
  const sv=document.createElementNS(ns,'svg');
  sv.setAttribute('viewBox','0 0 760 430'); sv.style.width='100%'; sv.style.height='430px';
  const el=(t,a,txt)=>{const n=document.createElementNS(ns,t);for(const k in a)n.setAttribute(k,a[k]);if(txt!==undefined)n.textContent=txt;return n;};
  sv.appendChild(el('line',{x1:60,y1:404,x2:720,y2:404,stroke:'#B9B1A3','stroke-width':.8}));
  sv.appendChild(el('path',{d:'M 70 404 C 180 372 245 220 350 162 C 455 220 515 350 566 404',fill:'none',stroke:'#8C6A3F','stroke-width':1.4}));
  sv.appendChild(el('rect',{x:292,y:150,width:120,height:13,fill:'none',stroke:'#1B1A17','stroke-width':1.2}));
  sv.appendChild(el('rect',{x:306,y:137,width:92,height:13,fill:'none',stroke:'#1B1A17','stroke-width':1.2}));
  sv.appendChild(el('rect',{x:320,y:124,width:64,height:13,fill:'none',stroke:'#1B1A17','stroke-width':1.2}));
  sv.appendChild(el('rect',{x:343,y:114,width:18,height:10,fill:'#EFE9DE',stroke:'#8C2E23','stroke-width':1}));
  sv.appendChild(el('text',{x:352,y:106,'text-anchor':'middle','font-size':9,fill:'#8C2E23'},'玉牒金泥'));
  sv.appendChild(el('text',{x:352,y:184,'text-anchor':'middle','font-size':10.5,fill:'#1B1A17','paint-order':'stroke','stroke':'#F3EFE7','stroke-width':3},'封土为坛　三级'));
  sv.appendChild(el('text',{x:352,y:200,'text-anchor':'middle','font-size':9,fill:'#3B3630','paint-order':'stroke','stroke':'#F3EFE7','stroke-width':3},'泰山之巅　报天'));
  sv.appendChild(el('rect',{x:590,y:392,width:86,height:11,fill:'none',stroke:'#1B1A17','stroke-width':1.1}));
  sv.appendChild(el('rect',{x:606,y:381,width:54,height:11,fill:'none',stroke:'#1B1A17','stroke-width':1.1}));
  sv.appendChild(el('text',{x:686,y:392,'text-anchor':'start','font-size':10,fill:'#1B1A17'},'梁父禅坛'));
  sv.appendChild(el('text',{x:686,y:406,'text-anchor':'start','font-size':9,fill:'#3B3630'},'泰山下阯　报地'));
  sv.appendChild(el('text',{x:120,y:262,'text-anchor':'middle','font-size':10,fill:'#8C6A3F'},'泰山'));
  sv.appendChild(el('text',{x:380,y:420,'text-anchor':'middle','font-size':10.5,fill:'#8C2E23'},'此环境无 WebGL，退为侧视白描；坛三级，梁父别坛'));
  stage.appendChild(sv);
  btnA.disabled=btnB.disabled=true; btnA.style.opacity=btnB.style.opacity=.4;
}

if(renderer){
  scene.add(new THREE.HemisphereLight(0xffffff,0xE8E2D6,1.0));
  const dl=new THREE.DirectionalLight(0xffffff,0.55); dl.position.set(5,10,7); scene.add(dl);
  const group=new THREE.Group(); scene.add(group);
  const add=(m,label)=>{m.userData.label=label;group.add(m);return m;};
  const earth=new THREE.MeshLambertMaterial({color:0x8C7A5E});
  const tier1=new THREE.MeshLambertMaterial({color:0xD9CBAA});
  const tier2=new THREE.MeshLambertMaterial({color:0xCFC098});
  const tier3=new THREE.MeshLambertMaterial({color:0xC4B487});
  const jade=new THREE.MeshLambertMaterial({color:0xEFE9DE});
  const gold=new THREE.MeshLambertMaterial({color:0xA8843C});

  const mount=new THREE.Mesh(new THREE.ConeGeometry(6.2,1.7,48),earth);
  mount.position.y=-0.85; add(mount,'泰山：封土为坛');
  const t1=new THREE.Mesh(new THREE.CylinderGeometry(3.0,3.2,0.45,40),tier1); t1.position.y=0.22; add(t1,'坛一级　广三丈');
  const t2=new THREE.Mesh(new THREE.CylinderGeometry(2.35,2.55,0.45,40),tier2); t2.position.y=0.67; add(t2,'坛二级');
  const t3=new THREE.Mesh(new THREE.CylinderGeometry(1.75,1.95,0.45,40),tier3); t3.position.y=1.12; add(t3,'坛三级　上为封');
  const tablet=new THREE.Mesh(new THREE.BoxGeometry(0.5,0.1,0.5),jade); tablet.position.y=1.4; add(tablet,'玉牒　书秘祝之辞');
  const seal=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.06,0.22),gold); seal.position.set(0.36,1.43,0.18); add(seal,'金泥　封检之');
  // 石检四枚
  [[0.3,0.3],[0.3,-0.3],[-0.3,0.3],[-0.3,-0.3]].forEach(p=>{
    const s=new THREE.Mesh(new THREE.BoxGeometry(0.08,0.16,0.08),jade); s.position.set(p[0],1.32,p[1]); add(s,'石检');
  });
  // 梁父别坛
  const lf1=new THREE.Mesh(new THREE.BoxGeometry(1.6,0.24,1.6),tier1); lf1.position.set(4.6,-0.35,1.4); add(lf1,'梁父禅坛　报地');
  const lf2=new THREE.Mesh(new THREE.BoxGeometry(1.1,0.22,1.1),tier2); lf2.position.set(4.6,-0.13,1.4); add(lf2,'禅坛二级　方');

  const controls=new THREE.OrbitControls(camera,renderer.domElement);
  controls.target.set(0,0.6,0); controls.enableDamping=true; controls.dampingFactor=.08;
  controls.minDistance=8; controls.maxDistance=30;
  camera.position.set(8,5.5,11); controls.update();

  const ray=new THREE.Raycaster(), ndc=new THREE.Vector2();
  renderer.domElement.addEventListener('pointerdown',e=>{
    const r=renderer.domElement.getBoundingClientRect();
    ndc.x=((e.clientX-r.left)/r.width)*2-1; ndc.y=-((e.clientY-r.top)/r.height)*2+1;
    ray.setFromCamera(ndc,camera);
    const hit=ray.intersectObjects(group.children,true)[0];
    if(hit){let o=hit.object;while(o&&!o.userData.label)o=o.parent;
      if(o&&o.userData.label){read.textContent=o.userData.label;read.style.color='#1B1A17';}}
  });
  btnA.onclick=()=>{camera.position.set(8,5.5,11);controls.target.set(0,0.6,0);controls.update();};
  btnB.onclick=()=>{camera.position.set(0,13,0.2);controls.target.set(0,0.4,0);controls.update();};
  function tick(){requestAnimationFrame(tick);controls.update();renderer.render(scene,camera);}
  tick();
  addEventListener('resize',()=>{camera.aspect=W()/H();camera.updateProjectionMatrix();renderer.setSize(W(),H());});
}
"""

SI_JS = r"""
const NS='http://www.w3.org/2000/svg';
const W=760,H=380;
const svg=document.createElementNS(NS,'svg');
svg.setAttribute('viewBox','0 0 760 380');svg.setAttribute('preserveAspectRatio','xMidYMid meet');
svg.style.width='100%'; svg.style.height='380px'; svg.style.display='block';
const el=(t,a,txt)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;};

function axis(y,intro,lo,hi,ticks,unit){
  svg.appendChild(el('line',{x1:80,y1:y,x2:700,y2:y,stroke:'#1B1A17','stroke-width':1}));
  svg.appendChild(el('text',{x:70,y:y-16,'text-anchor':'end','font-size':11,fill:'#8C2E23'},intro));
  const X=v=>80+(v-lo)/(hi-lo)*620;
  ticks.forEach(t=>{
    svg.appendChild(el('line',{x1:X(t),y1:y-4,x2:X(t),y2:y+4,stroke:'#B9B1A3','stroke-width':1}));
    svg.appendChild(el('text',{x:X(t),y:y+18,'text-anchor':'middle','font-size':8.5,fill:'#7C6D5C'},unit+Math.abs(t)));
  });
  return X;
}

const XQ=axis(120,'秦之畤',-800,-180,[-800,-700,-600,-500,-400,-300,-200],'前');
const XH=axis(280,'汉之祠',-150,-100,[-150,-140,-130,-120,-110,-100],'前');

const LAY={'鄜畤':[-1,44],'密畤':[1,44],'吴阳上畤':[-1,54],'吴阳下畤':[1,40],'北畤':[-1,44],
           '后土祠':[1,52],'泰畤':[-1,52],'封禅':[-1,92]};
const DX={'后土祠':-14,'泰畤':0,'封禅':16};
const nodes=[];
DATA.forEach(d=>{
  const X=(d.row===0)?XQ:XH, y=(d.row===0)?120:280;
  const x=X(d.y)+(DX[d.k]||0);
  const cy=y+((d.k==='吴阳下畤')?24:0);
  nodes.push({x,cy,d});
});
nodes.forEach((n,i)=>{
  const lay=LAY[n.d.k]||[-1,44], dir=lay[0], off=lay[1];
  const ly=n.cy+dir*off;
  svg.appendChild(el('line',{x1:n.x,y1:n.cy,x2:n.x,y2:ly-dir*9,stroke:'#B9B1A3','stroke-width':.8}));
  const c=el('circle',{cx:n.x,cy:n.cy,r:5.5,fill:'#F7F4EE',stroke:'#8C2E23','stroke-width':1.4});
  c.setAttribute('data-i',i); c.style.cursor='pointer'; svg.appendChild(c);
  const t=el('text',{x:n.x,y:ly,'text-anchor':'middle','font-size':11,fill:'#1B1A17'},n.d.k);
  t.setAttribute('data-i',i); t.style.cursor='pointer'; svg.appendChild(t);
  svg.appendChild(el('text',{x:n.x,y:ly+13,'text-anchor':'middle','font-size':8,fill:'#7C6D5C'},'前'+String(-n.d.y)));
});
document.getElementById('tl').appendChild(svg);
const panel=document.getElementById('panel');
function show(i){
  const d=DATA[i];
  panel.innerHTML='<b>'+d.k+'</b>　立者：'+d.who+'　所祭：'+d.god+'<br><span style="color:#3B3630">《封禅书》：「'+d.say+'」</span>';
}
const hits=svg.querySelectorAll('[data-i]');
hits.forEach(t=>{t.addEventListener('click',()=>show(+t.getAttribute('data-i')));});
show(0);
"""


def sh029_hedao():
    data = [
        {"k": "积石", "x": 86, "y": 118, "t": "河", "say": "道河自積石歷龍門，南到華陰，東下砥柱，及孟津、雒汭，至於大邳。"},
        {"k": "龙门", "x": 172, "y": 146, "t": "河", "say": "導河自積石，歷龍門。"},
        {"k": "华阴", "x": 252, "y": 176, "t": "河", "say": "南到華陰，東折而東。"},
        {"k": "砥柱", "x": 330, "y": 208, "t": "河", "say": "東下砥柱；其後河東守番系言漕更砥柱之限，敗亡甚多。"},
        {"k": "孟津", "x": 410, "y": 238, "t": "河", "say": "及孟津、雒汭，至於大邳。"},
        {"k": "大邳", "x": 492, "y": 268, "t": "河", "say": "至於大邳；禹以爲河所從來者高，水湍悍，難以行平地。"},
        {"k": "大陆", "x": 566, "y": 298, "t": "河", "say": "北載之高地，過降水，至於大陸。"},
        {"k": "九河", "x": 646, "y": 326, "t": "河", "say": "播爲九河，同爲逆河，入於勃海。"},
        {"k": "勃海", "x": 716, "y": 350, "t": "河", "say": "入於勃海；九川既疏，九澤既灑，諸夏艾安，功施於三代。"},
        {"k": "鸿沟", "x": 470, "y": 356, "t": "渠", "say": "滎陽下引河東南爲鴻溝，以通宋、鄭、陳、蔡、曹、衛，與濟、汝、淮、泗會。"},
        {"k": "郑国渠", "x": 286, "y": 300, "t": "渠", "say": "鑿涇水自中山西邸瓠口爲渠，並北山，東注洛，三百餘里，欲以溉田。"},
        {"k": "漕渠", "x": 366, "y": 336, "t": "渠", "say": "引渭穿渠，起長安，並南山下，至河三百餘里，徑，易漕，度可令三月罷。"},
        {"k": "龙首渠", "x": 420, "y": 372, "t": "渠", "say": "穿洛以溉重泉以東萬餘頃故鹵地；岸善崩，乃鑿井，深者四十餘丈，井下相通行水。"},
    ]
    body = """
<div style="max-width:820px;margin:0 auto">
<div id="map" style="height:430px"></div>
<div id="panel" style="font-size:13px;line-height:1.9;min-height:58px;border-top:1px solid #D8D1C3;padding-top:8px"></div>
</div>
"""
    script = ("const DATA=" + json.dumps(data, ensure_ascii=False) + ";\n" + HD_JS)
    return page("九川水道", "书七　河渠书　导河积石　播为九河　鸿沟郑国　漕渠龙首", body, script,
                extra_css="svg text{font-family:inherit}", height=600,
                tip="黄河自积石至勃海，一线东行；鸿沟、郑国、漕渠、龙首四支旁出，点各见原文")


def sh029_kou():
    three = open(os.path.join(VENDOR, "three.min.js"), encoding="utf-8").read()
    orbit = open(os.path.join(VENDOR, "OrbitControls.js"), encoding="utf-8").read()
    html = page("瓠子堵口", "书七　河渠书　瓠子决兮　沉玉负薪　宣房塞兮", KOU_HTML, height=580,
                tip="瓠子决口，塞之辄复；沉白马玉璧，负薪填石，卒塞而筑宣房宫")
    html = html.replace("</body></html>",
                        "<script>" + three + "</script><script>" + orbit + "</script><script>" + KOU_JS + "</script></body></html>")
    return html


HD_JS = r"""
const NS='http://www.w3.org/2000/svg';
const W=760,H=430;
const svg=document.createElementNS(NS,'svg');
svg.setAttribute('viewBox','0 0 760 430');svg.setAttribute('preserveAspectRatio','xMidYMid meet');
svg.style.width='100%';svg.style.height='470px';svg.style.display='block';
const el=(t,a,txt)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;};

svg.appendChild(el('text',{x:380,y:34,'text-anchor':'middle','font-size':11,fill:'#3B3630'},'西　→　东'));
const main=DATA.filter(d=>d.t==='河');
let dpath='M '+main[0].x+' '+main[0].y;
main.slice(1).forEach(d=>{ dpath+=' L '+d.x+' '+d.y; });
svg.appendChild(el('path',{d:dpath,fill:'none',stroke:'#1B1A17','stroke-width':2.2,'stroke-opacity':.85}));

// 九河分汊
const jiu=main[main.length-2], hai=main[main.length-1];
[0,-26,26].forEach(off=>{
  const x1=jiu.x, y1=jiu.y, x2=hai.x, y2=hai.y+off;
  svg.appendChild(el('line',{x1,y1,x2,y2,stroke:'#1B1A17','stroke-width':1,'stroke-opacity':.5}));
});

const branch=[['鸿沟',470,356],['郑国渠',286,300],['漕渠',366,336],['龙首渠',420,372]];
branch.forEach(b=>{
  const src=main.reduce((a,d)=>Math.abs(d.x-b[1])<Math.abs(a.x-b[1])?d:a,main[0]);
  svg.appendChild(el('path',{d:'M '+src.x+' '+src.y+' Q '+((src.x+b[1])/2)+' '+(src.y+18)+' '+b[1]+' '+b[2],fill:'none',stroke:'#A8843C','stroke-width':1.2,'stroke-dasharray':'6 4'}));
});

const ABOVE={'积石':1,'华阴':1,'孟津':1,'大陆':1,'勃海':1,'龙门':0,'砥柱':0,'大邳':0,'九河':0};
DATA.forEach((d,i)=>{
  const r=(d.t==='河')?6:4.5;
  const c=el('circle',{cx:d.x,cy:d.y,r,fill:'#F7F4EE',stroke:'#8C2E23','stroke-width':1.2});
  c.setAttribute('data-i',i); c.style.cursor='pointer'; svg.appendChild(c);
  if(d.t==='渠'){
    svg.appendChild(el('line',{x1:d.x-8,y1:d.y,x2:d.x-14,y2:d.y,stroke:'#A8843C','stroke-width':.8}));
    const t=el('text',{x:d.x-16,y:d.y+4,'text-anchor':'end','font-size':10,fill:'#8C6A3F'},d.k);
    t.setAttribute('data-i',i); t.style.cursor='pointer'; svg.appendChild(t);
  }else{
    const up=ABOVE[d.k], ly=d.y+(up?-17:23);
    const t=el('text',{x:d.x,y:ly,'text-anchor':'middle','font-size':10.5,fill:'#1B1A17'},d.k);
    t.setAttribute('data-i',i); t.style.cursor='pointer'; svg.appendChild(t);
  }
});

svg.appendChild(el('text',{x:760-8,y:420,'text-anchor':'end','font-size':9,fill:'#7C6D5C'},'—— 河　── 渠'));
document.getElementById('map').appendChild(svg);
const panel=document.getElementById('panel');
function show(i){
  const d=DATA[i];
  panel.innerHTML='<b>'+d.k+'</b>　'+(d.t==='河'?'黄河干流':'支渠')+'<br><span style="color:#3B3630">《河渠书》：「'+d.say+'」</span>';
}
svg.addEventListener('click',e=>{
  const i=e.target.getAttribute && e.target.getAttribute('data-i');
  if(i!==null && i!==undefined) show(+i);
});
show(0);
"""

KOU_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="stage" style="width:100%;height:430px;border:1px solid #B9B1A3;background:linear-gradient(#F3EFE7,#E6DFD2)"></div>
<div class="row" style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:12.5px;color:#3B3630">
  <span>拖动旋转 · 滚轮缩放</span>
  <button id="btnA" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">正视</button>
  <button id="btnB" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">俯视</button>
  <span id="read" style="color:#8C2E23">点堤、埽、宫，各见其名</span>
</div>
</div>
"""

KOU_JS = r"""
const W=()=>stage.clientWidth,H=()=>430;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0xF3EFE7);
const camera=new THREE.PerspectiveCamera(38,W()/H(),0.1,500);
let renderer=null;
try{
  renderer=new THREE.WebGLRenderer({antialias:true,powerPreference:"low-power"});
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));
  renderer.setSize(W(),H()); stage.appendChild(renderer.domElement);
}catch(e){ renderer=null; }

if(!renderer){
  const ns='http://www.w3.org/2000/svg';
  const sv=document.createElementNS(ns,'svg');
  sv.setAttribute('viewBox','0 0 760 430'); sv.style.width='100%'; sv.style.height='430px';
  const el=(t,a,txt)=>{const n=document.createElementNS(ns,t);for(const k in a)n.setAttribute(k,a[k]);if(txt!==undefined)n.textContent=txt;return n;};
  sv.appendChild(el('path',{d:'M 70 360 L 180 360 L 205 250 L 545 250 L 570 360 L 690 360',fill:'none',stroke:'#8C6A3F','stroke-width':1.3}));
  sv.appendChild(el('path',{d:'M 205 250 L 545 250',fill:'none',stroke:'#1B1A17','stroke-width':1.8}));
  for(let i=0;i<5;i++){
    sv.appendChild(el('circle',{cx:262+i*38,cy:300,r:16,fill:'none',stroke:'#1B1A17','stroke-width':1.2}));
    sv.appendChild(el('line',{x1:262+i*38-10,y1:300,x2:262+i*38+10,y2:300,stroke:'#8C2E23','stroke-width':1}));
    sv.appendChild(el('line',{x1:262+i*38,y1:290,x2:262+i*38,y2:310,stroke:'#8C2E23','stroke-width':.8}));
  }
  sv.appendChild(el('rect',{x:366,y:284,width:64,height:16,fill:'none',stroke:'#1B1A17','stroke-width':1.2}));
  sv.appendChild(el('path',{d:'M 356 284 L 398 258 L 440 284 Z',fill:'none',stroke:'#1B1A17','stroke-width':1.2}));
  sv.appendChild(el('text',{x:448,y:274,'text-anchor':'start','font-size':10,fill:'#8C2E23'},'宣房宫'));
  sv.appendChild(el('rect',{x:250,y:286,width:16,height:9,fill:'#EFE9DE',stroke:'#8C2E23','stroke-width':1}));
  sv.appendChild(el('circle',{cx:276,cy:290,r:6,fill:'none',stroke:'#A8843C','stroke-width':1.2}));
  sv.appendChild(el('text',{x:196,y:242,'text-anchor':'end','font-size':9.5,fill:'#3B3630'},'沉白马玉璧'));
  sv.appendChild(el('text',{x:126,y:332,'text-anchor':'middle','font-size':10,fill:'#1B1A17'},'金堤'));
  sv.appendChild(el('text',{x:624,y:332,'text-anchor':'middle','font-size':10,fill:'#1B1A17'},'金堤'));
  sv.appendChild(el('text',{x:380,y:396,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'无 WebGL，退为正视白描：埽五捆，塞成而筑宣房宫'));
  stage.appendChild(sv);
  btnA.disabled=btnB.disabled=true; btnA.style.opacity=btnB.style.opacity=.4;
}

if(renderer){
  scene.add(new THREE.HemisphereLight(0xffffff,0xE8E2D6,1.0));
  const dl=new THREE.DirectionalLight(0xffffff,0.55); dl.position.set(4,9,8); scene.add(dl);
  const group=new THREE.Group(); scene.add(group);
  const add=(m,label)=>{m.userData.label=label;group.add(m);return m;};
  const earth=new THREE.MeshLambertMaterial({color:0x8C7A5E});
  const dike=new THREE.MeshLambertMaterial({color:0xB9A98A});
  const rod=new THREE.MeshLambertMaterial({color:0xA8843C});
  const jade=new THREE.MeshLambertMaterial({color:0xEFE9DE});
  const roof=new THREE.MeshLambertMaterial({color:0x6B4A2F});

  const ground=new THREE.Mesh(new THREE.BoxGeometry(14,0.2,6),earth); ground.position.y=-0.1; add(ground,'河滩');
  // 两岸金堤（梯形用两段 box 叠）
  [[-4.6,0],[4.6,0]].forEach(p=>{
    const b1=new THREE.Mesh(new THREE.BoxGeometry(3.2,0.8,3.0),dike); b1.position.set(p[0],0.4,p[1]); add(b1,'金堤');
    const b2=new THREE.Mesh(new THREE.BoxGeometry(2.4,0.7,2.4),dike); b2.position.set(p[0],1.15,p[1]); add(b2,'金堤（堤身）');
  });
  // 缺口（中央）与埽：横放圆柱五捆
  for(let i=0;i<5;i++){
    const m=new THREE.Mesh(new THREE.CylinderGeometry(0.34,0.34,1.1,12),rod);
    m.rotation.z=Math.PI/2; m.position.set(-2.0+i*0.98,0.42,0); add(m,'埽　竹落薪柴土石');
  }
  const m2=new THREE.Mesh(new THREE.CylinderGeometry(0.34,0.34,1.1,12),rod);
  m2.rotation.z=Math.PI/2; m2.position.set(-0.6,0.95,0.25); add(m2,'埽（第二层）');
  // 白马玉璧
  const horse=new THREE.Mesh(new THREE.BoxGeometry(0.55,0.35,0.22),jade); horse.position.set(-1.8,1.2,0.5); add(horse,'沉白马');
  const bi=new THREE.Mesh(new THREE.CylinderGeometry(0.28,0.28,0.06,20),jade); bi.position.set(-1.2,1.06,0.6); add(bi,'沉玉璧');
  // 宣房宫
  const hall=new THREE.Mesh(new THREE.BoxGeometry(1.4,0.55,1.1),dike); hall.position.set(0,1.55,0); add(hall,'宣房宫');
  const rf=new THREE.Mesh(new THREE.ConeGeometry(1.05,0.6,4),roof); rf.rotation.y=Math.PI/4; rf.position.set(0,2.1,0); add(rf,'宣房宫　筑于塞上');

  const controls=new THREE.OrbitControls(camera,renderer.domElement);
  controls.target.set(0,0.8,0); controls.enableDamping=true; controls.dampingFactor=.08;
  controls.minDistance=9; controls.maxDistance=28;
  camera.position.set(9,5,10); controls.update();

  const ray=new THREE.Raycaster(), ndc=new THREE.Vector2();
  renderer.domElement.addEventListener('pointerdown',e=>{
    const r=renderer.domElement.getBoundingClientRect();
    ndc.x=((e.clientX-r.left)/r.width)*2-1; ndc.y=-((e.clientY-r.top)/r.height)*2+1;
    ray.setFromCamera(ndc,camera);
    const hit=ray.intersectObjects(group.children,true)[0];
    if(hit){let o=hit.object;while(o&&!o.userData.label)o=o.parent;
      if(o&&o.userData.label){read.textContent=o.userData.label;read.style.color='#1B1A17';}}
  });
  btnA.onclick=()=>{camera.position.set(9,5,10);controls.target.set(0,0.8,0);controls.update();};
  btnB.onclick=()=>{camera.position.set(0,12,0.2);controls.target.set(0,0.5,0);controls.update();};
  function tick(){requestAnimationFrame(tick);controls.update();renderer.render(scene,camera);}
  tick();
  addEventListener('resize',()=>{camera.aspect=W()/H();camera.updateProjectionMatrix();renderer.setSize(W(),H());});
}
"""


def sh030_qianfa():
    three = open(os.path.join(VENDOR, "three.min.js"), encoding="utf-8").read()
    orbit = open(os.path.join(VENDOR, "OrbitControls.js"), encoding="utf-8").read()
    html = page("五铢钱", "书八　平准书　半两四铢　白金三品　赤侧当五　上林三官", QF_HTML, height=560,
                tip="汉钱四变：文帝四铢半两，武帝三铢、白金三品、五铢；五铢行世最久，周郭其下以防磨鋊")
    html = html.replace("</body></html>",
                        "<script>" + three + "</script><script>" + orbit + "</script><script>" + QF_JS + "</script></body></html>")
    return html


def sh030_pingzhun():
    return page("三路财源", "书八　平准书　盐铁官营　算缗告缗　均输平准", PZ_HTML,
                "const DATA=" + json.dumps([
                    {"k": "盐铁", "x": 170, "y": 110, "say": "敢私铸铁器煮盐者，釱左趾，没入其器物；使孔仅、东郭咸阳乘传举行天下盐铁。"},
                    {"k": "缗钱", "x": 170, "y": 310, "say": "率缗钱二千而一算；杨可告缗遍天下，中家以上大抵皆遇告。"},
                    {"k": "均输平准", "x": 170, "y": 210, "say": "置平准于京师，都受天下委输；贵即卖之，贱则买之。"},
                    {"k": "大农", "x": 400, "y": 160, "say": "大农以均输调盐铁助赋，故能赡之；山东漕益岁六百万石。"},
                    {"k": "水衡少府", "x": 400, "y": 280, "say": "及杨可告缗钱，上林财物众，乃令水衡主上林；上林既充满，益广。"},
                    {"k": "军费", "x": 640, "y": 105, "say": "捕斩首虏之士受赐黄金二十余万斤；汉军之士马死者十余万，兵甲之财转漕之费不与焉。"},
                    {"k": "赈灾", "x": 640, "y": 200, "say": "山东被水菑，民多饥乏，乃徙贫民于关以西及充朔方以南新秦中，七十余万口，衣食皆仰给县官。"},
                    {"k": "宫室巡幸", "x": 640, "y": 300, "say": "乃作柏梁台，高数十丈；宫室之修，由此日丽。"},
], ensure_ascii=False) + ";\n" + PZ_JS,
                height=500, tip="盐铁、缗钱、均输三路所入，皆以给军费、赈灾、宫室巡幸；财路既开，本末之辨亦在其中")


QF_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="stage" style="width:100%;height:400px;border:1px solid #B9B1A3;background:linear-gradient(#F3EFE7,#E6DFD2)"></div>
<div class="row" style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:12.5px;color:#3B3630">
  <span>拖动旋转 · 滚轮缩放</span>
  <button id="btnA" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">正视</button>
  <span id="read" style="color:#8C2E23">点钱面，见其制</span>
</div>
</div>
"""

QF_JS = r"""
const W=()=>stage.clientWidth,H=()=>400;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0xF3EFE7);
const camera=new THREE.PerspectiveCamera(36,W()/H(),0.1,500);
let renderer=null;
try{renderer=new THREE.WebGLRenderer({antialias:true,powerPreference:"low-power"});
renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.setSize(W(),H());stage.appendChild(renderer.domElement);}catch(e){renderer=null;}

if(!renderer){
  const ns='http://www.w3.org/2000/svg';
  const sv=document.createElementNS(ns,'svg'); sv.setAttribute('viewBox','0 0 760 400');
  sv.style.width='100%'; sv.style.height='400px';
  const el=(t,a,txt)=>{const n=document.createElementNS(ns,t);for(const k in a)n.setAttribute(k,a[k]);if(txt!==undefined)n.textContent=txt;return n;};
  const coin=(cx,cy,r,half,label,note)=>{
    sv.appendChild(el('circle',{cx,cy,r,fill:'none',stroke:'#1B1A17','stroke-width':1.6}));
    sv.appendChild(el('circle',{cx,cy,r:r-6,fill:'none',stroke:'#A8843C','stroke-width':.8}));
    sv.appendChild(el('rect',{x:cx-half,y:cy-half,width:half*2,height:half*2,fill:'#F3EFE7',stroke:'#1B1A17','stroke-width':1.2}));
    sv.appendChild(el('text',{x:cx-half-20,y:cy+6,'text-anchor':'middle','font-size':19,fill:'#1B1A17'},'五'));
    sv.appendChild(el('text',{x:cx+half+20,y:cy+6,'text-anchor':'middle','font-size':19,fill:'#1B1A17'},'銖'));
    sv.appendChild(el('text',{x:cx,y:cy+r+22,'text-anchor':'middle','font-size':11,fill:'#8C2E23'},label));
    sv.appendChild(el('text',{x:cx,y:cy+r+38,'text-anchor':'middle','font-size':9.5,fill:'#3B3630'},note));
  };
  coin(300,205,108,28,'五銖','上林三官　周郭其下');
  sv.appendChild(el('text',{x:560,y:210,'text-anchor':'middle','font-size':10.5,fill:'#8C2E23'},'无 WebGL'));
  sv.appendChild(el('text',{x:560,y:230,'text-anchor':'middle','font-size':10,fill:'#3B3630'},'退为正视白描'));
  sv.appendChild(el('text',{x:380,y:372,'text-anchor':'middle','font-size':10,fill:'#7C6D5C'},'自半两、三铢、赤侧，终定于五铢；方孔者，贯钱之绳所过'));
  stage.appendChild(sv); btnA.style.display='none'; read.textContent='正视白描：周郭、方孔、五銖';
}

if(renderer){
  scene.add(new THREE.HemisphereLight(0xffffff,0xE8E2D6,1.05));
  const dl=new THREE.DirectionalLight(0xffffff,0.6); dl.position.set(3,8,9); scene.add(dl);
  const bronze=new THREE.MeshStandardMaterial({color:0xA8843C,metalness:.55,roughness:.42});
  const shape=new THREE.Shape(); shape.absarc(0,0,1,0,Math.PI*2,false);
  const hole=new THREE.Path();
  hole.moveTo(-.2,-.2); hole.lineTo(.2,-.2); hole.lineTo(.2,.2); hole.lineTo(-.2,.2); hole.lineTo(-.2,-.2);
  shape.holes.push(hole);
  const geo=new THREE.ExtrudeGeometry(shape,{depth:.09,bevelEnabled:true,bevelThickness:.03,bevelSize:.03,bevelSegments:2,curveSegments:48});
  const coin=new THREE.Mesh(geo,bronze); coin.rotation.x=-Math.PI/2.15; coin.position.y=0.1; scene.add(coin);
  const rim=new THREE.Mesh(new THREE.TorusGeometry(1.0,.035,12,64),bronze);
  rim.rotation.x=Math.PI/2.15; rim.position.y=0.02; scene.add(rim);

  const controls=new THREE.OrbitControls(camera,renderer.domElement);
  controls.enableDamping=true; controls.dampingFactor=.08; controls.minDistance=2.2; controls.maxDistance=8;
  camera.position.set(0.6,2.6,3.4); controls.target.set(0,0,0); controls.update();
  btnA.onclick=()=>{camera.position.set(0.6,2.6,3.4);controls.target.set(0,0,0);controls.update();};
  renderer.domElement.addEventListener('pointerdown',()=>{read.textContent='五銖：周郭其下，令不可磨取鋊焉';read.style.color='#1B1A17';});
  function tick(){requestAnimationFrame(tick);controls.update();renderer.render(scene,camera);}
  tick();
  addEventListener('resize',()=>{camera.aspect=W()/H();camera.updateProjectionMatrix();renderer.setSize(W(),H());});
}
"""

PZ_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="map" style="height:410px"></div>
<div id="panel" style="font-size:13px;line-height:1.9;min-height:58px;border-top:1px solid #D8D1C3;padding-top:8px"></div>
</div>
"""

PZ_JS = r"""
const NS='http://www.w3.org/2000/svg';
const svg=document.createElementNS(NS,'svg');
svg.setAttribute('viewBox','0 0 760 410');svg.setAttribute('preserveAspectRatio','xMidYMid meet');
svg.style.width='100%';svg.style.height='410px';svg.style.display='block';
const el=(t,a,txt)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;};
const DEF=document.createElementNS(NS,'defs');
DEF.innerHTML='<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#8C2E23"/></marker>';
svg.appendChild(DEF);
const arrow=(x1,y1,x2,y2)=>{
  svg.appendChild(el('line',{x1,y1,x2,y2,stroke:'#8C2E23','stroke-width':1,'stroke-opacity':.65,'marker-end':'url(#ar)'}));
};
const box=(d,i,cls)=>{
  const g=el('rect',{x:d.x-62,y:d.y-17,width:124,height:34,rx:3,fill:'#F7F4EE',stroke:'#1B1A17','stroke-width':1.1});
  g.setAttribute('data-i',i); g.style.cursor='pointer'; svg.appendChild(g);
  const t=el('text',{x:d.x,y:d.y+5,'text-anchor':'middle','font-size':11,fill:'#1B1A17'},d.k);
  t.setAttribute('data-i',i); t.style.cursor='pointer'; svg.appendChild(t);
};
svg.appendChild(el('text',{x:170,y:38,'text-anchor':'middle','font-size':11,fill:'#8C2E23'},'三路所入'));
svg.appendChild(el('text',{x:400,y:38,'text-anchor':'middle','font-size':11,fill:'#8C2E23'},'所司'));
svg.appendChild(el('text',{x:640,y:38,'text-anchor':'middle','font-size':11,fill:'#8C2E23'},'三处所出'));

DATA.forEach((d,i)=>box(d,i));
// 入线
arrow(232,110,338,158); arrow(232,210,338,178); arrow(232,310,338,282);
// 出线
arrow(462,150,578,108); arrow(462,168,578,198); arrow(462,280,578,300);
svg.appendChild(el('text',{x:400,y:230,'text-anchor':'middle','font-size':9.5,fill:'#7C6D5C'},'「縣官大空」→「用益饒矣」'));
svg.appendChild(el('text',{x:60,y:392,'font-size':9.5,fill:'#7C6D5C'},'三条财路皆起于「縣官大空」，三处所出皆归「兵革數動」与「天子巡狩」。'));
document.getElementById('map').appendChild(svg);
const panel=document.getElementById('panel');
function show(i){
  const d=DATA[i];
  panel.innerHTML='<b>'+d.k+'</b><br><span style="color:#3B3630">《平准书》：「'+d.say+'」</span>';
}
svg.addEventListener('click',e=>{
  const i=e.target.getAttribute && e.target.getAttribute('data-i');
  if(i!==null && i!==undefined) show(+i);
});
show(0);
"""


def sh031_jian():
    three = open(os.path.join(VENDOR, "three.min.js"), encoding="utf-8").read()
    orbit = open(os.path.join(VENDOR, "OrbitControls.js"), encoding="utf-8").read()
    html = page("季札之剑", "世家一　吴太伯世家　徐君好剑　系之冢树　延陵季子", JIAN_HTML, height=560,
                tip="季札过徐，徐君好其剑而未言；还而徐君已死，乃解剑系于冢树——一诺不因生死而废")
    html = html.replace("</body></html>",
                        "<script>" + three + "</script><script>" + orbit + "</script><script>" + JIAN_JS + "</script></body></html>")
    return html


def sh031_shixi():
    return page("吴君世系", "世家一　吴太伯世家　太伯让国　寿梦四子　季札三让　夫差亡吴", SX_HTML,
                "const DATA=" + json.dumps([
                    {"k": "太王", "x": 380, "y": 78, "say": "太伯、仲雍皆周太王之子，而王季历之兄也。太王欲立季历以及昌。"},
                    {"k": "太伯", "x": 288, "y": 148, "say": "太伯、仲雍二人乃奔荆蛮，文身断发，示不可用，以避季历。太伯之奔荆蛮，自号句吴。"},
                    {"k": "仲雍", "x": 380, "y": 148, "say": "太伯卒，无子，弟仲雍立，是为吴仲雍。"},
                    {"k": "虞仲", "x": 288, "y": 208, "say": "周武王克殷，求太伯、仲雍之后，得周章；又封周章弟虞仲于周之北故夏虚，是为虞仲。"},
                    {"k": "周章", "x": 380, "y": 208, "say": "周章已君吴，因而封之。自太伯作吴，五世而武王克殷，封其后为二：其一虞，在中国；其一吴，在夷蛮。"},
                    {"k": "寿梦", "x": 380, "y": 285, "say": "王寿梦二年，楚之亡大夫申公巫臣……自晋使吴，教吴用兵乘车，吴于是始通于中国。"},
                    {"k": "诸樊", "x": 288, "y": 352, "say": "王诸樊元年，诸樊已除丧，让位季札。季札谢……" },
                    {"k": "余祭", "x": 380, "y": 352, "say": "十三年，王诸樊卒。有命授弟余祭，欲传以次，必致国于季札而止。"},
                    {"k": "余眛", "x": 472, "y": 352, "say": "十七年，王余祭卒，弟余眛立。"},
                    {"k": "季札", "x": 564, "y": 352, "say": "季札贤，而寿梦欲立之，季札让不可；余眛卒，欲授弟季札，季札让，逃去。"},
                    {"k": "僚", "x": 472, "y": 424, "say": "吴人曰：先王有命，兄卒弟代立，必致季子；季子今逃位，则王余眛后立。今卒，其子当代。乃立王余眛之子僚为王。"},
                    {"k": "光", "x": 380, "y": 424, "say": "公子光者，王诸樊之子也。常以为吾父兄弟四人，当传至季子；季子即不受国，光父先立。"},
                    {"k": "夫差", "x": 380, "y": 496, "say": "王夫差元年……二年，吴王悉精兵以伐越，败之夫椒。二十三年，越败吴，吴王自杀。"},
                ], ensure_ascii=False) + ";\n" + SX_JS,
                height=600, tip="自太王至夫差；实线为传位，虚线为让国；点一君，见本篇原文")


JIAN_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="stage" style="width:100%;height:400px;border:1px solid #B9B1A3;background:linear-gradient(#F3EFE7,#E6DFD2)"></div>
<div class="row" style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:12.5px;color:#3B3630">
  <span>拖动旋转 · 滚轮缩放</span>
  <button id="btnA" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">正视</button>
  <span id="read" style="color:#8C2E23">点剑身、格、首，各见其名</span>
</div>
</div>
"""

JIAN_JS = r"""
const W=()=>stage.clientWidth,H=()=>400;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0xF3EFE7);
const camera=new THREE.PerspectiveCamera(36,W()/H(),0.1,500);
let renderer=null;
try{renderer=new THREE.WebGLRenderer({antialias:true,powerPreference:"low-power"});
renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.setSize(W(),H());stage.appendChild(renderer.domElement);}catch(e){renderer=null;}

if(!renderer){
  const ns='http://www.w3.org/2000/svg';
  const sv=document.createElementNS(ns,'svg'); sv.setAttribute('viewBox','0 0 760 400');
  sv.style.width='100%'; sv.style.height='400px';
  const el=(t,a,txt)=>{const n=document.createElementNS(ns,t);for(const k in a)n.setAttribute(k,a[k]);if(txt!==undefined)n.textContent=txt;return n;};
  // 剑：首—茎—格—身—锋，横置于案
  sv.appendChild(el('line',{x1:96,y1:272,x2:676,y2:272,stroke:'#C9BFAE','stroke-width':1}));
  // 身（微收，端有锋）
  sv.appendChild(el('path',{d:'M 206 247 L 560 246 L 624 252 L 560 258 L 206 257 Z',fill:'none',stroke:'#1B1A17','stroke-width':1.3}));
  // 格（竖阑）
  sv.appendChild(el('rect',{x:192,y:230,width:10,height:44,fill:'none',stroke:'#1B1A17','stroke-width':1.2}));
  // 茎
  sv.appendChild(el('rect',{x:126,y:244,width:66,height:16,fill:'none',stroke:'#1B1A17','stroke-width':1.2}));
  // 首
  sv.appendChild(el('circle',{cx:114,cy:252,r:11,fill:'none',stroke:'#1B1A17','stroke-width':1.2}));
  sv.appendChild(el('text',{x:114,y:296,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'剑首'));
  sv.appendChild(el('text',{x:158,y:228,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'茎'));
  sv.appendChild(el('text',{x:197,y:218,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'格'));
  sv.appendChild(el('text',{x:400,y:296,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'剑身'));
  sv.appendChild(el('text',{x:640,y:296,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'锋'));
  sv.appendChild(el('text',{x:380,y:180,'text-anchor':'middle','font-size':10.5,fill:'#3B3630'},'「解其宝剑，系之徐君冢树而去」'));
  sv.appendChild(el('text',{x:380,y:360,'text-anchor':'middle','font-size':10,fill:'#7C6D5C'},'无 WebGL，退为侧视白描'));
  stage.appendChild(sv); btnA.style.display='none'; read.textContent='白描：首、茎、格、身、锋';
}

if(renderer){
  scene.add(new THREE.HemisphereLight(0xffffff,0xE8E2D6,1.05));
  const dl=new THREE.DirectionalLight(0xffffff,0.6); dl.position.set(2,8,9); scene.add(dl);
  const bronze=new THREE.MeshStandardMaterial({color:0xA8843C,metalness:.6,roughness:.38});
  const group=new THREE.Group(); scene.add(group);
  const add=(m,l)=>{m.userData.label=l;group.add(m);return m;};

  // 剑身：横置于 X 轴，断面薄
  const blade=new THREE.Mesh(new THREE.BoxGeometry(4.2,0.16,0.5),bronze); blade.position.set(0.7,0,0); add(blade,'剑身');
  const tip=new THREE.Mesh(new THREE.ConeGeometry(0.35,0.9,4),bronze);
  tip.rotation.z=-Math.PI/2; tip.rotation.x=Math.PI/4; tip.position.set(3.2,0,0); add(tip,'锋');
  const ge=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.22,1.05),bronze); ge.position.set(-1.55,0,0); add(ge,'格');
  const jing=new THREE.Mesh(new THREE.BoxGeometry(0.9,0.18,0.3),bronze); jing.position.set(-2.1,0,0); add(jing,'茎');
  const shou=new THREE.Mesh(new THREE.CylinderGeometry(0.26,0.26,0.14,24),bronze);
  shou.rotation.z=Math.PI/2; shou.position.set(-2.62,0,0); add(shou,'剑首');
  // 案（承剑之木）
  const table=new THREE.Mesh(new THREE.BoxGeometry(9,0.12,1.6),new THREE.MeshLambertMaterial({color:0x8C6A3F}));
  table.position.set(0.4,-0.35,0); add(table,'承剑之案');

  const controls=new THREE.OrbitControls(camera,renderer.domElement);
  controls.enableDamping=true; controls.dampingFactor=.08; controls.minDistance=4; controls.maxDistance=16;
  camera.position.set(5,4.2,6.5); controls.target.set(0.4,0,0); controls.update();
  btnA.onclick=()=>{camera.position.set(5,4.2,6.5);controls.target.set(0.4,0,0);controls.update();};

  const ray=new THREE.Raycaster(), ndc=new THREE.Vector2();
  renderer.domElement.addEventListener('pointerdown',e=>{
    const r=renderer.domElement.getBoundingClientRect();
    ndc.x=((e.clientX-r.left)/r.width)*2-1; ndc.y=-((e.clientY-r.top)/r.height)*2+1;
    ray.setFromCamera(ndc,camera);
    const hit=ray.intersectObjects(group.children,true)[0];
    if(hit){let o=hit.object;while(o&&!o.userData.label)o=o.parent;
      if(o&&o.userData.label){read.textContent=o.userData.label;read.style.color='#1B1A17';}}
  });
  function tick(){requestAnimationFrame(tick);controls.update();renderer.render(scene,camera);}
  tick();
  addEventListener('resize',()=>{camera.aspect=W()/H();camera.updateProjectionMatrix();renderer.setSize(W(),H());});
}
"""

SX_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="map" style="height:520px"></div>
<div id="panel" style="font-size:13px;line-height:1.9;min-height:58px;border-top:1px solid #D8D1C3;padding-top:8px"></div>
</div>
"""

SX_JS = r"""
const NS='http://www.w3.org/2000/svg';
const svg=document.createElementNS(NS,'svg');
svg.setAttribute('viewBox','0 0 760 520');svg.setAttribute('preserveAspectRatio','xMidYMid meet');
svg.style.width='100%';svg.style.height='520px';svg.style.display='block';
const el=(t,a,txt)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;};
const DEF=document.createElementNS(NS,'defs');
DEF.innerHTML='<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#1B1A17"/></marker><marker id="ay" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#A8843C"/></marker>';
svg.appendChild(DEF);
const ln=(x1,y1,x2,y2,dash,left)=>{
  svg.appendChild(el('line',{x1,y1,x2,y2,stroke:dash?'#A8843C':'#1B1A17','stroke-width':dash?1.1:1.2,
    'stroke-dasharray':dash?'5 4':null,'marker-end':left?'url(#ay)':'url(#ar)'}));
};

ln(380,100,380,134,false);
svg.appendChild(el('text',{x:392,y:116,'font-size':9.5,fill:'#7C6D5C'},'传位'));
ln(324,150,346,150,true,false);
svg.appendChild(el('text',{x:304,y:150,'text-anchor':'end','font-size':9.5,fill:'#8C2E23'},'让'));
ln(380,164,380,198,false);
ln(348,214,316,214,true,true);
svg.appendChild(el('text',{x:308,y:204,'text-anchor':'end','font-size':9,fill:'#8C6A3F'},'别封'));
svg.appendChild(el('path',{d:'M 380 228 L 380 262',fill:'none',stroke:'#1B1A17','stroke-width':1,'stroke-dasharray':'3 4','marker-end':'url(#ar)'}));
svg.appendChild(el('text',{x:394,y:250,'font-size':9.5,fill:'#7C6D5C'},'十二世　句卑、去齐以下略'));
ln(380,306,380,330,false);
ln(290,330,560,330,false);
svg.appendChild(el('text',{x:380,y:320,'text-anchor':'middle','font-size':9,fill:'#7C6D5C'},'寿梦四子　兄终弟及，欲传以次'));
[290,380,470,560].forEach(x=>{ln(x,330,x,340,false);});
ln(290,370,340,410,false);
svg.appendChild(el('text',{x:300,y:404,'font-size':8.6,fill:'#7C6D5C'},'诸樊之子'));
ln(470,370,470,410,false);
svg.appendChild(el('text',{x:482,y:396,'font-size':8.6,fill:'#7C6D5C'},'余眛之子'));
ln(560,370,502,412,true,false);
svg.appendChild(el('text',{x:568,y:404,'font-size':9,fill:'#8C2E23'},'让'));
ln(350,438,350,478,false);

DATA.forEach((d,i)=>{
  const w=(d.k.length>2)?80:62;
  const g=el('rect',{x:d.x-w/2,y:d.y-14,width:w,height:28,rx:2,fill:'#F7F4EE',stroke:'#1B1A17','stroke-width':1.1});
  g.setAttribute('data-i',i); g.style.cursor='pointer'; svg.appendChild(g);
  const t=el('text',{x:d.x,y:d.y+4,'text-anchor':'middle','font-size':11,fill:'#1B1A17'},d.k);
  t.setAttribute('data-i',i); t.style.cursor='pointer'; svg.appendChild(t);
});

svg.appendChild(el('text',{x:80,y:518,'font-size':9.5,fill:'#7C6D5C'},'实线传位　虚线让国·别封　点一君见原文'));
document.getElementById('map').appendChild(svg);
const panel=document.getElementById('panel');
function show(i){const d=DATA[i];panel.innerHTML='<b>'+d.k+'</b><br><span style="color:#3B3630">《吴太伯世家》：「'+d.say+'」</span>';}
svg.addEventListener('click',e=>{const i=e.target.getAttribute && e.target.getAttribute('data-i');if(i!==null&&i!==undefined)show(+i);});
show(1);
"""


def sh032_daobi():
    three = open(os.path.join(VENDOR, "three.min.js"), encoding="utf-8").read()
    orbit = open(os.path.join(VENDOR, "OrbitControls.js"), encoding="utf-8").read()
    html = page("齐刀币", "世家二　齐太公世家　通商工之业　便鱼盐之利　齐法化", DB_HTML, height=560,
                tip="齐刀币：首、身、柄、环四事，铭「齐法化」；太公至国，通商工、便鱼盐，齐以富彊")
    html = html.replace("</body></html>",
                        "<script>" + three + "</script><script>" + orbit + "</script><script>" + DB_JS + "</script></body></html>")
    return html


def sh032_tianshi():
    return page("政归田氏", "世家二　齐太公世家　陈完奔齐　田乞专权　田常弑简公　田和列诸侯", TS_HTML,
                "const DATA=" + json.dumps([
                    {"k": "陈完奔齐", "x": 120, "y": 300, "lane": "tian", "say": "十四年，陈厉公子完，号敬仲，来奔齐……田成子常之祖也。"},
                    {"k": "晏婴预言", "x": 262, "y": 300, "lane": "tian", "say": "景公使晏婴之晋，与叔向私语曰：齐政卒归田氏。田氏虽无大德，以公权私，有德于民，民爱之。"},
                    {"k": "田乞", "x": 386, "y": 300, "lane": "tian", "say": "田乞欲为乱，树党于逆臣，说景公曰：范、中行数有德于齐，不可不救。及使乞救而输之粟。"},
                    {"k": "田常弑简公", "x": 508, "y": 300, "lane": "tian", "say": "甲午，田常弑简公于俆州。田常乃立简公弟骜，是为平公。平公即位，田常相之，专齐之政。"},
                    {"k": "田和列诸侯", "x": 646, "y": 300, "lane": "tian", "say": "十九年，田常曾孙田和始为诸侯，迁康公海滨。二十六年，康公卒，吕氏遂绝其祀。"},
                    {"k": "太公封齐", "x": 100, "y": 150, "lane": "jiang", "say": "封师尚父于齐营丘……太公至国，修政，因其俗，简其礼，通商工之业，便鱼盐之利。"},
                    {"k": "桓公称伯", "x": 250, "y": 150, "lane": "jiang", "say": "三十五年夏，会诸侯于葵丘。周襄王使宰孔赐桓公文武胙……桓公之盛，修善政，以为诸侯会盟，称伯。"},
                    {"k": "五公子争立", "x": 372, "y": 150, "lane": "jiang", "say": "桓公病，五公子各树党争立。及桓公卒，遂相攻，以故宫中空，莫敢棺。"},
                    {"k": "崔庆之乱", "x": 486, "y": 150, "lane": "jiang", "say": "崔杼立庄公异母弟杵臼，是为景公……二相恐乱起，乃与国人盟曰：不与崔庆者死。"},
                    {"k": "康公绝祀", "x": 646, "y": 150, "lane": "jiang", "say": "二十六年，康公卒，吕氏遂绝其祀。田氏卒有齐国，为齐威王，彊于天下。"},
                ], ensure_ascii=False) + ";\n" + TS_JS,
                height=470, tip="上为姜齐，下为田氏；一线自太公至康公，一线自陈完至田和；点一节点，见本篇原文")


DB_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="stage" style="width:100%;height:400px;border:1px solid #B9B1A3;background:linear-gradient(#F3EFE7,#E6DFD2)"></div>
<div class="row" style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:12.5px;color:#3B3630">
  <span>拖动旋转 · 滚轮缩放</span>
  <button id="btnA" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">正视</button>
  <span id="read" style="color:#8C2E23">点首、身、柄、环，各见其名</span>
</div>
</div>
"""

DB_JS = r"""
const W=()=>stage.clientWidth,H=()=>400;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0xF3EFE7);
const camera=new THREE.PerspectiveCamera(34,W()/H(),0.1,500);
let renderer=null;
try{renderer=new THREE.WebGLRenderer({antialias:true,powerPreference:"low-power"});
renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.setSize(W(),H());stage.appendChild(renderer.domElement);}catch(e){renderer=null;}

if(!renderer){
  const ns='http://www.w3.org/2000/svg';
  const sv=document.createElementNS(ns,'svg'); sv.setAttribute('viewBox','0 0 760 400');
  sv.style.width='100%'; sv.style.height='400px';
  const el=(t,a,txt)=>{const n=document.createElementNS(ns,t);for(const k in a)n.setAttribute(k,a[k]);if(txt!==undefined)n.textContent=txt;return n;};
  sv.appendChild(el('path',{d:'M 148 244 L 166 206 L 190 202 L 520 202 L 542 210 L 640 210 L 640 246 L 542 246 L 520 254 L 190 254 L 166 250 Z',fill:'none',stroke:'#1B1A17','stroke-width':1.3}));
  sv.appendChild(el('circle',{cx:654,cy:228,r:14,fill:'none',stroke:'#1B1A17','stroke-width':1.2}));
  sv.appendChild(el('text',{x:366,y:234,'text-anchor':'middle','font-size':13,fill:'#8C6A3F','letter-spacing':4},'齊法化'));
  sv.appendChild(el('text',{x:150,y:290,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'首'));
  sv.appendChild(el('text',{x:372,y:290,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'身'));
  sv.appendChild(el('text',{x:590,y:290,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'柄'));
  sv.appendChild(el('text',{x:654,y:290,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'环'));
  sv.appendChild(el('text',{x:380,y:120,'text-anchor':'middle','font-size':10.5,fill:'#3B3630'},'「太公至國，通商工之業，便魚鹽之利」'));
  sv.appendChild(el('text',{x:380,y:350,'text-anchor':'middle','font-size':10,fill:'#7C6D5C'},'无 WebGL，退为侧视白描'));
  stage.appendChild(sv); btnA.style.display='none'; read.textContent='白描：首、身、柄、环，铭曰齐法化';
}

if(renderer){
  scene.add(new THREE.HemisphereLight(0xffffff,0xE8E2D6,1.05));
  const dl=new THREE.DirectionalLight(0xffffff,0.6); dl.position.set(3,8,9); scene.add(dl);
  const bronze=new THREE.MeshStandardMaterial({color:0xA8843C,metalness:.55,roughness:.4});

  const s=new THREE.Shape();
  s.moveTo(-1.85,0.30); s.lineTo(-1.6,0.28); s.lineTo(-1.52,0.22);
  s.lineTo(0.9,0.22); s.lineTo(1.05,0.16); s.lineTo(1.55,0.16);
  s.lineTo(1.55,-0.16); s.lineTo(1.05,-0.16); s.lineTo(0.9,-0.22);
  s.lineTo(-1.52,-0.22); s.lineTo(-1.62,-0.28); s.lineTo(-1.85,-0.30);
  s.closePath();
  const hole=new THREE.Path(); hole.absarc(1.66,0,0.15,0,Math.PI*2,true); s.holes.push(hole);

  const geo=new THREE.ExtrudeGeometry(s,{depth:0.07,bevelEnabled:true,bevelThickness:0.02,bevelSize:0.02,bevelSegments:2,curveSegments:24});
  const coin=new THREE.Mesh(geo,bronze); coin.rotation.x=-Math.PI/2.4; coin.position.set(0,0.15,0);
  scene.add(coin);

  const controls=new THREE.OrbitControls(camera,renderer.domElement);
  controls.enableDamping=true; controls.dampingFactor=.08; controls.minDistance=3; controls.maxDistance=12;
  camera.position.set(1.2,3.6,4.6); controls.target.set(0,0.15,0); controls.update();
  btnA.onclick=()=>{camera.position.set(1.2,3.6,4.6);controls.target.set(0,0.15,0);controls.update();};
  renderer.domElement.addEventListener('pointerdown',()=>{read.textContent='刀币：首、身、柄、环；铭「齊法化」';read.style.color='#1B1A17';});
  function tick(){requestAnimationFrame(tick);controls.update();renderer.render(scene,camera);}
  tick();
  addEventListener('resize',()=>{camera.aspect=W()/H();camera.updateProjectionMatrix();renderer.setSize(W(),H());});
}
"""

TS_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="map" style="height:470px"></div>
<div id="panel" style="font-size:13px;line-height:1.9;min-height:58px;border-top:1px solid #D8D1C3;padding-top:8px"></div>
</div>
"""

TS_JS = r"""
const NS='http://www.w3.org/2000/svg';
const svg=document.createElementNS(NS,'svg');
svg.setAttribute('viewBox','0 0 760 430');svg.setAttribute('preserveAspectRatio','xMidYMid meet');
svg.style.width='100%';svg.style.height='430px';svg.style.display='block';
const el=(t,a,txt)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;};
const Y={jiang:92,tian:250}, LY=70;

svg.appendChild(el('text',{x:84,y:40,'font-size':10.5,fill:'#1B1A17'},'姜齊　太公—桓公—景公—簡公—康公'));
svg.appendChild(el('line',{x1:80,y1:Y.jiang,x2:700,y2:Y.jiang,stroke:'#1B1A17','stroke-width':1.2}));
svg.appendChild(el('line',{x1:80,y1:Y.tian,x2:700,y2:Y.tian,stroke:'#8C2E23','stroke-width':1.2}));
svg.appendChild(el('text',{x:84,y:208,'font-size':10.5,fill:'#8C2E23'},'田氏　陳完—田乞—田常—田和'));

DATA.forEach((d,i)=>{
  const base=Y[d.lane], col=(d.lane==='tian')?'#8C2E23':'#1B1A17';
  svg.appendChild(el('line',{x1:d.x,y1:base,x2:d.x,y2:base-14,stroke:col,'stroke-width':1,'stroke-opacity':.7}));
  const c=el('circle',{cx:d.x,cy:base,r:5,fill:col,'fill-opacity':.85});
  c.setAttribute('data-i',i); c.style.cursor='pointer'; svg.appendChild(c);
  const t=el('text',{x:d.x,y:LY+(d.lane==='tian'?180:0),'text-anchor':'middle','font-size':10,fill:col},d.k);
  t.setAttribute('data-i',i); t.style.cursor='pointer'; svg.appendChild(t);
});

svg.appendChild(el('text',{x:100,y:274,'font-size':9.5,fill:'#7C6D5C'},'前11世纪封齐'));
svg.appendChild(el('text',{x:648,y:274,'text-anchor':'middle','font-size':9.5,fill:'#7C6D5C'},'前379吕氏绝祀'));
svg.appendChild(el('text',{x:380,y:322,'text-anchor':'middle','font-size':10,fill:'#3B3630'},'「齊政卒歸田氏」——自陳完奔齊至田和列諸侯，凡二百餘年'));
svg.appendChild(el('text',{x:80,y:410,'font-size':9.5,fill:'#7C6D5C'},'上为姜齐世系节点，下为田氏崛起节点；点任一节点，见《齐太公世家》本文。'));
document.getElementById('map').appendChild(svg);
const panel=document.getElementById('panel');
function show(i){const d=DATA[i];panel.innerHTML='<b>'+d.k+'</b>　'+(d.lane==='tian'?'田氏':'姜齐')+'<br><span style="color:#3B3630">《齐太公世家》：「'+d.say+'」</span>';}
svg.addEventListener('click',e=>{const i=e.target.getAttribute && e.target.getAttribute('data-i');if(i!==null&&i!==undefined)show(+i);});
show(5);
"""


def sh033_jinteng():
    three = open(os.path.join(VENDOR, "three.min.js"), encoding="utf-8").read()
    orbit = open(os.path.join(VENDOR, "OrbitControls.js"), encoding="utf-8").read()
    html = page("金縢之匮", "世家三　鲁周公世家　以旦代某之身　纳其策于金縢之匮", JT_HTML, height=520,
                tip="金縢之匮：匮、册、縢、缄四事；周公祝于三王，愿以身代武王，缄书藏匮，成王后开乃泣")
    html = html.replace("</body></html>",
                        "<script>" + three + "</script><script>" + orbit + "</script><script>" + JT_JS + "</script></body></html>")
    return html


def sh033_lishen():
    return page("礼之沉", "世家三　鲁周公世家　公室—三桓—陪臣—外兵　四阶下沉", LS_HTML,
                "const DATA=" + json.dumps([
                    {"k": "公室", "say": "隐公摄位，公子挥弑之；桓公死于齐；庄公卒而庆父连弑般与湣公——君位已不能自保。"},
                    {"k": "三桓", "say": "襄公十一年，三桓氏分为三军。季氏与郈氏斗鸡，季平子怒而攻之，昭公出奔，死于乾侯。"},
                    {"k": "陪臣", "say": "定公五年，季平子卒，阳虎私怒，囚季桓子，与盟，乃舍之。鲁国之政，遂在陪臣。"},
                    {"k": "外兵", "say": "齐伐鲁取郓、取三邑；吴王夫差伐齐至缯，征百牢于鲁；越灭吴，鲁亦随之。礼之国，终屈于兵。"},
                ], ensure_ascii=False) + ";\n" + LS_JS,
                height=500, tip="公室、三桓、陪臣、外兵四阶；阶愈下而愈窄，礼之秩序一层少一层；点一阶见本文")


JT_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="stage" style="width:100%;height:400px;border:1px solid #B9B1A3;background:linear-gradient(#F3EFE7,#E6DFD2)"></div>
<div class="row" style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:12.5px;color:#3B3630">
  <span>拖动旋转 · 滚轮缩放</span>
  <button id="btnA" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">正视</button>
  <span id="read" style="color:#8C2E23">点匮、册、縢、缄，各见其名</span>
</div>
</div>
"""

JT_JS = r"""
const W=()=>stage.clientWidth,H=()=>400;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0xF3EFE7);
const camera=new THREE.PerspectiveCamera(34,W()/H(),0.1,500);
let renderer=null;
try{renderer=new THREE.WebGLRenderer({antialias:true,powerPreference:"low-power"});
renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.setSize(W(),H());stage.appendChild(renderer.domElement);}catch(e){renderer=null;}

if(!renderer){
  const ns='http://www.w3.org/2000/svg';
  const sv=document.createElementNS(ns,'svg'); sv.setAttribute('viewBox','0 0 760 400');
  sv.style.width='100%'; sv.style.height='400px';
  const el=(t,a,txt)=>{const n=document.createElementNS(ns,t);for(const k in a)n.setAttribute(k,a[k]);if(txt!==undefined)n.textContent=txt;return n;};
  sv.appendChild(el('rect',{x:190,y:150,width:380,height:104,fill:'none',stroke:'#1B1A17','stroke-width':1.4}));
  sv.appendChild(el('line',{x1:190,y1:172,x2:570,y2:172,stroke:'#1B1A17','stroke-width':1}));
  [330,380,430].forEach(x=>sv.appendChild(el('line',{x1:x,y1:178,x2:x,y2:248,stroke:'#7C6D5C','stroke-width':.9,'stroke-dasharray':'3 4'})));
  [272,488].forEach(x=>sv.appendChild(el('line',{x1:x,y1:150,x2:x,y2:254,stroke:'#8C6A3F','stroke-width':3.2})));
  sv.appendChild(el('rect',{x:352,y:190,width:56,height:44,fill:'#F3EFE7',stroke:'#8C2E23','stroke-width':1.2}));
  sv.appendChild(el('text',{x:380,y:219,'text-anchor':'middle','font-size':9,fill:'#8C2E23'},'缄'));
  sv.appendChild(el('text',{x:380,y:132,'text-anchor':'middle','font-size':15,fill:'#1B1A17','letter-spacing':6},'金縢'));
  sv.appendChild(el('text',{x:202,y:278,'font-size':10,fill:'#8C2E23'},'匮'));
  sv.appendChild(el('text',{x:272,y:278,'text-anchor':'middle','font-size':10,fill:'#8C6A3F'},'縢'));
  sv.appendChild(el('text',{x:380,y:278,'text-anchor':'middle','font-size':10,fill:'#8C2E23'},'缄'));
  sv.appendChild(el('text',{x:488,y:278,'text-anchor':'middle','font-size':10,fill:'#8C6A3F'},'縢'));
  sv.appendChild(el('text',{x:560,y:278,'text-anchor':'end','font-size':10,fill:'#3B3630'},'册'));
  sv.appendChild(el('text',{x:380,y:322,'text-anchor':'middle','font-size':10.5,fill:'#3B3630'},'「以旦代某之身……纳其策于金縢之匮」'));
  sv.appendChild(el('text',{x:380,y:356,'text-anchor':'middle','font-size':9.5,fill:'#7C6D5C'},'无 WebGL，退为侧视白描'));
  stage.appendChild(sv); btnA.style.display='none'; read.textContent='白描：匮、册、縢、缄';
}

if(renderer){
  scene.add(new THREE.HemisphereLight(0xffffff,0xE8E2D6,1.05));
  const dl=new THREE.DirectionalLight(0xffffff,0.55); dl.position.set(4,9,8); scene.add(dl);
  const wood=new THREE.MeshStandardMaterial({color:0x8A6A44,metalness:.15,roughness:.7});
  const gold=new THREE.MeshStandardMaterial({color:0xB08C3A,metalness:.72,roughness:.32});
  const g=new THREE.Group();
  const body=new THREE.Mesh(new THREE.BoxGeometry(3.2,1.0,1.9),wood); body.position.y=0.5; g.add(body);
  const lid=new THREE.Mesh(new THREE.BoxGeometry(3.32,0.18,2.0),wood); lid.position.y=1.09; g.add(lid);
  [-0.85,0.85].forEach(x=>{
    const band=new THREE.Mesh(new THREE.BoxGeometry(0.12,1.34,2.06),gold); band.position.set(x,0.6,0); g.add(band);
    const band2=new THREE.Mesh(new THREE.BoxGeometry(0.12,0.16,2.12),gold); band2.position.set(x,1.12,0); g.add(band2);
  });
  const seal=new THREE.Mesh(new THREE.CylinderGeometry(0.20,0.20,0.10,28),gold);
  seal.rotation.x=Math.PI/2; seal.position.set(0,0.62,1.00); g.add(seal);
  const sealIn=new THREE.Mesh(new THREE.BoxGeometry(0.44,0.44,0.06),gold); sealIn.position.set(0,0.62,0.99); g.add(sealIn);
  g.position.y=-0.55; scene.add(g);
  const base=new THREE.Mesh(new THREE.BoxGeometry(4.6,0.14,3.0),new THREE.MeshStandardMaterial({color:0xD8CEBD,roughness:.9}));
  base.position.y=-0.62; scene.add(base);

  const controls=new THREE.OrbitControls(camera,renderer.domElement);
  controls.enableDamping=true; controls.dampingFactor=.08; controls.minDistance=3.5; controls.maxDistance=13;
  camera.position.set(2.6,3.2,5.0); controls.target.set(0,-0.1,0); controls.update();
  btnA.onclick=()=>{camera.position.set(2.6,3.2,5.0);controls.target.set(0,-0.1,0);controls.update();};
  renderer.domElement.addEventListener('pointerdown',()=>{read.textContent='匮藏册，縢束匮，缄封之：史官所守，人不欲知';read.style.color='#1B1A17';});
  function tick(){requestAnimationFrame(tick);controls.update();renderer.render(scene,camera);}
  tick();
  addEventListener('resize',()=>{camera.aspect=W()/H();camera.updateProjectionMatrix();renderer.setSize(W(),H());});
}
"""

LS_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<div id="map" style="height:460px"></div>
<div id="panel" style="font-size:13px;line-height:1.9;min-height:58px;border-top:1px solid #D8D1C3;padding-top:8px"></div>
</div>
"""

LS_JS = r"""
const NS='http://www.w3.org/2000/svg';
const svg=document.createElementNS(NS,'svg');
svg.setAttribute('viewBox','0 0 760 460');svg.setAttribute('preserveAspectRatio','xMidYMid meet');
svg.style.width='100%';svg.style.height='460px';svg.style.display='block';
const el=(t,a,txt)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!==undefined)e.textContent=txt;return e;};
const COLS=['#2A2721','#4A4238','#6E3A2E','#8C2E23'];
const ROWS=[{x:100,right:656,y:64,k:'公室',sub:'隐·桓·庄·闵·僖·文'},
{ x:100,right:566,y:158,k:'三桓',sub:'季孙·孟孙·叔孙'},
{ x:100,right:468,y:252,k:'陪臣',sub:'阳虎'},
{ x:100,right:362,y:346,k:'外兵',sub:'齐·吴·越'}];

svg.appendChild(el('text',{x:80,y:34,'font-size':10.5,fill:'#7C6D5C'},'鲁之权力，四阶下沉；阶愈下，所余愈窄'));
ROWS.forEach((r,i)=>{
  const h=74, d=(r.right-r.x);
  const g=el('g',{}); g.setAttribute('data-i',i); g.style.cursor='pointer';
  g.appendChild(el('rect',{x:r.x,y:r.y,width:d,height:h,fill:COLS[i],'fill-opacity':.06,stroke:COLS[i],'stroke-width':1.2}));
  g.appendChild(el('rect',{x:r.x,y:r.y,width:d,height:4,fill:COLS[i]}));
  g.appendChild(el('text',{x:r.x+16,y:r.y+34,'font-size':15,fill:COLS[i],'letter-spacing':3},r.k));
  g.appendChild(el('text',{x:r.x+16,y:r.y+56,'font-size':10.5,fill:'#3B3630'},r.sub));
  if(i>0) g.appendChild(el('line',{x1:r.x,y1:r.y,x2:r.x,y2:r.y-20,stroke:COLS[i],'stroke-width':1,'stroke-dasharray':'4 4'}));
  svg.appendChild(g);
});
svg.appendChild(el('text',{x:80,y:440,'font-size':9.5,fill:'#7C6D5C'},'数据依《鲁周公世家》本文；点一阶，见其行事。'));
document.getElementById('map').appendChild(svg);
const panel=document.getElementById('panel');
function show(i){const d=DATA[i];panel.innerHTML='<b>'+d.k+'</b><br><span style="color:#3B3630">'+d.say+'</span>';}
svg.addEventListener('click',e=>{const g=e.target.closest?e.target.closest('g'):null;const i=g&&g.getAttribute('data-i');if(i!==null&&i!==undefined&&i!=='')show(+i);});
show(0);
"""


def sh034_gantang():
    return page("甘棠听讼", "世家四　燕召公世家　召公巡行乡邑　决狱政事其下　甘棠且思之", GT_HTML,
                GT_JS, height=420,
                tip="甘棠听讼：棠树、席、简牍、讼者、乡邑；召公自侯伯至庶人各得其所，无失职者")


def sh034_sie():
    return page("燕之四厄", "世家四　燕召公世家　召公封燕　子之之乱　昭王招贤　秦灭燕", SE_HTML,
                "const DATA=" + json.dumps([
                    {"k": "召公封燕", "y": "周初", "say": "周武王之灭纣，封召公于北燕。其在成王时，召公为三公：自陜以西，召公主之。"},
                    {"k": "子之之乱", "y": "前三一六", "say": "鹿毛寿谓燕王：不如以国让相子之。王因收印自三百石吏而效之子之。三年，国大乱，百姓恫恐。"},
                    {"k": "昭王招贤", "y": "前三一一", "say": "燕昭王于破燕之后即位，卑身厚币以招贤者。谓郭隗曰：诚得贤士以共国，以雪先王之耻，孤之愿也。"},
                    {"k": "秦灭燕", "y": "前二二二", "say": "三十三年，秦拔辽东，虏燕王喜，卒灭燕。是岁，秦将王贲亦虏代王嘉。"},
                ], ensure_ascii=False) + ";\n" + SE_JS,
                height=410, tip="四格：召公封燕、子之之乱、昭王招贤、秦灭燕；点一格见本文")


GT_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 0 760 360" style="width:100%;height:360px;display:block">
  <line x1="56" y1="296" x2="704" y2="296" stroke="#B9B1A3" stroke-width="1"/>
  <ellipse cx="150" cy="296" rx="52" ry="6" fill="#E6DFD2"/>
  <path d="M150 296 L150 190 M150 238 L120 212 M150 246 L182 220 M150 220 L130 202" fill="none" stroke="#1B1A17" stroke-width="2"/>
  <g fill="none" stroke="#2A2721" stroke-width="1.05">
    <circle cx="150" cy="146" r="40"/><circle cx="110" cy="166" r="24"/><circle cx="190" cy="162" r="23"/>
    <circle cx="128" cy="120" r="21"/><circle cx="174" cy="122" r="23"/><circle cx="150" cy="174" r="19"/>
  </g>
  <g stroke="#2A2721" stroke-width=".9" fill="none">
    <path d="M120 174 q9 7 18 0"/><path d="M150 186 q9 7 18 0"/><path d="M176 168 q9 7 18 0"/>
    <path d="M112 154 q8 6 16 0"/><path d="M182 148 q8 6 16 0"/>
  </g>
  <polygon points="296,296 322,272 464,272 438,296" fill="none" stroke="#1B1A17" stroke-width="1.3"/>
  <g stroke="#7C6D5C" stroke-width=".7">
    <line x1="303" y1="290" x2="457" y2="290"/><line x1="309" y1="284" x2="463" y2="284"/><line x1="316" y1="278" x2="470" y2="278"/>
  </g>
  <g stroke="#8C6A3F" stroke-width="1" fill="none">
    <polygon points="330,286 354,266 452,266 428,286"/>
    <polygon points="332,292 356,272 460,272 436,292"/>
  </g>
  <g fill="none" stroke="#2A2721" stroke-width="1.1">
    <circle cx="522" cy="250" r="9"/><path d="M510 262 q12 -6 24 0"/><path d="M510 262 L506 296 M534 262 L538 296 M522 262 L522 296"/>
    <circle cx="608" cy="254" r="9"/><path d="M596 266 q12 -6 24 0"/><path d="M596 266 L592 296 M620 266 L624 296 M608 266 L608 296"/>
  </g>
  <g stroke="#3B3630" stroke-width="1" fill="none">
    <path d="M652 296 L652 262 L690 262 L690 296"/><path d="M644 262 L671 244 L698 262"/><line x1="671" y1="262" x2="671" y2="296"/>
  </g>
  <g font-size="10" fill="#8C2E23">
    <circle cx="92" cy="104" r="9" fill="none" stroke="#8C2E23" stroke-width="1"/><text x="88" y="108" fill="#8C2E23">1</text>
    <circle cx="278" cy="266" r="9" fill="none" stroke="#8C2E23" stroke-width="1"/><text x="274" y="270" fill="#8C2E23">2</text>
    <circle cx="352" cy="250" r="9" fill="none" stroke="#8C2E23" stroke-width="1"/><text x="348" y="254" fill="#8C2E23">3</text>
    <circle cx="560" cy="240" r="9" fill="none" stroke="#8C2E23" stroke-width="1"/><text x="556" y="244" fill="#8C2E23">4</text>
    <circle cx="712" cy="252" r="9" fill="none" stroke="#8C2E23" stroke-width="1"/><text x="708" y="256" fill="#8C2E23">5</text>
  </g>
  <text x="56" y="330" font-size="10.5" fill="#3B3630">「召公巡行鄉邑，有棠樹，決獄政事其下，自侯伯至庶人各得其所，無失職者。」</text>
  <text x="56" y="352" font-size="9.5" fill="#7C6D5C">点①—⑤，各见其名与本文</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

GT_JS = r"""
const DATA={
 1:{k:'棠树', v:'「召公巡行乡邑，有棠树，决狱政事其下。」——《诗经·召南·甘棠》即咏此树；树不在高，在其下所行之事。'},
 2:{k:'席', v:'召公所坐之席。不设厅堂、不设狱署，就树下铺席而听——这是「简」的治体，也是「近民」的姿态。'},
 3:{k:'简牍', v:'狱讼之辞与政事之籍。棠树之下所决者，非一狱，是「自侯伯至庶人」之政。'},
 4:{k:'讼者', v:'自侯伯至庶人，各得其所，无失职者。图作二人跪坐，示「有诉者、有听者」；不设官威，唯见席次。'},
 5:{k:'乡邑', v:'召公所巡之邑。屋三楹以示意：非王城，是乡里；召公之政，行于野。'}
};
const svg=document.querySelector('svg'),note=document.getElementById('note');
function show(i){const d=DATA[i];note.innerHTML='<b>'+d.k+'</b><br><span style="color:#3B3630">'+d.v+'</span>';}
svg.addEventListener('click',e=>{
  const t=e.target; if(t.tagName!=='text'&&t.tagName!=='circle')return;
  const s=t.textContent.trim();
  if(/^[1-5]$/.test(s))show(+s);
});
show(1);
"""

SE_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="panels" viewBox="0 34 760 350" style="width:100%;height:400px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="30" y="76" width="168" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="44" y="98" font-size="10" fill="#8C2E23">一　召公封燕</text>
    <path d="M76 292 L76 214 M76 244 L56 228 M76 252 L98 236" fill="none" stroke="#1B1A17" stroke-width="1.8"/>
    <g fill="none" stroke="#2A2721" stroke-width="1"><circle cx="76" cy="196" r="26"/><circle cx="52" cy="208" r="16"/><circle cx="100" cy="206" r="15"/></g>
    <g stroke="#3B3630" stroke-width="1" fill="none"><path d="M132 292 L132 250 L172 250 L172 292"/><path d="M126 250 L152 232 L178 250"/></g>
    <text x="114" y="312" text-anchor="middle" font-size="9.5" fill="#7C6D5C">棠树与燕城</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="212" y="76" width="168" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="226" y="98" font-size="10" fill="#8C2E23">二　子之之乱</text>
    <g stroke="#2A2721" stroke-width="1.1" fill="none">
      <rect x="240" y="150" width="52" height="66"/><rect x="252" y="140" width="52" height="66"/>
    </g>
    <text x="278" y="186" text-anchor="middle" font-size="9" fill="#3B3630">印</text>
    <path d="M300 210 L330 200" fill="none" stroke="#8C2E23" stroke-width="1.2" stroke-dasharray="4 3"/>
    <g stroke="#3B3630" stroke-width="1" fill="none"><path d="M300 268 L300 236 L352 236 L352 268"/><path d="M310 236 L310 268"/><path d="M326 236 L326 268"/><path d="M342 236 L342 268"/></g>
    <text x="296" y="312" text-anchor="middle" font-size="9.5" fill="#7C6D5C">收印效之，国大乱</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="394" y="76" width="168" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="408" y="98" font-size="10" fill="#8C2E23">三　昭王招贤</text>
    <g stroke="#1B1A17" stroke-width="1.2" fill="none">
      <rect x="420" y="248" width="112" height="44"/><rect x="432" y="212" width="88" height="36"/><rect x="444" y="182" width="64" height="30"/>
    </g>
    <circle cx="452" cy="168" r="8" fill="none" stroke="#2A2721" stroke-width="1.1"/>
    <path d="M444 176 q8 -5 16 0 L458 196 L438 196 Z" fill="none" stroke="#2A2721" stroke-width="1.1"/>
    <circle cx="494" cy="168" r="8" fill="none" stroke="#2A2721" stroke-width="1.1"/>
    <path d="M486 176 q8 -5 16 0 L500 196 L480 196 Z" fill="none" stroke="#2A2721" stroke-width="1.1"/>
    <text x="476" y="312" text-anchor="middle" font-size="9.5" fill="#7C6D5C">筑台而师事郭隗</text>
  </g>
  <g data-i="3" cursor="pointer">
    <rect x="576" y="76" width="158" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="590" y="98" font-size="10" fill="#8C2E23">四　秦灭燕</text>
    <g stroke="#2A2721" stroke-width="1.1" fill="none">
      <path d="M600 268 L600 224 L636 224 L636 268"/><path d="M624 224 L624 205 L648 205 L648 224"/>
    </g>
    <path d="M648 216 L648 258 M648 216 L666 210 L660 226 L648 228" fill="none" stroke="#8C2E23" stroke-width="1.3"/>
    <path d="M596 288 q34 14 70 0" fill="none" stroke="#3B3630" stroke-width="1"/>
    <text x="654" y="312" text-anchor="middle" font-size="9.5" fill="#7C6D5C">拔辽东，虏王喜</text>
  </g>
  <line x1="30" y1="352" x2="734" y2="352" stroke="#D8D1C3" stroke-width="1"/>
  <text x="30" y="374" font-size="9.5" fill="#7C6D5C">点任一格，见《燕召公世家》本文</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

SE_JS = r"""
const svg=document.getElementById('panels'),note=document.getElementById('note');
function show(i){const d=DATA[i];note.innerHTML='<b>'+d.k+'</b>　<span style="color:#8C2E23">'+d.y+'</span><br><span style="color:#3B3630">'+d.say+'</span>';}
svg.addEventListener('click',e=>{const g=e.target.closest?e.target.closest('g[data-i]'):null;if(g)show(+g.getAttribute('data-i'));});
show(0);
"""


def sh035_sanjian():
    return page("三监之乱", "世家五　管蔡世家　封叔鲜于管　封叔度于蔡　挟武庚以作乱　周公东征", SJ_HTML,
                "const DATA=" + json.dumps([
                    {"k": "三监之分", "say": "封叔鲜于管，封叔度于蔡：二人相纣子武庚禄父，治殷遗民。封叔处于霍，是为三监。"},
                    {"k": "流言与作乱", "say": "武王既崩，成王少，周公旦专王室。管叔、蔡叔疑周公之为不利于成王，乃挟武庚以作乱。"},
                    {"k": "东征分殷", "say": "周公旦承成王命伐诛武庚，杀管叔，而放蔡叔，迁之，与车十乘、徒七十人从。分殷余民为二：一封微子启于宋，一封康叔为卫君。"},
                ], ensure_ascii=False) + ";\n" + SJ_JS,
                height=430, tip="三格：三监之分、流言作乱、东征分殷；点一格见本文")


def sh035_shizi():
    return page("文王十子·存亡谱", "世家五　管蔡世家　同母十人　一诛一放一存　德与不德分途", SZ_HTML,
                "const DATA=" + json.dumps([
                    {"k": "伯邑考", "f": "早卒", "say": "伯邑考，其后不知所封。"},
                    {"k": "武王发", "f": "周", "say": "武王发，其后为周，有本纪言。"},
                    {"k": "管叔鲜", "f": "诛", "say": "管叔鲜作乱诛死，无后。"},
                    {"k": "周公旦", "f": "鲁", "say": "周公旦，其后为鲁，有世家言。"},
                    {"k": "蔡叔度", "f": "放·复封", "say": "蔡叔度，其后为蔡，有世家言。其子胡改行率德，复封于蔡，是为蔡仲。"},
                    {"k": "曹叔振铎", "f": "曹", "say": "曹叔振铎，有后为曹，有世家言。"},
                    {"k": "成叔武", "f": "后无见", "say": "成叔武，其后世无所见。"},
                    {"k": "霍叔处", "f": "晋灭霍", "say": "霍叔处，其后晋献公时灭霍。"},
                    {"k": "康叔封", "f": "卫", "say": "康叔封，其后为卫，有世家言。周公举为周司寇，有令名于天下。"},
                    {"k": "冉季载", "f": "后无见", "say": "冉季载，其后世无所见。周公举为周司空，皆有令名于天下。"},
                ], ensure_ascii=False) + ";\n" + SZ_JS,
                height=400, tip="文王十子，同母而生；十人之中，一诛、一放、二无后见、一为晋所灭；点一人见本文")


SJ_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="panels" viewBox="0 34 760 350" style="width:100%;height:350px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="30" y="70" width="212" height="252" fill="none" stroke="#B9B1A3"/>
    <text x="44" y="92" font-size="10" fill="#8C2E23">一　三监之分</text>
    <g stroke="#1B1A17" stroke-width="1.1" fill="none">
      <path d="M54 248 L54 214 L86 214 L86 248"/><path d="M48 214 L70 198 L92 214"/>
      <path d="M100 248 L100 214 L132 214 L132 248"/><path d="M94 214 L116 198 L138 214"/>
      <path d="M146 248 L146 214 L178 214 L178 248"/><path d="M140 214 L162 198 L184 214"/>
    </g>
    <text x="70" y="266" text-anchor="middle" font-size="9" fill="#8C2E23">管</text>
    <text x="116" y="266" text-anchor="middle" font-size="9" fill="#8C2E23">蔡</text>
    <text x="162" y="266" text-anchor="middle" font-size="9" fill="#1B1A17">霍</text>
    <text x="136" y="300" text-anchor="middle" font-size="9" fill="#7C6D5C">三人相武庚，治殷遗民</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="262" y="70" width="212" height="252" fill="none" stroke="#B9B1A3"/>
    <text x="276" y="92" font-size="10" fill="#8C2E23">二　流言与作乱</text>
    <g stroke="#1B1A17" stroke-width="1.1" fill="none">
      <rect x="292" y="150" width="46" height="62"/><line x1="292" y1="150" x2="338" y2="212"/><line x1="338" y1="150" x2="292" y2="212"/>
    </g>
    <text x="315" y="186" text-anchor="middle" font-size="9" fill="#1B1A17">疑</text>
    <path d="M350 178 q28 -14 48 2" fill="none" stroke="#8C2E23" stroke-width="1" stroke-dasharray="5 4"/>
    <g stroke="#3B3630" stroke-width="1" fill="none">
      <path d="M404 248 L404 206 L452 206 L452 248"/><path d="M396 206 L428 186 L460 206"/>
    </g>
    <text x="428" y="268" text-anchor="middle" font-size="9" fill="#3B3630">武庚</text>
    <text x="366" y="300" text-anchor="middle" font-size="9" fill="#7C6D5C">挟武庚以作乱</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="494" y="70" width="212" height="252" fill="none" stroke="#B9B1A3"/>
    <text x="508" y="92" font-size="10" fill="#8C2E23">三　东征分殷</text>
    <path d="M516 262 L556 226" fill="none" stroke="#8C2E23" stroke-width="1.4"/>
    <path d="M556 226 L545 231 M556 226 L548 235" fill="none" stroke="#8C2E23" stroke-width="1.4"/>
    <g stroke="#1B1A17" stroke-width="1" fill="none">
      <path d="M562 262 L562 234 L598 234 L598 262"/><path d="M556 234 L580 218 L604 234"/>
      <path d="M622 262 L622 234 L658 234 L658 262"/><path d="M616 234 L640 218 L664 234"/>
    </g>
    <text x="580" y="280" text-anchor="middle" font-size="9" fill="#1B1A17">宋</text>
    <text x="640" y="280" text-anchor="middle" font-size="9" fill="#1B1A17">卫</text>
    <text x="586" y="306" text-anchor="middle" font-size="9" fill="#7C6D5C">杀管叔，放蔡叔，分殷民为二</text>
  </g>
  <line x1="30" y1="348" x2="734" y2="348" stroke="#D8D1C3"/>
  <text x="30" y="370" font-size="9.5" fill="#7C6D5C">点任一格，见《管蔡世家》本文</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

SJ_JS = r"""
const svg=document.getElementById('panels'),note=document.getElementById('note');
function show(i){const d=DATA[i];note.innerHTML='<b>'+d.k+'</b><br><span style="color:#3B3630">'+d.say+'</span>';}
svg.addEventListener('click',e=>{const g=e.target.closest?e.target.closest('g[data-i]'):null;if(g)show(+g.getAttribute('data-i'));});
show(0);
"""

SZ_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="tree" viewBox="0 0 760 300" style="width:100%;height:300px;display:block">
  <g cursor="pointer">
    <rect x="330" y="26" width="100" height="38" fill="none" stroke="#1B1A17" stroke-width="1.3"/>
    <text x="380" y="51" text-anchor="middle" font-size="13" fill="#1B1A17" letter-spacing="3">文王</text>
  </g>
  <line x1="380" y1="64" x2="380" y2="86" stroke="#1B1A17" stroke-width="1"/>
  <line x1="68" y1="86" x2="725" y2="86" stroke="#B9B1A3" stroke-width="1"/>
  <g id="nodes"></g>
  <text x="30" y="272" font-size="9.5" fill="#7C6D5C">十人同母而生：朱框为「诛·放」，墨框为「得国」，灰框为「后无见／为他国所灭」</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

SZ_JS = r"""
const NS='http://www.w3.org/2000/svg';
const POS=[[68],[141],[214],[287],[360],[433],[506],[579],[652],[725]].map(p=>[p[0],150]);
const COL=f=>(f==='诛'||f==='放·复封')?'#8C2E23':((f==='周'||f==='鲁'||f==='曹'||f==='卫')?'#1B1A17':'#8A8378');
const nodes=document.getElementById('nodes');
DATA.forEach((d,i)=>{
  const x=POS[i][0], y=POS[i][1], c=COL(d.f);
  const g=document.createElementNS(NS,'g'); g.setAttribute('cursor','pointer');
  const ln=document.createElementNS(NS,'line');
  ln.setAttribute('x1',x); ln.setAttribute('y1',86); ln.setAttribute('x2',x); ln.setAttribute('y2',y-26);
  ln.setAttribute('stroke',c); ln.setAttribute('stroke-width',1); ln.setAttribute('stroke-opacity',.5);
  g.appendChild(ln);
  const r=document.createElementNS(NS,'rect');
  r.setAttribute('x',x-33); r.setAttribute('y',y-26); r.setAttribute('width',66); r.setAttribute('height',52);
  r.setAttribute('fill','none'); r.setAttribute('stroke',c); r.setAttribute('stroke-width',1.1);
  g.appendChild(r);
  const t1=document.createElementNS(NS,'text');
  t1.setAttribute('x',x); t1.setAttribute('y',y-3); t1.setAttribute('text-anchor','middle');
  t1.setAttribute('font-size',9.5); t1.setAttribute('fill',c); t1.textContent=d.k;
  g.appendChild(t1);
  const t2=document.createElementNS(NS,'text');
  t2.setAttribute('x',x); t2.setAttribute('y',y+15); t2.setAttribute('text-anchor','middle');
  t2.setAttribute('font-size',9); t2.setAttribute('fill',c); t2.textContent=d.f;
  g.appendChild(t2);
  g.addEventListener('click',()=>{show(i);});
  nodes.appendChild(g);
});
function show(i){const d=DATA[i];const note=document.getElementById('note');
  note.innerHTML='<b>'+d.k+'</b>　<span style="color:#8C2E23">'+d.f+'</span><br><span style="color:#3B3630">'+d.say+'</span>';}
show(2);
"""


def sh036_gua():
    return page("卦得观之否", "世家六　陈杞世家　周太史过陈　以周易筮之　此其代陈有国乎", GUA_HTML,
                GUA_JS, height=430,
                tip="观之否：观卦六四变而为否；断辞「非此其身，在其子孙」，陈完之后为田齐")


def sh036_erwang():
    return page("二王之后", "世家六　陈杞世家　陈奉舜祀　杞奉禹祀　陈亡前478　杞亡前445", EW_HTML,
                "const DATA=" + json.dumps([
                    {"k": "胡公封陈", "y": "前1046", "lane": "chen", "side": 1,
                     "say": "周武王克殷纣，乃复求舜后，得妫满，封之于陈，以奉帝舜祀，是为胡公。"},
                    {"k": "筮得观之否", "y": "前672", "lane": "chen", "side": 1,
                     "say": "厉公二年，生子敬仲完。周太史过陈，使以《周易》筮之，卦得观之否：此其代陈有国乎？不在此，其在异国；非此其身，在其子孙。"},
                    {"k": "夏姬之乱·楚庄复陈", "y": "前599", "lane": "chen", "side": -1,
                     "say": "灵公与孔宁、仪行父皆通于夏姬，衷其衣以戏于朝。征舒伏弩厩门射杀灵公。楚庄王伐陈，诛征舒而县陈，申叔时不贺，乃迎灵公太子午于晋而立之，复君陈如故。"},
                    {"k": "楚灵灭陈·平王复陈", "y": "前534", "lane": "chen", "side": 1,
                     "say": "哀公病，司徒招杀悼太子，发兵围守哀公，哀公自经杀。楚灵王闻陈乱，伐陈灭之，使弃疾为陈公。五岁而平王立，求悼太子师之子吴，立为陈侯，是为惠公。"},
                    {"k": "楚惠灭陈", "y": "前478", "lane": "chen", "side": -1,
                     "say": "二十四年，楚惠王复国，以兵北伐，杀陈湣公，遂灭陈而有之。是岁，孔子卒。"},
                    {"k": "东楼公封杞", "y": "前1046", "lane": "qi", "side": 1,
                     "say": "杞东楼公者，夏后禹之后苗裔也。周武王克殷纣，求禹之后，得东楼公，封之于杞，以奉夏后氏祀。"},
                    {"k": "湣公十五年·陈亡", "y": "前478", "lane": "qi", "side": -1,
                     "say": "湣公十五年，楚惠王灭陈。杞小微，其事不足称述。"},
                    {"k": "楚惠灭杞", "y": "前445", "lane": "qi", "side": 1,
                     "say": "简公春立一年，楚惠王之四十四年，灭杞。杞后陈亡三十四年。"},
                ], ensure_ascii=False) + ";\n" + EW_JS,
                height=440, tip="上陈下杞：陈五事、杞三事；点一节点见本文；二王之后，皆亡于楚惠王之手")


GUA_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="gua" viewBox="0 0 760 380" style="width:100%;height:380px;display:block">
  <text x="150" y="60" text-anchor="middle" font-size="13" fill="#1B1A17" letter-spacing="4">观</text>
  <text x="470" y="60" text-anchor="middle" font-size="13" fill="#1B1A17" letter-spacing="4">否</text>
  <g data-i="1" cursor="pointer" stroke="#1B1A17" stroke-width="3">
    <line x1="100" y1="92" x2="200" y2="92"/><line x1="100" y1="128" x2="200" y2="128"/>
    <line x1="100" y1="164" x2="140" y2="164"/><line x1="160" y1="164" x2="200" y2="164"/>
    <line x1="100" y1="200" x2="140" y2="200"/><line x1="160" y1="200" x2="200" y2="200"/>
    <line x1="100" y1="236" x2="140" y2="236"/><line x1="160" y1="236" x2="200" y2="236"/>
    <line x1="100" y1="272" x2="140" y2="272"/><line x1="160" y1="272" x2="200" y2="272"/>
  </g>
  <g data-i="3" cursor="pointer" stroke="#1B1A17" stroke-width="3">
    <line x1="420" y1="92" x2="520" y2="92"/><line x1="420" y1="128" x2="520" y2="128"/>
    <line x1="420" y1="164" x2="520" y2="164"/>
    <line x1="420" y1="200" x2="460" y2="200"/><line x1="480" y1="200" x2="520" y2="200"/>
    <line x1="420" y1="236" x2="460" y2="236"/><line x1="480" y1="236" x2="520" y2="236"/>
    <line x1="420" y1="272" x2="460" y2="272"/><line x1="480" y1="272" x2="520" y2="272"/>
  </g>
  <rect x="92" y="152" width="112" height="18" fill="none" stroke="#8C2E23" stroke-width="1" stroke-dasharray="4 3"/>
  <g data-i="2" cursor="pointer">
    <path d="M248 161 L392 161" fill="none" stroke="#8C2E23" stroke-width="1.2"/>
    <path d="M392 161 L380 155 M392 161 L380 167" fill="none" stroke="#8C2E23" stroke-width="1.2"/>
    <text x="320" y="149" text-anchor="middle" font-size="10" fill="#8C2E23">六四变</text>
  </g>
  <g font-size="9" fill="#7C6D5C" text-anchor="end">
    <text x="88" y="96">上九</text><text x="88" y="132">九五</text>
    <text x="88" y="168">六四</text><text x="88" y="204">六三</text><text x="88" y="240">六二</text><text x="88" y="276">初六</text>
  </g>
  <g font-size="9" fill="#7C6D5C">
    <text x="536" y="96">上九</text><text x="536" y="132">九五</text><text x="536" y="168">九四</text>
    <text x="536" y="204">六三</text><text x="536" y="240">六二</text><text x="536" y="276">初六</text>
  </g>
  <text x="150" y="316" text-anchor="middle" font-size="10" fill="#3B3630">巽上坤下</text>
  <text x="470" y="316" text-anchor="middle" font-size="10" fill="#3B3630">乾上坤下</text>
  <line x1="60" y1="336" x2="700" y2="336" stroke="#D8D1C3"/>
  <text data-i="4" x="60" y="358" font-size="10.5" fill="#3B3630" cursor="pointer">「是為觀國之光，利用賓于王。此其代陳有國乎？不在此，其在異國；非此其身，在其子孫。」</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

GUA_JS = r"""
const DATA={
 1:{k:'观卦',v:'巽上坤下：初六、六二、六三、六四为阴，九五、上九为阳。「观」者，上观下也——风行地上，遍抚万物，故曰「观国之光」。'},
 2:{k:'六四一变',v:'「卦得观之否」，即观卦六四由阴变阳，一爻之变而成「否」：乾上坤下，天地不交，故名「否」。'},
 3:{k:'否卦',v:'乾上坤下。太史断曰「不在此，其在异国；非此其身，在其子孙」——事不归陈厉公之身，而归其子孙与异国。'},
 4:{k:'断辞',v:'「利用宾于王」：陈完后奔齐为工正，田氏自此始；至田和列为诸侯，田齐代姜齐，正应「若在异国，必姜姓」一句。'}
};
const svg=document.getElementById('gua'),note=document.getElementById('note');
function show(i){const d=DATA[i];note.innerHTML='<b>'+d.k+'</b><br><span style="color:#3B3630">'+d.v+'</span>';}
svg.addEventListener('click',e=>{
  let n=e.target; while(n&&n!==svg){ if(n.getAttribute&&n.getAttribute('data-i')){ show(+n.getAttribute('data-i')); return;} n=n.parentNode; }
});
show(1);
"""

EW_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="tl" viewBox="0 0 760 360" style="width:100%;height:356px;display:block">
  <text x="60" y="30" font-size="10.5" fill="#7C6D5C">前1050 — 前430　上陈（舜后）　下杞（禹后）</text>
  <text x="56" y="146" font-size="12" fill="#1B1A17">陈</text>
  <line x1="80" y1="150" x2="712" y2="150" stroke="#1B1A17" stroke-width="1"/>
  <text x="56" y="296" font-size="12" fill="#2A2721">杞</text>
  <line x1="80" y1="300" x2="712" y2="300" stroke="#2A2721" stroke-width="1" stroke-dasharray="6 5"/>
  <g id="dots"></g>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

EW_JS = r"""
const NS='http://www.w3.org/2000/svg';
const dots=document.getElementById('dots');
const X=y=>80+((1050-y)/(1050-430))*632;
DATA.forEach((d,i)=>{
  const x=X(parseInt(d.y.replace('前',''),10));
  const y=d.lane==='chen'?150:300;
  const col=d.lane==='chen'?'#8C2E23':'#2A2721';
  const g=document.createElementNS(NS,'g'); g.setAttribute('cursor','pointer');
  const c=document.createElementNS(NS,'circle');
  c.setAttribute('cx',x); c.setAttribute('cy',y); c.setAttribute('r',4.5);
  c.setAttribute('fill',col); g.appendChild(c);
  const up=d.side>0;
  const l1=document.createElementNS(NS,'text');
  l1.setAttribute('x',x); l1.setAttribute('y',up?y-14:y+20); l1.setAttribute('text-anchor','middle');
  l1.setAttribute('font-size',9.5); l1.setAttribute('fill',col); l1.textContent=d.y;
  g.appendChild(l1);
  const l2=document.createElementNS(NS,'text');
  l2.setAttribute('x',x); l2.setAttribute('y',up?y-28:y+34); l2.setAttribute('text-anchor','middle');
  l2.setAttribute('font-size',9.5); l2.setAttribute('fill','#3B3630'); l2.textContent=d.k;
  g.appendChild(l2);
  g.addEventListener('click',()=>show(i));
  dots.appendChild(g);
});
function show(i){const d=DATA[i];const note=document.getElementById('note');
  note.innerHTML='<b>'+d.k+'</b>　<span style="color:#8C2E23">'+d.y+'</span><br><span style="color:#3B3630">'+d.say+'</span>';}
show(4);
"""


def sh037_baimao():
    return page("白旄：伋寿争死", "世家七　卫康叔世家　宣公夺太子之妇　寿盗白旄先行　界盗并杀伋寿", BM_HTML,
                "const DATA=" + json.dumps([
                    {"k": "一　夺妇", "say": "右公子为太子伋取齐女，未入室，而宣公见所欲为太子妇者好，说而自取之，更为太子取他女。"},
                    {"k": "二　盗旄", "say": "宣公使太子伋于齐，而令盗遮界上杀之，与太子白旄，而告界盗见持白旄者杀之。寿知其事，乃盗其白旄而先驰至界。"},
                    {"k": "三　并杀", "say": "界盗见其验，即杀之。寿已死，而太子伋又至，谓盗曰：所当杀乃我也。盗并杀太子伋，以报宣公。"},
                ], ensure_ascii=False) + ";\n" + BM_JS,
                height=420, tip="三格：夺妇、盗旄、并杀；点一格见本文")


SR_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="panels" viewBox="0 34 760 344" style="width:100%;height:344px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="74" width="228" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="96" font-size="10" fill="#8C2E23">一　去之</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M60 246 L60 158 L112 158 L112 246"/>
      <path d="M60 174 L112 174"/><path d="M60 190 L112 190"/>
      <line x1="60" y1="246" x2="52" y2="246"/><line x1="112" y1="246" x2="120" y2="246"/>
    </g>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="160" cy="176" r="8"/><path d="M160 164 L160 156 M152 156 L168 156"/>
      <path d="M148 188 L172 188 L167 238 L153 238 Z"/>
      <path d="M148 196 L142 224 M172 196 L178 224"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <path d="M186 226 Q196 214 206 226"/><line x1="186" y1="226" x2="206" y2="226"/>
      <line x1="190" y1="226" x2="188" y2="238"/><line x1="202" y1="226" x2="204" y2="238"/><line x1="196" y1="228" x2="196" y2="240"/>
    </g>
    <text x="86" y="266" text-anchor="middle" font-size="9" fill="#7C6D5C">军门</text>
    <text x="160" y="266" text-anchor="middle" font-size="9" fill="#7C6D5C">微子</text>
    <text x="196" y="266" text-anchor="middle" font-size="9" fill="#8C2E23">祭器</text>
    <text x="142" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">持其祭器造于军门</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="74" width="228" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="96" font-size="10" fill="#8C2E23">二　为之奴</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="348" cy="172" r="8"/>
      <path d="M340 162 Q348 152 356 162"/>
      <path d="M340 166 Q332 190 334 214" fill="none"/>
      <path d="M345 168 Q340 196 342 224" fill="none"/>
      <path d="M352 168 Q356 196 354 224" fill="none"/>
      <path d="M338 184 L362 184 L357 242 L343 242 Z"/>
    </g>
    <g fill="none" stroke="#3B3630" stroke-width="1.1">
      <path d="M384 238 L456 234 L456 242 L384 246 Z"/>
      <path d="M392 238 L392 236 M400 237 L400 235 M408 237 L408 235 M416 236 L416 234 M424 236 L424 234 M432 235 L432 233 M440 235 L440 233 M448 234 L448 232"/>
    </g>
    <text x="348" y="266" text-anchor="middle" font-size="9" fill="#7C6D5C">箕子</text>
    <text x="420" y="266" text-anchor="middle" font-size="9" fill="#7C6D5C">琴</text>
    <text x="364" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">被发详狂而鼓琴</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="74" width="228" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="96" font-size="10" fill="#8C2E23">三　谏而死</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="566" cy="172" r="8"/><path d="M566 158 L566 150 M558 150 L574 150"/>
      <path d="M554 184 L578 184 L573 242 L559 242 Z"/>
      <path d="M554 192 L548 220 M578 192 L584 220"/>
    </g>
    <g fill="none" stroke="#3B3630" stroke-width="1.1">
      <rect x="598" y="188" width="16" height="48"/>
      <path d="M598 200 L614 200 M598 212 L614 212 M598 224 L614 224"/>
    </g>
    <path d="M626 208 L666 208" fill="none" stroke="#8C2E23" stroke-width="1.3"/>
    <path d="M660 201 L668 208 L660 215" fill="none" stroke="#8C2E23" stroke-width="1.1"/>
    <text x="568" y="266" text-anchor="middle" font-size="9" fill="#7C6D5C">比干</text>
    <text x="642" y="266" text-anchor="middle" font-size="9" fill="#8C2E23">折简</text>
    <text x="612" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">直言谏纣</text>
  </g>
  <line x1="28" y1="350" x2="732" y2="350" stroke="#D8D1C3"/>
  <text x="28" y="372" font-size="9.5" fill="#7C6D5C">点任一格，见《宋微子世家》本文；三仁之目，出孔子之口</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

SR_JS = r"""
const svg=document.getElementById('panels'),note=document.getElementById('note');
function show(i){const d=DATA[i];note.innerHTML='<b>'+d.k+'</b><br><span style="color:#3B3630">'+d.say+'</span>';}
svg.addEventListener('click',e=>{const g=e.target.closest?e.target.closest('g[data-i]'):null;if(g)show(+g.getAttribute('data-i'));});
show(1);
"""

SL_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="chain" viewBox="0 0 760 430" style="width:100%;height:430px;display:block">
  <text x="40" y="30" font-size="10.5" fill="#7C6D5C">宣公让弟，穆公还位，而乱十世——史公曰「国以不宁者十世」</text>
  <g id="nodes"></g>
  <g id="edges"></g>
  <text x="40" y="412" font-size="9.5" fill="#7C6D5C">点一君，见《宋微子世家》本文；朱边为弑夺，墨边为让继</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

SL_JS = r"""
const NS='http://www.w3.org/2000/svg';
const CX=[120,300,480,660];
const ROW=[92,216,340];
const H=52,W=150;
const nodes=document.getElementById('nodes'),edges=document.getElementById('edges');
function pos(i){const r=Math.floor(i/4), c=i%4, col=(r%2===0)?c:3-c;
  return {cx:CX[col], cy:ROW[r]};}
DATA.forEach((d,i)=>{
  const p=pos(i), hot=['弑','乱','败'].includes(d.e);
  const g=document.createElementNS(NS,'g'); g.setAttribute('cursor','pointer');
  const r=document.createElementNS(NS,'rect');
  r.setAttribute('x',p.cx-W/2); r.setAttribute('y',p.cy-H/2); r.setAttribute('width',W); r.setAttribute('height',H);
  r.setAttribute('fill',hot?'#8C2E23':'#2A2721'); r.setAttribute('fill-opacity',.05);
  r.setAttribute('stroke',hot?'#8C2E23':'#2A2721'); r.setAttribute('stroke-width',1.1); g.appendChild(r);
  const t=document.createElementNS(NS,'text');
  t.setAttribute('x',p.cx); t.setAttribute('y',p.cy+5); t.setAttribute('text-anchor','middle');
  t.setAttribute('font-size',13); t.setAttribute('fill',hot?'#8C2E23':'#2A2721'); t.textContent=d.k; g.appendChild(t);
  g.addEventListener('click',()=>show(i)); nodes.appendChild(g);
});
for(let i=1;i<DATA.length;i++){
  const a=pos(i-1), b=pos(i), e=DATA[i].e;
  const hot=['弑','乱','败'].includes(e), col=hot?'#8C2E23':'#3B3630';
  const ln=document.createElementNS(NS,'line');
  let x1=a.cx,y1=a.cy,x2=b.cx,y2=b.cy;
  if(y1===y2){ const sg=Math.sign(x2-x1); x1+=sg*W/2; x2-=sg*W/2; }
  else { const sg=Math.sign(y2-y1); y1+=sg*H/2; y2-=sg*H/2; }
  ln.setAttribute('x1',x1); ln.setAttribute('y1',y1); ln.setAttribute('x2',x2); ln.setAttribute('y2',y2);
  ln.setAttribute('stroke',col); ln.setAttribute('stroke-width',1.1);
  if(!hot) ln.setAttribute('stroke-dasharray','5 4');
  edges.appendChild(ln);
  if(e){ const t=document.createElementNS(NS,'text');
    t.setAttribute('text-anchor','middle'); t.setAttribute('font-size',10.5); t.setAttribute('fill',col);
    if(y1===y2){ t.setAttribute('x',(x1+x2)/2); t.setAttribute('y',y1-11); }
    else { t.setAttribute('x',x1+13); t.setAttribute('y',(y1+y2)/2+3); }
    t.textContent=e; edges.appendChild(t);}
}
function show(i){const d=DATA[i];const note=document.getElementById('note');
  note.innerHTML='<b>'+d.k+'</b>'+(d.e?'　<span style="color:#8C2E23">'+d.e+'</span>':'')+'<br><span style="color:#3B3630">'+d.say+'</span>';}
show(2);
"""

TY_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="panels" viewBox="0 34 760 344" style="width:100%;height:344px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="74" width="228" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="96" font-size="10" fill="#8C2E23">一　削桐叶</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="110" cy="168" r="8"/><path d="M110 154 L110 146 M102 146 L118 146"/>
      <path d="M96 182 L124 182 L119 240 L101 240 Z"/><path d="M96 190 L84 214 M124 190 L136 214"/>
    </g>
    <g fill="none" stroke="#3B3630" stroke-width="1.1">
      <path d="M146 226 Q162 210 176 226 Q162 242 146 226 Z"/>
      <path d="M146 226 L176 226"/>
      <path d="M160 214 L160 238"/>
    </g>
    <path d="M182 222 L196 218" fill="none" stroke="#8C2E23" stroke-width="1" stroke-dasharray="3 3"/>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <path d="M202 200 L212 190 L222 200 L222 244 L202 244 Z"/>
      <path d="M206 208 L218 208"/>
    </g>
    <text x="212" y="266" text-anchor="middle" font-size="9" fill="#8C2E23">圭</text>
    <text x="110" y="266" text-anchor="middle" font-size="9" fill="#7C6D5C">成王</text>
    <text x="158" y="266" text-anchor="middle" font-size="9" fill="#7C6D5C">桐叶</text>
    <text x="142" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">以此封若</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="74" width="228" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="96" font-size="10" fill="#8C2E23">二　史佚请期</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="330" cy="170" r="8"/><path d="M330 156 L330 148 M322 148 L338 148"/>
      <path d="M316 182 L344 182 L339 240 L321 240 Z"/><path d="M316 190 L306 212 M344 190 L352 212"/>
      <rect x="356" y="184" width="16" height="50"/>
      <path d="M356 196 L372 196 M356 208 L372 208 M356 220 L372 220"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <path d="M400 208 L446 208"/><path d="M440 200 L448 208 L440 216"/>
    </g>
    <text x="330" y="266" text-anchor="middle" font-size="9" fill="#7C6D5C">史佚</text>
    <text x="426" y="266" text-anchor="middle" font-size="9" fill="#8C2E23">择日</text>
    <text x="360" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">言则史书之</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="74" width="228" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="96" font-size="10" fill="#8C2E23">三　封唐</text>
    <g fill="none" stroke="#3B3630" stroke-width="1.2">
      <path d="M512 240 Q546 208 580 240"/><path d="M598 240 Q632 216 664 240"/>
    </g>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <rect x="586" y="188" width="46" height="30"/><path d="M586 188 L598 178 L632 178 L644 188"/>
      <path d="M600 218 L600 198 M618 218 L618 198"/>
    </g>
    <text x="546" y="262" text-anchor="middle" font-size="9" fill="#7C6D5C">河</text>
    <text x="632" y="262" text-anchor="middle" font-size="9" fill="#7C6D5C">汾</text>
    <text x="604" y="278" text-anchor="middle" font-size="9" fill="#1B1A17">唐</text>
    <text x="604" y="296" text-anchor="middle" font-size="9" fill="#7C6D5C">河汾之东方百里</text>
  </g>
  <line x1="28" y1="350" x2="732" y2="350" stroke="#D8D1C3"/>
  <text x="28" y="372" font-size="9.5" fill="#7C6D5C">点任一格，见《晋世家》本文；晋之始封，出于一叶之戏</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

TY_JS = r"""
const svg=document.getElementById('panels'),note=document.getElementById('note');
function show(i){const d=DATA[i];note.innerHTML='<b>'+d.k+'</b><br><span style="color:#3B3630">'+d.say+'</span>';}
svg.addEventListener('click',e=>{const g=e.target.closest?e.target.closest('g[data-i]'):null;if(g)show(+g.getAttribute('data-i'));});
show(1);
"""

QW_HTML = r"""
<div style="max-width:830px;margin:0 auto">
<svg id="qw" viewBox="0 0 760 440" style="width:100%;height:440px;display:block">
  <text x="30" y="30" font-size="10.5" fill="#7C6D5C">大宗在上（翼），小宗在下（曲沃）；六十七年，小宗代大宗</text>
  <text x="30" y="58" font-size="9.5" fill="#3B3630">大宗</text>
  <text x="30" y="212" font-size="9.5" fill="#8C2E23">小宗</text>
  <g id="nodes"></g>
  <g id="arrows"></g>
  <g stroke="#7C6D5C" stroke-width=".9" fill="none">
    <path d="M140 316 L140 310 M140 310 L525 310 M525 310 L525 316"/>
  </g>
  <text x="332" y="332" text-anchor="middle" font-size="9.5" fill="#7C6D5C">自桓叔初封曲沃至武公灭晋，凡六十七岁</text>
  <text x="30" y="392" font-size="10" fill="#8C2E23">尽以其宝器赂献于周厘王，厘王命曲沃武公为晋君，列为诸侯——天子受赂而许篡，礼之终也。</text>
  <text x="30" y="418" font-size="9.5" fill="#7C6D5C">点一君，见《晋世家》本文</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

QW_JS = r"""
const NS='http://www.w3.org/2000/svg';
const BOX=[
 {i:0,k:'文侯仇',x:80,y:96,w:100,hot:0},
 {i:1,k:'昭侯伯',x:195,y:96,w:100,hot:0},
 {i:2,k:'孝侯平',x:310,y:96,w:100,hot:1},
 {i:3,k:'鄂侯郄',x:425,y:96,w:100,hot:0},
 {i:4,k:'哀侯光',x:540,y:96,w:100,hot:1},
 {i:5,k:'小子',x:655,y:96,w:100,hot:1},
 {i:7,k:'桓叔成师',x:195,y:250,w:110,hot:0},
 {i:8,k:'曲沃庄伯',x:340,y:250,w:110,hot:0},
 {i:9,k:'武公称',x:470,y:250,w:110,hot:1},
 {i:6,k:'侯缗',x:690,y:250,w:80,hot:1}
];
const H=44;
const nodes=document.getElementById('nodes'),arrows=document.getElementById('arrows');
BOX.forEach(b=>{
  const g=document.createElementNS(NS,'g'); g.setAttribute('cursor','pointer');
  const r=document.createElementNS(NS,'rect');
  r.setAttribute('x',b.x-b.w/2); r.setAttribute('y',b.y-H/2); r.setAttribute('width',b.w); r.setAttribute('height',H);
  r.setAttribute('fill',b.hot?'#8C2E23':'#2A2721'); r.setAttribute('fill-opacity',.06);
  r.setAttribute('stroke',b.hot?'#8C2E23':'#2A2721'); r.setAttribute('stroke-width',1.1); g.appendChild(r);
  const t=document.createElementNS(NS,'text');
  t.setAttribute('x',b.x); t.setAttribute('y',b.y+4); t.setAttribute('text-anchor','middle');
  t.setAttribute('font-size',12); t.setAttribute('fill',b.hot?'#8C2E23':'#2A2721'); t.textContent=b.k;
  g.appendChild(t);
  g.addEventListener('click',()=>show(b.i)); nodes.appendChild(g);
});
const AR=[
 {x1:195,y1:228,x2:195,y2:118,dash:1,t:'迎',tx:205,ty:172},
 {x1:340,y1:228,x2:318,y2:118,dash:0,t:'弑',tx:352,ty:176},
 {x1:470,y1:228,x2:533,y2:118,dash:0,t:'虏',tx:462,ty:178},
 {x1:505,y1:222,x2:640,y2:114,dash:1,t:'诱杀',tx:584,ty:160},
 {x1:525,y1:250,x2:649,y2:250,dash:0,t:'灭',tx:590,ty:242}
];
AR.forEach(a=>{
  const ln=document.createElementNS(NS,'line');
  ln.setAttribute('x1',a.x1); ln.setAttribute('y1',a.y1); ln.setAttribute('x2',a.x2); ln.setAttribute('y2',a.y2);
  ln.setAttribute('stroke','#8C2E23'); ln.setAttribute('stroke-width',1.2);
  if(a.dash) ln.setAttribute('stroke-dasharray','5 4');
  arrows.appendChild(ln);
  const t=document.createElementNS(NS,'text');
  t.setAttribute('x',a.tx); t.setAttribute('y',a.ty); t.setAttribute('font-size',10); t.setAttribute('fill','#8C2E23');
  t.textContent=a.t; arrows.appendChild(t);
});
[ [250,250,285,250],[395,250,415,250] ].forEach(p=>{
  const ln=document.createElementNS(NS,'line');
  ln.setAttribute('x1',p[0]); ln.setAttribute('y1',p[1]); ln.setAttribute('x2',p[2]); ln.setAttribute('y2',p[3]);
  ln.setAttribute('stroke','#3B3630'); ln.setAttribute('stroke-width',1.1); ln.setAttribute('stroke-dasharray','5 4');
  arrows.appendChild(ln);
});
function show(i){const d=DATA[i];const note=document.getElementById('note');
  note.innerHTML='<b>'+d.k+'</b><br><span style="color:#3B3630">'+d.say+'</span>';}
show(1);
"""

ZY_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="panels" viewBox="0 34 760 344" style="width:100%;height:344px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="74" width="228" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="96" font-size="10" fill="#8C2E23">一　六百里</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="92" cy="158" r="8"/><path d="M92 144 L92 136 M84 136 L100 136"/>
      <path d="M80 170 L104 170 L99 222 L85 222 Z"/><path d="M80 178 L70 200 M104 178 L114 200"/>
      <circle cx="182" cy="164" r="8"/><path d="M182 150 L182 142"/>
      <path d="M170 176 L194 176 L189 222 L175 222 Z"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <rect x="122" y="176" width="30" height="30"/>
      <path d="M122 186 L152 186 M122 196 L152 196"/>
    </g>
    <text x="137" y="224" text-anchor="middle" font-size="9" fill="#8C2E23">六百里</text>
    <text x="92" y="248" text-anchor="middle" font-size="9" fill="#7C6D5C">张仪</text>
    <text x="182" y="248" text-anchor="middle" font-size="9" fill="#7C6D5C">怀王</text>
    <text x="142" y="278" text-anchor="middle" font-size="9" fill="#7C6D5C">请先绝齐，地可复得</text>
    <text x="142" y="300" text-anchor="middle" font-size="9" fill="#7C6D5C">「商於之地六百里」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="74" width="228" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="96" font-size="10" fill="#8C2E23">二　详醉</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M300 186 L344 186 L344 216 L300 216 Z"/>
      <line x1="300" y1="200" x2="282" y2="200"/>
      <circle cx="312" cy="234" r="14"/><circle cx="312" cy="234" r="2"/>
      <circle cx="352" cy="234" r="14"/><circle cx="352" cy="234" r="2"/>
      <path d="M312 220 L344 220"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <circle cx="404" cy="208" r="6"/>
      <path d="M400 216 Q410 220 418 216"/>
      <path d="M418 216 L432 212"/>
    </g>
    <text x="322" y="266" text-anchor="middle" font-size="9" fill="#7C6D5C">车</text>
    <text x="404" y="240" text-anchor="middle" font-size="9" fill="#8C2E23">详醉</text>
    <text x="360" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">称病不出三月，地不可得</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="74" width="228" height="248" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="96" font-size="10" fill="#8C2E23">三　六里</text>
    <g fill="none" stroke="#3B3630" stroke-width="1.1">
      <line x1="540" y1="196" x2="700" y2="196"/>
      <path d="M540 188 L540 204 M700 188 L700 204"/>
      <path d="M560 190 L560 202 M580 190 L580 202 M600 190 L600 202 M620 190 L620 202 M640 190 L640 202 M660 190 L660 202 M680 190 L680 202"/>
    </g>
    <text x="620" y="182" text-anchor="middle" font-size="9" fill="#8C2E23">广袤六里</text>
    <text x="620" y="220" text-anchor="middle" font-size="9" fill="#3B3630">一尺之量</text>
    <text x="620" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">臣所命者六百里，不闻六里</text>
  </g>
  <line x1="28" y1="350" x2="732" y2="350" stroke="#D8D1C3"/>
  <text x="28" y="372" font-size="9.5" fill="#7C6D5C">点任一格，见《楚世家》本文；一诺之地，缩了一百倍</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

ZY_JS = r"""
const svg=document.getElementById('panels'),note=document.getElementById('note');
function show(i){const d=DATA[i];note.innerHTML='<b>'+d.k+'</b><br><span style="color:#3B3630">'+d.say+'</span>';}
svg.addEventListener('click',e=>{const g=e.target.closest?e.target.closest('g[data-i]'):null;if(g)show(+g.getAttribute('data-i'));});
show(2);
"""

SD_HTML = r"""
<div style="max-width:830px;margin:0 auto">
<svg id="sd" viewBox="0 0 760 440" style="width:100%;height:440px;display:block">
  <text x="26" y="30" font-size="10.5" fill="#7C6D5C">楚之三次伸手向鼎：一次问轻重，一次求分器，一次谋图周</text>
  <g id="cards"></g>
  <g id="ding" stroke="#1B1A17" stroke-width="1.4" fill="none">
    <path d="M332 178 L332 154 L352 154 L352 178"/>
    <path d="M398 178 L398 154 L418 154 L418 178"/>
    <path d="M320 178 Q372 166 424 178 L414 268 Q372 282 330 268 Z"/>
    <path d="M330 268 L338 330 M372 274 L372 334 M414 268 L408 330"/>
    <path d="M334 196 L410 196 M332 208 L412 208"/>
    <path d="M340 226 Q352 218 364 226 T388 226 M340 244 Q352 236 364 244 T388 244"/>
    <path d="M352 196 L352 208 M372 196 L372 208 M392 196 L392 208"/>
  </g>
  <text x="372" y="356" text-anchor="middle" font-size="10.5" fill="#1B1A17">周鼎</text>
  <text x="26" y="390" font-size="10" fill="#8C2E23">王孙满曰：在德不在鼎。德之休明，虽小必重；其奸回昏乱，虽大必轻。鼎之轻重，未可问也。</text>
  <text x="26" y="414" font-size="9.5" fill="#7C6D5C">点一卡，见《楚世家》本文；三问而鼎终不落楚</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

SD_JS = r"""
const NS="http://www.w3.org/2000/svg";
const CARDS=[
 {x:22,y:120,w:212,h:78,tx:340,ty:220},
 {x:526,y:66,w:212,h:78,tx:426,ty:186},
 {x:526,y:246,w:212,h:78,tx:426,ty:272}
];
const cards=document.getElementById("cards");
DATA.forEach((d,i)=>{
  const c=CARDS[i];
  const ln=document.createElementNS(NS,"line");
  ln.setAttribute("x1", c.x<380? c.x+c.w : c.x);
  ln.setAttribute("y1", c.y+c.h/2);
  ln.setAttribute("x2", c.tx); ln.setAttribute("y2", c.ty);
  ln.setAttribute("stroke","#B9B1A3"); ln.setAttribute("stroke-width",.9); ln.setAttribute("stroke-dasharray","4 4");
  cards.appendChild(ln);
  const g=document.createElementNS(NS,"g"); g.setAttribute("cursor","pointer");
  const r=document.createElementNS(NS,"rect");
  r.setAttribute("x",c.x); r.setAttribute("y",c.y); r.setAttribute("width",c.w); r.setAttribute("height",c.h);
  r.setAttribute("fill","#8C2E23"); r.setAttribute("fill-opacity",.05);
  r.setAttribute("stroke","#8C2E23"); r.setAttribute("stroke-width",1.1); g.appendChild(r);
  const t1=document.createElementNS(NS,"text");
  t1.setAttribute("x",c.x+15); t1.setAttribute("y",c.y+30); t1.setAttribute("font-size",13); t1.setAttribute("fill","#8C2E23");
  t1.textContent=d.k; g.appendChild(t1);
  const t2=document.createElementNS(NS,"text");
  t2.setAttribute("x",c.x+15); t2.setAttribute("y",c.y+54); t2.setAttribute("font-size",10); t2.setAttribute("fill","#3B3630");
  t2.textContent=d.y+"　"+d.say.slice(0,12)+"…"; g.appendChild(t2);
  g.addEventListener("click",()=>show(i)); cards.appendChild(g);
});
function show(i){const d=DATA[i];document.getElementById("note").innerHTML=
 "<b>"+d.k+"</b>　<span style=\'color:#8C2E23\'>"+d.y+"</span><br><span style=\'color:#3B3630\'>"+d.say+"</span>";}
show(0);
"""

def sh037_sijiang():
    return page("卫之四降", "世家七　卫康叔世家　卫公—卫侯—卫君—庶人　爵降而祀不绝", SJ2_HTML,
                "const DATA=" + json.dumps([
                    {"k": "卫公", "sub": "康叔受封，周公申告《康诰》《酒诰》《梓材》", "y": "周初",
                     "say": "卫康叔名封，周武王同母少弟也。周公惧康叔齿少，申告之曰：必求殷之贤人君子长者，问其先殷所以兴、所以亡，而务爱民。康叔之国，能和集其民，民大说。"},
                    {"k": "更贬号曰侯", "sub": "成侯十六年，卫事秦而自贬", "y": "前356",
                     "say": "成侯十一年，公孙鞅入秦。十六年，卫更贬号曰侯。"},
                    {"k": "更贬号曰君", "sub": "嗣君五年，独有濮阳", "y": "前320",
                     "say": "嗣君五年，更贬号曰君，独有濮阳。"},
                    {"k": "废为庶人", "sub": "君角二十一年，二世废之，卫绝祀", "y": "前209",
                     "say": "元君十四年，秦拔魏东地，徙卫野王县。君角九年，秦并天下，立为始皇帝。二十一年，二世废君角为庶人，卫绝祀。"},
                ], ensure_ascii=False) + ";\n" + SJ2_JS,
                height=470, tip="卫之四降：公—侯—君—庶人；爵愈降而祀愈长，至秦二世乃绝")


SJ2_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="steps" viewBox="0 0 760 440" style="width:100%;height:440px;display:block">
  <text x="70" y="34" font-size="10.5" fill="#7C6D5C">卫之四降：爵愈降，祀愈长——至秦二世二十一年乃绝</text>
  <g id="nodes"></g>
  <text x="70" y="424" font-size="9.5" fill="#7C6D5C">点一阶，见《卫康叔世家》本文</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

SJ2_JS = r"""
const NS='http://www.w3.org/2000/svg';
const COL=['#2A2721','#4A4238','#6E3A2E','#8C2E23'];
const ROWS=[[70,644,84],[120,590,164],[170,530,244],[220,470,324]];
const nodes=document.getElementById('nodes');
DATA.forEach((d,i)=>{
  const [x,right,y]=ROWS[i], w=right-x, col=COL[i];
  const g=document.createElementNS(NS,'g'); g.setAttribute('cursor','pointer');
  const r=document.createElementNS(NS,'rect');
  r.setAttribute('x',x); r.setAttribute('y',y); r.setAttribute('width',w); r.setAttribute('height',62);
  r.setAttribute('fill',col); r.setAttribute('fill-opacity',.06);
  r.setAttribute('stroke',col); r.setAttribute('stroke-width',1.2); g.appendChild(r);
  const t1=document.createElementNS(NS,'text');
  t1.setAttribute('x',x+18); t1.setAttribute('y',y+27); t1.setAttribute('font-size',14);
  t1.setAttribute('fill',col); t1.textContent=d.k; g.appendChild(t1);
  const t2=document.createElementNS(NS,'text');
  t2.setAttribute('x',x+18); t2.setAttribute('y',y+48); t2.setAttribute('font-size',9.5);
  t2.setAttribute('fill','#3B3630'); t2.textContent=d.sub; g.appendChild(t2);
  const t3=document.createElementNS(NS,'text');
  t3.setAttribute('x',right-14); t3.setAttribute('y',y+40); t3.setAttribute('text-anchor','end');
  t3.setAttribute('font-size',10); t3.setAttribute('fill',col); t3.textContent=d.y; g.appendChild(t3);
  g.addEventListener('click',()=>show(i));
  nodes.appendChild(g);
});
function show(i){const d=DATA[i];const note=document.getElementById('note');
  note.innerHTML='<b>'+d.k+'</b>　<span style="color:#8C2E23">'+d.y+'</span><br><span style="color:#3B3630">'+d.say+'</span>';}
show(3);
"""


def sh038_sanren():
    return page("殷有三仁", "世家八　宋微子世家　微子去之　箕子为之奴　比干谏而死", SR_HTML,
                "const DATA=" + json.dumps([
                    {"k": "一　微子去之", "say": "微子度纣终不可谏，乃问于太师、少师。太师曰：今诚得治国，国治身死不恨；为死，终不得治，不如去。遂亡。"},
                    {"k": "二　箕子为之奴", "say": "纣为淫泆，箕子谏不听。人或曰可以去矣。箕子曰：为人臣谏不听而去，是彰君之恶而自说于民，吾不忍为也。乃被发详狂而为奴，遂隐而鼓琴以自悲。"},
                    {"k": "三　比干谏而死", "say": "比干曰：君有过而不以死争，则百姓何辜！乃直言谏纣。纣怒曰：吾闻圣人之心有七窍，信有诸乎？乃遂杀王子比干，刳视其心。"},
                ], ensure_ascii=False) + ";\n" + SR_JS,
                height=420, tip="三格：去、奴、死；点一格见本文")


def sh038_shiluan():
    return page("宋之十世不宁", "世家八　宋微子世家　宣公让弟而乱十世　让一而争十", SL_HTML,
                "const DATA=" + json.dumps([
                    {"k":"宣公","e":"","say":"宣公有太子与夷。十九年，宣公病，让其弟和，曰：父死子继，兄死弟及，天下通义也。我其立和。和亦三让而受之。"},
                    {"k":"穆公和","e":"让","say":"穆公九年，病，召大司马孔父曰：先君舍太子与夷而立我，我不敢忘。我死，必立与夷也。君子曰：宋宣公可谓知人矣，立其弟以成义，然卒其子复享之。"},
                    {"k":"殇公与夷","e":"弑","say":"十年，华督攻杀孔父，取其妻。殇公怒，遂弑殇公，而迎穆公子冯于郑而立之，是为庄公。"},
                    {"k":"庄公冯","e":"迎","say":"庄公元年，华督为相。九年，执郑之祭仲，要以立突为郑君。十九年，庄公卒。"},
                    {"k":"湣公捷","e":"弑","say":"十一年秋，湣公与南宫万猎，因博争行，湣公怒，辱之曰：始吾敬若；今若，鲁虏也。万有力，病此言，遂以局杀湣公于蒙泽。"},
                    {"k":"桓公御说","e":"立","say":"萧及宋之诸公子共击杀南宫牛，弑宋新君游而立湣公弟御说，是为桓公。"},
                    {"k":"襄公兹甫","e":"败","say":"冬十一月，襄公与楚成王战于泓。楚人未济，目夷曰：及其未济击之。公不听。已济未陈，又曰可击。公曰：待其已陈。宋师大败，襄公伤股。"},
                    {"k":"成公王臣","e":"继","say":"十四年夏，襄公病伤于泓而竟卒，子成公王臣立。三年，倍楚盟亲晋，以有德于文公也。"},
                    {"k":"昭公杵臼","e":"弑","say":"九年，昭公无道，国人不附。昭公出猎，夫人王姬使卫伯攻杀昭公杵臼。弟鲍革立，是为文公。"},
                    {"k":"文公鲍革","e":"代","say":"文公元年，晋率诸侯伐宋，责以弑君。闻文公定立，乃去。"},
                    {"k":"共公瑕","e":"继","say":"二十二年，文公卒，子共公瑕立。始厚葬。君子讥华元不臣矣。"},
                    {"k":"平公成","e":"乱","say":"司马唐山攻杀太子肥，欲杀华元，华元奔晋，鱼石止之，至河乃还，诛唐山。乃立共公少子成，是为平公。"},
                ], ensure_ascii=False) + ";\n" + SL_JS,
                height=470, tip="十二君一链：让者二，弑者三，乱者二；十世不宁")



def sh039_tongye():
    return page("桐叶封弟", "世家九　晋世家　削桐叶为珪　天子无戏言　封叔虞于唐", TY_HTML,
                "const DATA=" + json.dumps([
                    {"k": "一　削桐叶", "say": "成王与叔虞戏，削桐叶为珪以与叔虞，曰：以此封若。"},
                    {"k": "二　史佚请期", "say": "史佚因请择日立叔虞。成王曰：吾与之戏耳。史佚曰：天子无戏言。言则史书之，礼成之，乐歌之。"},
                    {"k": "三　封唐", "say": "于是遂封叔虞于唐。唐在河、汾之东，方百里，故曰唐叔虞。"},
                ], ensure_ascii=False) + ";\n" + TY_JS,
                height=420, tip="三格：削桐叶、史佚请期、封唐")


def sh039_quwo():
    return page("曲沃代翼", "世家九　晋世家　小宗三世　六十七年　赂王而受命", QW_HTML,
                "const DATA=" + json.dumps([
                    {"k":"文侯仇","say":"穆侯太子仇率其徒袭殇叔而立，是为文侯。文侯十年，周幽王无道，犬戎杀幽王，周东徙。"},
                    {"k":"昭侯伯","say":"昭侯元年，封文侯弟成师于曲沃。曲沃邑大于翼。君子曰：晋之乱其在曲沃矣，末大于本而得民心，不乱何待！"},
                    {"k":"孝侯平","say":"孝侯十五年，曲沃庄伯弑其君晋孝侯于翼。"},
                    {"k":"鄂侯郄","say":"鄂侯六年卒。曲沃庄伯闻晋鄂侯卒，乃兴兵伐晋。周平王使虢公将兵伐曲沃庄伯，庄伯走保曲沃。"},
                    {"k":"哀侯光","say":"哀侯九年，伐晋于汾旁，虏哀侯。晋人乃立哀侯子小子为君，是为小子侯。"},
                    {"k":"小子","say":"晋小子之四年，曲沃武公诱召晋小子杀之。"},
                    {"k":"侯缗","say":"晋侯二十八年，齐桓公始霸。曲沃武公伐晋侯缗，灭之，尽以其宝器赂献于周厘王。"},
                    {"k":"桓叔成师","say":"成师封曲沃，号为桓叔。桓叔是时年五十八矣，好德，晋国之众皆附焉。"},
                    {"k":"曲沃庄伯","say":"孝侯八年，曲沃桓叔卒，子庄伯立。孝侯十五年，曲沃庄伯弑其君晋孝侯于翼。"},
                    {"k":"武公称","say":"曲沃武公已即位三十七年矣，更号曰晋武公。自桓叔初封曲沃以至武公灭晋也，凡六十七岁，而卒代晋为诸侯。"},
                ], ensure_ascii=False) + ";\n" + QW_JS,
                height=470, tip="大宗六君在上，小宗三世在下；五道朱箭为弑夺，终以赂王受命")



XD_HTML = r"""
<div style="max-width:800px;margin:0 auto">
<svg viewBox="0 0 760 390" style="width:100%;height:390px;display:block">
  <g stroke="#1B1A17" stroke-width="1.2" fill="none">
    <path d="M104 74 L656 74 M118 74 L118 334 M642 74 L642 334"/>
    <path d="M380 74 L380 112"/>
    <path d="M364 112 Q380 100 396 112 Q402 150 380 184 Q358 150 364 112 Z"/>
    <path d="M370 122 Q380 116 390 122"/>
  </g>
  <g stroke="#1B1A17" stroke-width="1.1" fill="none">
    <circle cx="380" cy="244" r="9"/>
    <path d="M380 253 L380 258"/>
    <path d="M366 258 L394 258 L402 304 L358 304 Z"/>
    <path d="M366 268 Q356 290 360 304 M394 268 Q404 290 400 304"/>
    <path d="M358 304 L402 304 M368 314 L392 314"/>
  </g>
  <g stroke="#B9B1A3" stroke-width=".9" stroke-dasharray="3 4" fill="none">
    <path d="M380 234 L380 188"/>
    <path d="M296 140 L344 142"/>
    <path d="M472 212 L414 226"/>
    <path d="M256 302 L352 302"/>
    <rect x="344" y="306" width="76" height="16"/>
  </g>
  <g stroke="#1B1A17" stroke-width="1.1" fill="none">
    <rect x="150" y="268" width="104" height="7"/>
    <path d="M158 275 L158 308 M246 275 L246 308"/>
    <path d="M170 268 Q170 254 180 254 Q190 254 190 268"/>
    <path d="M178 268 L182 268"/>
    <path d="M214 268 Q214 254 224 254 Q234 254 234 268"/>
    <path d="M222 268 L226 268"/>
  </g>
  <text x="232" y="140" font-size="10" fill="#8C2E23">置膽於坐</text>
  <text x="474" y="210" font-size="10" fill="#8C2E23">坐臥即仰膽</text>
  <text x="196" y="328" font-size="10" fill="#8C2E23">飲食亦嘗膽</text>
  <text x="380" y="356" text-anchor="middle" font-size="12" fill="#1B1A17">「女忘會稽之恥邪？」</text>
  <text x="380" y="380" text-anchor="middle" font-size="9.5" fill="#7C6D5C">苦身焦思，置膽於坐；身自耕作，夫人自織，食不加肉，衣不重采</text>
</svg>
</div>
"""

SR_HTML = r"""
<div style="max-width:830px;margin:0 auto">
<svg id="sr" viewBox="0 0 760 420" style="width:100%;height:420px;display:block">
  <text x="24" y="28" font-size="10.5" fill="#7C6D5C">越既平吳，四人之終：一自裁、一賜劍、一賜劍、一浮海</text>
  <g id="cards"></g>
  <g id="glyphs" stroke="#1B1A17" stroke-width="1.1" fill="none">
    <path d="M284 96 L318 92 L316 146 L282 150 Z M290 102 L288 144 M302 99 L300 145"/>
    <g transform="translate(676,118) rotate(22)">
      <path d="M-1.5 -26 L1.5 -26 L2 0 L-2 0 Z"/>
      <path d="M-8 0 L8 0"/>
      <path d="M-1.5 0 L-1.5 12 L1.5 12 L1.5 0"/>
      <circle cx="0" cy="15" r="2.6"/>
    </g>
    <ellipse cx="700" cy="104" rx="8" ry="4.5"/><circle cx="700" cy="104" r="1.4"/>
    <g transform="translate(302,264) rotate(-22)">
      <path d="M-1.5 -26 L1.5 -26 L2 0 L-2 0 Z"/>
      <path d="M-8 0 L8 0"/>
      <path d="M-1.5 0 L-1.5 12 L1.5 12 L1.5 0"/>
      <circle cx="0" cy="15" r="2.6"/>
    </g>
    <rect x="322" y="238" width="18" height="50"/>
    <path d="M322 252 L340 252 M322 266 L340 266 M322 280 L340 280"/>
    <path d="M650 282 Q676 300 702 282 M662 282 L690 282 M668 275 L668 282 M684 275 L684 282"/>
  </g>
  <text x="24" y="372" font-size="10" fill="#8C2E23">范蠡曰：蜚鳥盡，良弓藏；狡兔死，走狗烹。越王為人長頸鳥喙，可與共患難，不可與共樂。</text>
  <text x="24" y="398" font-size="9.5" fill="#7C6D5C">點一卡，見《越王句踐世家》本文；四人同功不同終</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

SR_JS = r"""
const NS="http://www.w3.org/2000/svg";
const POS=[{x:24,y:58},{x:400,y:58},{x:24,y:204},{x:400,y:204}];
const cards=document.getElementById("cards");
DATA.forEach((d,i)=>{
  const c=POS[i], w=336, h=126;
  const g=document.createElementNS(NS,"g"); g.setAttribute("cursor","pointer");
  const r=document.createElementNS(NS,"rect");
  r.setAttribute("x",c.x); r.setAttribute("y",c.y); r.setAttribute("width",w); r.setAttribute("height",h);
  r.setAttribute("fill","#8C2E23"); r.setAttribute("fill-opacity",.05);
  r.setAttribute("stroke","#8C2E23"); r.setAttribute("stroke-width",1.1); g.appendChild(r);
  const t1=document.createElementNS(NS,"text");
  t1.setAttribute("x",c.x+16); t1.setAttribute("y",c.y+30); t1.setAttribute("font-size",14); t1.setAttribute("fill","#8C2E23");
  t1.textContent=d.k; g.appendChild(t1);
  const t2=document.createElementNS(NS,"text");
  t2.setAttribute("x",c.x+16); t2.setAttribute("y",c.y+54); t2.setAttribute("font-size",10); t2.setAttribute("fill","#1B1A17");
  t2.textContent=d.end; g.appendChild(t2);
  const t3=document.createElementNS(NS,"text");
  t3.setAttribute("x",c.x+16); t3.setAttribute("y",c.y+78); t3.setAttribute("font-size",10); t3.setAttribute("fill","#3B3630");
  t3.textContent=d.line; g.appendChild(t3);
  g.addEventListener("click",()=>show(i)); cards.appendChild(g);
});
function show(i){const d=DATA[i];document.getElementById("note").innerHTML=
 "<b>"+d.k+"</b>　<span style=\'color:#8C2E23\'>"+d.end+"</span><br><span style=\'color:#3B3630\'>"+d.say+"</span>";}
show(3);
"""


HQ_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="panels" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　誓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M48 128 L48 296 L128 296 L128 128"/>
      <path d="M48 128 L48 116 L64 116 L64 128 M72 128 L72 116 L88 116 L88 128 M96 128 L96 116 L112 116 L112 128"/>
      <path d="M70 296 L70 200 Q88 184 106 200 L106 296"/>
      <circle cx="152" cy="182" r="8"/><path d="M152 168 L152 160"/>
      <path d="M140 194 L164 194 L158 250 L146 250 Z"/>
      <path d="M140 202 L130 226 M164 202 L174 226"/>
      <path d="M166 214 L178 206 L184 224 L172 232 Z"/>
      <circle cx="208" cy="250" r="10"/><circle cx="208" cy="250" r="2"/>
      <circle cx="240" cy="250" r="10"/><circle cx="240" cy="250" r="2"/>
      <path d="M196 214 L248 214 L248 240 L196 240 Z"/>
      <path d="M196 226 L186 230"/>
    </g>
    <text x="88" y="312" text-anchor="middle" font-size="8.5" fill="#7C6D5C">城潁之門</text>
    <text x="222" y="274" text-anchor="middle" font-size="8.5" fill="#7C6D5C">母車</text>
    <text x="142" y="326" text-anchor="middle" font-size="9" fill="#7C6D5C">遷母於城潁　誓曰：不至黃泉，毋相見也</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　獻食</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="318" cy="168" r="9"/><path d="M318 152 L318 144"/>
      <path d="M304 182 L332 182 L325 248 L311 248 Z"/>
      <path d="M304 192 L294 220 M332 192 L342 220"/>
      <circle cx="448" cy="172" r="9"/><path d="M448 156 L448 148"/>
      <path d="M434 186 L462 186 L455 248 L441 248 Z"/>
      <path d="M434 196 L424 222 M462 196 L472 222"/>
      <rect x="350" y="250" width="62" height="7"/>
      <path d="M358 257 L358 282 M404 257 L404 282"/>
      <path d="M368 250 Q368 234 381 234 Q394 234 394 250"/>
      <path d="M373 234 L373 228 M389 234 L389 228"/>
    </g>
    <text x="318" y="272" text-anchor="middle" font-size="9" fill="#7C6D5C">潁考叔</text>
    <text x="448" y="272" text-anchor="middle" font-size="9" fill="#7C6D5C">莊公</text>
    <text x="381" y="296" text-anchor="middle" font-size="8.5" fill="#7C6D5C">食</text>
    <text x="380" y="326" text-anchor="middle" font-size="9" fill="#7C6D5C">臣有母，請君食賜臣母</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　隧</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M532 296 L532 200 Q618 146 704 200 L704 296"/>
      <path d="M556 296 L556 212 Q618 172 680 212 L680 296"/>
      <path d="M532 200 L556 212 M704 200 L680 212"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <circle cx="598" cy="226" r="9"/>
      <path d="M584 240 L612 240 L605 292 L591 292 Z"/>
      <circle cx="644" cy="226" r="9"/>
      <path d="M630 240 L658 240 L651 292 L637 292 Z"/>
    </g>
    <text x="598" y="310" text-anchor="middle" font-size="9" fill="#8C2E23">母</text>
    <text x="644" y="310" text-anchor="middle" font-size="9" fill="#8C2E23">莊公</text>
    <text x="618" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C">穿地至黃泉，隧而相見</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《郑世家》本文；一誓既出，遂穿地及泉</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

HQ_JS = r"""
const svg=document.getElementById("panels"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(2);
"""

SC_HTML = r"""
<div style="max-width:830px;margin:0 auto">
<svg id="sc" viewBox="0 0 760 400" style="width:100%;height:400px;display:block">
  <text x="24" y="28" font-size="10.5" fill="#7C6D5C">子产三相：对季札以礼、对韩宣子以德、对晋平公以博物</text>
  <g id="cards"></g>
  <g stroke="#1B1A17" stroke-width="1.1" fill="none">
    <path d="M112 164 L112 116 L124 102 L136 116 L136 164"/>
    <path d="M124 110 L124 162"/>
    <path d="M106 164 L142 164 L142 172 L106 172 Z"/>
    <path d="M362 168 Q348 142 364 116 Q372 104 380 94 Q390 118 392 136 Q394 156 376 168 Z"/>
    <path d="M376 160 Q366 146 372 132 Q380 146 378 160"/>
    <path d="M356 172 L398 172"/>
    <circle cx="592" cy="116" r="2.6"/><circle cx="618" cy="128" r="2.6"/><circle cx="644" cy="114" r="2.6"/>
    <path d="M592 106 L592 100 M592 126 L592 132 M586 110 L580 106 M598 122 L604 126
          M618 118 L618 112 M618 138 L618 144 M612 122 L606 118 M624 134 L630 138
          M644 104 L644 98 M644 124 L644 130 M638 108 L632 104 M650 120 L656 124"/>
  </g>
  <text x="24" y="352" font-size="10" fill="#8C2E23">「子產仁人，鄭所以存者子產也」　及聞子產死，孔子為泣曰：古之遺愛也</text>
  <text x="24" y="376" font-size="9.5" fill="#7C6D5C">点一卡，见《郑世家》本文；三对一断：礼、德、博物</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

SC_JS = r"""
const NS="http://www.w3.org/2000/svg";
const POS=[{x:24,y:52},{x:280,y:52},{x:536,y:52}];
const cards=document.getElementById("cards");
DATA.forEach((d,i)=>{
  const c=POS[i], w=200, h=250;
  const g=document.createElementNS(NS,"g"); g.setAttribute("cursor","pointer");
  const r=document.createElementNS(NS,"rect");
  r.setAttribute("x",c.x); r.setAttribute("y",c.y); r.setAttribute("width",w); r.setAttribute("height",h);
  r.setAttribute("fill","#8C2E23"); r.setAttribute("fill-opacity",.05);
  r.setAttribute("stroke","#8C2E23"); r.setAttribute("stroke-width",1.1); g.appendChild(r);
  const t1=document.createElementNS(NS,"text");
  t1.setAttribute("x",c.x+100); t1.setAttribute("y",c.y+186); t1.setAttribute("font-size",14);
  t1.setAttribute("text-anchor","middle"); t1.setAttribute("fill","#8C2E23");
  t1.textContent=d.k; g.appendChild(t1);
  const t2=document.createElementNS(NS,"text");
  t2.setAttribute("x",c.x+100); t2.setAttribute("y",c.y+212); t2.setAttribute("font-size",10.5);
  t2.setAttribute("text-anchor","middle"); t2.setAttribute("fill","#1B1A17");
  t2.textContent=d.line; g.appendChild(t2);
  const t3=document.createElementNS(NS,"text");
  t3.setAttribute("x",c.x+100); t3.setAttribute("y",c.y+234); t3.setAttribute("font-size",9.5);
  t3.setAttribute("text-anchor","middle"); t3.setAttribute("fill","#3B3630");
  t3.textContent=d.q; g.appendChild(t3);
  g.addEventListener("click",()=>show(i)); cards.appendChild(g);
});
function show(i){const d=DATA[i];document.getElementById("note").innerHTML=
 "<b>"+d.k+"</b>　<span style='color:#8C2E23'>"+d.line+"</span><br><span style='color:#3B3630'>"+d.say+"</span>";}
show(0);
"""


XG_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="xg" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　下宮</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 146 L142 112 L240 146"/>
      <path d="M52 146 L52 288 M232 146 L232 288"/>
      <path d="M36 288 L248 288"/>
      <path d="M96 288 L96 196 L142 178 L188 196 L188 288"/>
      <path d="M142 196 L142 288"/>
      <path d="M96 240 L188 240"/>
      <path d="M62 300 L62 196 L78 196 L78 300" stroke-width="1"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <path d="M148 298 L204 298 M148 302 L204 302"/>
      <path d="M148 298 L138 300 L148 302"/>
      <path d="M206 302 L206 292 M214 292 L214 312 M210 292 L210 312"/>
    </g>
    <text x="142" y="306" text-anchor="middle" font-size="8.5" fill="#7C6D5C">下宮</text>
    <text x="142" y="326" text-anchor="middle" font-size="9" fill="#7C6D5C">屠岸賈不請而攻趙氏，滅其族</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　藏孤</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 292 Q306 206 336 246 Q366 186 396 246 Q426 202 458 292"/>
      <path d="M356 292 L356 236 Q380 218 404 236 L404 292"/>
      <circle cx="330" cy="226" r="8"/><path d="M330 212 L330 204"/>
      <path d="M318 236 L342 236 L336 288 L324 288 Z"/>
      <path d="M318 244 L308 268 M342 244 L352 268"/>
      <path d="M346 258 Q360 250 374 258 Q374 276 360 276 Q346 276 346 258 Z" stroke="#8C2E23"/>
      <path d="M360 250 L360 244" stroke="#8C2E23"/>
      <circle cx="424" cy="226" r="8"/><path d="M424 212 L424 204"/>
      <path d="M412 236 L436 236 L430 288 L418 288 Z"/>
      <path d="M412 244 L402 268 M436 244 L446 268"/>
    </g>
    <text x="330" y="302" text-anchor="middle" font-size="9" fill="#7C6D5C">公孫杵臼</text>
    <text x="424" y="302" text-anchor="middle" font-size="9" fill="#7C6D5C">程嬰</text>
    <text x="390" y="256" font-size="8" fill="#8C2E23">孤</text>
    <text x="380" y="326" text-anchor="middle" font-size="9" fill="#8C2E23">死易，立孤難耳</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　復立</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M516 152 L618 120 L720 152"/>
      <path d="M524 152 L524 288 M712 152 L712 288"/>
      <path d="M508 288 L728 288"/>
      <circle cx="588" cy="204" r="8"/><path d="M588 190 L588 182"/>
      <path d="M576 214 L600 214 L594 276 L582 276 Z"/>
      <path d="M576 222 L566 250 M600 222 L610 250"/>
      <path d="M648 208 L674 208 L674 232 L648 232 Z"/>
      <path d="M654 232 L654 262 M668 232 L668 262"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <circle cx="660" cy="190" r="8"/>
      <path d="M648 200 L672 200 L666 262 L654 262 Z"/>
      <path d="M648 208 L640 232 M672 208 L680 232"/>
      <path d="M676 234 L676 292"/>
      <path d="M668 234 L684 234 M672 226 L672 234 M680 226 L680 234"/>
    </g>
    <text x="588" y="298" text-anchor="middle" font-size="9" fill="#7C6D5C">趙武</text>
    <text x="660" y="298" text-anchor="middle" font-size="9" fill="#8C2E23">程嬰</text>
    <text x="618" y="326" text-anchor="middle" font-size="9" fill="#8C2E23">我將下報趙宣孟與公孫杵臼</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《赵世家》本文；下宫一难，程婴杵臼以两命换一孤</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

XG_JS = HQ_JS.replace('document.getElementById("panels")','document.getElementById("xg")').replace('show(2);','show(0);')

HF_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="hf" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　大朝信宮</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 150 L142 116 L240 150"/>
      <path d="M56 150 L56 286 M228 150 L228 286"/>
      <path d="M40 286 L244 286"/>
      <circle cx="118" cy="198" r="8"/><path d="M118 184 L118 176"/>
      <path d="M106 208 L130 208 L124 268 L112 268 Z"/>
      <path d="M106 216 L96 244 M130 216 L140 244"/>
      <circle cx="198" cy="206" r="8"/><path d="M198 192 L198 184"/>
      <path d="M186 216 L210 216 L204 268 L192 268 Z"/>
      <path d="M186 224 L176 250 M210 224 L220 250"/>
      <path d="M138 214 L152 214 L152 242 L138 242 Z"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <path d="M60 206 L60 244 L74 244 L74 206 Z"/>
      <path d="M64 210 L70 210 M64 218 L70 218 M64 226 L70 226"/>
    </g>
    <text x="118" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">武靈王</text>
    <text x="198" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">肥義</text>
    <text x="142" y="326" text-anchor="middle" font-size="9" fill="#8C2E23">今吾將胡服騎射以教百姓</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　公子成家</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 154 L380 122 L484 154"/>
      <path d="M288 154 L288 286 M472 154 L472 286"/>
      <path d="M272 286 L488 286"/>
      <circle cx="332" cy="204" r="8"/><path d="M332 190 L332 182"/>
      <path d="M320 214 L344 214 L338 274 L326 274 Z"/>
      <path d="M320 222 L310 248 M344 222 L354 248"/>
      <circle cx="430" cy="208" r="8"/><path d="M430 194 L430 186"/>
      <path d="M418 218 L442 218 L436 274 L424 274 Z"/>
      <path d="M418 226 L408 250 M442 226 L452 250"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <path d="M374 196 L374 246"/>
      <path d="M360 196 L388 196 L388 214 L360 214 Z"/>
      <path d="M366 214 L366 240 M382 214 L382 240"/>
      <path d="M372 246 L366 254 M376 246 L382 254"/>
    </g>
    <text x="332" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">武靈王</text>
    <text x="430" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">公子成</text>
    <text x="374" y="188" text-anchor="middle" font-size="8" fill="#8C2E23">胡服</text>
    <text x="380" y="326" text-anchor="middle" font-size="9" fill="#8C2E23">服者所以便用，禮者所以便事</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　沙丘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M516 286 L516 150 L720 150 L720 286"/>
      <path d="M516 178 L720 178"/>
      <path d="M546 178 L546 200 M576 178 L576 200 M606 178 L606 200 M636 178 L636 200 M666 178 L666 200 M696 178 L696 200"/>
      <path d="M600 214 Q620 202 640 214 Q640 234 620 234 Q600 234 600 214 Z"/>
      <path d="M612 206 L612 198 M628 206 L628 198"/>
      <circle cx="660" cy="236" r="8"/><path d="M660 222 L660 214"/>
      <path d="M648 246 L672 246 L666 288 L654 288 Z"/>
      <path d="M648 254 L620 232 M672 254 L684 244"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <circle cx="614" cy="220" r="2"/><circle cx="626" cy="220" r="2"/>
    </g>
    <text x="620" y="196" text-anchor="middle" font-size="8" fill="#7C6D5C">爵鷇</text>
    <text x="660" y="304" text-anchor="middle" font-size="9" fill="#8C2E23">主父</text>
    <text x="618" y="326" text-anchor="middle" font-size="9" fill="#8C2E23">探爵鷇而食之，三月餘而餓死</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《赵世家》本文；一变服，一变礼，一变父子</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

HF_JS = XG_JS.replace('"xg"','"hf"').replace('show(0);','show(1);')


def sh042_huangquan():
    return page("黄泉见母", "世家十二　鄭世家　遷母城潁　潁考叔獻食　穿地及泉", HQ_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　誓","say":"莊公遷其母武姜於城潁，誓言曰：不至黃泉，毋相見也。居歲餘，已悔思母。"},
                    {"k":"二　獻食","say":"潁谷之考叔有獻於公，公賜食。考叔曰：臣有母，請君食賜臣母。莊公曰：我甚思母，惡負盟，柰何？考叔曰：穿地至黃泉，則相見矣。"},
                    {"k":"三　隧","say":"於是遂從之，見母。莊公入而賦：大隧之中，其樂也融融。姜出而賦：大隧之外，其樂也泄泄。遂為母子如初。"},
                ], ensure_ascii=False) + ";\n" + HQ_JS,
                height=520, tip="三格：一誓、一獻、一隧；誓在口，泉在地")


def sh042_zichan():
    return page("子产三对", "世家十二　鄭世家　季札告以禮　韓宣子問以德　平公疾非神祟", SC_HTML,
                "const DATA=" + json.dumps([
                    {"k":"对季札　礼","line":"子为政，必以礼","q":"不然，郑将败","say":"吴使延陵季子于郑，见子产如旧交，谓子产曰：郑之执政者侈，难将至，政将及子。子为政，必以礼；不然，郑将败。子产厚遇季子。"},
                    {"k":"对韩宣子　德","line":"为政必以德","q":"毋忘所以立　郑火，不如修德","say":"四年，晋昭公卒，其六卿强，公室卑。子产谓韩宣子曰：为政必以德，毋忘所以立。六年，郑火，公欲禳之。子产曰：不如修德。"},
                    {"k":"对平公　博物","line":"疾非神祟","q":"饮食哀乐女色所生也","say":"郑使子产于晋，问平公疾。平公曰：卜而曰实沈、台骀为祟。子产对以实沈为参神、台骀为汾洮神，然后曰：若君疾，饮食哀乐女色所生也。平公及叔向曰：善，博物君子也！"},
                ], ensure_ascii=False) + ";\n" + SC_JS,
                height=580, tip="三卡：礼、德、博物；孔子闻其死，泣曰古之遗爱")


def sh041_xuandan():
    return page("悬胆", "世家十一　越王句踐世家　置膽於坐　坐臥仰膽　飲食嘗膽", XD_HTML,
                height=580, tip="一梁一胆一人：胆悬于坐，仰而尝之")


def sh041_sizhiren():
    return page("四人之终", "世家十一　越王句踐世家　夫差自裁　子胥屬鏤　文種賜劍　范蠡浮海", SR_HTML,
                "const DATA=" + json.dumps([
                    {"k":"吳王夫差","end":"自裁","line":"吾無面以見子胥也","say":"越復棲吳王於姑蘇之山，吳王使公孫雄肉袒膝行請成；句踐不忍，范蠡鼓進兵。吳王謝曰：吾老矣，不能事君王。遂自殺。乃蔽其面，曰：吾無面以見子胥也！"},
                    {"k":"伍子胥","end":"賜屬鏤劍","line":"必取吾眼置吳東門","say":"子胥諫釋齊先越，吳王弗聽；太宰嚭讒之，王使子胥於齊，聞其託子於鮑氏，乃大怒，使人賜子胥屬鏤劍以自殺。子胥曰：必取吾眼置吳東門，以觀越兵入也！"},
                    {"k":"大夫種","end":"賜劍","line":"七術用三，其四在子","say":"范蠡遺種書曰：蜚鳥盡，良弓藏；狡兔死，走狗烹。種見書稱病不朝。越王乃賜種劍曰：子教寡人伐吳七術，寡人用其三而敗吳，其四在子，子為我從先王試之。種遂自殺。"},
                    {"k":"范蠡","end":"浮海三徙","line":"所止必成名","say":"范蠡辭句踐曰：君行令，臣行意。乃裝輕寶珠玉，乘舟浮海以行，終不反。止于陶，自謂陶朱公，致貲累巨萬，卒老死于陶。"},
                ], ensure_ascii=False) + ";\n" + SR_JS,
                height=620, tip="四卡并置：自裁、賜劍、賜劍、浮海；同功而不同終")


def sh040_zhangyi():
    return page("张仪欺楚", "世家十　楚世家　商於六百里　详醉坠车　实为六里", ZY_HTML,
                "const DATA=" + json.dumps([
                    {"k": "一　六百里", "say": "张仪谓楚王曰：王为仪闭关而绝齐，今使使者从仪西取秦所分楚商於之地方六百里。怀王大悦，乃置相玺于张仪，日与置酒，宣言吾复得吾商於之地。"},
                    {"k": "二　详醉", "say": "张仪至秦，详醉坠车，称病不出三月，地不可得。楚王曰：仪以吾绝齐为尚薄邪？乃使勇士宋遗北辱齐王。齐王大怒，折楚符而合于秦。"},
                    {"k": "三　六里", "say": "张仪乃起朝，谓楚将军曰：子何不受地？从某至某，广袤六里。楚将军曰：臣之所以见命者六百里，不闻六里。怀王大怒，兴师伐秦。"},
                ], ensure_ascii=False) + ";\n" + ZY_JS,
                height=545, tip="三格：许六百里、详醉不出、实予六里")


def sh040_sanding():
    return page("三问周鼎", "世家十　楚世家　庄王问鼎　灵王求鼎　顷襄图周　鼎不落楚", SD_HTML,
                "const DATA=" + json.dumps([
                    {"k":"庄王问鼎","y":"前606","say":"楚王问鼎小大轻重。王孙满对曰：在德不在鼎……德之休明，虽小必重；其奸回昏乱，虽大必轻。鼎之轻重，未可问也。"},
                    {"k":"灵王求鼎","y":"前530","say":"灵王曰：齐、晋、鲁、卫，其封皆受宝器，我独不。今吾使使周求鼎以为分，其予我乎？"},
                    {"k":"顷襄图周","y":"前281","say":"楚欲与齐、韩连和伐秦，因欲图周。周王赧使武公谓楚相昭子曰：三国以兵割周郊地以便输，而南器以尊楚，臣以为不然。"},
                ], ensure_ascii=False) + ";\n" + SD_JS,
                height=640, tip="一鼎当中，三面伸手：问、求、图；三问而鼎不落楚")



WX_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="wx" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　轼闾</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M56 152 L132 152 M64 152 L64 280 M124 152 L124 280 M56 280 L132 280"/>
      <circle cx="96" cy="208" r="7"/><path d="M96 200 L96 194"/>
      <path d="M84 218 L108 218 L112 262 L80 262 Z"/>
      <path d="M84 226 L74 250 M108 226 L118 250"/>
      <circle cx="200" cy="266" r="16"/><circle cx="200" cy="266" r="4"/>
      <path d="M176 224 L224 224 L224 248 L176 248 Z"/>
      <path d="M184 224 L184 248 M192 224 L192 248 M208 224 L208 248 M216 224 L216 248" stroke-width="0.9"/>
      <path d="M224 238 L246 234 M246 228 L246 240"/>
      <circle cx="200" cy="198" r="7"/><path d="M200 190 L200 184"/>
      <path d="M192 208 L208 208 L204 228 L196 228 Z"/>
      <path d="M208 210 L220 216"/>
      <path d="M212 216 L232 212"/>
    </g>
    <text x="94" y="286" text-anchor="middle" font-size="8.5" fill="#7C6D5C">段干木</text>
    <text x="196" y="296" text-anchor="middle" font-size="8.5" fill="#7C6D5C">文侯</text>
    <text x="142" y="326" text-anchor="middle" font-size="9" fill="#8C2E23">過其閭，未嘗不軾</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　五視</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 152 L380 122 L484 152"/>
      <path d="M288 152 L288 286 M472 152 L472 286"/>
      <path d="M272 286 L488 286"/>
      <circle cx="316" cy="200" r="7"/><path d="M316 192 L316 186"/>
      <path d="M308 210 L324 210 L320 266 L312 266 Z"/>
      <path d="M308 218 L298 242 M324 218 L334 242"/>
      <circle cx="440" cy="200" r="7"/><path d="M440 192 L440 186"/>
      <path d="M432 210 L448 210 L444 266 L436 266 Z"/>
      <path d="M432 218 L422 242 M448 218 L458 242"/>
      <rect x="366" y="252" width="72" height="6"/>
      <path d="M372 258 L372 284 M432 258 L432 284"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <path d="M374 250 L374 224 M386 250 L386 224 M398 250 L398 224 M410 250 L410 224 M422 250 L422 224"/>
      <path d="M374 224 L422 224"/>
    </g>
    <text x="316" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">文侯</text>
    <text x="440" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">李克</text>
    <text x="398" y="216" text-anchor="middle" font-size="8" fill="#8C2E23">五視</text>
    <text x="380" y="326" text-anchor="middle" font-size="9" fill="#8C2E23">五者足以定之矣，何待克哉</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　驕人</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M516 286 L516 200 L720 200"/>
      <circle cx="552" cy="226" r="7"/><path d="M552 218 L552 212"/>
      <path d="M540 236 L564 236 L560 286 L544 286 Z"/>
      <path d="M564 244 L578 240"/>
      <circle cx="620" cy="268" r="15"/><circle cx="620" cy="268" r="4"/>
      <path d="M598 230 L642 230 L642 252 L598 252 Z"/>
      <path d="M642 242 L660 238"/>
      <circle cx="682" cy="222" r="8"/><path d="M682 212 L682 204"/>
      <path d="M669 234 L695 234 L701 286 L663 286 Z"/>
      <path d="M669 244 L650 236 M695 244 L714 232"/>
    </g>
    <text x="552" y="304" text-anchor="middle" font-size="9" fill="#7C6D5C">子擊</text>
    <text x="684" y="306" text-anchor="middle" font-size="9" fill="#7C6D5C">田子方</text>
    <text x="618" y="326" text-anchor="middle" font-size="9" fill="#8C2E23">亦貧賤者驕人耳</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《魏世家》本文；文侯之贤，在轼、在五视、在不以贵骄人</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

WX_JS = r"""
const svg=document.getElementById("wx"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(1);
"""

QF_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="qf" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　邯鄲</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M48 286 L48 196 L60 196 L60 184 L72 184 L72 196 L84 196 L84 184 L96 184 L96 196 L108 196 L108 184 L120 184 L120 196 L132 196 L132 286"/>
      <path d="M76 286 L76 236 Q92 222 108 236 L108 286"/>
      <path d="M150 286 L150 210 M150 210 L164 218 L150 226"/>
      <path d="M186 286 L186 210 M186 210 L200 218 L186 226"/>
      <path d="M222 286 L222 210 M222 210 L236 218 L222 226"/>
      <path d="M140 286 L246 286"/>
    </g>
    <text x="92" y="304" text-anchor="middle" font-size="8.5" fill="#7C6D5C">邯鄲</text>
    <text x="196" y="300" text-anchor="middle" font-size="8.5" fill="#7C6D5C">秦軍</text>
    <text x="142" y="326" text-anchor="middle" font-size="9" fill="#8C2E23">二十年，秦圍邯鄲，無忌救趙</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　矯符</text>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <path d="M320 214 L320 254 L352 254 L352 242 L344 234 L352 226 L352 214 Z"/>
      <path d="M400 214 L400 254 L368 254 L368 242 L376 234 L368 226 L368 214 Z"/>
      <path d="M320 224 L344 224 M400 224 L376 224"/>
    </g>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="330" cy="272" r="8"/><path d="M330 262 L330 254"/>
      <path d="M317 284 L343 284 L337 320 L323 320 Z"/>
      <path d="M317 292 L306 306 M343 292 L354 306"/>
      <circle cx="400" cy="272" r="8"/><path d="M400 262 L400 254"/>
      <path d="M387 284 L413 284 L407 320 L393 320 Z"/>
    </g>
    <text x="330" y="334" text-anchor="middle" font-size="8.5" fill="#7C6D5C">信陵君</text>
    <text x="400" y="334" text-anchor="middle" font-size="8.5" fill="#7C6D5C">晉鄙</text>
    <text x="360" y="206" text-anchor="middle" font-size="9" fill="#8C2E23">符</text>
    <text x="380" y="190" text-anchor="middle" font-size="9" fill="#8C2E23">矯奪將軍晉鄙兵</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　河外</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M530 286 L530 210 M530 210 L546 218 L530 226"/>
      <path d="M566 286 L566 210 M566 210 L582 218 L566 226"/>
      <path d="M602 286 L602 210 M602 210 L618 218 L602 226"/>
      <path d="M638 286 L638 210 M638 210 L654 218 L638 226"/>
      <path d="M520 286 L664 286"/>
      <circle cx="700" cy="238" r="8"/><path d="M700 228 L700 220"/>
      <path d="M688 250 L712 250 L716 286 L684 286 Z"/>
      <path d="M712 250 L724 240"/>
    </g>
    <text x="592" y="304" text-anchor="middle" font-size="8.5" fill="#7C6D5C">五國兵</text>
    <text x="700" y="300" text-anchor="middle" font-size="8.5" fill="#7C6D5C">蒙驁</text>
    <text x="618" y="326" text-anchor="middle" font-size="9" fill="#8C2E23">敗之河外，走蒙驁</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《魏世家》本文；窃符一节本篇只一句，详见卷七十七《魏公子列传》</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

QF_JS = WX_JS.replace('"wx"','"qf"').replace('show(1);','show(1);')


def sh043_xiaogong():
    return page("下宫之难", "世家十三　趙世家　屠岸賈誅趙氏　杵臼程嬰藏孤　趙武復立", XG_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　下宫","say":"晉景公三年，大夫屠岸賈欲誅趙氏，遍告諸將曰：盾雖不知，猶為賊首，以臣弒君，子孫在朝，何以懲罪？韓厥諫不聽，告趙朔趣亡。朔曰：子必不絕趙祀，朔死不恨。賈不請而擅與諸將攻趙氏於下宮，殺趙朔、趙同、趙括、趙嬰齊，皆滅其族。"},
                    {"k":"二　藏孤","say":"趙朔妻有遺腹，走公宮匿，生男。屠岸賈索於宮中，夫人置兒袴中，祝曰：趙宗滅乎，若號；即不滅，若無聲。及索，兒竟無聲。程嬰謂杵臼曰：立孤與死孰難？杵臼曰：死易，立孤難耳。乃取他人嬰兒負之，匿山中；程嬰謬告諸將，攻杵臼，殺之與孤兒，而真孤反在。"},
                    {"k":"三　復立","say":"居十五年，景公疾，卜曰大業之後不遂者為祟。韓厥具以實告，景公乃與韓厥謀立趙孤，名曰武。諸將反與程嬰、趙武攻屠岸賈，滅其族。及趙武冠，程嬰辭曰：我將下報趙宣孟與公孫杵臼。遂自殺。趙武服齊衰三年，世世祠之。"},
                ], ensure_ascii=False) + ";\n" + XG_JS,
                height=620, tip="三格：下宫、藏孤、复立；两命换一孤，一孤续一宗")

def sh043_hufu():
    return page("胡服骑射", "世家十三　趙世家　大朝信宮　公子成家　沙丘宮", HF_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　大朝信宫","say":"十九年春正月，大朝信宫，召肥义与议天下，五日而毕。王曰：吾欲胡服。群臣皆不欲。肥义曰：疑事无功，疑行无名。王曰：虽驱世以笑我，胡地中山吾必有之。于是遂胡服矣。"},
                    {"k":"二　公子成家","say":"王使王绁告公子成，成称疾不从，曰：中国者，聪明徇智之所居，诗书礼乐之所用，今王舍此而袭远方之服，臣愿王图之。王自往请之，曰：服者，所以便用也；礼者，所以便事也。乡异而用变，事异而礼易。成再拜曰：臣敢不听命。乃赐胡服，明日服而朝。"},
                    {"k":"三　沙丘","say":"二十七年，传国于王子何，自号主父。封长子章为代安阳君，章心不服。主父及王游沙丘，异宫，章与田不礼作乱，诈以主父令召王；肥义先入，被杀。公子成、李兑起兵杀章，因围主父宫，令宫中后出者夷。主父欲出不得，又不得食，探爵鷇而食之，三月余而饿死沙丘宫。"},
                ], ensure_ascii=False) + ";\n" + HF_JS,
                height=620, tip="三格：议服、辩服、饿死；一变服而强，一变礼而乱")


HJ_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="hj" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　鞍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="96" cy="248" r="15"/><circle cx="96" cy="248" r="4"/>
      <path d="M74 212 L118 212 L118 234 L74 234 Z"/>
      <path d="M118 224 L134 220"/>
      <circle cx="196" cy="248" r="15"/><circle cx="196" cy="248" r="4"/>
      <path d="M174 212 L218 212 L218 234 L174 234 Z"/>
      <path d="M174 224 L158 220"/>
      <path d="M228 214 L228 160 M228 160 L244 168 L228 176"/>
      <circle cx="156" cy="264" r="6"/>
      <path d="M148 274 L164 274 L160 292 L152 292 Z"/>
    </g>
    <text x="96" y="278" text-anchor="middle" font-size="8.5" fill="#7C6D5C">齊師</text>
    <text x="196" y="278" text-anchor="middle" font-size="8.5" fill="#7C6D5C">晉師</text>
    <text x="156" y="308" text-anchor="middle" font-size="8.5" fill="#8C2E23">逢丑父</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">八百乘敗齊于鞍，獲逢丑父</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　稱功</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 154 L380 124 L484 154"/>
      <path d="M288 154 L288 284 M472 154 L472 284"/>
      <path d="M272 284 L488 284"/>
      <circle cx="320" cy="202" r="7"/><path d="M320 194 L320 188"/>
      <path d="M310 212 L330 212 L326 268 L314 268 Z"/>
      <path d="M330 220 L342 216"/>
      <circle cx="440" cy="202" r="7"/><path d="M440 194 L440 188"/>
      <path d="M430 212 L450 212 L446 268 L434 268 Z"/>
      <path d="M430 220 L418 232"/>
      <rect x="356" y="240" width="60" height="6"/>
      <path d="M362 246 L362 272 M410 246 L410 272"/>
      <path d="M370 238 Q380 224 390 238 Q398 246 390 252 Q380 258 370 252 Q364 246 370 238 Z"/>
    </g>
    <text x="320" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">景公</text>
    <text x="440" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">韓厥</text>
    <text x="386" y="272" text-anchor="middle" font-size="8" fill="#7C6D5C">龜</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">稱趙成季之功，今後無祀</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　復祀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <rect x="540" y="238" width="96" height="42"/>
      <path d="M552 238 L552 280 M564 238 L564 280 M576 238 L576 280 M588 238 L588 280 M600 238 L600 280 M612 238 L612 280 M624 238 L624 280"/>
      <path d="M540 250 L636 250 M540 268 L636 268"/>
      <rect x="664" y="244" width="52" height="38"/>
      <path d="M690 244 L690 282 M664 263 L716 263"/>
      <path d="M672 250 L672 276 M682 250 L682 276 M698 250 L698 276 M708 250 L708 276" stroke-width="0.8"/>
      <path d="M526 286 L724 286"/>
    </g>
    <text x="588" y="300" text-anchor="middle" font-size="8.5" fill="#7C6D5C">冊</text>
    <text x="690" y="300" text-anchor="middle" font-size="8.5" fill="#7C6D5C">阡陌</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">復與故趙氏田邑，續趙氏祀</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《韩世家》本文；韩氏之兴，起于一次称功</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

HJ_JS = r"""
const svg=document.getElementById("hj"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(1);
"""

SD_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="sd" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　太行</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 286 Q70 196 96 226 Q118 240 128 252 Q140 232 156 226 Q186 210 216 286"/>
      <path d="M106 286 L106 224 L116 224 L116 212 L126 212 L126 224 L136 224 L136 212 L146 212 L146 224 L156 224 L156 286"/>
      <path d="M116 286 L116 254 Q131 242 146 254 L146 286"/>
      <path d="M172 286 L172 216 M172 216 L188 224 L172 232"/>
      <path d="M208 286 L208 216 M208 216 L224 224 L208 232"/>
      <path d="M162 286 L236 286"/>
    </g>
    <text x="128" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">太行</text>
    <text x="196" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">秦軍</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">秦擊我於太行，上黨道絕</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　降趙</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M286 286 L286 200 L298 200 L298 188 L310 188 L310 200 L322 200 L322 188 L334 188 L334 200 L346 200 L346 286"/>
      <path d="M302 286 L302 244 Q316 232 330 244 L330 286"/>
      <circle cx="396" cy="208" r="7"/><path d="M396 200 L396 194"/>
      <path d="M386 218 L406 218 L402 268 L390 268 Z"/>
      <path d="M386 226 L376 246 M406 226 L416 246"/>
      <rect x="424" y="216" width="46" height="52"/>
      <path d="M430 224 L430 260 M438 224 L438 260 M446 224 L446 260 M454 224 L454 260 M462 224 L462 260"/>
    </g>
    <text x="318" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">上黨</text>
    <text x="396" y="290" text-anchor="middle" font-size="8.5" fill="#7C6D5C">郡守</text>
    <text x="446" y="290" text-anchor="middle" font-size="8.5" fill="#7C6D5C">降書</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">以上黨郡降趙，十七城嫁禍</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　長平</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 286 Q548 214 584 246 Q620 200 656 246 Q692 218 724 286"/>
      <path d="M512 286 L724 286"/>
      <path d="M540 276 L550 276 M562 280 L572 280 M584 274 L594 274 M606 280 L616 280 M628 274 L638 274 M650 280 L660 280 M672 276 L682 276 M694 278 L704 278"
            stroke-width="0.9"/>
    </g>
    <text x="618" y="302" text-anchor="middle" font-size="9" fill="#8C2E23">四十餘萬</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">秦拔趙上黨，殺馬服子卒</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《韩世家》本文；上党一献，祸嫁于赵，韩亦不免</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

SD_JS = HJ_JS.replace('"hj"','"sd"').replace('show(1);','show(0);')


def sh044_wanwenhou():
    return page("文侯礼贤", "世家十三　魏世家　過段干木之閭而軾　李克五視　田子方驕人", WX_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　轼闾","say":"文侯受子夏经艺，客段干木，过其闾，未尝不轼也。秦尝欲伐魏，或曰：魏君贤人是礼，国人称仁，上下和合，未可图也。文侯由此得誉于诸侯。"},
                    {"k":"二　五视","say":"文侯谓李克曰：家贫则思良妻，国乱则思良相。今所置非成则璜，二子何如？李克曰：居视其所亲，富视其所与，达视其所举，穷视其所不为，贫视其所不取，五者足以定之矣，何待克哉！文侯曰：先生就舍，寡人之相定矣。魏成子为相。"},
                    {"k":"三　骄人","say":"子击逢文侯之师田子方于朝歌，引车避，下谒。田子方不为礼。子击曰：富贵者骄人乎？且贫贱者骄人乎？子方曰：亦贫贱者骄人耳。诸侯而骄人则失其国，大夫而骄人则失其家；贫贱者行不合、言不用，则去之楚越，若脱屣然。子击不怿而去。"},
                ], ensure_ascii=False) + ";\n" + WX_JS,
                height=620, tip="三格：轼闾、五视、骄人；文侯之贤，在其礼与不问")

def sh044_qiefu():
    return page("窃符救赵", "世家十三　魏世家　秦圍邯鄲　矯奪晉鄙兵　河外走蒙驁", QF_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　邯郸","say":"安釐王二十年，秦围邯郸，信陵君无忌矫夺将军晋鄙兵以救赵，赵得全。无忌因留赵。本篇止此一句，其详在《魏公子列传》：侯嬴抱关、如姬窃符、朱亥椎晋鄙。"},
                    {"k":"二　矫符","say":"无忌矫夺晋鄙兵以救赵。符者，君命之半；无忌取符于卧内，合之于将，故曰矫。以君之符，夺君之军，救君之邻——事成则为义，事败则为叛。"},
                    {"k":"三　河外","say":"安釐王三十年，无忌归魏，率五国兵攻秦，败之河外，走蒙骜。魏太子增质于秦，秦怒欲囚之；或为增说秦王，乃止。三十四年，安釐王卒，信陵君无忌卒。"},
                ], ensure_ascii=False) + ";\n" + QF_JS,
                height=620, tip="三格：围邯郸、矫符夺军、河外破秦；符可矫，义不可矫")


CW_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="cw" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　卜卦</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M84 160 L196 160 M84 148 L196 148 M84 136 L196 136"/>
      <path d="M84 124 L132 124 M160 124 L196 124"/>
      <path d="M84 112 L196 112 M84 100 L196 100"/>
      <ellipse cx="96" cy="238" rx="34" ry="20"/>
      <path d="M68 238 L124 238 M96 220 L96 256 M84 224 L108 252 M108 224 L84 252"/>
      <circle cx="192" cy="208" r="7"/><path d="M192 200 L192 194"/>
      <path d="M182 218 L202 218 L198 264 L186 264 Z"/>
      <path d="M182 226 L166 236 M202 226 L218 240"/>
      <rect x="206" y="238" width="26" height="34"/>
      <path d="M212 238 L212 272 M220 238 L220 272 M228 238 L228 272"/>
    </g>
    <circle cx="146" cy="124" r="3.2" fill="#8C2E23" stroke="none"/>
    <text x="146" y="178" text-anchor="middle" font-size="8.5" fill="#7C6D5C">觀之否</text>
    <text x="192" y="288" text-anchor="middle" font-size="9" fill="#7C6D5C">周太史</text>
    <text x="96" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">龜</text>
    <text x="140" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">觀國之光，利用賓于王</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　奔齊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M284 286 L284 212 L294 212 L294 200 L304 200 L304 212 L314 212 L314 200 L324 200 L324 212 L334 212 L334 286"/>
      <path d="M298 286 L298 250 Q309 240 320 250 L320 286"/>
      <circle cx="396" cy="212" r="7"/><path d="M396 204 L396 198"/>
      <path d="M386 222 L406 222 L402 272 L390 272 Z"/>
      <path d="M386 230 L372 246 M406 230 L420 246"/>
      <path d="M348 252 L424 252" stroke-dasharray="7 7"/>
      <path d="M418 246 L430 252 L418 258"/>
      <path d="M446 286 L446 222 M486 286 L486 222"/>
      <path d="M438 222 L494 222"/>
    </g>
    <text x="309" y="302" text-anchor="middle" font-size="9" fill="#7C6D5C">陳</text>
    <text x="396" y="290" text-anchor="middle" font-size="9" fill="#7C6D5C">完</text>
    <text x="466" y="302" text-anchor="middle" font-size="9" fill="#7C6D5C">齊</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">恐禍及己，完故奔齊</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　鳳皇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <ellipse cx="572" cy="238" rx="26" ry="14"/>
      <path d="M548 238 L596 238 M572 224 L572 252 M558 228 L586 248 M586 228 L558 248"/>
      <circle cx="664" cy="212" r="7"/><path d="M664 205 L664 199 M671 209 L676 206"/>
      <path d="M664 219 L664 244 L680 262 M664 226 L690 244"/>
      <path d="M636 228 Q648 210 664 214 Q678 217 675 230 Q667 242 648 240 Q635 237 636 228"/>
      <path d="M677 210 L688 213 L677 217"/>
      <path d="M640 224 Q652 216 664 222 M640 231 Q654 235 670 230"/>
      <path d="M650 240 Q672 260 708 268 M648 238 Q668 264 702 282 M653 236 Q654 260 682 274"/>
      <path d="M656 241 L653 254 M665 240 L667 253"/>
    </g>
    <text x="572" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">懿仲</text>
    <text x="700" y="292" text-anchor="middle" font-size="9" fill="#7C6D5C">鳳</text>
    <text x="616" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">五世其昌，八世莫之與京</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《田敬仲完世家》本文；两次卜筮，一次出奔</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

CW_JS = r"""
const svg=document.getElementById("cw"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(1);
"""

QW_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="qw" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　濟西</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M58 286 L58 208 L68 208 L68 196 L78 196 L78 208 L88 208 L88 196 L98 196 L98 208 L108 208 L108 286"/>
      <path d="M74 286 L74 252 Q83 244 92 252 L92 286"/>
      <path d="M64 226 L84 212 M78 232 L96 220"/>
      <path d="M122 286 L122 204 M122 204 L140 212 L122 220"/>
      <path d="M148 286 L148 210 M148 210 L166 218 L148 226"/>
      <path d="M174 286 L174 204 M174 204 L192 212 L174 220"/>
      <path d="M200 286 L200 210 M200 210 L218 218 L200 226"/>
      <path d="M52 286 L224 286"/>
    </g>
    <text x="83" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">臨菑</text>
    <text x="170" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">五國之師</text>
    <text x="140" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">敗我濟西，樂毅入臨淄</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　愛粟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 286 L282 214 L292 214 L292 202 L302 202 L302 214 L312 214 L312 202 L322 202 L322 214 L332 214 L332 286"/>
      <path d="M296 286 L296 252 Q304 244 312 252 L312 286"/>
      <path d="M356 286 L356 210 M356 210 L374 218 L356 226"/>
      <path d="M390 240 L390 286 M390 240 L408 248 L390 256"/>
      <path d="M420 286 L420 244 L470 244 L470 286"/>
      <path d="M420 244 L445 226 L470 244"/>
      <path d="M428 258 Q432 268 436 258 M444 258 Q448 268 452 258 M458 256 Q462 266 466 256"/>
      <path d="M352 286 L488 286"/>
    </g>
    <text x="298" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">趙</text>
    <text x="374" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">秦</text>
    <text x="445" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">齊粟</text>
    <text x="386" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">脣亡則齒寒，齊王弗聽</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　松柏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="540" cy="216" r="7"/><path d="M540 209 L540 203"/>
      <path d="M530 226 L550 226 L546 278 L534 278 Z"/>
      <path d="M566 286 L584 210" stroke-width="1.2"/>
      <path d="M584 210 L584 226 L604 244 L584 252"/>
      <path d="M566 286 L566 292 M566 286 L578 292"
      <path d="M642 286 L642 240 M630 256 L642 246 L654 256 M628 274 L642 262 L656 274"/>
      <path d="M706 286 L706 238 M692 254 L706 244 L720 254 M690 274 L706 262 L722 274"/>
      <path d="M636 286 L726 286"/>
    </g>
    <text x="548" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">王建</text>
    <text x="594" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">降旗</text>
    <text x="680" y="302" text-anchor="middle" font-size="8.5" fill="#7C6D5C">松柏</text>
    <text x="620" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">不戰以兵降秦，遷之共</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《田敬仲完世家》本文；济西一败，齐不复振</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

QW_JS = CW_JS.replace('"cw"', '"qw"').replace("show(1);", "show(0);")


def sh045_hanjue():
    return page("韩厥存孤", "世家十五　韓世家　鞍之戰　稱趙成季之功　復趙氏田邑", HJ_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　鞍","say":"韩厥，晋景公之三年。景公十一年，厥与郤克将兵八百乘伐齐，败齐顷公于鞍，获逢丑父。于是晋作六卿，而韩厥在一卿之位。"},
                    {"k":"二　称功","say":"晋景公十七年，病，卜大业之不遂者为祟。韩厥称赵成季之功，今后无祀，以感景公。景公问曰：尚有世乎？厥于是言赵武，而复与故赵氏田邑，续赵氏祀。"},
                    {"k":"三　复祀","say":"屠岸贾诛赵氏时，韩厥止贾不听，告赵朔令亡；朔曰：子必能不绝赵祀，死不恨矣。及贾诛赵氏，厥称疾不出。程婴、公孙杵臼之藏赵孤，厥知之。"},
                ], ensure_ascii=False) + ";\n" + HJ_JS,
                height=620, tip="三格：鞍战、称功、复祀；韩氏之兴，起于一次称功")

def sh045_shangdang():
    return page("上党嫁祸", "世家十五　韓世家　秦擊太行　上黨降趙　長平四十萬", SD_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　太行","say":"桓惠王九年，秦拔我陉，城汾旁。十年，秦击我于太行。上党郡守以上党郡降赵——韩不能守，乃以地嫁祸于赵。"},
                    {"k":"二　降赵","say":"上党十七城降赵，赵受之，发兵取上党，廉颇军长平。韩之谋：秦服其劳而赵受其利，祸嫁于邻，己可以少纾。"},
                    {"k":"三　长平","say":"桓惠王十四年，秦拔赵上党，杀马服子卒四十余万于长平。韩嫁祸于赵，赵以四十万人受之；而韩亦不免，二十九年秦拔我十三城，王安九年秦虏王安，韩亡。"},
                ], ensure_ascii=False) + ";\n" + SD_JS,
                height=620, tip="三格：道绝、献地、长平；嫁祸者亦不免于祸")


JG_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="jg" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　黎鉏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 286 L44 160 L128 136 L212 160 L212 286"/>
      <path d="M44 176 L212 176"/>
      <circle cx="86" cy="206" r="7"/><path d="M86 198 L86 192"/>
      <path d="M76 216 L96 216 L92 262 L80 262 Z"/>
      <path d="M96 224 L110 240"/>
      <circle cx="168" cy="206" r="7"/><path d="M168 198 L168 192"/>
      <path d="M158 216 L178 216 L174 262 L162 262 Z"/>
      <path d="M158 224 L146 236 M178 224 L190 236"/>
      <rect x="120" y="240" width="34" height="44"/>
      <path d="M128 240 L128 284 M137 240 L137 284 M146 240 L146 284"/>
    </g>
    <text x="86" y="280" text-anchor="middle" font-size="8.5" fill="#7C6D5C">景公</text>
    <text x="168" y="280" text-anchor="middle" font-size="8.5" fill="#7C6D5C">黎鉏</text>
    <text x="120" y="306" text-anchor="middle" font-size="8.5" fill="#7C6D5C">簡</text>
    <text x="128" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">魯用孔丘，其勢危齊</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　夾谷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 286 L280 262 L300 262 L300 250 L320 250 L320 238 L440 238 L440 250 L460 250 L460 262 L480 262 L480 286"/>
      <circle cx="330" cy="204" r="7"/><path d="M330 196 L330 190"/>
      <path d="M320 214 L340 214 L336 234 L324 234 Z"/>
      <circle cx="418" cy="204" r="7"/><path d="M418 196 L418 190"/>
      <path d="M408 214 L428 214 L424 234 L412 234 Z"/>
      <circle cx="374" cy="188" r="7"/><path d="M374 180 L374 174"/>
      <path d="M364 198 L384 198 L380 234 L368 234 Z"/>
      <path d="M384 202 L392 174 M392 174 L406 182 M364 204 L356 242"/>
      <path d="M462 286 L462 218 M462 218 L484 226 L462 234"/>
      <path d="M290 286 L290 224 M290 224 L308 232 L290 240"/>
      <ellipse cx="404" cy="270" rx="12" ry="7"/>
    </g>
    <text x="330" y="252" text-anchor="middle" font-size="8.5" fill="#7C6D5C">魯君</text>
    <text x="418" y="252" text-anchor="middle" font-size="8.5" fill="#7C6D5C">齊侯</text>
    <text x="374" y="252" text-anchor="middle" font-size="8.5" fill="#7C6D5C">孔子</text>
    <text x="374" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">歷階而登，舉袂而言</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　歸田</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M524 216 L524 184 L548 184 L548 216"/>
      <path d="M524 184 L524 172 M532 184 L532 172 M540 184 L540 172 L548 184 L548 172"/>
      <path d="M530 216 L530 198 Q536 192 542 198 L542 216"/>
      <path d="M562 216 L562 184 L586 184 L586 216"/>
      <path d="M562 184 L562 172 M570 184 L570 172 M578 184 L578 172 L586 184 L586 172"/>
      <path d="M568 216 L568 196 Q574 190 580 196 L580 216"/>
      <path d="M600 216 L600 184 L624 184 L624 216"/>
      <path d="M600 184 L600 172 M608 184 L608 172 M616 184 L616 172 L624 184 L624 172"/>
      <path d="M606 216 L606 198 Q612 192 618 198 L618 216"/>
      <path d="M520 262 L628 262"/>
      <path d="M632 240 L664 240 M656 234 L664 240 L656 246"/>
      <path d="M668 286 L668 214 M668 214 L690 222 L668 230"/>
      <path d="M644 286 L700 286"/>
    </g>
    <text x="546" y="232" text-anchor="middle" font-size="8" fill="#7C6D5C">鄆</text>
    <text x="584" y="232" text-anchor="middle" font-size="8" fill="#7C6D5C">汶陽</text>
    <text x="622" y="232" text-anchor="middle" font-size="8" fill="#7C6D5C">龜陰</text>
    <text x="672" y="304" text-anchor="middle" font-size="8.5" fill="#7C6D5C">魯</text>
    <text x="576" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">歸所侵魯之田以謝過</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《孔子世家》本文；夹谷一会，以礼折齐</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

JG_JS = r"""
const svg=document.getElementById("jg"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(1);
"""

CC_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="cc" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　圍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <ellipse cx="142" cy="216" rx="86" ry="56" stroke-dasharray="8 7"/>
      <circle cx="118" cy="204" r="6"/><path d="M118 197 L118 192"/>
      <path d="M109 213 L127 213 L124 244 L112 244 Z"/>
      <rect x="136" y="222" width="30" height="24"/>
      <path d="M142 222 L142 246 M150 222 L150 246 M158 222 L158 246"/>
      <circle cx="190" cy="204" r="6"/><path d="M190 197 L190 192"/>
      <path d="M181 213 L199 213 L196 244 L184 244 Z"/>
      <circle cx="72" cy="254" r="6"/><path d="M72 247 L72 242"/>
      <path d="M63 263 L81 263 L78 290 L66 290 Z"/>
      <path d="M96 268 L96 232 M96 232 L104 238 L96 244"/>
      <path d="M214 268 L214 232 M214 232 L222 238 L214 244"/>
      <path d="M60 286 L226 286"/>
    </g>
    <text x="118" y="266" text-anchor="middle" font-size="8" fill="#7C6D5C">孔子</text>
    <text x="190" y="266" text-anchor="middle" font-size="8" fill="#7C6D5C">弟子</text>
    <text x="96" y="320" text-anchor="middle" font-size="8" fill="#7C6D5C">徒役</text>
    <text x="150" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">相與發徒役圍孔子於野</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　弦歌</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="352" cy="200" r="7"/><path d="M352 192 L352 186"/>
      <path d="M342 210 L362 210 L358 258 L346 258 Z"/>
      <path d="M342 218 L322 236 M362 218 L380 236"/>
      <path d="M312 240 L396 240 M312 240 L312 260 L396 260 L396 240"/>
      <path d="M318 240 L318 260 M330 240 L330 260 M342 240 L342 260 M354 240 L354 260 M366 240 L366 260 M378 240 L378 260"
            stroke-width="0.8"/>
      <circle cx="300" cy="276" r="6"/><path d="M291 285 L309 285 L306 292 L294 292 Z"/>
      <circle cx="404" cy="276" r="6"/><path d="M395 285 L413 285 L410 292 L398 292 Z"/>
      <path d="M282 292 L428 292"/>
    </g>
    <text x="352" y="276" text-anchor="middle" font-size="8" fill="#7C6D5C">孔子</text>
    <text x="296" y="304" text-anchor="middle" font-size="8" fill="#7C6D5C">從者病</text>
    <text x="406" y="304" text-anchor="middle" font-size="8" fill="#7C6D5C">從者病</text>
    <text x="354" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">講誦弦歌不衰</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　不容</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="560" cy="200" r="7"/><path d="M560 192 L560 186"/>
      <path d="M550 210 L570 210 L566 258 L554 258 Z"/>
      <path d="M570 218 L586 232"/>
      <circle cx="666" cy="204" r="7"/><path d="M666 196 L666 190"/>
      <path d="M656 214 L676 214 L672 258 L660 258 Z"/>
      <path d="M656 222 L642 238 M676 222 L690 238"/>
      <rect x="620" y="228" width="30" height="36"/>
      <path d="M626 228 L626 264 M634 228 L634 264 M642 228 L642 264"/>
      <path d="M532 272 L706 272"/>
    </g>
    <text x="560" y="276" text-anchor="middle" font-size="8" fill="#7C6D5C">孔子</text>
    <text x="666" y="276" text-anchor="middle" font-size="8" fill="#7C6D5C">顏回</text>
    <text x="634" y="286" text-anchor="middle" font-size="8" fill="#7C6D5C">簡</text>
    <text x="620" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">不容何病，不容然後見君子</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《孔子世家》本文；绝粮七日，弦歌不衰</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

CC_JS = JG_JS.replace('"jg"', '"cc"').replace("show(1);", "show(0);")


def sh046_chenwan():
    return page("田氏之兴", "世家十六　田敬仲完世家　觀之否　完奔齊　鳳皇于蜚", CW_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　卜卦","say":"陈完者，陈厉公他之子也。完生，周太史过陈，陈厉公使卜完，卦得观之否：「是为观国之光，利用宾于王。此其代陈有国乎？不在此而在异国乎？非此其身也，在其子孙。若在异国，必姜姓。物莫能两大，陈衰，此其昌乎？」"},
                    {"k":"二　奔齐","say":"宣公二十一年杀其太子御寇，御寇与完相爱，恐祸及己，完故奔齐。齐桓公欲使为卿，辞曰「羁旅之臣幸得免负檐，君之惠也，不敢当高位」，桓公使为工正；敬仲之如齐，以陈字为田氏。"},
                    {"k":"三　凤皇","say":"齐懿仲欲妻完，卜之，占曰「是谓凤皇于蜚，和鸣锵锵。有妫之后，将育于姜。五世其昌，并于正卿。八世之后，莫之与京」，卒妻完。完之奔齐，齐桓公立十四年矣。"},
                ], ensure_ascii=False) + ";\n" + CW_JS,
                height=620, tip="三格：卜卦、奔齐、凤皇；田氏之兴，起于两次卜筮")

def sh046_qiwang():
    return page("齐之亡", "世家十六　田敬仲完世家　濟西之敗　愛粟不救趙　不戰降秦", QW_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　济西","say":"湣王四十年，燕、秦、楚、三晋合谋，各出锐师以伐，败我济西。燕将乐毅遂入临淄，尽取齐之宝藏器；湣王出亡，走莒，楚使淖齿将兵救齐，因相齐湣王，淖齿遂杀湣王而与燕共分齐之侵地卤器。"},
                    {"k":"二　爱粟","say":"王建六年，秦攻赵，齐楚救之。赵无食，请粟于齐，齐不听。周子曰「赵之于齐楚，捍蔽也，犹齿之有唇也，唇亡则齿寒……救赵，高义也；却秦兵，显名也」，齐王弗听。秦破赵于长平四十余万，遂围邯郸。"},
                    {"k":"三　松柏","say":"四十四年，秦兵击齐，齐王听相后胜计，不战，以兵降秦，秦虏王建，迁之共，遂灭齐为郡。齐人歌之曰「松耶柏耶？住建共者客耶」，疾建用客之不详也。"},
                ], ensure_ascii=False) + ";\n" + QW_JS,
                height=620, tip="三格：济西、爱粟、松柏；得齐以德，失齐以吝")


DZ_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dz" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　壟上</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 286 L240 286"/>
      <path d="M40 248 L240 248 M40 256 L240 256" stroke-width="0.8"/>
      <circle cx="76" cy="212" r="7"/><path d="M76 205 L76 200"/>
      <path d="M66 222 L86 222 L82 258 L70 258 Z"/>
      <path d="M66 230 L54 246 M86 230 L96 250"/>
      <path d="M96 250 L108 286 M102 280 L114 282"/>
      <circle cx="166" cy="212" r="7"/><path d="M166 205 L166 200"/>
      <path d="M156 222 L176 222 L172 258 L160 258 Z"/>
      <path d="M156 230 L146 246 M176 230 L186 246"/>
      <path d="M186 246 L198 286 M192 280 L204 282"/>
      <path d="M196 146 Q204 138 212 146 M204 138 L204 143"/>
      <path d="M214 160 Q222 154 230 160"/>
    </g>
    <text x="76" y="278" text-anchor="middle" font-size="8" fill="#7C6D5C">陳涉</text>
    <text x="166" y="278" text-anchor="middle" font-size="8" fill="#7C6D5C">傭者</text>
    <text x="204" y="132" text-anchor="middle" font-size="8" fill="#7C6D5C">鴻鵠</text>
    <text x="130" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">輟耕之壟上，悵恨久之</text>
    <text x="130" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">燕雀安知鴻鵠之志哉</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　大澤鄉</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M294 100 L290 116 M314 96 L310 112 M334 100 L330 116 M354 96 L350 112 M374 100 L370 116 M394 96 L390 112 M414 100 L410 116 M434 96 L430 112 M454 100 L450 116 M474 96 L470 112"
            stroke-width="0.8"/>
      <path d="M280 286 L480 286"/>
      <circle cx="308" cy="212" r="6"/><path d="M308 206 L308 202"/>
      <path d="M300 220 L316 220 L313 250 L303 250 Z"/>
      <circle cx="346" cy="212" r="6"/><path d="M346 206 L346 202"/>
      <path d="M338 220 L354 220 L351 250 L341 250 Z"/>
      <circle cx="384" cy="212" r="6"/><path d="M384 206 L384 202"/>
      <path d="M376 220 L392 220 L389 250 L379 250 Z"/>
      <circle cx="436" cy="206" r="7"/><path d="M436 199 L436 194"/>
      <path d="M426 216 L446 216 L442 258 L430 258 Z"/>
      <path d="M446 222 L466 200" stroke-width="1.3"/>
      <path d="M466 200 L474 208 M466 200 L458 192"/>
      <path d="M300 258 L470 258"/>
      <rect x="410" y="248" width="12" height="10"/>
    </g>
    <text x="346" y="268" text-anchor="middle" font-size="8" fill="#7C6D5C">戍卒九百</text>
    <text x="436" y="276" text-anchor="middle" font-size="8" fill="#7C6D5C">將尉</text>
    <text x="370" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">失期，法皆斬</text>
    <text x="370" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">王侯將相寧有種乎</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　為壇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 286 L520 262 L540 262 L540 250 L560 250 L560 262 L580 262 L580 286"/>
      <circle cx="550" cy="222" r="6"/><path d="M550 216 L550 212"/>
      <path d="M542 230 L558 230 L555 258 L545 258 Z"/>
      <path d="M558 236 L570 250"/>
      <path d="M604 286 L604 178 M604 178 L636 190 L604 202"/>
      <path d="M604 190 L624 196" stroke-width="0.8"/>
      <circle cx="668" cy="230" r="6"/><path d="M668 224 L668 220"/>
      <path d="M660 238 L676 238 L673 268 L663 268 Z"/>
      <path d="M660 246 L648 218 M676 246 L688 218"/>
      <circle cx="706" cy="234" r="6"/><path d="M706 228 L706 224"/>
      <path d="M698 242 L714 242 L711 270 L701 270 Z"/>
      <path d="M698 250 L690 222 M714 250 L722 222"/>
      <path d="M520 286 L724 286"/>
    </g>
    <text x="550" y="276" text-anchor="middle" font-size="8" fill="#7C6D5C">壇</text>
    <text x="620" y="216" text-anchor="middle" font-size="8.5" fill="#7C6D5C">大楚</text>
    <text x="600" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">斬木為兵，揭竿為旗</text>
    <text x="600" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">袒右，稱大楚</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《陈涉世家》本文；戍卒九百，六月而王</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

DZ_JS = r"""
const svg=document.getElementById("dz"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(1);
"""

ZW_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="zw" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　王陳</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 190 L96 158 L148 190"/>
      <path d="M38 190 L154 190"/>
      <path d="M56 190 L56 286 M136 190 L136 286"/>
      <path d="M96 194 Q104 206 96 218 Q88 230 96 242 Q104 254 96 266" stroke-width="0.8"/>
      <path d="M60 194 L60 280 M76 194 L76 280 M116 194 L116 280 M132 194 L132 280" stroke-width="0.8"/>
      <path d="M170 286 L170 212 M216 286 L216 212 M164 212 L222 212"/>
      <circle cx="192" cy="244" r="7"/><path d="M192 237 L192 232"/>
      <path d="M182 254 L202 254 L198 286 L186 286 Z"/>
      <path d="M202 262 L216 256"/>
      <path d="M52 286 L232 286"/>
    </g>
    <text x="96" y="300" text-anchor="middle" font-size="8" fill="#7C6D5C">殿屋帷帳</text>
    <text x="192" y="302" text-anchor="middle" font-size="8" fill="#7C6D5C">故人扣門</text>
    <text x="140" y="320" text-anchor="middle" font-size="9" fill="#8C2E23">夥頤！涉之為王沈沈者</text>
    <text x="140" y="338" text-anchor="middle" font-size="8.5" fill="#7C6D5C">夥涉為王，由陳涉始</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　周文</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 286 L290 200 M290 200 L312 208 L290 216"/>
      <path d="M320 286 L320 206 M320 206 L342 214 L320 222"/>
      <path d="M290 286 L440 286"/>
      <path d="M356 262 L368 246 M368 246 L380 262"/>
      <circle cx="404" cy="228" r="6"/><path d="M404 222 L404 218"/>
      <path d="M396 236 L412 236 L409 262 L399 262 Z"/>
      <path d="M412 244 L426 258"/>
      <path d="M436 264 L452 264" stroke-width="1.3"/>
      <path d="M452 264 L460 258"/>
      <path d="M424 262 L440 250 M424 262 L440 274"/>
      <path d="M440 262 L462 286"/>
    </g>
    <text x="316" y="276" text-anchor="middle" font-size="8" fill="#7C6D5C">章邯</text>
    <text x="404" y="284" text-anchor="middle" font-size="8" fill="#7C6D5C">周文</text>
    <text x="466" y="276" text-anchor="middle" font-size="8" fill="#7C6D5C">敗旗</text>
    <text x="386" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">免酈山徒以擊楚</text>
    <text x="386" y="330" text-anchor="middle" font-size="9" fill="#8C2E23">周文自剄，軍遂不戰</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　莊賈</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M540 246 L540 226 L580 214 L620 226 L620 246"/>
      <path d="M546 246 L576 236 L606 246 L606 286"/>
      <circle cx="536" cy="266" r="13"/><circle cx="536" cy="266" r="3"/>
      <circle cx="616" cy="266" r="13"/><circle cx="616" cy="266" r="3"/>
      <path d="M548 258 L596 258" stroke-width="0.8"/>
      <circle cx="660" cy="230" r="7"/><path d="M660 223 L660 218"/>
      <path d="M650 240 L670 240 L666 286 L654 286 Z"/>
      <path d="M670 246 L692 226" stroke-width="1.3"/>
      <path d="M692 226 L700 234 M692 226 L684 218"/>
      <path d="M510 286 L724 286"/>
      <path d="M700 286 Q716 262 732 286"/>
    </g>
    <text x="578" y="272" text-anchor="middle" font-size="8" fill="#7C6D5C">車</text>
    <text x="660" y="298" text-anchor="middle" font-size="8" fill="#7C6D5C">莊賈</text>
    <text x="716" y="300" text-anchor="middle" font-size="8" fill="#7C6D5C">葬碭</text>
    <text x="600" y="320" text-anchor="middle" font-size="9" fill="#8C2E23">其御莊賈殺以降秦</text>
    <text x="600" y="338" text-anchor="middle" font-size="8.5" fill="#7C6D5C">謚曰隱王</text>
  </g>
  <line x1="28" y1="346" x2="732" y2="346" stroke="#D8D1C3"/>
  <text x="28" y="366" font-size="9.5" fill="#7C6D5C">点任一格，见《陈涉世家》本文；王凡六月，死于其御</text>
</svg>
<div id="note" style="font-size:13px;line-height:1.9;border-top:1px solid #D8D1C3;padding-top:8px;min-height:52px"></div>
</div>
"""

ZW_JS = DZ_JS.replace('"dz"', '"zw"').replace("show(1);", "show(0);")


def sh047_jiagu():
    return page("夹谷之会", "世家十七　孔子世家　黎鉏進言　歷階而登　歸田謝過", JG_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　黎鉏","say":"定公十年春，鲁及齐平。齐大夫黎鉏言于景公曰「鲁用孔丘，其势危齐」，乃使使告鲁为好会，会于夹谷。定公且以乘车好往；孔子摄相事，曰「有文事者必有武备」，请具左右司马。"},
                    {"k":"二　夹谷","say":"会齐侯夹谷，为坛位，土阶三等，以会遇之礼相见。齐有司请奏四方之乐，旍旄羽袚矛戟剑拨鼓噪而至；孔子趋而进，历阶而登，不尽一等，举袂而言曰「吾两君为好会，夷狄之乐何为于此」。景公心怍，麾而去之。"},
                    {"k":"三　归田","say":"齐又请奏宫中之乐，优倡侏儒为戏而前，孔子曰「匹夫而营惑诸侯者罪当诛」，有司加法焉。景公惧而动，归而大恐，乃归所侵鲁之郓、汶阳、龟阴之田以谢过。"},
                ], ensure_ascii=False) + ";\n" + JG_JS,
                height=620, tip="三格：黎鉏、夹谷、归田；以礼折齐，不出一兵")

def sh047_chencai():
    return page("陈蔡之间", "世家十七　孔子世家　徒役圍於野　絕糧弦歌　三問而後笑", CC_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　围","say":"孔子迁于蔡三岁，吴伐陈，楚救陈。闻孔子在陈蔡之间，楚使人聘孔子。陈蔡大夫谋曰「孔子用于楚，则陈蔡用事大夫危矣」，乃相与发徒役围孔子于野，不得行，绝粮，从者病，莫能兴。"},
                    {"k":"二　弦歌","say":"孔子讲诵弦歌不衰。子路愠见曰「君子亦有穷乎」，孔子曰「君子固穷，小人穷斯滥矣」。子贡色作；孔子曰「赐，尔以予为多学而识之者与」，曰「非也，予一以贯之」。"},
                    {"k":"三　不容","say":"孔子召子路、子贡、颜回三问「吾道非邪，吾何为于此」。颜回曰「夫子之道至大，故天下莫能容。虽然，夫子推而行之，不容何病，不容然后见君子」；孔子欣然而笑曰「有是哉颜氏之子！使尔多财，吾为尔宰」。"},
                ], ensure_ascii=False) + ";\n" + CC_JS,
                height=620, tip="三格：围、弦歌、不容；道之不行，已知之矣")


def sh048_dazexiang():
    return page("大泽乡", "世家十八　陳涉世家　輟耕壟上　失期當斬　為壇而盟", DZ_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　垄上","say":"陈胜者，阳城人也，字涉。陈涉少时，尝与人佣耕，辍耕之垄上，怅恨久之，曰「苟富贵，无相忘」。佣者笑而应曰「若为佣耕，何富贵也」，陈涉太息曰「嗟乎，燕雀安知鸿鹄之志哉」。"},
                    {"k":"二　大泽乡","say":"二世元年七月，发闾左适戍渔阳九百人，屯大泽乡。会天大雨，道不通，度已失期，失期法皆斩。陈胜吴广谋曰「今亡亦死，举大计亦死，等死，死国可乎」。乃丹书帛曰「陈胜王」，置鱼腹中；夜篝火狐鸣「大楚兴，陈胜王」。"},
                    {"k":"三　为坛","say":"吴广夺尉剑，并杀两尉，召令徒属曰「公等遇雨，皆已失期，失期当斩……且壮士不死即已，死即举大名耳，王侯将相宁有种乎」。徒属皆曰「敬受命」，乃诈称公子扶苏、项燕，袒右，称大楚，为坛而盟，祭以尉首。"},
                ], ensure_ascii=False) + ";\n" + DZ_JS,
                height=620, tip="三格：垄上、大泽乡、为坛；九百戍卒，六月而王")

def sh048_zhangchu():
    return page("张楚之亡", "世家十八　陳涉世家　夥涉為王　周文自剄　莊賈殺王", ZW_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　王陈","say":"陈胜王凡六月，已为王，王陈。其故人尝与佣耕者闻之，之陈，扣宫门曰「吾欲见涉」；入宫见殿屋帷帐，客曰「夥颐！涉之为王沈沈者」。楚人谓多为夥，故天下传之，夥涉为王，由陈涉始。"},
                    {"k":"二　周文","say":"周文自言习兵，陈王与之将军印，西击秦，行收兵至关，车千乘，卒数十万，至戏军焉。秦令少府章邯免骊山徒、人奴产子，悉发以击楚大军，尽败之；周文败走，章邯追破之，周文自刭，军遂不战。"},
                    {"k":"三　庄贾","say":"章邯破伍徐，击陈，柱国房君死；又击陈西张贺军，陈王出监战，军破，张贺死。腊月，陈王之汝阴，还至下城父，其御庄贾杀以降秦。陈胜葬砀，谥曰隐王。"},
                ], ensure_ascii=False) + ";\n" + ZW_JS,
                height=620, tip="三格：王陈、周文、庄贾；其兴也勃，其亡也忽")


XU_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="xu" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　魏宮</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 286 L46 152 M232 286 L232 152" stroke-width="0.9"/>
      <path d="M40 152 L40 140 L238 140 L238 152" stroke-width="0.9"/>
      <path d="M34 140 L139 118 L244 140" stroke-width="0.9"/>
      <path d="M40 286 L240 286"/>
      <circle cx="86" cy="212" r="7"/><path d="M86 205 L86 200"/>
      <path d="M76 222 L96 222 L92 262 L80 262 Z"/>
      <path d="M76 232 L64 250 M96 232 L106 250"/>
      <text x="86" y="278" font-size="8" fill="#7C6D5C" text-anchor="middle">魏媼</text>
      <circle cx="134" cy="208" r="7"/><path d="M134 201 L134 196"/>
      <path d="M124 218 L144 218 L140 264 L128 264 Z"/>
      <path d="M124 228 L112 244 M144 228 L154 244"/>
      <text x="134" y="280" font-size="8" fill="#7C6D5C" text-anchor="middle">薄姬</text>
      <circle cx="192" cy="206" r="8"/><path d="M192 198 L192 192"/>
      <path d="M182 216 L202 216 L198 268 L186 268 Z"/>
      <path d="M182 220 L166 196"/>
      <path d="M202 232 L216 250"/>
      <path d="M222 224 L226 218 M222 224 L228 230" stroke-width="0.8"/>
      <text x="196" y="284" font-size="8" fill="#7C6D5C" text-anchor="middle">許負</text>
    </g>
    <text x="142" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">許負相薄姬</text>
    <text x="142" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">云「當生天子」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　織室</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 286 L468 286"/>
      <path d="M296 286 L296 172 M296 172 L360 172 M360 172 L360 286" stroke-width="0.9"/>
      <path d="M304 180 L304 270 M312 180 L312 270 M320 180 L320 270 M328 180 L328 270 M336 180 L336 270 M344 180 L344 270 M352 180 L352 270" stroke-width="0.5"/>
      <path d="M296 172 L360 172" stroke-width="1.3"/>
      <path d="M300 196 L356 196" stroke-width="1"/>
      <path d="M300 200 L356 200 M300 204 L356 204" stroke-width="0.5"/>
      <path d="M356 196 L366 190 M356 204 L366 198" stroke-width="0.6"/>
      <path d="M376 286 L376 200 M376 200 L406 200 M406 200 L406 286" stroke-width="0.9"/>
      <path d="M376 200 L406 200" stroke-width="1.1"/>
      <circle cx="414" cy="212" r="7"/><path d="M414 205 L414 200"/>
      <path d="M404 222 L424 222 L420 262 L408 262 Z"/>
      <path d="M404 232 L394 250 M424 232 L434 250"/>
      <text x="414" y="278" font-size="8" fill="#7C6D5C" text-anchor="middle">薄姬</text>
      <text x="328" y="164" font-size="8" fill="#7C6D5C" text-anchor="middle">織機</text>

      <path d="M440 200 L448 196 M440 210 L448 214" stroke-width="0.6"/>
    </g>
    <text x="380" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">薄姬輸織室</text>
    <text x="380" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">歲餘不得幸</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　蒼龍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 250 L724 250" stroke-width="0.8"/>
      <path d="M556 240 L600 240 L606 250" stroke-width="1"/>
      <circle cx="548" cy="228" r="7"/>
      <path d="M556 236 L604 236 L606 250" stroke-width="1.2"/>
      <path d="M606 250 L612 244" stroke-width="0.8"/>
      <path d="M566 216 Q596 186 626 216 Q656 246 688 214" stroke-width="1.4"/>
      <path d="M688 214 Q700 204 706 216 M688 214 Q696 226 704 222" stroke-width="1"/>
      <path d="M566 216 Q560 208 566 200" stroke-width="1"/>
      <path d="M636 206 L640 196 M654 214 L658 202" stroke-width="0.7"/>
      <text x="612" y="164" font-size="8" fill="#7C6D5C" text-anchor="middle">蒼龍據腹</text>
      <text x="576" y="270" font-size="8" fill="#7C6D5C" text-anchor="middle">薄姬</text>
      <path d="M640 262 L660 262" stroke-width="0.8"/>
    </g>
    <text x="618" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">夢蒼龍據吾腹</text>
    <text x="618" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">一幸生男，是為代王</text>
  </g>
  <path d="M520 300 L520 302" fill="none" stroke="#B9B1A3" stroke-width="0.6"/>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

XU_JS = r"""
const svg=document.getElementById("xu"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(1);
"""

YI_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="yi" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　誤置</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M56 286 L232 286" stroke-width="0.8"/>
      <path d="M96 182 L96 276 M118 182 L118 276 M140 182 L140 276 M162 182 L162 276 M184 182 L184 276" stroke-width="0.6"/>
      <path d="M90 182 L190 182" stroke-width="1.2"/>
      <path d="M90 276 L190 276" stroke-width="0.9"/>
      <text x="140" y="172" font-size="8" fill="#7C6D5C" text-anchor="middle">籍　趙／代</text>
      <text x="120" y="240" font-size="8" fill="#7C6D5C" text-anchor="middle">趙</text>
      <text x="176" y="240" font-size="8" fill="#7C6D5C" text-anchor="middle">代</text>
      <circle cx="60" cy="216" r="7"/>
      <path d="M50 226 L70 226 L66 266 L54 266 Z"/>
      <path d="M50 234 L40 250 M70 234 L80 250"/>
      <path d="M52 218 L48 228 M68 218 L72 228" stroke-width="0.7"/>
      <circle cx="212" cy="196" r="8"/><path d="M212 188 L212 182"/>
      <path d="M202 206 L222 206 L218 258 L206 258 Z"/>
      <path d="M202 216 L192 204"/>
      <path d="M192 204 L196 210 M192 204 L198 202" stroke-width="0.7"/>
      <path d="M222 218 L232 240"/>
      <text x="212" y="276" font-size="8" fill="#7C6D5C" text-anchor="middle">宦者</text>
      <text x="60" y="282" font-size="8" fill="#7C6D5C" text-anchor="middle">竇姬</text>
    </g>
    <text x="130" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">必置我籍趙之伍中</text>
    <text x="130" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">宦者忘之，誤置代伍</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　奪婚</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 286 L480 286" stroke-width="0.8"/>
      <path d="M300 250 Q330 210 360 250 L300 250" stroke-width="1.1"/>
      <path d="M306 244 Q330 222 354 244" stroke-width="0.7"/>
      <path d="M330 214 L330 206 M324 208 L336 208" stroke-width="0.8"/>
      <text x="330" y="266" font-size="8" fill="#7C6D5C" text-anchor="middle">龜甲</text>
      <path d="M368 200 L376 246 M384 198 L390 244 M400 202 L404 240" stroke-width="0.8"/>
      <text x="386" y="266" font-size="8" fill="#7C6D5C" text-anchor="middle">蓍</text>
      <circle cx="430" cy="204" r="8"/><path d="M430 196 L430 190"/>
      <path d="M420 214 L440 214 L436 264 L424 264 Z"/>
      <path d="M420 224 L410 240 M440 224 L450 238"/>
      <text x="422" y="288" font-size="8" fill="#7C6D5C" text-anchor="middle">臧兒</text>
      <circle cx="466" cy="212" r="7"/>
      <path d="M456 222 L476 222 L472 262 L460 262 Z"/>
      <path d="M456 230 L444 246 M476 230 L486 244"/>
      <text x="484" y="288" font-size="8" fill="#7C6D5C" text-anchor="middle">金氏</text>
    </g>
    <text x="376" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">卜曰「兩女皆當貴」</text>
    <text x="376" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">乃奪金氏，內之太子宮</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　圖畫</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 286 L724 286" stroke-width="0.8"/>
      <path d="M532 150 L640 150 L640 250 L532 250 Z" stroke-width="0.9"/>
      <path d="M532 150 L540 142 L648 142 L640 150" stroke-width="0.7"/>
      <path d="M536 246 L636 246" stroke-width="0.6"/>
      <circle cx="566" cy="196" r="6"/>
      <path d="M556 204 L576 204 L572 236 L560 236 Z" stroke-width="0.9"/>
      <circle cx="598" cy="216" r="4.5"/>
      <path d="M590 222 L606 222 L604 240 L592 240 Z" stroke-width="0.8"/>
      <path d="M574 216 Q586 208 590 222" stroke-width="1"/>
      <text x="586" y="166" font-size="8" fill="#7C6D5C" text-anchor="middle">周公負成王</text>
      <text x="618" y="272" font-size="8" fill="#7C6D5C" text-anchor="middle">畫工圖之</text>
      <circle cx="690" cy="252" r="7"/>
      <path d="M680 260 L700 260 L696 272 L684 272 Z"/>
      <path d="M680 258 L694 252 M700 258 L712 248" stroke-width="0.9"/>
      <text x="700" y="286" font-size="8" fill="#7C6D5C" text-anchor="middle">夫人叩頭</text>
      <path d="M652 236 L656 232 M652 244 L656 248" stroke-width="0.6"/>
    </g>
    <text x="618" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">圖畫周公負成王</text>
    <text x="618" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">「趣行，女不得活」</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

YI_JS = r"""
const svg=document.getElementById("yi"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def sh049_xufu():
    return page("許負與蒼龍", "世家十九　外戚世家　當生天子　薄姬輸織室　一幸生男", XU_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　魏宮","say":"薄太后，父吴人，姓薄氏，秦时与故魏王宗家女魏媪通，生薄姬。及诸侯畔秦，魏豹立为魏王，而魏媪内其女于魏宫。媪之许负所相，相薄姬，云「当生天子」。"},
                    {"k":"二　织室","say":"豹初与汉击楚，及闻许负言，心独喜，因背汉而畔，中立，更与楚连和。汉使曹参等击虏魏王豹，以其国为郡，而薄姬输织室。豹已死，汉王入织室，见薄姬有色，诏内后宫，岁余不得幸。"},
                    {"k":"三　苍龙","say":"始姬少时，与管夫人、赵子儿相爱，约曰「先贵无相忘」。已而两人先幸，相与笑薄姬初时约。汉王闻之，问其故，心惨然，怜薄姬，是日召而幸之。薄姬曰「昨暮夜妾梦苍龙据吾腹」，高帝曰「此贵征也，吾为女遂成之」。一幸生男，是为代王。"},
                ], ensure_ascii=False) + ";\n" + XU_JS,
                height=620, tip="三格：魏宫许负一相、织室岁余不幸、苍龙一梦；一句话定四十年")

def sh049_yixian():
    return page("一线之柄", "世家十九　外戚世家　誤置代伍　兩女皆當貴　周公負成王", YI_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　误置","say":"窦太后，赵之清河观津人也。吕太后时，窦姬以良家子入宫侍太后。太后出宫人以赐诸王，各五人，窦姬与在行中。窦姬家在清河，欲如赵近家，请其主遣宦者吏「必置我籍赵之伍中」。宦者忘之，误置其籍代伍中。籍奏，诏可，当行。"},
                    {"k":"二　夺婚","say":"王太后，槐里人，母曰臧儿。臧儿者，故燕王臧荼孙也。臧儿长女嫁为金王孙妇，生一女矣，而臧儿卜筮之，曰「两女皆当贵」。因欲奇两女，乃夺金氏。金氏怒，不肯予决，乃内之太子宫。"},
                    {"k":"三　图画","say":"上居甘泉宫，召画工图画周公负成王也。于是左右群臣知武帝意欲立少子也。后数日，帝谴责钩弋夫人。夫人脱簪珥叩头。帝曰「引持去，送掖庭狱」，夫人还顾，帝曰「趣行，女不得活」。夫人死云阳宫。"},
                ], ensure_ascii=False) + ";\n" + YI_JS,
                height=620, tip="三格：宦者一笔、臧儿一卜、武帝一图；三朝之柄，系于一线")


FT_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="ft" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　櫟釜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 286 L240 286" stroke-width="0.8"/>
      <path d="M64 250 L64 286 M96 250 L96 286 M128 250 L128 286" stroke-width="0.7"/>
      <path d="M58 250 L134 250" stroke-width="1"/>
      <path d="M70 246 Q96 226 122 246" stroke-width="1.1"/>
      <path d="M76 246 L80 232 M92 246 L92 228 M108 246 L104 232" stroke-width="0.5"/>
      <path d="M70 246 L70 238 M122 246 L122 238" stroke-width="0.7"/>
      <text x="96" y="272" font-size="8" fill="#7C6D5C" text-anchor="middle">釜</text>
      <circle cx="164" cy="200" r="8"/><path d="M164 192 L164 186"/>
      <path d="M154 210 L174 210 L170 256 L158 256 Z"/>
      <path d="M154 220 L140 232 M174 220 L184 234"/>
      <path d="M140 232 L132 236" stroke-width="0.9"/>
      <text x="164" y="274" font-size="8" fill="#7C6D5C" text-anchor="middle">嫂</text>
      <circle cx="216" cy="196" r="6"/><path d="M216 190 L216 186"/>
      <path d="M208 204 L224 204 L221 240 L211 240 Z" stroke-width="0.9"/>
      <path d="M208 210 L198 224 M224 210 L232 222" stroke-width="0.8"/>
      <text x="216" y="256" font-size="8" fill="#7C6D5C" text-anchor="middle">客</text>
    </g>
    <text x="136" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">嫂詳為羹盡，櫟釜</text>
    <text x="136" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">賓客以故去</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　視釜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 286 L480 286" stroke-width="0.8"/>
      <path d="M304 230 L304 286 M336 230 L336 286 M368 230 L368 286" stroke-width="0.7"/>
      <path d="M298 230 L374 230" stroke-width="1"/>
      <path d="M310 226 Q336 200 362 226" stroke-width="1.2"/>
      <path d="M316 224 Q336 208 356 224" stroke-width="0.9"/>
      <path d="M316 222 L316 214 M356 222 L356 214" stroke-width="0.7"/>
      <path d="M314 216 Q336 210 358 216" stroke-width="0.8"/>
      <path d="M398 214 Q412 204 426 214 Q440 224 452 214" stroke-width="0.6"/>
      <circle cx="414" cy="186" r="8"/><path d="M414 178 L414 172"/>
      <path d="M404 196 L424 196 L420 240 L408 240 Z"/>
      <path d="M404 206 L396 220 M424 206 L434 220"/>
      <text x="414" y="262" font-size="8" fill="#7C6D5C" text-anchor="middle">高祖</text>
      <text x="336" y="276" font-size="8" fill="#7C6D5C" text-anchor="middle">釜中有羹</text>
    </g>
    <text x="376" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">已而視釜中尚有羹</text>
    <text x="376" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">高祖由此怨其嫂</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　羹頡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 286 L724 286" stroke-width="0.8"/>
      <path d="M552 236 L592 236 L592 266 L552 266 Z" stroke-width="1.1"/>
      <path d="M558 234 Q572 220 586 234" stroke-width="0.9"/>
      <path d="M562 232 L562 226 M582 232 L582 226" stroke-width="0.6"/>
      <text x="572" y="258" font-size="9" fill="#8C2E23" text-anchor="middle">羹頡</text>
      <text x="572" y="282" font-size="8" fill="#7C6D5C" text-anchor="middle">印</text>
      <circle cx="668" cy="204" r="8"/><path d="M668 196 L668 190"/>
      <path d="M658 214 L678 214 L674 258 L662 258 Z"/>
      <path d="M658 224 L646 236 M678 224 L690 236"/>
      <path d="M646 232 L598 240" stroke-width="0.9"/>
      <text x="672" y="276" font-size="8" fill="#7C6D5C" text-anchor="middle">信</text>
    </g>
    <text x="614" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">封其子信為羹頡侯</text>
    <text x="614" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">為其母不長者耳</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

FT_JS = r"""
const svg=document.getElementById("ft"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

JN_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="jn" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　楚諫</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 286 L240 286" stroke-width="0.8"/>
      <path d="M52 268 L232 268 M64 268 L64 286 M220 268 L220 286" stroke-width="0.7"/>
      <path d="M64 268 L64 246 M220 268 L220 246 M64 246 L220 246" stroke-width="0.9"/>
      <circle cx="140" cy="222" r="8"/><path d="M140 214 L140 208"/>
      <path d="M130 232 L150 232 L146 264 L134 264 Z"/>
      <path d="M130 238 L152 244" stroke-width="0.8"/>
      <text x="140" y="240" font-size="0" fill="#7C6D5C" text-anchor="middle">王</text>
      <circle cx="88" cy="210" r="7"/><path d="M88 203 L88 198"/>
      <path d="M78 220 L98 220 L94 258 L82 258 Z"/>
      <path d="M98 226 L112 214"/>
      <text x="88" y="274" font-size="8" fill="#7C6D5C" text-anchor="middle">張尚</text>
      <circle cx="192" cy="210" r="7"/><path d="M192 203 L192 198"/>
      <path d="M182 220 L202 220 L198 258 L186 258 Z"/>
      <path d="M182 226 L168 214"/>
      <text x="192" y="274" font-size="8" fill="#7C6D5C" text-anchor="middle">趙夷吾</text>
      <text x="140" y="286" font-size="8" fill="#7C6D5C" text-anchor="middle">楚王戊</text>
    </g>
    <text x="136" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">其相張尚、太傅趙夷吾諫</text>
    <text x="136" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">不聽，戊則殺尚、夷吾</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　趙諫</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 286 L480 286" stroke-width="0.8"/>
      <circle cx="330" cy="210" r="8"/><path d="M330 202 L330 196"/>
      <path d="M320 220 L340 220 L336 262 L324 262 Z"/>
      <path d="M340 226 L356 216"/>
      <text x="330" y="278" font-size="8" fill="#7C6D5C" text-anchor="middle">趙王遂</text>
      <circle cx="392" cy="212" r="7"/>
      <path d="M382 222 L402 222 L398 260 L386 260 Z"/>
      <path d="M382 228 L370 216"/>
      <text x="392" y="276" font-size="8" fill="#7C6D5C" text-anchor="middle">建德</text>
      <circle cx="446" cy="212" r="7"/>
      <path d="M436 222 L456 222 L452 260 L440 260 Z"/>
      <path d="M436 228 L426 216"/>
      <text x="446" y="276" font-size="8" fill="#7C6D5C" text-anchor="middle">王悍</text>
      <path d="M400 190 Q412 170 424 190 M414 190 Q426 172 438 190" stroke-width="0.9"/>
      <path d="M408 186 L404 178 M430 186 L434 178" stroke-width="0.6"/>
      <text x="420" y="162" font-size="8" fill="#7C6D5C" text-anchor="middle">燒殺</text>
      <path d="M296 246 L316 238 M296 254 L316 246" stroke-width="0.6"/>
    </g>
    <text x="376" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">其相建德、內史王悍諫</text>
    <text x="376" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">遂燒殺建德、王悍</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　灌城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 286 L724 286" stroke-width="0.8"/>
      <path d="M536 286 L536 216 L552 216 L552 200 L604 200 L604 216 L620 216 L620 286" stroke-width="1"/>
      <path d="M544 226 L544 278 M556 226 L556 278 M580 226 L580 278 M592 226 L592 278 M600 226 L600 278" stroke-width="0.6"/>
      <path d="M620 286 L620 250 L640 250 L640 286" stroke-width="0.8"/>
      <path d="M528 292 Q560 280 596 292 Q628 304 656 290 Q684 278 712 292" stroke-width="0.9"/>
      <path d="M528 300 Q562 288 598 300 Q630 312 660 298 Q688 286 714 300" stroke-width="0.6"/>
      <text x="596" y="188" font-size="8" fill="#7C6D5C" text-anchor="middle">邯鄲</text>
      <path d="M672 216 L686 208 M672 224 L688 230" stroke-width="0.6"/>
      <circle cx="702" cy="196" r="7"/>
      <path d="M694 204 L710 204 L707 236 L697 236 Z" stroke-width="0.8"/>
      <text x="702" y="252" font-size="8" fill="#7C6D5C" text-anchor="middle">欒布</text>
    </g>
    <text x="618" y="316" text-anchor="middle" font-size="9" fill="#8C2E23">欒布引水灌趙城</text>
    <text x="618" y="334" text-anchor="middle" font-size="9" fill="#8C2E23">趙城壞，趙王遂自殺</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

JN_JS = r"""
const svg=document.getElementById("jn"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def sh050_geng():
    return page("一釜之怨", "世家二十　楚元王世家　櫟釜　尚有羹　羹頡侯", FT_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　栎釜","say":"高祖兄弟四人，长兄伯，伯蚤卒。始高祖微时，尝辟事，时时与宾客过巨嫂食。嫂厌叔，叔与客来，嫂详为羹尽，栎釜，宾客以故去。"},
                    {"k":"二　视釜","say":"已而视釜中尚有羹，高祖由此怨其嫂。及高祖为帝，封昆弟，而伯子独不得封。太上皇以为言，高祖曰「某非忘封之也，为其母不长者耳」。于是乃封其子信为羹颉侯。"},
                    {"k":"三　羹颉","say":"「羹颉」之名，后世注家或解为「戛羹」（以勺刮釜之声），或以为地名，其义不专。而一封之由，出于一釜之怨，此《史记》记高祖性情之处。"},
                ], ensure_ascii=False) + ";\n" + FT_JS,
                height=620, tip="三格：栎釜逐客、视釜尚羹、封羹颉侯；一釜之怨，记了一辈子")

def sh050_jian():
    return page("谏而不听", "世家二十　楚元王世家　張尚趙夷吾　建德王悍　引水灌趙城", JN_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　楚谏","say":"王戊立二十年，冬，坐为薄太后服私奸，削东海郡。春，戊与吴王合谋反，其相张尚、太傅赵夷吾谏，不听。戊则杀尚、夷吾，起兵与吴西攻梁，破棘壁。至昌邑南，与汉将周亚夫战。汉绝吴楚粮道，士卒饥，吴王走，楚王戊自杀，军遂降汉。"},
                    {"k":"二　赵谏","say":"遂既王赵二十六年，孝景帝时坐晁错以适削赵王常山之郡。吴楚反，赵王遂与合谋起兵。其相建德、内史王悍谏，不听。遂烧杀建德、王悍，发兵屯其西界，欲待吴与俱西。北使匈奴，与连和攻汉。"},
                    {"k":"三　灌城","say":"汉使曲周侯郦寄击之。赵王遂还，城守邯郸，相距七月。吴楚败于梁，不能西。匈奴闻之，亦止，不肯入汉边。栾布自破齐还，乃并兵引水灌赵城。赵城坏，赵王自杀，邯郸遂降。赵幽王绝后。"},
                ], ensure_ascii=False) + ";\n" + JN_JS,
                height=620, tip="三格：楚杀二谏臣、赵烧二谏臣、引水灌城；两王皆自杀")


JJ_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="jj" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　燒積聚</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 264 Q70 252 100 264 Q130 276 158 262 Q186 250 214 264 Q232 274 244 266" stroke-width="0.9"/>
      <path d="M40 276 Q72 264 102 276 Q132 288 160 274 Q188 262 216 276" stroke-width="0.6"/>
      <path d="M64 250 L64 224 L112 224 L112 250" stroke-width="1"/>
      <path d="M64 236 L112 236" stroke-width="0.5"/>
      <path d="M70 250 L70 238 M82 250 L82 238 M94 250 L94 238 M106 250 L106 238" stroke-width="0.4"/>
      <text x="88" y="214" font-size="8" fill="#7C6D5C" text-anchor="middle">積聚</text>
      <path d="M124 242 Q128 226 124 210 M136 242 Q142 222 136 202 M148 242 Q154 224 148 208" stroke-width="1.2"/>
      <path d="M128 216 Q132 210 136 214 M140 208 Q144 202 148 206" stroke-width="0.6"/>
      <text x="136" y="196" font-size="8" fill="#7C6D5C" text-anchor="middle">火</text>
      <path d="M178 264 Q190 250 202 264 Q214 250 226 264" stroke-width="0.9"/>
      <path d="M186 266 L186 250 M196 266 L196 244 M206 266 L206 250 M216 266 L216 244" stroke-width="0.5"/>
      <text x="206" y="240" font-size="8" fill="#7C6D5C" text-anchor="middle">船</text>
    </g>
    <text x="140" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">渡白馬津，入楚地</text>
    <text x="140" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">燒其積聚，破其業</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　會垓下</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 286 L480 286" stroke-width="0.8"/>
      <path d="M300 286 L300 214 L300 214 L326 226 L300 238" stroke-width="1.1"/>
      <text x="312" y="212" font-size="8" fill="#7C6D5C" text-anchor="middle">漢</text>
      <path d="M348 286 L348 206 M348 206 L372 216 L348 226" stroke-width="1.1"/>
      <text x="360" y="204" font-size="8" fill="#7C6D5C" text-anchor="middle">九江</text>
      <path d="M398 286 L398 214 M398 214 L422 224 L398 234" stroke-width="1.1"/>
      <text x="410" y="212" font-size="8" fill="#7C6D5C" text-anchor="middle">黥布</text>
      <path d="M442 286 L442 220 M442 220 L464 230 L442 240" stroke-width="1.1"/>
      <text x="454" y="218" font-size="8" fill="#7C6D5C" text-anchor="middle">彭越</text>
      <path d="M336 262 L440 262" stroke-width="0.5"/>
      <text x="386" y="258" font-size="8" fill="#7C6D5C" text-anchor="middle">共擊項籍</text>
    </g>
    <text x="376" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">招楚大司馬周殷</text>
    <text x="376" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">皆會垓下，共擊項籍</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　王淮東</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M524 286 L524 232 L540 232 L540 216 L604 216 L604 232 L620 232 L620 286" stroke-width="1"/>
      <path d="M532 240 L532 278 M548 240 L548 278 M572 240 L572 278 M588 240 L588 278 M596 240 L596 278" stroke-width="0.5"/>
      <path d="M540 216 L540 204 M604 216 L604 204 M540 204 L604 204" stroke-width="0.6"/>
      <text x="572" y="196" font-size="8" fill="#7C6D5C" text-anchor="middle">淮東</text>
      <path d="M644 250 L690 250 L690 278 L644 278 Z" stroke-width="1.1"/>
      <path d="M652 244 Q667 232 682 244" stroke-width="0.9"/>
      <text x="667" y="270" font-size="10" fill="#8C2E23" text-anchor="middle">荊</text>
      <text x="667" y="294" font-size="8" fill="#7C6D5C" text-anchor="middle">王印</text>
      <path d="M636 286 L700 286" stroke-width="0.7"/>
    </g>
    <text x="614" y="316" text-anchor="middle" font-size="9" fill="#8C2E23">立劉賈為荊王</text>
    <text x="614" y="334" text-anchor="middle" font-size="8.5" fill="#7C6D5C">王淮東五十二城</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

JJ_JS = r"""
const svg=document.getElementById("jj"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

TS_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="ts" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23">一　干策</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 286 L240 286" stroke-width="0.8"/>
      <path d="M74 216 L74 268 M84 216 L84 268 M94 216 L94 268 M104 216 L104 268 M114 216 L114 268" stroke-width="0.6"/>
      <path d="M68 216 L120 216 M68 268 L120 268" stroke-width="0.9"/>
      <text x="94" y="206" font-size="8" fill="#7C6D5C" text-anchor="middle">策</text>
      <circle cx="60" cy="196" r="7"/><path d="M60 189 L60 184"/>
      <path d="M50 206 L70 206 L66 252 L54 252 Z"/>
      <path d="M70 214 L86 226"/>
      <text x="60" y="272" font-size="8" fill="#7C6D5C" text-anchor="middle">田生</text>
      <circle cx="158" cy="190" r="8"/><path d="M158 182 L158 176"/>
      <path d="M148 200 L168 200 L164 254 L152 254 Z"/>
      <path d="M148 210 L134 226 M168 210 L180 224"/>
      <text x="158" y="272" font-size="8" fill="#7C6D5C" text-anchor="middle">營陵侯澤</text>
      <circle cx="206" cy="222" r="7"/><path d="M198 222 L196 214 M214 222 L216 214" stroke-width="0.4"/>
      <circle cx="206" cy="242" r="7"/><path d="M198 242 L196 234 M214 242 L216 234" stroke-width="0.4"/>
      <text x="206" y="264" font-size="8" fill="#7C6D5C" text-anchor="middle">金二百斤</text>
    </g>
    <text x="136" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">田生游乏資，以畫干澤</text>
    <text x="136" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">澤大說之，用金二百斤</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23">二　帷帳</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 286 L480 286" stroke-width="0.8"/>
      <path d="M288 192 L456 192" stroke-width="1.1"/>
      <path d="M300 192 Q306 214 300 238 Q294 258 300 278" stroke-width="0.7"/>
      <path d="M330 192 Q336 214 330 238 Q324 258 330 278" stroke-width="0.7"/>
      <path d="M440 192 Q446 214 440 238 Q434 258 440 278" stroke-width="0.7"/>
      <text x="366" y="176" font-size="8" fill="#7C6D5C" text-anchor="middle">盛帷帳共具</text>
      <path d="M362 286 Q356 268 362 258 L362 250 L370 244 L378 244 L386 250 L386 258 Q392 268 386 286" stroke-width="1"/>
      <path d="M370 244 L370 236 M378 244 L378 236 M370 236 L378 236" stroke-width="0.6"/>
      <path d="M386 262 Q396 262 396 270" stroke-width="0.7"/>
      <text x="374" y="296" font-size="8" fill="#7C6D5C" text-anchor="middle">酒</text>
      <circle cx="320" cy="222" r="7"/><path d="M320 215 L320 210"/>
      <path d="M312 232 L328 232 L325 268 L315 268 Z" stroke-width="0.9"/>
      <path d="M328 238 L342 246"/>
      <text x="318" y="282" font-size="7.5" fill="#7C6D5C" text-anchor="middle">張卿</text>
      <circle cx="422" cy="222" r="7"/><path d="M422 215 L422 210"/>
      <path d="M414 232 L430 232 L427 268 L417 268 Z" stroke-width="0.9"/>
      <path d="M414 238 L400 246"/>
      <text x="424" y="282" font-size="7.5" fill="#7C6D5C" text-anchor="middle">田生</text>
      <path d="M342 246 L400 246" stroke-width="0.5"/>
    </g>
    <text x="376" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">屏人說張卿，風大臣</text>
    <text x="376" y="328" text-anchor="middle" font-size="9" fill="#8C2E23">乃以營陵侯為瑯邪王</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23">三　出關</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 286 L724 286" stroke-width="0.8"/>
      <path d="M544 286 L544 216 M544 216 L600 216 M600 216 L600 286" stroke-width="1"/>
      <path d="M536 216 L536 204 L608 204 L608 216" stroke-width="0.8"/>
      <path d="M530 204 L572 186 L614 204" stroke-width="0.8"/>
      <text x="572" y="200" font-size="8" fill="#7C6D5C" text-anchor="middle">關</text>
      <path d="M606 258 L654 258 L654 274 L606 274 Z" stroke-width="0.9"/>
      <circle cx="616" cy="282" r="8"/><circle cx="644" cy="282" r="8"/>
      <path d="M616 282 L616 274 M644 282 L644 274" stroke-width="0.6"/>
      <path d="M654 256 L674 250 M654 262 L674 262" stroke-width="0.6"/>
      <text x="630" y="270" font-size="8" fill="#7C6D5C" text-anchor="middle">車</text>
      <path d="M690 240 L700 232 M690 248 L702 250" stroke-width="0.7"/>
      <text x="700" y="258" font-size="8" fill="#7C6D5C" text-anchor="middle">追</text>
    </g>
    <text x="618" y="308" text-anchor="middle" font-size="10" fill="#8C2E23">田生勸澤急行，毋留</text>
    <text x="618" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C">太后果使人追止，已出</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

TS_JS = r"""
const svg=document.getElementById("ts"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def sh051_liujia():
    return page("烧积聚", "世家二十一　荊燕世家　白馬津　垓下　王淮東五十二城", JJ_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　烧积聚","say":"汉四年，汉王之败成皋，北渡河，得张耳、韩信军，军修武，深沟高垒，使刘贾将二万人、骑数百，渡白马津入楚地，烧其积聚，以破其业，无以给项王军食。已而楚兵击刘贾，贾辄壁不肯与战，而与彭越相保。"},
                    {"k":"二　会垓下","say":"汉五年，汉王追项籍至固陵，使刘贾南渡淮围寿春。还至，使人间招楚大司马周殷。周殷反楚，佐刘贾举九江，迎武王黥布兵，皆会垓下，共击项籍。汉王因使刘贾将九江兵，与太尉卢绾西南击临江王共尉。"},
                    {"k":"三　王淮东","say":"汉六年春，会诸侯于陈，废楚王信，囚之，分其地为二国。当是时也，高祖子幼，昆弟少，又不贤，欲王同姓以镇天下，乃诏曰「将军刘贾有功，及择子弟可以为王者」。群臣皆曰「立刘贾为荆王，王淮东五十二城；高祖弟交为楚王，王淮西三十六城」。"},
                ], ensure_ascii=False) + ";\n" + JJ_JS,
                height=620, tip="三格：烧积聚、会垓下、王淮东；以策为王，填江淮之间")

def sh051_tiansheng():
    return page("一策三转", "世家二十一　荊燕世家　以畫干澤　盛帷說張卿　急行出關", TS_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　干策","say":"高后时，齐人田生游乏资，以画干营陵侯泽。泽大说之，用金二百斤为田生寿。田生已得金，即归齐。二年，泽使人谓田生曰「弗与矣」。田生如长安，不见泽，而假大宅，令其子求事吕后所幸大谒者张子卿。"},
                    {"k":"二　帷帐","say":"居数月，田生子请张卿临，亲修具。张卿许往。田生盛帷帐共具，譬如列侯。张卿惊。酒酣，乃屏人说张卿曰「……何不风大臣以闻太后，太后必喜。诸吕已王，万户侯亦卿之有」，又说之曰「今营陵侯泽，诸刘，为大将军，独此尚觖望。今卿言太后，列十余县王之，彼得王，喜去，诸吕王益固矣」。"},
                    {"k":"三　出关","say":"张卿入言，太后然之。乃以营陵侯刘泽为琅邪王。琅邪王乃与田生之国。田生劝泽急行，毋留。出关，太后果使人追止之，已出，即还。"},
                ], ensure_ascii=False) + ";\n" + TS_JS,
                height=620, tip="三格：田生干策、帷帐说张卿、急行出关；一策换一王")


QT_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="qt" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23" stroke="none">一　為酒吏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 288 L244 288" stroke-width="0.8"/>
      <path d="M116 252 L198 252 L198 258 L116 258 Z" stroke-width="1"/>
      <path d="M124 258 L124 284 M190 258 L190 284" stroke-width="0.7"/>
      <path d="M148 252 Q146 236 148 226 L168 226 Q170 236 168 252" stroke-width="1"/>
      <path d="M148 234 L138 228 M168 234 L178 228" stroke-width="0.7"/>
      <path d="M148 226 L148 220 L156 220" stroke-width="0.6"/>
      <path d="M204 250 L216 250 L213 238 L207 238 Z" stroke-width="0.9"/>
      <path d="M216 244 Q222 244 222 248" stroke-width="0.6"/>
      <circle cx="76" cy="204" r="7"/>
      <path d="M68 214 L84 214 L80 274 L72 274 Z" stroke-width="1"/>
      <path d="M84 222 L96 232" stroke-width="0.7"/>
      <path d="M97 234 L128 198" stroke-width="1.1"/>
      <path d="M92 236 L104 226" stroke-width="0.8"/>
      <path d="M97 234 L91 240" stroke-width="0.6"/>
    </g>
    <text x="136" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">臣，將種也　請以軍法行酒</text>
    <text x="136" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">朱虛侯劉章為酒吏</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23" stroke="none">二　耕田歌</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 288 L480 288" stroke-width="0.8"/>
      <path d="M288 240 Q330 230 372 240 Q414 250 456 240" stroke-width="0.9"/>
      <path d="M288 262 Q330 252 372 262 Q414 272 456 262" stroke-width="0.9"/>
      <path d="M288 284 Q330 274 372 284 Q414 294 456 284" stroke-width="0.9"/>
      <path d="M300 232 L300 214 M318 228 L318 210 M336 226 L336 208 M354 228 L354 210 M372 232 L372 214 M390 236 L390 218 M404 240 L404 222" stroke-width="0.6"/>
      <path d="M302 254 L302 238 M320 250 L320 234 M338 248 L338 232 M356 250 L356 234 M374 254 L374 238 M392 258 L392 242 M406 260 L406 244" stroke-width="0.6"/>
      <path d="M304 276 L304 260 M322 272 L322 256 M340 270 L340 254 M358 272 L358 256 M376 276 L376 260 M394 280 L394 264" stroke-width="0.6"/>
      <path d="M300 240 L300 226 M306 241 L306 227" stroke-width="0.5"/>
      <path d="M422 244 Q426 234 430 244 Q434 234 438 244" stroke-width="0.8"/>
      <path d="M425 246 L425 252 M433 246 L433 252" stroke-width="0.5"/>
      <path d="M456 286 L434 228" stroke-width="1"/>
      <path d="M428 226 L442 222 L446 234 L432 238 Z" stroke-width="0.8"/>
    </g>
    <text x="462" y="222" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">鉏</text>
    <text x="330" y="206" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">苗</text>
    <text x="380" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">深耕穊種，立苗欲疏</text>
    <text x="380" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">非其種者，鉏而去之</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23" stroke="none">三　斬亡酒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M516 288 L724 288" stroke-width="0.8"/>
      <path d="M548 272 L574 258 L578 240 L556 236 Z" stroke-width="1"/>
      <path d="M578 262 Q586 268 582 276" stroke-width="0.6"/>
      <path d="M560 250 Q570 248 574 256" stroke-width="0.4"/>
      <path d="M540 280 Q548 276 552 280 M548 284 Q556 280 560 284" stroke-width="0.4"/>
      <path d="M624 286 L644 216" stroke-width="1.3"/>
      <path d="M612 228 L634 220 L638 232 L616 240 Z" stroke-width="0.8"/>
      <path d="M616 244 L608 286 M628 236 L620 286" stroke-width="0.5"/>
      <path d="M604 286 L596 286 M632 286 L640 286" stroke-width="0.5"/>
    </g>
    <text x="692" y="252" font-size="9" fill="#7C6D5C" text-anchor="middle" stroke="none">亡酒</text>
    <text x="618" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">章追，拔劍斬之</text>
    <text x="614" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">諸呂憚朱虛侯，劉氏益彊</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

QT_JS = r"""
const svg=document.getElementById("qt"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

YF_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="yf" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23" stroke="none">一　食七十城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 288 L244 288" stroke-width="0.8"/>
      <rect x="52" y="112" width="180" height="150" stroke-width="0.5"/>
      <path d="M72 264 L72 182 L110 182 L110 264" stroke-width="1"/>
      <path d="M72 204 L110 204 M72 226 L110 226" stroke-width="0.5"/>
      <path d="M80 264 L80 238 L102 238 L102 264" stroke-width="0.8"/>
      <path d="M66 182 L66 170 L116 170 L116 182" stroke-width="0.7"/>
      <text x="158" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">臨菑</text>
      <path d="M138 208 L178 208" stroke-width="0.4"/>
      <text x="158" y="228" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">食七十城</text>
      <text x="158" y="248" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">能齊言者予之</text>
    </g>
    <text x="136" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">高祖六年，立肥為齊王</text>
    <text x="136" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">食七十城，都臨菑</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23" stroke="none">二　分齊為七</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <rect x="282" y="112" width="196" height="132" stroke-width="0.5"/>
      <path d="M282 176 L478 176" stroke-width="0.8"/>
      <path d="M331 112 L331 176 M380 112 L380 176 M429 112 L429 176" stroke-width="0.7"/>
      <path d="M347 176 L347 244 M413 176 L413 244" stroke-width="0.7"/>
      <text x="306" y="148" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">齊</text>
      <text x="355" y="148" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">城陽</text>
      <text x="404" y="148" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">濟北</text>
      <text x="453" y="148" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">濟南</text>
      <text x="314" y="216" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">菑川</text>
      <text x="380" y="216" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">膠西</text>
      <text x="446" y="216" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">膠東</text>
      <text x="380" y="262" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">悼惠王子七人，各王一郡</text>
    </g>
    <text x="380" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">文帝十六年，分齊為七</text>
    <text x="380" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">故齊別郡盡以王悼惠王子</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23" stroke="none">三　唯二國存</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <rect x="516" y="112" width="94" height="70" stroke-width="1.2"/>
      <text x="563" y="142" font-size="8.5" fill="#7C6D5C" text-anchor="middle" stroke="none">城陽</text>
      <text x="563" y="162" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">景王章</text>
      <rect x="620" y="112" width="100" height="70" stroke-width="1.2"/>
      <text x="670" y="142" font-size="8.5" fill="#7C6D5C" text-anchor="middle" stroke="none">菑川</text>
      <text x="670" y="162" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">懿王志</text>
      <g stroke-dasharray="3 3" stroke-width="0.7">
        <rect x="516" y="196" width="42" height="34"/>
        <rect x="566" y="196" width="42" height="34"/>
        <rect x="616" y="196" width="42" height="34"/>
        <rect x="666" y="196" width="42" height="34"/>
      </g>
      <text x="600" y="248" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">濟北　濟南　膠西　膠東</text>
      <text x="600" y="264" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">與吳楚反，誅，地入于漢</text>
      <text x="618" y="278" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">割環冢園邑予菑川，奉祭祀</text>
    </g>
    <text x="618" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">及後分裂，固其理也</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

YF_JS = r"""
const svg=document.getElementById("yf"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

def sh052_gengtian():
    return page("耕田歌", "世家二十二　齊悼惠王世家　酒吏　軍法行酒　非其種者鉏而去之", QT_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　为酒吏","say":"朱虚侯年二十，有气力，忿刘氏不得职。尝入待高后燕饮，高后令朱虚侯刘章为酒吏。章自请曰「臣，将种也，请得以军法行酒」。高后曰「可」。酒酣，章进饮歌舞。"},
                    {"k":"二　耕田歌","say":"已而曰「请为太后言耕田歌」。高后儿子畜之，笑曰「顾而父知田耳。若生而为王子，安知田乎」？章曰「臣知之」。太后曰「试为我言田」。章曰「深耕穊种，立苗欲疏，非其种者，鉏而去之」。吕后默然。"},
                    {"k":"三　斩亡酒","say":"顷之，诸吕有一人醉，亡酒，章追，拔剑斩之，而还报曰「有亡酒一人，臣谨行法斩之」。太后左右皆大惊。业已许其军法，无以罪也。因罢。自是之后，诸吕惮朱虚侯，虽大臣皆依朱虚侯，刘氏为益彊。"},
                ], ensure_ascii=False) + ";\n" + QT_JS,
                height=620, tip="三格：为酒吏、耕田歌、斩亡酒；一歌一剑，刘氏益彊")

def sh052_yifen():
    return page("一分七", "世家二十二　齊悼惠王世家　食七十城　分齊為七　唯二國存", YF_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　食七十城","say":"齐悼惠王刘肥者，高祖长庶男也。其母外妇也，曰曹氏。高祖六年，立肥为齐王，食七十城，诸民能齐言者皆予齐王。齐王，孝惠帝兄也。孝惠帝二年，齐王入朝，惠帝与齐王燕饮，亢礼如家人。"},
                    {"k":"二　分齐为七","say":"文帝十六年，复以齐悼惠王子安都侯志为济北王；济南王辟光、菑川王贤、胶西王卬、胶东王雄渠，皆以列侯于文帝十六年为王。故齐别郡尽以王悼惠王子：子志为济北王，子辟光为济南王，子贤为菑川王，子卬为胶西王，子雄渠为胶东王，与城阳、齐凡七王。"},
                    {"k":"三　唯二国存","say":"齐悼惠王后尚有二国，城阳及菑川。菑川地比齐。天子怜齐，为悼惠王冢园在郡，割临菑东环悼惠王冢园邑尽以予菑川，以奉悼惠王祭祀。太史公曰：诸侯大国无过齐悼惠王。以海内初定，子弟少，激秦之无尺土封，故大封同姓，以填万民之心。及后分裂，固其理也。"},
                ], ensure_ascii=False) + ";\n" + YF_JS,
                height=620, tip="三格：食七十城、分齐为七、唯二国存；大封同姓，及后分裂")


# -*- coding: utf-8 -*-
GR_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="gr" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23" stroke="none">一　爭功</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 288 L244 288" stroke-width="0.8"/>
      <path d="M108 210 L108 252 M116 208 L116 252 M124 208 L124 252 M132 208 L132 252" stroke-width="0.7"/>
      <path d="M108 222 L132 222 M108 240 L132 240" stroke-width="0.45"/>
      <path d="M100 252 L140 252 L140 258 L100 258 Z" stroke-width="0.9"/>
      <path d="M104 258 L104 286 M136 258 L136 286" stroke-width="0.7"/>
      <circle cx="186" cy="212" r="6.5"/>
      <path d="M178 221 L194 221 L190 282 L182 282 Z" stroke-width="0.9"/>
      <path d="M194 228 L206 242" stroke-width="0.6"/>
      <path d="M206 286 L206 226" stroke-width="1"/>
      <path d="M199 236 L213 236 L213 224 L206 216 L199 224 Z" stroke-width="0.8"/>
      <circle cx="228" cy="220" r="6.5"/>
      <path d="M220 229 L236 229 L233 282 L223 282 Z" stroke-width="0.9"/>
      <path d="M220 236 L212 248" stroke-width="0.6"/>
    </g>
    <text x="120" y="198" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">文墨</text>
    <text x="142" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">未嘗有汗馬之勞</text>
    <text x="142" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">徒持文墨議論，顧反居上</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23" stroke="none">二　獵喻</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 288 L480 288" stroke-width="0.8"/>
      <path d="M296 264 Q316 252 340 256 Q352 260 352 270 L348 280 Q326 284 304 282 Z" stroke-width="1"/>
      <circle cx="356" cy="264" r="7"/>
      <path d="M352 258 L348 250 L356 252" stroke-width="0.7"/>
      <path d="M356 271 L360 268" stroke-width="0.5"/>
      <path d="M298 282 L300 288 M310 283 L312 288 M334 283 L336 288 M346 281 L348 288" stroke-width="0.7"/>
      <path d="M298 258 Q288 248 284 240" stroke-width="0.8"/>
      <path d="M388 274 Q394 262 404 264 Q412 268 410 276 Q400 282 390 280 Z" stroke-width="0.9"/>
      <path d="M404 262 Q406 252 400 250 M408 264 Q412 254 406 252" stroke-width="0.7"/>
      <path d="M410 272 L416 270" stroke-width="0.5"/>
      <path d="M372 284 Q378 278 386 278 M380 286 Q386 280 392 282" stroke-width="0.4"/>
      <circle cx="446" cy="222" r="6.5"/>
      <path d="M438 231 L454 231 L450 282 L442 282 Z" stroke-width="0.9"/>
      <path d="M454 236 L462 224" stroke-width="0.6"/>
      <path d="M462 286 L462 202" stroke-width="1"/>
      <path d="M462 206 L448 214 L462 226 Z" stroke-width="0.8"/>
    </g>
    <text x="330" y="248" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">犬</text>
    <text x="400" y="250" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">兔</text>
    <text x="440" y="196" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">發蹤指示</text>
    <text x="380" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">追殺獸兔者，狗也</text>
    <text x="380" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">發蹤指示獸處者，人也</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23" stroke="none">三　位次第一</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M516 288 L684 288" stroke-width="0.5"/>
      <path d="M516 288 L516 276 L540 276 L540 264 L566 264 L566 254 L676 254 L676 288" stroke-width="1"/>
      <circle cx="618" cy="204" r="7"/>
      <path d="M610 214 L626 214 L622 254 L614 254 Z" stroke-width="1"/>
      <path d="M626 220 L638 232" stroke-width="0.6"/>
      <path d="M608 226 L598 224 M608 232 L598 230" stroke-width="0.9"/>
      <path d="M650 250 Q654 240 664 242 Q670 248 666 254 Q656 256 650 252 Z" stroke-width="0.9"/>
      <path d="M672 254 Q676 244 686 246 Q692 252 688 258 Q678 260 672 256 Z" stroke-width="0.9"/>
    </g>
    <text x="592" y="228" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">劍</text>
    <text x="660" y="272" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">履</text>
    <text x="618" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">賜帶劍履上殿</text>
    <text x="618" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">入朝不趨　蕭何第一</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

GR_JS = r"""
const svg=document.getElementById("gr"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

ZQ_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="zq" viewBox="0 34 760 356" style="width:100%;height:356px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="88" font-size="10" fill="#8C2E23" stroke="none">一　遣子孫</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 288 L244 288" stroke-width="0.8"/>
      <path d="M70 288 L70 214 M118 288 L118 214" stroke-width="1"/>
      <path d="M64 214 L124 214 L124 206" stroke-width="0.8"/>
      <path d="M70 236 L118 236" stroke-width="0.4"/>
      <text x="94" y="204" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">關中</text>
      <circle cx="150" cy="222" r="6"/>
      <path d="M143 231 L157 231 L154 284 L147 284 Z" stroke-width="0.9"/>
      <circle cx="172" cy="228" r="5.5"/>
      <path d="M167 236 L177 236 L175 284 L169 284 Z" stroke-width="0.9"/>
      <path d="M157 238 L167 242" stroke-width="0.5"/>
      <path d="M198 288 L198 200" stroke-width="1"/>
      <path d="M198 204 L182 214 L198 226 Z" stroke-width="0.8"/>
    </g>
    <text x="160" y="212" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">子孫昆弟</text>
    <text x="142" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">遣子孫昆弟能勝兵者</text>
    <text x="142" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">悉詣軍所，上必益信君</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="88" font-size="10" fill="#8C2E23" stroke="none">二　讓封</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 288 L480 288" stroke-width="0.8"/>
      <rect x="292" y="196" width="46" height="46" stroke-width="1"/>
      <path d="M292 218 L338 218 M292 242 L338 242" stroke-width="0.4"/>
      <path d="M304 196 L304 186 L326 186 L326 196" stroke-width="0.9"/>
      <path d="M304 186 L304 178 L326 178 L326 186" stroke-width="0.7"/>
      <text x="315" y="228" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">酂</text>
      <path d="M346 226 Q358 208 374 198" stroke-width="0.8"/>
      <path d="M374 198 L380 204 M368 202 L372 210" stroke-width="0.5"/>
      <text x="356" y="192" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">讓</text>
      <path d="M386 252 L422 252 L422 278 L386 278 Z" stroke-width="0.9"/>
      <path d="M392 252 L392 278 M416 252 L416 278" stroke-width="0.4"/>
      <path d="M386 258 Q380 258 380 264 Q380 270 386 270" stroke-width="0.5"/>
      <circle cx="440" cy="246" r="6"/><circle cx="440" cy="246" r="2"/>
      <circle cx="452" cy="258" r="6"/><circle cx="452" cy="258" r="2"/>
      <circle cx="440" cy="270" r="6"/><circle cx="440" cy="270" r="2"/>
      <path d="M446 248 Q452 250 452 252 M446 266 Q452 262 452 264" stroke-width="0.4"/>
    </g>
    <text x="420" y="240" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">家財佐軍</text>
    <text x="380" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">召平獨弔：「禍自此始」</text>
    <text x="380" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">讓封勿受，以私財佐軍</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="66" width="228" height="272" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="88" font-size="10" fill="#8C2E23" stroke="none">三　自污</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M516 288 L724 288" stroke-width="0.8"/>
      <path d="M532 200 L608 200 L608 268 L532 268 Z" stroke-width="1"/>
      <path d="M532 216 L608 216 M532 232 L608 232 M548 200 L548 268 M566 200 L566 268 M584 200 L584 268" stroke-width="0.5"/>
      <text x="570" y="252" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">田 券</text>
      <circle cx="646" cy="238" r="9"/>
      <circle cx="646" cy="238" r="2.5"/>
      <circle cx="666" cy="248" r="9"/>
      <circle cx="666" cy="248" r="2.5"/>
      <circle cx="638" cy="264" r="9"/>
      <circle cx="638" cy="264" r="2.5"/>
      <path d="M646 228 Q654 226 662 240 M666 238 Q660 244 652 262" stroke-width="0.4"/>
      <text x="652" y="230" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">錢</text>
    </g>
    <text x="618" y="308" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">多買田地，賤貰貸以自汙</text>
    <text x="618" y="328" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">上心乃安　而民遮道上書</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

ZQ_JS = r"""
const svg=document.getElementById("zq"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

def sh053_gongren():
    return page("功人功狗", "世家二十三　蕭相國世家　文墨　獵喻　位次第一", GR_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　争功","say":"汉五年，既杀项羽，定天下，论功行封。群臣争功，岁余功不决。高祖以萧何功最盛，封为酂侯，所食邑多。功臣皆曰「臣等身被坚执锐，多者百余战，少者数十合，攻城略地，大小各有差。今萧何未尝有汗马之劳，徒持文墨议论，不战，顾反居臣等上，何也」？"},
                    {"k":"二　猎喻","say":"高帝曰「诸君知猎乎」？曰「知之」。「知猎狗乎」？曰「知之」。高帝曰「夫猎，追杀兽兔者狗也，而发踪指示兽处者人也。今诸君徒能得走兽耳，功狗也。至如萧何，发踪指示，功人也。且诸君独以身随我，多者两三人。今萧何举宗数十人皆随我，功不可忘也」。群臣皆莫敢言。"},
                    {"k":"三　位次第一","say":"列侯毕已受封，及奏位次，皆曰「平阳侯曹参身被七十创，攻城略地，功最多，宜第一」。上心欲何第一。关内侯鄂君进曰「……陛下虽数亡山东，萧何常全关中以待陛下，此万世之功也……柰何欲以一旦之功而加万世之功哉！萧何第一，曹参次之」。高祖曰「善」。于是乃令萧何，赐带剑履上殿，入朝不趋。"},
                ], ensure_ascii=False) + ";\n" + GR_JS,
                height=620, tip="三格：争功、猎喻、位次第一；功人非功狗")

def sh053_ziqu():
    return page("三计一狱", "世家二十三　蕭相國世家　遣子孫　讓封佐軍　買田自汙", ZQ_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　遣子孙","say":"汉三年，汉王与项羽相距京索之间，上数使使劳苦丞相。鲍生谓丞相曰「王暴衣露盖，数使使劳苦君者，有疑君心也。为君计，莫若遣君子孙昆弟能胜兵者悉诣军所，上必益信君」。于是何从其计，汉王大说。"},
                    {"k":"二　让封","say":"汉十一年，陈豨反，高祖自将。淮阴侯谋反关中，吕后用萧何计诛之。上使使拜丞相何为相国，益封五千户，令卒五百人一都尉为相国卫。诸君皆贺，召平独吊，曰「祸自此始矣……愿君让封勿受，悉以家私财佐军，则上心说」。相国从其计，高帝乃大喜。"},
                    {"k":"三　自污","say":"汉十二年秋，黥布反，上自将击之，数使使问相国何为。客有说相国曰「君灭族不久矣……今君胡不多买田地，贱贳贷以自污？上心乃安」。于是相国从其计，上乃大说。上罢布军归，民道遮行上书，言相国贱强买民田宅数千万。"},
                ], ensure_ascii=False) + ";\n" + ZQ_JS,
                height=620, tip="三格：遣子孙、让封佐军、买田自污；三计皆自污，一狱因真言")


# -*- coding: utf-8 -*-
S54SJ_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="sj" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　先登</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M66 286 L66 196 L198 196 L198 286" stroke-width="1.1"/>
      <path d="M66 196 L66 182 L78 182 L78 196 M88 196 L88 182 L100 182 L100 196 M110 196 L110 182 L122 182 L122 196 M132 196 L132 182 L144 182 L144 196 M154 196 L154 182 L166 182 L166 196 M176 196 L176 182 L188 182 L188 196" stroke-width="0.8"/>
      <path d="M74 208 L74 286 M90 208 L90 286 M106 208 L106 286 M122 208 L122 286 M138 208 L138 286 M154 208 L154 286 M170 208 L170 286 M186 208 L186 286" stroke-width="0.35"/>
      <path d="M74 208 L190 208" stroke-width="0.5"/>
      <path d="M218 286 L200 196 M236 286 L208 196" stroke-width="1"/>
      <path d="M203 240 L226 240 M206 224 L229 224 M209 208 L232 208 M222 262 L242 262" stroke-width="0.5"/>
    </g>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="114" cy="164" r="6.5"/>
      <path d="M108 172 L120 172 L118 194 L110 194 Z" stroke-width="0.9"/>
      <path d="M120 172 L120 128" stroke-width="0.7"/>
      <path d="M120 128 L146 136 L120 148 Z" stroke-width="0.8"/>
    </g>
    <text x="158" y="118" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">先登</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">攻爰戚及亢父，先登</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">遷為五大夫</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　虜魏豹</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M326 206 L326 268 L426 268 L426 206 Z" stroke-width="1.1"/>
      <path d="M340 206 L340 268 M354 206 L354 268 M368 206 L368 268 M382 206 L382 268 M396 206 L396 268 M410 206 L410 268" stroke-width="0.45"/>
      <path d="M322 206 L322 198 M430 206 L430 198 M322 198 L430 198" stroke-width="0.8"/>
      <path d="M316 268 L436 268 L436 276 L316 276 Z" stroke-width="0.9"/>
      <circle cx="344" cy="283" r="11"/><circle cx="344" cy="283" r="2.5"/>
      <circle cx="408" cy="283" r="11"/><circle cx="408" cy="283" r="2.5"/>
      <path d="M316 272 L292 268" stroke-width="0.8"/>
      <path d="M448 210 L448 286" stroke-width="1"/>
      <path d="M448 212 L470 204 L468 218 Z" stroke-width="0.9"/>
    </g>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="376" cy="228" r="6.5"/>
      <path d="M370 236 L382 236 L380 262 L372 262 Z" stroke-width="0.9"/>
    </g>
    <text x="376" y="192" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">檻車</text>
    <text x="376" y="252" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">豹</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">追至武垣，生得魏王豹</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">盡定魏地，凡五十二城</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　定齊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M530 286 L530 218 L664 218 L664 286" stroke-width="1.1"/>
      <path d="M530 218 L530 204 L544 204 L544 218 M556 218 L556 204 L570 204 L570 218 M582 218 L582 204 L596 204 L596 218 M608 218 L608 204 L622 204 L622 218 M634 218 L634 204 L648 204 L648 218 M650 218 L650 204 L664 204 L664 218" stroke-width="0.8"/>
      <path d="M588 286 L588 252 Q597 240 606 252 L606 286" stroke-width="1"/>
      <path d="M538 232 L656 232 M538 262 L656 262" stroke-width="0.35"/>
      <path d="M678 286 L678 160" stroke-width="1"/>
      <path d="M678 168 L712 168 L712 196 L678 196 Z" stroke-width="0.9"/>
    </g>
    <text x="695" y="187" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">齊</text>
    <text x="597" y="198" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">臨菑</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">遂取臨菑，定齊七十餘縣</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">斬龍且，虜周蘭</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

S54QJ_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="qj" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　不擾</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M56 200 L56 286 M110 200 L110 286" stroke-width="1.1"/>
      <path d="M52 200 L114 200 L114 194 L52 194 Z" stroke-width="0.9"/>
      <path d="M70 200 L70 250 L96 250 L96 200" stroke-width="0.8"/>
      <path d="M66 200 L66 212 M100 200 L100 212" stroke-width="0.5"/>
      <path d="M150 218 L150 286 M214 218 L214 286 M150 218 L214 218" stroke-width="1.1"/>
      <path d="M160 218 L160 286 M172 218 L172 286 M184 218 L184 286 M196 218 L196 286 M206 218 L206 286" stroke-width="0.45"/>
      <path d="M146 218 L146 210 M218 218 L218 210 M146 210 L218 210" stroke-width="0.8"/>
    </g>
    <text x="83" y="234" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">市</text>
    <text x="182" y="240" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">獄</text>
    <text x="131" y="186" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">并容</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">以齊獄市為寄，慎勿擾也</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">擾之，姦人安所容</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　不變</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M316 200 L316 268 M338 200 L338 268 M360 200 L360 268 M382 200 L382 268 M404 200 L404 268" stroke-width="0.9"/>
      <path d="M312 200 L408 200 M312 268 L408 268" stroke-width="0.9"/>
      <path d="M312 216 L408 216 M312 252 L408 252" stroke-width="0.5"/>
      <path d="M404 236 L452 236 M404 246 L444 246" stroke-width="0.5" stroke-dasharray="4 3"/>
      <path d="M412 244 L412 274 M446 244 L446 274 M412 274 L446 274 M412 244 L446 244" stroke-width="1"/>
      <path d="M412 258 L446 258" stroke-width="0.4"/>
    </g>
    <text x="356" y="178" font-size="8.5" fill="#8C2E23" text-anchor="middle" stroke="none">約束</text>
    <text x="429" y="266" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">封</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">舉事無所變更</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一遵蕭何約束</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　不言</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M562 286 Q552 258 560 232 L596 232 Q604 258 594 286" stroke-width="1.1"/>
      <path d="M556 232 L600 232 L600 224 L556 224 Z" stroke-width="0.9"/>
      <path d="M560 244 L552 236 M596 244 L604 236" stroke-width="0.6"/>
      <path d="M556 224 L556 216 L568 216" stroke-width="0.6"/>
    </g>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="630" cy="212" r="6.5"/>
      <path d="M624 220 L636 220 L634 252 L626 252 Z" stroke-width="0.9"/>
      <path d="M636 228 L650 236" stroke-width="0.7"/>
      <path d="M644 214 L658 214 L656 226 L646 226 Z" stroke-width="0.9"/>
      <path d="M658 218 Q665 218 665 223" stroke-width="0.5"/>
      <circle cx="700" cy="216" r="6.5"/>
      <path d="M694 224 L706 224 L704 254 L696 254 Z" stroke-width="0.9"/>
      <path d="M694 232 L682 240" stroke-width="0.7"/>
      <path d="M672 218 L686 218 L684 230 L674 230 Z" stroke-width="0.9"/>
      <path d="M672 222 Q666 222 666 227" stroke-width="0.5"/>
    </g>
    <text x="578" y="270" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">醇酒</text>
    <text x="618" y="300" font-size="0" fill="none">.</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">至者輒飲以醇酒</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">醉而後去，終莫得開說</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""


def sh054_sanjie():
    return page("三捷", "世家二十四　曹相國世家　先登　虜魏豹　定齊", S54SJ_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　先登","say":"高祖为沛公而初起也，参以中涓从。……攻爰戚及亢父，先登。迁为五大夫。北救阿，击章邯军，陷陈，追至濮阳。攻定陶，取临济。南救雍丘。击李由军，破之，杀李由，虏秦候一人。"},
                    {"k":"二　虏魏豹","say":"高祖二年，拜为假左丞相，入屯兵关中。月余，魏王豹反，以假左丞相别与韩信东攻魏将军孙遬军东张，大破之。因攻安邑，得魏将王襄。击魏王于曲阳，追至武垣，生得魏王豹。取平阳，得魏王母妻子，尽定魏地，凡五十二城。赐食邑平阳。"},
                    {"k":"三　定齐","say":"参以右丞相属韩信，攻破齐历下军，遂取临菑。还定济北郡……已而从韩信击龙且军于上假密，大破之，斩龙且，虏其将军周兰。定齐，凡得七十余县。得故齐王田广相田光，其守相许章，及故齐胶东将军田既。"},
                ], ensure_ascii=False) + ";\n" + S54SJ_JS,
                height=620, tip="三格：先登、虏魏豹、定齐；参功一百二十二县")

def sh054_qingjing():
    return page("三不", "世家二十四　曹相國世家　不擾　不變　不言", S54QJ_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　不扰","say":"参去，属其后相曰「以齐狱市为寄，慎勿扰也」。后相曰「治无大于此者乎」？参曰「不然。夫狱市者，所以并容也，今君扰之，奸人安所容也？吾是以先之」。"},
                    {"k":"二　不变","say":"参始微时，与萧何善；及为将相，有却。至何且死，所推贤唯参。参代何为汉相国，举事无所变更，一遵萧何约束。"},
                    {"k":"三　不言","say":"择郡国吏木诎于文辞、重厚长者，即召除为丞相史。吏之言文刻深、欲务声名者，辄斥去之。日夜饮醇酒。卿大夫已下吏及宾客见参不事事，来者皆欲有言。至者，参辄饮以醇酒，间之，欲有所言，复饮之，醉而后去，终莫得开说，以为常。"},
                ], ensure_ascii=False) + ";\n" + S54QJ_JS,
                height=620, tip="三格：不扰狱市、一遵约束、饮醇酒不言")

S54SJ_JS = r"""
const svg=document.getElementById("sj"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

S54QJ_JS = r"""
const svg=document.getElementById("qj"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

# -*- coding: utf-8 -*-
L55A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lh" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鐵椎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M94 194 L144 194 L152 206 L152 274 L144 286 L94 286 L86 274 L86 206 Z" stroke-width="1.2"/>
      <path d="M94 214 L144 214 M94 234 L144 234 M94 254 L144 254 M94 274 L144 274" stroke-width="0.4"/>
      <path d="M152 226 L214 234 L214 248 L152 242 Z" stroke-width="1"/>
      <path d="M152 234 L214 241" stroke-width="0.4"/>
    </g>
    <text x="119" y="182" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">百二十斤</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">良與客狙擊秦皇帝博浪沙中</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">誤中副車</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　履</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M300 254 L300 286 M372 254 L372 286" stroke-width="1"/>
      <path d="M288 246 L384 246 L384 256 L288 256 Z" stroke-width="1.1"/>
      <path d="M296 246 L296 234 M318 246 L318 234 M340 246 L340 234 M362 246 L362 234 M382 246 L382 234" stroke-width="0.6"/>
      <path d="M292 234 L386 234" stroke-width="0.9"/>
      <path d="M318 286 L320 270 Q330 262 346 266 L354 272 L370 272 L370 286 Z" stroke-width="1"/>
      <path d="M322 276 L352 278 M320 282 L366 282" stroke-width="0.4"/>
      <circle cx="424" cy="212" r="8"/>
      <path d="M412 221 L436 221 L444 286 L404 286 Z" stroke-width="0.9"/>
      <path d="M414 234 L434 236 M412 250 L440 252 M410 266 L444 268" stroke-width="0.35"/>
      <path d="M414 234 L400 248 M436 234 L450 246" stroke-width="0.7"/>
    </g>
    <text x="344" y="228" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">圯</text>
    <text x="424" y="190" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">圯上老父</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">直墮其履圯下，顧謂良曰</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「孺子，下取履！」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　前箸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M560 244 L690 244 L690 254 L560 254 Z" stroke-width="1.1"/>
      <path d="M572 254 L572 286 M678 254 L678 286" stroke-width="1"/>
      <path d="M574 222 L618 222 L610 244 L582 244 Z" stroke-width="1"/>
      <path d="M572 222 L620 222" stroke-width="0.6"/>
      <path d="M584 236 L608 236" stroke-width="0.4"/>
      <path d="M612 236 L684 230 M612 242 L684 236" stroke-width="0.9"/>
    </g>
    <text x="656" y="218" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">前箸</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">臣請藉前箸為大王籌之</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">輟食吐哺，罵曰豎儒</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

L55B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lt" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　辭封</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M92 234 L156 234 L156 286 L92 286 Z" stroke-width="1.2"/>
      <path d="M92 248 L156 248" stroke-width="0.4"/>
      <path d="M104 234 L104 220 L144 220 L144 234" stroke-width="1"/>
      <path d="M114 220 L114 234 M134 220 L134 234" stroke-width="0.5"/>
      <path d="M144 226 Q178 216 176 246 Q174 272 192 270" stroke-width="0.8"/>
      <path d="M190 280 L204 284 M190 280 L196 292" stroke-width="0.6"/>
    </g>
    <text x="124" y="276" font-size="12" fill="#8C2E23" text-anchor="middle" stroke="none">留</text>
    <text x="168" y="210" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">綬</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">願封留足矣，不敢當三萬戶</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">乃封張良為留侯</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　不將</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M322 210 L322 286 L374 286 L374 210 Z" stroke-width="1.2"/>
      <path d="M374 210 L392 226 L374 242 L392 258 L374 274 L374 286" stroke-width="1"/>
      <path d="M374 224 L394 240" stroke-width="0.4"/>
      <path d="M334 230 L334 262 M346 230 L346 262 M358 228 L358 264" stroke-width="0.4"/>
    </g>
    <text x="348" y="194" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">符</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">良未嘗有戰鬬功</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">常為畫策，未嘗特將</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　辟穀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M596 286 L600 210" stroke-width="1.2"/>
      <path d="M600 226 L566 206 M600 226 L634 208" stroke-width="0.9"/>
      <path d="M600 250 L574 238 M600 262 L630 250" stroke-width="0.8"/>
      <path d="M566 206 L556 200 M566 206 L560 214 M634 208 L644 200 M634 208 L646 214" stroke-width="0.5"/>
      <path d="M660 286 L656 268 L668 262 L680 270 L686 286 Z" stroke-width="1"/>
      <path d="M700 286 L696 274 L708 270 L718 278 L720 286 Z" stroke-width="0.9"/>
      <path d="M540 190 Q548 182 556 190 M632 178 Q640 170 648 178" stroke-width="0.5"/>
    </g>
    <text x="600" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">赤松</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">願棄人間事，欲從赤松子游</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">乃學辟穀，道引輕身</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

L55A_JS = r"""
const svg=document.getElementById("lh"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

L55B_JS = r"""
const svg=document.getElementById("lt"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def sh055_sanwu():
    return page("三物", "世家二十五　留侯世家　鐵椎　履　前箸", L55A_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　铁椎","say":"良尝学礼淮阳，东见仓海君，得力士，为铁椎重百二十斤。秦皇帝东游，良与客狙击博浪沙中，误中副车。秦大索天下，良乃更名姓，亡匿下邳。"},
                    {"k":"二　履","say":"良步游下邳圯上，一老父衣褐，直堕其履圯下，曰「孺子，下取履！」良鄂然，欲殴之；为其老，彊忍，下取履。父曰「履我！」良因长跪履之，父以足受，笑而去。"},
                    {"k":"三　前箸","say":"汉王方食，曰「子房前！客有为吾计桡楚权者」。良曰「谁为陛下画此计者？陛下事去矣」。王曰「何哉？」良对曰「臣请藉前箸为大王筹之」。……王辍食吐哺，骂曰「竖儒，几败而公事」，令趣销印。"},
                ], ensure_ascii=False) + ";\n" + L55A_JS,
                height=620, tip="三格：铁椎、履、前箸；三物皆在手中")

def sh055_santui():
    return page("三退", "世家二十五　留侯世家　辭封　不將　辟穀", L55B_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　辞封","say":"汉六年封功臣，良未尝有战鬬功。高帝曰「自择齐三万户」。良曰「始臣起下邳，与上会留，此天以臣授陛下。臣愿封留足矣，不敢当三万户」。乃封为留侯。"},
                    {"k":"二　不将","say":"张良多病，未尝特将也，常为画策，时时从汉王。高帝曰「运筹策帷帐中，决胜千里外，子房功也」。"},
                    {"k":"三　辟谷","say":"留侯称曰「以三寸舌为帝者师，封万户，位列侯，此布衣之极，于良足矣。愿弃人间事，欲从赤松子游耳」。乃学辟谷，道引轻身。高帝崩，吕后德之，彊食之曰「何至自苦如此」，留侯不得已，彊听而食。"},
                ], ensure_ascii=False) + ";\n" + L55B_JS,
                height=620, tip="三格：辞三万户而取留、未尝特将、辟谷从赤松")


# -*- coding: utf-8 -*-
C56A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="cp" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　反間</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M56 250 L232 250 L232 258 L56 258 Z" stroke-width="1"/>
      <path d="M64 258 L64 286 M112 258 L112 286 M160 258 L160 286 M216 258 L216 286" stroke-width="0.6"/>
      <path d="M72 214 L108 214 L104 240 L76 240 Z" stroke-width="1.2"/>
      <path d="M66 214 L114 214" stroke-width="0.8"/>
      <path d="M72 214 L72 202 L86 202 L86 214 M94 214 L94 202 L108 202 L108 214" stroke-width="0.8"/>
      <path d="M76 240 L76 250 M96 240 L96 250 M86 240 L86 252" stroke-width="0.8"/>
      <path d="M78 226 L102 226" stroke-width="0.4"/>
      <path d="M156 236 L196 236 L192 248 L160 248 Z" stroke-width="1"/>
      <path d="M152 236 L200 236" stroke-width="0.7"/>
      <path d="M162 248 L162 254 L186 254 L186 248 Z" stroke-width="0.7"/>
      <path d="M168 242 L184 242" stroke-width="0.3"/>
    </g>
    <text x="89" y="192" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">太牢</text>
    <text x="176" y="226" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">草具</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">詳驚曰「吾以為亞父使，乃項王使」</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">更以惡草具進楚使</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　雲夢</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M292 274 Q306 266 320 274 M296 284 Q312 276 328 284" stroke-width="0.5"/>
      <path d="M436 274 Q450 266 464 274 M432 284 Q448 276 464 284" stroke-width="0.5"/>
      <path d="M352 262 L418 262 L418 274 L352 274 Z" stroke-width="1.1"/>
      <path d="M344 240 L426 240 L420 250 L350 250 Z" stroke-width="1"/>
      <path d="M396 250 L396 262 M352 262 L338 250 M418 262 L432 250" stroke-width="0.7"/>
      <path d="M384 262 L384 214" stroke-width="0.9"/>
      <path d="M354 214 Q384 198 414 214" stroke-width="1"/>
      <path d="M384 200 L384 214 M368 206 L384 214 M400 206 L384 214" stroke-width="0.4"/>
      <circle cx="384" cy="198" r="2.5"/>
      <circle cx="360" cy="282" r="9"/><circle cx="410" cy="282" r="9"/>
      <circle cx="360" cy="282" r="2"/><circle cx="410" cy="282" r="2"/>
      <path d="M432 240 L440 190" stroke-width="0.8"/>
      <path d="M440 192 L468 200 L440 208 Z" stroke-width="0.8"/>
    </g>
    <text x="424" y="204" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">華蓋</text>
    <text x="454" y="182" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">漢</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">弟出偽遊雲夢，會諸侯於陳</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">此特一力士之事耳</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　平城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M576 286 L576 232 L648 232 L648 286" stroke-width="1.2"/>
      <path d="M576 232 L576 220 L592 220 L592 232 M602 232 L602 220 L618 220 L618 232 M628 232 L628 220 L644 220 L644 232" stroke-width="0.8"/>
      <path d="M576 244 L648 244" stroke-width="0.4"/>
      <path d="M596 286 L596 262 Q603 254 610 262 L610 286" stroke-width="0.8"/>
      <path d="M540 286 L540 250 Q540 232 556 232 Q572 232 572 250 L572 286" stroke-width="1"/>
      <path d="M548 286 Q550 272 560 272 Q566 272 566 286" stroke-width="0.7"/>
      <path d="M652 286 L652 250 Q652 232 668 232 Q684 232 684 250 L684 286" stroke-width="1"/>
      <path d="M660 286 Q662 272 672 272 Q678 272 678 286" stroke-width="0.7"/>
      <path d="M694 286 L694 258 Q694 242 706 242 Q718 242 718 258 L718 286" stroke-width="0.9"/>
      <path d="M700 286 Q701 274 709 274 Q713 274 713 286" stroke-width="0.6"/>
      <path d="M520 214 L546 226 M518 240 L544 248" stroke-width="0.5"/>
      <path d="M700 200 L676 216 M714 208 L690 222" stroke-width="0.5"/>
    </g>
    <text x="612" y="212" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">白登</text>
    <text x="518" y="228" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">穹廬</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">卒至平城，為匈奴所圍，七日不得食</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">其計祕，世莫得聞</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

C56B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="cz" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　醇酒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M104 286 Q94 258 102 232 L138 232 Q146 258 136 286" stroke-width="1.2"/>
      <path d="M98 232 L142 232 L142 224 L98 224 Z" stroke-width="0.9"/>
      <path d="M102 244 L94 236 M138 244 L146 236" stroke-width="0.6"/>
      <path d="M98 224 L98 216 L110 216" stroke-width="0.6"/>
      <path d="M164 258 L176 258 L173 244 L167 244 Z" stroke-width="0.9"/>
      <path d="M176 250 Q182 250 182 254" stroke-width="0.5"/>
      <path d="M196 264 L208 264 L205 250 L199 250 Z" stroke-width="0.9"/>
      <path d="M208 256 Q214 256 214 260" stroke-width="0.5"/>
      <path d="M56 198 L232 198" stroke-width="0.8"/>
      <path d="M64 204 L64 286 M80 204 L80 286 M96 204 L96 286 M196 204 L196 286 M212 204 L212 286 M228 204 L228 286" stroke-width="0.4" stroke-dasharray="7 6"/>
    </g>
    <text x="120" y="272" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">醇酒</text>
    <text x="144" y="184" font-size="8" fill="#7C6D5C" text-anchor="middle" stroke="none">帷</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">日飲醇酒，戲婦女</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">平聞，日益甚</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　讓相</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M292 232 L344 232 L344 282 L292 282 Z" stroke-width="1.2"/>
      <path d="M300 232 L300 220 L336 220 L336 232" stroke-width="1"/>
      <path d="M314 220 L314 232" stroke-width="0.5"/>
      <path d="M412 244 L452 244 L452 282 L412 282 Z" stroke-width="1.1"/>
      <path d="M420 244 L420 234 L444 234 L444 244" stroke-width="0.8"/>
      <path d="M348 256 L370 256" stroke-width="0.9"/>
      <path d="M364 250 L372 256 L364 262" stroke-width="0.9"/>
    </g>
    <text x="318" y="264" font-size="10" fill="#8C2E23" text-anchor="middle" stroke="none">右</text>
    <text x="432" y="270" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">左</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">願以右丞相讓勃</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">乃謝病</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　分職</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M526 246 L556 246 L556 282 L526 282 Z" stroke-width="0.9"/>
      <path d="M532 246 L532 238 L550 238 L550 246" stroke-width="0.6"/>
      <path d="M596 240 L634 240 L634 282 L596 282 Z" stroke-width="1.2"/>
      <path d="M604 240 L604 230 L626 230 L626 240" stroke-width="0.8"/>
      <path d="M668 246 L698 246 L698 282 L668 282 Z" stroke-width="0.9"/>
      <path d="M674 246 L674 238 L692 238 L692 246" stroke-width="0.6"/>
    </g>
    <text x="541" y="272" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">廷尉</text>
    <text x="615" y="268" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">宰相</text>
    <text x="683" y="272" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">治粟</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">苟各有主者，而君所主者何事也</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">上佐天子理陰陽，下育萬物之宜</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

C56A_JS = r"""
const svg=document.getElementById("cp"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

C56B_JS = r"""
const svg=document.getElementById("cz"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def sh056_sanji():
    return page("三計", "世家二十六　陳丞相世家　反間　雲夢　平城", C56A_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　反间","say":"项王使使至汉。汉王为太牢具，举进。见楚使，即详惊曰「吾以为亚父使，乃项王使」！复持去，更以恶草具进楚使。楚使归，具以报项王，项王果大疑亚父。亚父疽发背而死。"},
                    {"k":"二　云梦","say":"平曰「古者天子巡狩，会诸侯。南方有云梦，陛下弟出伪游云梦，会诸侯于陈。陈，楚之西界，信闻天子以好出游，其势必无事而郊迎谒。谒，而陛下因禽之，此特一力士之事耳」。"},
                    {"k":"三　平城","say":"其明年，以护军中尉从攻反者韩王信于代。卒至平城，为匈奴所围，七日不得食。高帝用陈平奇计，使单于阏氏，围以得开。高帝既出，其计秘，世莫得闻。"},
                ], ensure_ascii=False) + ";\n" + C56A_JS,
                height=620, tip="三格：反间·伪游云梦·平城解围")

def sh056_sanzi():
    return page("三自處", "世家二十六　陳丞相世家　醇酒　讓相　分職", C56B_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　醇酒","say":"吕媭常以前陈平为高帝谋执樊哙，数谗曰「陈平为相非治事，日饮醇酒，戏妇女」。陈平闻，日益甚。吕太后闻之，私独喜，面质吕媭于陈平曰「儿妇人口不可用，顾君与我何如耳」。"},
                    {"k":"二　让相","say":"孝文帝立，以为太尉勃亲以兵诛吕氏，功多；陈平欲让勃尊位，乃谢病。平曰「高祖时，勃功不如臣平；及诛诸吕，臣功亦不如勃。愿以右丞相让勃」。于是以绛侯勃为右丞相，位次第一；平徙为左丞相，位次第二。"},
                    {"k":"三　分职","say":"上问左丞相平。平曰「有主者」。上曰「主者谓谁？」平曰「陛下即问决狱，责廷尉；问钱谷，责治粟内史」。上曰「苟各有主者，而君所主者何事也？」平曰「宰相者，上佐天子理阴阳，顺四时，下育万物之宜，外镇抚四夷诸侯，内亲附百姓，使卿大夫各得任其职焉」。"},
                ], ensure_ascii=False) + ";\n" + C56B_JS,
                height=620, tip="三格：醇酒自污·让右丞相·宰相分职")


J57A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="jh" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　薄曲</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M56 206 L138 206 L138 284 L56 284 Z" stroke-width="1"/>
      <path d="M70 206 L70 284 M84 206 L84 284 M98 206 L98 284 M112 206 L112 284 M126 206 L126 284" stroke-width="0.5"/>
      <path d="M56 234 L138 234 M56 262 L138 262" stroke-width="0.6"/>
      <path d="M60 284 L60 290 M72 284 L72 290 M96 284 L96 290 M108 284 L108 290 M132 284 L132 290" stroke-width="0.5"/>
      <path d="M152 214 L152 262 M162 210 L162 262 M172 206 L172 262 M182 208 L182 262 M192 214 L192 262" stroke-width="0.9"/>
      <path d="M150 262 Q172 272 194 262" stroke-width="0.8"/>
      <ellipse cx="152" cy="214" rx="2.6" ry="1.6"/><ellipse cx="162" cy="210" rx="2.6" ry="1.6"/><ellipse cx="172" cy="206" rx="2.6" ry="1.6"/><ellipse cx="182" cy="208" rx="2.6" ry="1.6"/><ellipse cx="192" cy="214" rx="2.6" ry="1.6"/>
    </g>
    <text x="97" y="196" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">薄曲</text>
    <text x="172" y="196" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">簫</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">勃以織薄曲為生，常為人吹簫給喪事</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">材官引彊</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　左袒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M288 286 L288 222 L336 222 L336 286" stroke-width="1"/>
      <path d="M424 286 L424 222 L472 222 L472 286" stroke-width="1"/>
      <path d="M286 216 L474 216" stroke-width="1"/>
      <path d="M300 228 L300 216 M322 228 L322 216 M438 228 L438 216 M460 228 L460 216" stroke-width="0.6"/>
      <path d="M344 232 L362 232 L362 242 L344 242 Z" stroke-width="0.8"/>
      <path d="M362 237 L392 237" stroke-width="1"/>
      <path d="M392 233 L400 231 L401 239 L392 241" stroke-width="0.7"/>
      <path d="M344 250 L362 250 L362 260 L344 260 Z" stroke-width="0.8"/>
      <path d="M362 255 L392 255" stroke-width="1"/>
      <path d="M392 251 L400 249 L401 257 L392 259" stroke-width="0.7"/>
      <path d="M344 268 L362 268 L362 278 L344 278 Z" stroke-width="0.8"/>
      <path d="M362 273 L392 273" stroke-width="1"/>
      <path d="M392 269 L400 267 L401 275 L392 277" stroke-width="0.7"/>
    </g>
    <text x="380" y="204" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">北軍</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">為呂氏右袒，為劉氏左袒</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">軍中皆左袒</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　牘背</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M552 202 L578 202 L578 282 L552 282 Z" stroke-width="1.1"/>
      <path d="M548 222 L582 222 M548 258 L582 258" stroke-width="0.6"/>
      <path d="M556 214 L556 282 M574 214 L574 282" stroke-width="0.3"/>
      <path d="M628 210 L664 210 L664 282 L628 282 Z" stroke-width="1.1"/>
      <path d="M636 230 L656 230 M636 244 L656 244 M636 258 L656 258 M636 272 L648 272" stroke-width="0.6"/>

    </g>
    <text x="565" y="192" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">牘</text>
    <text x="646" y="200" font-size="7.5" fill="#8C2E23" text-anchor="middle" stroke="none">牘背</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">獄吏乃書牘背示之</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「以公主為證」</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

J57B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="jz" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　細柳</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M118 286 L118 218 L226 218 L226 286" stroke-width="1"/>
      <path d="M126 218 L126 210 L142 210 L142 218 M162 218 L162 210 L178 210 L178 218 M198 218 L198 210 L214 210 L214 218" stroke-width="0.6"/>
      <path d="M150 286 L150 246 M194 286 L194 246" stroke-width="0.8"/>
      <path d="M146 246 L198 246" stroke-width="0.8"/>
      <path d="M154 286 L192 250 M192 286 L154 250" stroke-width="0.9"/>
      <circle cx="66" cy="274" r="10"/><circle cx="102" cy="274" r="10"/>
      <circle cx="66" cy="274" r="2.4"/><circle cx="102" cy="274" r="2.4"/>
      <path d="M56 252 L112 252 L112 264 L56 264 Z" stroke-width="1"/>
      <path d="M58 240 L110 240 L110 252 L58 252 Z" stroke-width="0.7"/>
      <path d="M112 258 L122 254" stroke-width="0.8"/>
    </g>
    <text x="204" y="204" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">細柳</text>
    <text x="86" y="232" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">天子車</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">軍中聞將軍令，不聞天子之詔</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">於是天子乃按轡徐行</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　絕糧</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M292 286 L292 216 L364 216 L364 286" stroke-width="1"/>
      <path d="M300 286 L300 222 L356 222 L356 286" stroke-width="0.6"/>
      <path d="M292 216 L292 208 L310 208 L310 216 M328 216 L328 208 L346 208 L346 216" stroke-width="0.6"/>
      <circle cx="392" cy="280" r="7"/><circle cx="392" cy="280" r="2"/>
      <path d="M384 262 L420 262 L420 274 L384 274 Z" stroke-width="1"/>
      <path d="M392 262 Q396 250 406 254 Q412 250 416 262" stroke-width="0.7"/>
      <path d="M432 246 L462 262" stroke-width="0.9"/>
      <path d="M462 262 L454 258 M462 262 L458 270" stroke-width="0.7"/>
      <path d="M444 238 L470 252" stroke-width="0.9"/>
      <path d="M470 252 L463 249 M470 252 L466 259" stroke-width="0.7"/>
      <path d="M436 274 L464 286" stroke-width="0.9"/>
      <path d="M464 286 L457 282 M464 286 L460 278" stroke-width="0.7"/>
    </g>
    <text x="328" y="202" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">昌邑</text>
    <text x="452" y="230" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">輕騎絕道</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">願以梁委之，絕其糧道</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">太尉不奉詔，堅壁不出</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　無箸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M556 226 L700 226 L700 234 L556 234 Z" stroke-width="1"/>
      <path d="M566 234 L566 286 M690 234 L690 286" stroke-width="0.7"/>
      <path d="M584 258 L656 258 L650 284 L590 284 Z" stroke-width="1"/>
      <path d="M600 262 L642 262 L638 278 L604 278 Z" stroke-width="0.8"/>
      <path d="M606 266 L636 266 M606 272 L636 272" stroke-width="0.3"/>
      <path d="M674 254 L694 244 M680 258 L694 252" stroke-width="0.5" stroke-dasharray="5 4"/>
      <path d="M671 274 L685 274 L685 284 L671 284 Z" stroke-width="0.8"/>
      <path d="M675 274 L675 284 M681 274 L681 284" stroke-width="0.3"/>
    </g>
    <text x="618" y="248" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">大胾</text>
    <text x="686" y="256" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">無櫡</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">獨置大胾，無切肉，又不置櫡</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">此怏怏者非少主臣也</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

J57A_JS = r"""
const svg=document.getElementById("jh"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

J57B_JS = r"""
const svg=document.getElementById("jz"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def sh057_sanben():
    return page("三本", "世家二十七　絳侯周勃世家　薄曲　左袒　牘背", J57A_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　薄曲","say":"绛侯周勃者，沛人也。其先卷人，徙沛。勃以织薄曲为生，常为人吹箫给丧事，材官引强。"},
                    {"k":"二　左袒","say":"太尉将之入军门，行令军中曰「为吕氏右袒，为刘氏左袒，军中皆左袒」。太尉遂将北军，然尚有南军。丞相平乃召朱虚侯章，令佐太尉。"},
                    {"k":"三　牘背","say":"勃恐，不知置辞。吏稍侵辱之。勃以千金与狱吏，狱吏乃书牍背示之，曰「以公主为证」。公主者，孝文帝女也，勃太子胜之尚之，故狱吏教引以为证。"},
                ], ensure_ascii=False) + ";\n" + J57A_JS,
                height=620, tip="三格：织薄曲·北军左袒·狱吏牍背")

def sh057_sanjie():
    return page("三節", "世家二十七　絳侯周勃世家　細柳　絕糧　無箸", J57B_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　细柳","say":"上自劳军。至霸上及棘门军，直驰入，将以下骑送迎。已而之细柳军，军士吏被甲，锐兵刃，彀弓弩，持满。天子先驱至，不得入。先驱曰「天子且至！」军门都尉曰「将军令曰：军中闻将军令，不闻天子之诏」。"},
                    {"k":"二　绝粮","say":"太尉既会兵荥阳，吴方攻梁，梁急，请救。太尉引兵东北走昌邑，深壁而守。梁日使使请太尉，太尉守便宜，不肯往。梁上书言景帝，景帝使使诏救梁。太尉不奉诏，坚壁不出，而使轻骑兵弓高侯等绝吴楚兵后食道。"},
                    {"k":"三　无箸","say":"顷之，景帝居禁中，召条侯，赐食。独置大胾，无切肉，又不置櫡。条侯心不平，顾谓尚席取櫡。景帝视而笑曰「此不足君所乎？」条侯免冠谢。上起，条侯因趋出。景帝以目送之，曰「此怏怏者非少主臣也！」"},
                ], ensure_ascii=False) + ";\n" + J57B_JS,
                height=620, tip="三格：细柳军门·昌邑绝粮·赐食无箸")


L58A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lxa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　東苑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M52 286 L52 252 L232 252 L232 286" stroke-width="1"/>
      <path d="M60 252 L60 246 L76 246 L76 252 M92 252 L92 246 L108 246 L108 252 M124 252 L124 246 L140 246 L140 252 M156 252 L156 246 L172 246 L172 252 M188 252 L188 246 L204 246 L204 252 M220 252 L220 246 L232 246" stroke-width="0.5"/>
      <path d="M118 286 L118 270 L164 270 L164 286" stroke-width="0.8"/>
      <path d="M66 196 L214 196 L214 206 L66 206 Z" stroke-width="1"/>
      <path d="M66 196 L74 188 L206 188 L214 196" stroke-width="0.7"/>
      <path d="M80 206 L80 252 M110 206 L110 252 M140 206 L140 252 M170 206 L170 252 M200 206 L200 252" stroke-width="0.6"/>
      <path d="M74 188 L86 176 L194 176 L206 188" stroke-width="0.5"/>
    </g>
    <text x="140" y="172" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">複道</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">筑東苑方三百餘里，廣睢陽城七十里</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">自宮連屬於平臺三十餘里</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　旌旗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M316 286 L316 190" stroke-width="0.9"/>
      <path d="M316 194 L372 198 L372 216 L316 212 Z" stroke-width="0.9"/>
      <path d="M322 200 L366 204 M322 206 L366 210" stroke-width="0.3"/>
      <path d="M400 286 L400 204" stroke-width="0.8"/>
      <path d="M400 206 L442 212 L442 226 L400 220 Z" stroke-width="0.8"/>
      <path d="M406 212 L436 216" stroke-width="0.3"/>
      <circle cx="404" cy="280" r="8"/><circle cx="404" cy="280" r="2"/>
      <path d="M396 262 L440 262 L440 274 L396 274 Z" stroke-width="0.9"/>
      <path d="M440 268 L452 264" stroke-width="0.6"/>
      <circle cx="456" cy="280" r="8"/><circle cx="456" cy="280" r="2"/>
    </g>
    <text x="344" y="182" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">天子旌旗</text>
    <text x="424" y="238" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">千乘萬騎</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">得賜天子旌旗，出從千乘萬騎</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">出言蹕，入言警</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　府庫</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M534 262 L590 262" stroke-width="0.9"/>
      <path d="M540 262 L540 286 M584 262 L584 286" stroke-width="0.6"/>
      <path d="M548 262 L544 218 M556 262 L560 214 M568 262 L572 218" stroke-width="0.9"/>
      <path d="M544 218 L540 214 L548 214 M560 214 L556 210 L564 210 M572 218 L568 214 L576 214" stroke-width="0.5"/>
      <path d="M604 262 L648 262 L648 282 L604 282 Z" stroke-width="1"/>
      <path d="M610 262 L610 250 L642 250 L642 262" stroke-width="0.7"/>
      <circle cx="664" cy="252" r="4"/><circle cx="674" cy="246" r="4"/><circle cx="684" cy="252" r="4"/>
      <path d="M664 256 Q674 262 684 256" stroke-width="0.5"/>
    </g>
    <text x="562" y="204" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">弩弓矛</text>
    <text x="626" y="244" font-size="7.5" fill="#8C2E23" text-anchor="middle" stroke="none">金錢</text>
    <text x="676" y="228" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">珠玉</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">兵器弩弓矛數十萬</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">珠玉寶器多於京師</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

L58B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lxb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　燕飲</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M56 262 L230 262 L230 268 L56 268 Z" stroke-width="1"/>
      <path d="M64 268 L64 286 M222 268 L222 286" stroke-width="0.6"/>
      <path d="M84 232 L100 232 L98 256 L86 256 Z" stroke-width="1"/>
      <path d="M80 232 L104 232" stroke-width="0.6"/>
      <path d="M88 256 L88 262 M96 256 L96 262" stroke-width="0.5"/>
      <path d="M132 240 L148 240 L146 258 L134 258 Z" stroke-width="1"/>
      <path d="M126 236 L154 236 L150 244 L130 244 Z" stroke-width="0.9"/>
      <path d="M134 258 L134 262 M146 258 L146 262" stroke-width="0.5"/>
      <path d="M180 250 L212 250 L212 262 L180 262 Z" stroke-width="0.9"/>
      <path d="M186 244 L206 244" stroke-width="0.5"/>
    </g>
    <text x="140" y="222" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">燕飲</text>
    <text x="142" y="304" text-anchor="middle" font-size="9.5" fill="#8C2E23" stroke="none">千秋萬歲後傳於王</text>
    <text x="142" y="324" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">王辭謝，雖知非至言，然心內喜</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　罍樽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M352 286 Q340 250 348 228 L390 228 Q398 250 386 286" stroke-width="1.2"/>
      <path d="M344 228 L394 228 L394 216 L344 216 Z" stroke-width="0.9"/>
      <path d="M350 216 L350 208 L362 204 L374 204" stroke-width="0.6"/>
      <path d="M348 244 L338 240 M390 244 L400 240" stroke-width="0.7"/>
      <path d="M352 250 L386 250" stroke-width="0.3"/>
      <path d="M300 286 L300 236 L316 236 L316 286" stroke-width="0.9"/>
      <path d="M318 286 L430 286" stroke-width="0.5"/>
      <path d="M318 262 L430 262" stroke-width="0.4" stroke-dasharray="6 5"/>
      <path d="M418 246 L446 246 L446 258 L418 258 Z" stroke-width="0.8"/>
    </g>
    <text x="380" y="196" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">罍樽　直千金</text>
    <text x="300" y="230" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">府</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">先王有命，無得以罍樽與人</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">平王直使人開府取罍樽，賜任王后</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　桐葉</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M574 244 L596 214 L618 232 L640 208 L662 236 L646 262 L614 268 L590 258 Z" stroke-width="1"/>
      <path d="M596 214 L612 268 M618 232 L617 268 M640 208 L633 262 M574 244 L588 258" stroke-width="0.3"/>
      <path d="M614 268 L620 286" stroke-width="0.7"/>
      <path d="M672 274 L692 274 L692 268 L682 256 L672 268 Z" stroke-width="0.9"/>
      <path d="M672 268 L692 268" stroke-width="0.4"/>
    </g>
    <text x="618" y="200" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">桐葉</text>
    <text x="680" y="280" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">圭</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">取一桐葉以與之，曰「吾用封汝」</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">人主無過舉，不當有戲言</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

L58A_JS = r"""
const svg=document.getElementById("lxa"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

L58B_JS = r"""
const svg=document.getElementById("lxb"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def sh058_sanzan():
    return page("三僭", "世家二十八　梁孝王世家　東苑　旌旗　府庫", L58A_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　东苑","say":"孝王，窦太后少子也，爱之，赏赐不可胜道。于是孝王筑东苑，方三百余里。广睢阳城七十里。大治宫室，为复道，自宫连属于平台三十余里。"},
                    {"k":"二　旌旗","say":"得赐天子旌旗，出从千乘万骑。东西驰猎，拟于天子。出言跸，入言警。招延四方豪桀，自山以东游说之士莫不毕至。"},
                    {"k":"三　府库","say":"公孙诡多奇邪计，初见王，赐千金，官至中尉，梁号之曰公孙将军。梁多作兵器弩弓矛数十万，而府库金钱且百巨万，珠玉宝器多于京师。"},
                ], ensure_ascii=False) + ";\n" + L58A_JS,
                height=620, tip="三格：东苑复道·天子旌旗·府库兵器")

def sh058_sanyan():
    return page("三言", "世家二十八　梁孝王世家　燕飲　罍樽　桐葉", L58B_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　燕饮","say":"二十五年，复入朝。是时上未置太子也。上与梁王燕饮，尝从容言曰「千秋万岁后传于王」。王辞谢。虽知非至言，然心内喜。太后亦然。"},
                    {"k":"二　罍樽","say":"初，孝王在时，有罍樽，直千金。孝王诫后世，善保罍樽，无得以与人。任王后闻而欲得罍樽。平王大母李太后曰「先王有命，无得以罍樽与人。他物虽百巨万，犹自恣也」。任王后绝欲得之。"},
                    {"k":"三　桐叶","say":"故成王与小弱弟立树下，取一桐叶以与之，曰「吾用封汝」。周公闻之，进见曰「天王封弟，甚善」。成王曰「吾直与戏耳」。周公曰「人主无过举，不当有戏言，言之必行之」。于是乃封小弟以应县。"},
                ], ensure_ascii=False) + ";\n" + L58B_JS,
                height=620, tip="三格：燕饮传位之言·罍樽先王之命·桐叶戏言")


W59A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="wza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　儒服</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M64 244 L64 286 M212 244 L212 286" stroke-width="0.9"/>
      <path d="M56 244 L220 244" stroke-width="1.2"/>
      <path d="M92 244 L84 250 L92 258 L92 286 L118 286 L118 258 L126 250 L118 244" stroke-width="1.1"/>
      <path d="M92 258 L86 274 L78 286 M118 258 L124 274 L132 286" stroke-width="0.7"/>
      <path d="M100 244 L110 258 M110 244 L100 258" stroke-width="0.5"/>
      <path d="M124 250 Q136 262 148 258" stroke-width="0.6"/>
      <path d="M100 262 L118 262" stroke-width="0.3"/>
      <path d="M162 208 L182 208 L182 200 L186 194 L190 200 L190 208 L210 208" stroke-width="0.9"/>
      <path d="M162 208 Q186 216 210 208" stroke-width="0.7"/>
      <path d="M186 194 L186 188" stroke-width="0.5"/>
    </g>
    <text x="186" y="180" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">冠</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">被服造次必於儒者</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">山東諸儒多從之游</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　折軸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M300 262 L420 250 L424 264 L304 276 Z" stroke-width="1"/>
      <circle cx="318" cy="280" r="9"/><circle cx="318" cy="280" r="2.4"/>
      <circle cx="402" cy="292" r="9"/><circle cx="402" cy="292" r="2.4"/>
      <path d="M318 271 L318 250" stroke-width="0.6"/>
      <path d="M300 258 L366 252" stroke-width="1"/>
      <path d="M370 251 L376 251 L381 245 L386 252 L392 251 L398 251" stroke-width="1"/>
      <path d="M402 250 L424 248" stroke-width="0.9"/>
      <path d="M424 258 L444 276 L438 282" stroke-width="0.8"/>
      <path d="M452 268 L472 262" stroke-width="0.4" stroke-dasharray="5 5"/>
    </g>
    <text x="380" y="232" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">軸折車廢</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">既已上車，軸折車廢</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">江陵父老流涕曰「吾王不反矣」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　牛車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <path d="M556 240 Q552 230 560 228 L600 228 Q612 232 612 246 L612 264 Q612 272 604 272 L566 272 Q556 268 556 258 Z" stroke-width="1.1"/>
      <path d="M556 252 L540 244 L536 250" stroke-width="0.9"/>
      <path d="M540 244 L534 236 M544 246 L540 238" stroke-width="0.6"/>
      <path d="M556 268 L556 286 M566 272 L566 286 M602 272 L602 286 M612 266 L612 286" stroke-width="0.6"/>
      <path d="M612 248 L646 252" stroke-width="0.7"/>
      <circle cx="660" cy="278" r="9"/><circle cx="660" cy="278" r="2.4"/>
      <path d="M646 256 L700 256 L700 268 L646 268 Z" stroke-width="1"/>
      <path d="M652 256 L652 286 M694 256 L694 286" stroke-width="0.4"/>
      <path d="M700 250 L714 244" stroke-width="0.6"/>
    </g>
    <text x="584" y="216" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">牛</text>
    <text x="672" y="240" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">車</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">其後諸侯貧者或乘牛車也</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">諸侯獨得食租稅，奪之權</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

W59B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="wzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　藥</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M40 286 L244 286" stroke-width="0.7"/>
      <path d="M70 250 L226 250 L226 256 L70 256 Z" stroke-width="1"/>
      <path d="M78 256 L78 286 M218 256 L218 286" stroke-width="0.6"/>
      <path d="M92 226 Q78 226 78 244 L78 250 L132 250 L132 244 Q132 226 118 226" stroke-width="1.1"/>
      <path d="M92 226 L118 226" stroke-width="0.6"/>
      <path d="M132 240 L142 236 L146 250" stroke-width="0.8"/>
      <path d="M158 250 L172 250 L169 218 L161 218 Z" stroke-width="1"/>
      <path d="M161 218 L169 218" stroke-width="0.7"/>
      <path d="M180 250 L188 250 L188 214" stroke-width="0.8"/>
      <circle cx="188" cy="212" r="2.5"/>
    </g>
    <text x="132" y="208" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">藥</text>
    <text x="142" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">醫進藥，太子勃不自嘗藥</text>
    <text x="142" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">又不宿留侍病</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　榷會</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M276 286 L484 286" stroke-width="0.7"/>
      <path d="M330 286 L330 226 L446 226 L446 286" stroke-width="1.1"/>
      <path d="M322 226 L454 226 L446 212 L330 212 Z" stroke-width="0.9"/>
      <path d="M356 286 L356 226 M420 286 L420 226" stroke-width="0.5"/>
      <path d="M348 286 L348 262 L366 262 L366 286" stroke-width="0.8"/>
      <path d="M410 286 L410 262 L428 262 L428 286" stroke-width="0.8"/>
      <path d="M370 250 L398 250" stroke-width="0.6"/>
      <circle cx="384" cy="244" r="5"/><circle cx="378" cy="252" r="4"/>
    </g>
    <text x="384" y="204" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">市</text>
    <text x="380" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">使使即縣為賈人榷會</text>
    <text x="380" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">入多於國經租稅</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　樓車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M516 286 L724 286" stroke-width="0.7"/>
      <circle cx="570" cy="278" r="9"/><circle cx="570" cy="278" r="2.4"/>
      <circle cx="628" cy="278" r="9"/><circle cx="628" cy="278" r="2.4"/>
      <path d="M560 258 L638 258 L638 270 L560 270 Z" stroke-width="1"/>
      <path d="M562 258 L562 226 L636 226 L636 258" stroke-width="1"/>
      <path d="M566 226 L566 210 L574 210 L574 226 M626 226 L626 210 L634 210 L634 226" stroke-width="0.6"/>
      <path d="M574 236 L626 236 M574 246 L626 246" stroke-width="0.4"/>
      <path d="M644 250 L690 250" stroke-width="0.8"/>
      <path d="M690 250 L682 245 M690 250 L682 255" stroke-width="0.7"/>
      <path d="M652 240 L684 240" stroke-width="0.7"/>
      <path d="M684 240 L676 236 M684 240 L676 244" stroke-width="0.6"/>
    </g>
    <text x="600" y="200" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">樓車</text>
    <text x="672" y="232" font-size="7.5" fill="#7C6D5C" text-anchor="middle" stroke="none">鏃矢</text>
    <text x="618" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">私作樓車鏃矢戰守備</text>
    <text x="618" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">候淮南之起</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

W59A_JS = r"""
const svg=document.getElementById("wza"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

W59B_JS = r"""
const svg=document.getElementById("wzb"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def sh059_sanwu():
    return page("三物", "世家二十九　五宗世家　儒服　折軸　牛車", W59A_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　儒服","say":"河间献王德，以孝景帝前二年用皇子为河间王。好儒学，被服造次必于儒者。山东诸儒多从之游。"},
                    {"k":"二　折轴","say":"四年，坐侵庙壖垣为宫，上征荣。荣行，祖于江陵北门。既已上车，轴折车废。江陵父老流涕窃言曰「吾王不反矣！」荣至，诣中尉府簿。中尉郅都责讯王，王恐，自杀。葬蓝田。燕数万衔土置冢上，百姓怜之。"},
                    {"k":"三　牛车","say":"太史公曰：高祖时诸侯皆赋，得自除内史以下，汉独为置丞相，黄金印……自吴楚反后，五宗王世，汉为置二千石，去「丞相」曰「相」，银印。诸侯独得食租税，夺之权。其后诸侯贫者或乘牛车也。"},
                ], ensure_ascii=False) + ";\n" + W59A_JS,
                height=620, tip="三格：儒服·折轴之车·牛车")

def sh059_sansi():
    return page("三私", "世家二十九　五宗世家　藥　榷會　樓車", W59B_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　药","say":"及宪王病甚，诸幸姬常侍病，故王后亦以妒媢不常侍病，辄归舍。医进药，太子勃不自尝药，又不宿留侍病。及王薨，王后、太子乃至。"},
                    {"k":"二　榷会","say":"而赵王擅权，使使即县为贾人榷会，入多于国经租税。以是赵王家多金钱，然所赐姬诸子，亦尽之矣。"},
                    {"k":"三　楼车","say":"胶东康王寄，以孝景中二年用皇子为胶东王。二十八年卒。淮南王谋反时，寄微闻其事，私作楼车鏃矢战守备，候淮南之起。及吏治淮南之事，辞出之。寄于上最亲，意伤之，发病而死，不敢置后。"},
                ], ensure_ascii=False) + ";\n" + W59B_JS,
                height=620, tip="三格：药不尝·县为榷会·私作楼车")


W60A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="wsa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　青社　東土</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M78 288 L78 262 L202 262 L202 288" stroke-width="1"/>
      <path d="M78 262 L90 254 L190 254 L202 262" stroke-width="0.8"/>
      <path d="M90 254 L98 248 L182 248 L190 254" stroke-width="0.7"/>
      <path d="M112 288 L112 262 M168 262 L168 288" stroke-width="0.4"/>
      <path d="M120 254 Q120 230 140 228 Q160 230 160 254" stroke-width="1"/>
      <path d="M120 254 L160 254" stroke-width="0.7"/>
      <path d="M140 228 L130 212 M138 216 L126 202" stroke-width="0.8"/>
      <path d="M140 228 L150 214 M142 222 L154 204" stroke-width="0.8"/>
      <path d="M122 242 L158 242" stroke-width="0.5"/>
      <path d="M136 242 Q140 248 144 242" stroke-width="0.4"/>
      <path d="M47 206 L47 248" stroke-width="0.7"/>
      <path d="M53 206 L53 248" stroke-width="0.7"/>
      <path d="M59 206 L59 248" stroke-width="0.7"/>
      <path d="M65 206 L65 248" stroke-width="0.7"/>
      <path d="M71 206 L71 248" stroke-width="0.7"/>
      <path d="M45 216 L71 216 M45 238 L71 238" stroke-width="0.5"/>
    </g>
    <text x="140" y="186" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">白茅裹青土</text>
    <text x="57" y="200" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">策</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">受茲青社</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">封于東土　世為漢藩輔</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　玄社　北土</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M316 288 L316 262 L440 262 L440 288" stroke-width="1"/>
      <path d="M316 262 L328 254 L428 254 L440 262" stroke-width="0.8"/>
      <path d="M328 254 L336 248 L420 248 L428 254" stroke-width="0.7"/>
      <path d="M350 288 L350 262 M406 262 L406 288" stroke-width="0.4"/>
      <path d="M358 254 Q358 230 378 228 Q398 230 398 254" stroke-width="1"/>
      <path d="M358 254 L398 254" stroke-width="0.7"/>
      <path d="M378 228 L368 212 M376 216 L364 202" stroke-width="0.8"/>
      <path d="M378 228 L388 214 M380 222 L392 204" stroke-width="0.8"/>
      <path d="M360 242 L396 242" stroke-width="0.5"/>
      <path d="M374 242 Q378 248 382 242" stroke-width="0.4"/>
      <path d="M285 206 L285 248" stroke-width="0.7"/>
      <path d="M291 206 L291 248" stroke-width="0.7"/>
      <path d="M297 206 L297 248" stroke-width="0.7"/>
      <path d="M303 206 L303 248" stroke-width="0.7"/>
      <path d="M309 206 L309 248" stroke-width="0.7"/>
      <path d="M283 216 L309 216 M283 238 L309 238" stroke-width="0.5"/>
    </g>
    <text x="378" y="186" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">白茅裹玄土</text>
    <text x="295" y="200" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">策</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">受茲玄社</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">封于北土　世為漢藩輔</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　赤社　南土</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M554 288 L554 262 L678 262 L678 288" stroke-width="1"/>
      <path d="M554 262 L566 254 L666 254 L678 262" stroke-width="0.8"/>
      <path d="M566 254 L574 248 L658 248 L666 254" stroke-width="0.7"/>
      <path d="M588 288 L588 262 M644 262 L644 288" stroke-width="0.4"/>
      <path d="M596 254 Q596 230 616 228 Q636 230 636 254" stroke-width="1"/>
      <path d="M596 254 L636 254" stroke-width="0.7"/>
      <path d="M616 228 L606 212 M614 216 L602 202" stroke-width="0.8"/>
      <path d="M616 228 L626 214 M618 222 L630 204" stroke-width="0.8"/>
      <path d="M598 242 L634 242" stroke-width="0.5"/>
      <path d="M612 242 Q616 248 620 242" stroke-width="0.4"/>
      <path d="M523 206 L523 248" stroke-width="0.7"/>
      <path d="M529 206 L529 248" stroke-width="0.7"/>
      <path d="M535 206 L535 248" stroke-width="0.7"/>
      <path d="M541 206 L541 248" stroke-width="0.7"/>
      <path d="M547 206 L547 248" stroke-width="0.7"/>
      <path d="M521 216 L547 216 M521 238 L547 238" stroke-width="0.5"/>
    </g>
    <text x="616" y="186" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">白茅裹赤土</text>
    <text x="533" y="200" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">策</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">受茲赤社</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">封于南土　世為漢藩輔</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

W60B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="wsb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　慎內</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M98 288 L98 222 M180 222 L180 288" stroke-width="1.1"/>
      <path d="M92 222 L186 222" stroke-width="1"/>
      <path d="M92 216 L186 216" stroke-width="0.6"/>
      <path d="M104 226 L104 262 Q110 268 116 262 Q122 256 128 262 Q134 268 140 262 Q146 256 152 262 Q158 268 164 262 Q170 256 176 262 L176 226" stroke-width="0.9"/>
      <path d="M104 234 Q140 240 176 234" stroke-width="0.4"/>
      <path d="M128 248 L112 236 M152 248 L168 236" stroke-width="0.6"/>
      <path d="M134 248 Q140 244 146 248" stroke-width="0.5"/>
      <path d="M140 248 L140 254" stroke-width="0.4"/>
      <path d="M198 246 L222 246 L222 284" stroke-width="0.7"/>
      <circle cx="199" cy="242" r="5"/>
      <path d="M204 242 L218 236" stroke-width="0.4"/>
      <path d="M206 250 L206 262 Q210 266 214 262" stroke-width="0.4"/>
    </g>
    <text x="140" y="204" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">帷　門以內</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">齊地多變詐，不習於禮義</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">故戒之曰「恭朕之詔」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　無作怨</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M296 288 Q340 266 384 288" stroke-width="0.8"/>
      <path d="M340 288 L348 256 L352 232 L380 232 L384 256 L392 288" stroke-width="1.1"/>
      <path d="M348 256 L384 256" stroke-width="0.6"/>
      <path d="M352 232 L360 226 L360 232 M366 232 L366 224 L372 232 M378 232 L378 226 L384 232" stroke-width="0.7"/>
      <path d="M356 240 L376 240" stroke-width="0.3"/>
      <path d="M354 262 L378 262 M352 274 L380 274" stroke-width="0.4"/>
      <path d="M362 226 Q356 210 364 200 Q372 192 368 182" stroke-width="0.4" stroke-dasharray="4 4"/>
      <path d="M374 222 Q370 204 378 194 Q386 186 382 176" stroke-width="0.4" stroke-dasharray="4 4"/>
      <path d="M344 290 L344 288" stroke-width="0.5"/>
    </g>
    <text x="368" y="170" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">烽　燧</text>
    <text x="374" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">燕土墝埆，北迫匈奴</text>
    <text x="374" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「毋作怨　毋卹德　毋乃廢備」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　慎外</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M534 286 Q528 280 534 274 Q542 268 548 274 Q554 280 548 286" stroke-width="0.5"/>
      <path d="M556 286 Q552 278 558 272 Q568 266 574 274 Q578 282 572 286" stroke-width="0.5"/>
      <path d="M640 286 Q634 280 640 274 Q650 268 656 274 Q662 280 656 286" stroke-width="0.5"/>
      <path d="M668 286 Q662 278 668 272 Q678 266 684 274 Q690 282 684 286" stroke-width="0.5"/>
      <path d="M700 286 Q696 280 702 274 Q710 270 714 276" stroke-width="0.4"/>
      <path d="M566 268 Q566 286 582 288 L626 288 Q644 286 648 268" stroke-width="1.1"/>
      <path d="M566 268 L648 268" stroke-width="0.9"/>
      <path d="M580 268 L580 262 L636 262 L636 268" stroke-width="0.4"/>
      <path d="M576 268 L572 252 M638 268 L644 252" stroke-width="0.7"/>
      <path d="M598 268 L606 288" stroke-width="0.4"/>
      <path d="M562 240 Q590 232 618 240" stroke-width="0.4" stroke-dasharray="5 5"/>
      <path d="M640 240 Q668 232 696 240" stroke-width="0.4" stroke-dasharray="5 5"/>
    </g>
    <text x="610" y="228" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">江湖之閒　其人輕心</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">毋侗好軼　毋邇宵人</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「臣不作威　不作福」</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

W60A_JS = r"""
const svg=document.getElementById("wsa"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

W60B_JS = r"""
const svg=document.getElementById("wsb"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def sh060_sance():
    return page("三策", "世家三十　三王世家　青社　玄社　赤社", W60A_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　齐王策","say":"维六年四月乙巳，皇帝使御史大夫汤庙立子闳为齐王。曰：於戏，小子闳，受兹青社！朕承祖考，维稽古建尔国家，封于东土，世为汉藩辅。"},
                    {"k":"二　燕王策","say":"维六年四月乙巳，皇帝使御史大夫汤庙立子旦为燕王。曰：於戏，小子旦，受兹玄社！朕承祖考，维稽古，建尔国家，封于北土，世为汉藩辅。"},
                    {"k":"三　广陵王策","say":"维六年四月乙巳，皇帝使御史大夫汤庙立子胥为广陵王。曰：於戏，小子胥，受兹赤社！朕承祖考，维稽古建尔国家，封于南土，世为汉藩辅。"},
                ], ensure_ascii=False) + ";\n" + W60A_JS,
                height=620, tip="三格：青社东土·玄社北土·赤社南土")

def sh060_sanjie():
    return page("三诫", "世家三十　三王世家　慎内　无作怨　慎外", W60B_HTML,
                "const DATA=" + json.dumps([
                    {"k":"一　诫齐以慎内","say":"齐地多变诈，不习于礼义，故戒之曰「恭朕之诏，唯命不可为常。人之好德，能明显光。不图于义，使君子怠慢」。齐王之國，左右维持以礼义，不幸中年早夭。然全身无过，如其策意。"},
                    {"k":"二　诫燕以无作怨","say":"燕土墝埆，北迫匈奴，其人民勇而少虑，故诫之曰「荤粥氏无有孝行而禽兽心」。「悉若心，无作怨」者，勿使从俗以怨望也。「无俷德」者，勿使背德也。「无废备」者，无乏武备，常备匈奴也。"},
                    {"k":"三　诫广陵以慎外","say":"夫广陵在吴越之地，其民精而轻，故诫之曰「江湖之闲，其人轻心」。「臣不作威」者，勿使因轻以倍义也。「臣不作福」者，勿使行财币，厚赏赐，以立声誉，为四方所归也。"},
                ], ensure_ascii=False) + ";\n" + W60B_JS,
                height=620, tip="三格：帷慎内·烽燧无作怨·江湖慎外")


FIGS = {
    "sh025-a-san-fen": sh025_sunyi,
    "sh025-b-bian-zhong": sh025_bianzhong,
    "sh026-a-bu": sh026_bu,
    "sh026-b-guibiao": sh026_guibiao,
    "sh027-a-fenye": sh027_fenye,
    "sh027-b-hunyi": sh027_hunyi,
    "sh028-a-fentan": sh028_fentan,
    "sh028-b-sici": sh028_sici,
    "sh029-a-hedao": sh029_hedao,
    "sh029-b-kou": sh029_kou,
    "sh030-a-qianfa": sh030_qianfa,
    "sh030-b-pingzhun": sh030_pingzhun,
    "sh031-a-jian": sh031_jian,
    "sh031-b-shixi": sh031_shixi,
    "sh032-a-daobi": sh032_daobi,
    "sh032-b-tianshi": sh032_tianshi,
    "sh033-a-jinteng": sh033_jinteng,
    "sh033-b-lishen": sh033_lishen,
    "sh034-a-gantang": sh034_gantang,
    "sh034-b-sie": sh034_sie,
    "sh035-a-sanjian": sh035_sanjian,
    "sh035-b-shizi": sh035_shizi,
    "sh036-a-gua": sh036_gua,
    "sh036-b-erwang": sh036_erwang,
    "sh037-a-baimao": sh037_baimao,
    "sh037-b-sijiang": sh037_sijiang,
    "sh038-a-sanren": sh038_sanren,
    "sh038-b-shiluan": sh038_shiluan,
    "sh039-a-tongye": sh039_tongye,
    "sh039-b-quwo": sh039_quwo,
    "sh040-a-zhangyi": sh040_zhangyi,
    "sh040-b-sanding": sh040_sanding,
    "sh041-a-xuandan": sh041_xuandan,
    "sh041-b-sizhiren": sh041_sizhiren,
    "sh042-a-huangquan": sh042_huangquan,
    "sh042-b-zichan": sh042_zichan,
    "sh043-a-xiaogong": sh043_xiaogong,
    "sh043-b-hufu": sh043_hufu,
    "sh044-a-wanwenhou": sh044_wanwenhou,
    "sh044-b-qiefu": sh044_qiefu,
    "sh045-a-hanjue": sh045_hanjue,
    "sh045-b-shangdang": sh045_shangdang,
    "sh046-a-chenwan": sh046_chenwan,
    "sh046-b-qiwang": sh046_qiwang,
    "sh047-a-jiagu": sh047_jiagu,
    "sh047-b-chencai": sh047_chencai,
    "sh048-a-dazexiang": sh048_dazexiang,
    "sh048-b-zhangchu": sh048_zhangchu,
    "sh049-a-xufu": sh049_xufu,
    "sh049-b-yixian": sh049_yixian,
    "sh050-a-geng": sh050_geng,
    "sh050-b-jian": sh050_jian,
    "sh051-a-liujia": sh051_liujia,
    "sh052-a-gengtian": sh052_gengtian,
    "sh052-b-yifen": sh052_yifen,
    "sh053-a-gongren": sh053_gongren,
    "sh053-b-ziqu": sh053_ziqu,
    "sh054-a-sanjie": sh054_sanjie,
    "sh054-b-qingjing": sh054_qingjing,
    "sh055-a-sanwu": sh055_sanwu,
    "sh055-b-santui": sh055_santui,
    "sh056-a-sanji": sh056_sanji,
    "sh056-b-sanzi": sh056_sanzi,
    "sh057-a-sanben": sh057_sanben,
    "sh057-b-sanjie": sh057_sanjie,
    "sh058-a-sanzan": sh058_sanzan,
    "sh058-b-sanyan": sh058_sanyan,
    "sh059-a-sanwu": sh059_sanwu,
    "sh059-b-sansi": sh059_sansi,
    "sh060-a-sance": sh060_sance,
    "sh060-b-sanjie": sh060_sanjie,
    "sh051-b-cetui": sh051_tiansheng,
}



# ---- 分篇图模块自动装载（scripts/figs/*.py，各导出 FIGS 字典）----
LOADER_FIGS = True
try:
    import glob, importlib.util
    for _p in sorted(glob.glob(os.path.join(ROOT, "scripts", "figs", "*.py"))):
        if _p.endswith("__init__.py"):
            continue
        _name = "figmod_" + os.path.basename(_p)[:-3]
        _spec = importlib.util.spec_from_file_location(_name, _p)
        _mod = importlib.util.module_from_spec(_spec)
        _spec.loader.exec_module(_mod)
        FIGS.update(getattr(_mod, "FIGS", {}))
except Exception as _e:
    print("figs loader:", _e)


def main():
    os.makedirs(FIG, exist_ok=True)
    want = sys.argv[1:]
    for key, fn in FIGS.items():
        if want and not any(key.startswith(w) for w in want):
            continue
        out = os.path.join(FIG, key + ".html")
        with open(out, "w", encoding="utf-8") as f:
            f.write(fn())
        print("write", key, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
