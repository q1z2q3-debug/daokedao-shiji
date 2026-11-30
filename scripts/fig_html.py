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
                extra_css="svg text{font-family:inherit}", height=560,
                tip="一蔀七十六年，四章，一章十九年而七闰；点任一年，见其章次与冬至方位")


# ── 四　圭表测影（3D 可旋转） ─────────────────────────────
GB_HTML = r"""
<div id="stage" style="width:100%;height:430px;border:1px solid #B9B1A3;background:linear-gradient(#F3EFE7,#E6DFD2)"></div>
<div class="row" style="display:flex;gap:10px;align-items:center;margin-top:8px;font-size:12.5px;color:#3B3630">
  <span>拖动旋转 · 滚轮缩放</span>
  <button id="btnA" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">侧视</button>
  <button id="btnB" style="font:inherit;padding:3px 10px;border:1px solid #B9B1A3;background:#F7F4EE;cursor:pointer">俯视</button>
  <span id="read" style="color:#8C2E23">点表、圭、影，各见其名</span>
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


FIGS = {
    "sh025-a-san-fen": sh025_sunyi,
    "sh025-b-bian-zhong": sh025_bianzhong,
    "sh026-a-bu": sh026_bu,
    "sh026-b-guibiao": sh026_guibiao,
}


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
