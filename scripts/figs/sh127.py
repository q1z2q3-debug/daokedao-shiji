# -*- coding: utf-8 -*-
"""SH127《日者列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　式</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M96 194 L188 194 L188 272 L96 272 Z" stroke-width="0.24"/>
      <path d="M102 200 L182 200 L182 266 L102 266 Z" stroke-width="0.08"/>
      <circle cx="142" cy="233" r="31" stroke-width="0.22"/>
      <circle cx="142" cy="233" r="19" stroke-width="0.1"/>
      <path d="M142 202 L142 264 M111 233 L173 233" stroke-width="0.08"/>
      <path d="M142 226 L142 240 M135 233 L149 233" stroke-width="0.1"/>
      <path d="M142 212 L143 216 M142 254 L143 258 M122 233 L126 234 M158 233 L162 234" stroke-width="0.06"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「分策定卦，旋式正棋」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">方的是地，圓的是天；轉一圈，方位就定了</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　策</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M350 274 L347 208" stroke-width="0.22"/>
      <path d="M360 274 L359 206" stroke-width="0.22"/>
      <path d="M370 274 L371 205" stroke-width="0.22"/>
      <path d="M380 274 L381 205" stroke-width="0.22"/>
      <path d="M390 274 L391 206" stroke-width="0.22"/>
      <path d="M400 274 L403 208" stroke-width="0.22"/>
      <path d="M410 274 L415 212" stroke-width="0.22"/>
      <path d="M344 246 L418 248" stroke-width="0.2"/>
      <path d="M344 253 L418 255" stroke-width="0.2"/>
      <path d="M346 246 L346 253 M416 248 L416 255" stroke-width="0.08"/>
      <path d="M381 253 L374 266 M381 253 L388 266" stroke-width="0.1"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「分策定卦，旋式正棋」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">五十根蓍草，抽出來擺成一卦</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　錢</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <circle cx="592" cy="232" r="23" stroke-width="0.24"/>
      <path d="M586 226 L598 226 L598 238 L586 238 Z" stroke-width="0.14"/>
      <circle cx="650" cy="250" r="23" stroke-width="0.24"/>
      <path d="M644 244 L656 244 L656 256 L644 256 Z" stroke-width="0.14"/>
      <circle cx="620" cy="214" r="13" stroke-width="0.14"/>
      <path d="M617 211 L623 211 L623 217 L617 217 Z" stroke-width="0.08"/>
      <path d="M586 210 Q600 202 614 208" stroke-width="0.08"/>
      <path d="M622 268 Q636 276 650 268" stroke-width="0.08"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「以義置數十百錢」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">幾十文錢，是一場問事的價</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　卜肆之席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M56 258 L142 240 L208 258 L122 276 Z" stroke-width="0.24"/>
      <path d="M72 257 L146 244 L192 257 L118 270 Z" stroke-width="0.08"/>
      <path d="M86 254 L104 268 M104 251 L122 265 M122 248 L140 262 M140 245 L158 259 M158 243 L176 257" stroke-width="0.06"/>
      <path d="M112 240 L150 232 L186 244 L148 252 Z" stroke-width="0.18"/>
      <ellipse cx="149" cy="242" rx="17" ry="7" style="stroke-width:0.16"/>
      <path d="M149 235 L149 249 M132 242 L166 242" stroke-width="0.06"/>
      <path d="M74 264 L94 259 M74 269 L94 264 M74 274 L94 269 M78 276 L98 271" stroke-width="0.1"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「游於卜肆中……司馬季主閒坐」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一張席，一具盤，三四人侍坐：這就是「卑」的地方</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　車蓋與印綬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M326 224 Q380 200 434 224" stroke-width="0.28"/>
      <path d="M326 224 L434 224" stroke-width="0.14"/>
      <path d="M380 212 L380 224" stroke-width="0.12"/>
      <path d="M380 210 L338 224 M380 210 L362 224 M380 210 L400 224 M380 210 L422 224" stroke-width="0.06"/>
      <path d="M380 224 L380 254" stroke-width="0.16"/>
      <path d="M356 254 L404 254 L404 282 L356 282 Z" stroke-width="0.24"/>
      <path d="M372 246 L388 246 L386 254 L374 254 Z" stroke-width="0.14"/>
      <path d="M370 248 Q348 250 340 264 M390 248 Q412 250 420 264" stroke-width="0.12"/>
      <path d="M340 264 L336 274 M420 264 L424 274" stroke-width="0.08"/>
      <path d="M364 262 L396 262 L396 268 L364 268 Z" stroke-width="0.06"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「居赫赫之勢，失身且有日矣」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">勢是別人給的；給的人一鬆手，就沒了</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　務華絕根</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M606 284 L606 244 M614 284 L614 244 M606 264 L614 264" stroke-width="0.22"/>
      <path d="M606 244 Q600 228 590 214" stroke-width="0.2"/>
      <path d="M614 244 Q620 226 632 214" stroke-width="0.2"/>
      <path d="M610 246 Q612 236 618 232" stroke-width="0.12"/>
      <path d="M590 214 Q586 208 584 204 M632 214 Q636 208 638 204" stroke-width="0.12"/>
      <circle cx="583" cy="200" r="4" stroke-width="0.12"/>
      <circle cx="583" cy="200" r="1" stroke-width="0.06"/>
      <circle cx="592" cy="190" r="3.6" stroke-width="0.12"/>
      <circle cx="592" cy="190" r="1" stroke-width="0.06"/>
      <circle cx="639" cy="200" r="4" stroke-width="0.12"/>
      <circle cx="639" cy="200" r="1" stroke-width="0.06"/>
      <circle cx="630" cy="190" r="3.6" stroke-width="0.12"/>
      <circle cx="630" cy="190" r="1" stroke-width="0.06"/>
      <circle cx="611" cy="186" r="3.6" stroke-width="0.12"/>
      <circle cx="611" cy="186" r="1" stroke-width="0.06"/>
      <circle cx="620" cy="228" r="3.2" stroke-width="0.1"/>
      <circle cx="600" cy="230" r="3.2" stroke-width="0.1"/>
      <path d="M606 284 L606 294 M614 284 L614 294" stroke-width="0.16"/>
      <path d="M606 294 L598 301 M614 294 L622 301 M610 294 L610 302" stroke-width="0.12"/>
      <path d="M600 290 L620 290" stroke-width="0.06"/>
      <path d="M602 287 L604 293 M616 287 L618 293" stroke-width="0.05"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「此務華絕根者也」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">只要花，不要根：宋忠、賈誼的下場</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

JS = r"""
const svg=document.getElementById("ID"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def a():
    d = [
        {"k":"一　式","say":"「分策定卦，旋式正棋。」——式就是栻盤：方的是地盤，圓的是天盤，轉一圈便定方位。這是一件有法度的器物，不是隨口一張嘴；季主辯的第一層，就是「我有我的規矩」。"},
        {"k":"二　策","say":"「分策定卦」——策是蓍草，五十根，抽、掛、揲、扐，四次成一爻，十八變成一卦。手上有活，才叫「術」；季主從不說自己「靈」，只說自己「法天地，象四時」。"},
        {"k":"三　錢","say":"「以義置數十百錢。」——幾十文錢，是一場問事的價。季主不諱言收錢，他只說：病者或以愈、且死或以生、患或以免、事或以成，「此之為德，豈直數十百錢哉」。收錢是義，成事是德。"},
    ]
    return page("三物", "列傳六十七　日者列傳　式　策　錢", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"dwa"'),
                height=620, tip="三格：式·策·錢")


def b():
    d = [
        {"k":"一　卜肆之席","say":"「二人即同輿而之市，游於卜肆中。天新雨，道少人，司馬季主閒坐，弟子三四人侍。」——一張席、一具盤、幾個人，這就是二大夫所謂「非其地」的地方。「天新雨，道少人」六字，把市寫得極靜。"},
        {"k":"二　車蓋與印綬","say":"「居赫赫之勢，失身且有日矣。」——車蓋是出行之榮，印綬是官位之憑。兩樣都是別人給的：給了才有，一收就無。季主所說的「安」，恰恰是不靠這兩樣東西的那種安。"},
        {"k":"三　務華絕根","say":"「此務華絕根者也。」——樹上開滿了花，根卻斷了。宋忠出使匈奴不至而還抵罪，賈誼為梁王傅而王墮馬死、誼不食而死：兩個人都開過很盛的花。「務華」是求榮，「絕根」是斷本，五個字，是太史公給這一類人的判詞。"},
    ]
    return page("三事", "列傳六十七　日者列傳　卜肆　車蓋印綬　務華絕根", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"dwb"'),
                height=620, tip="三格：卜肆·車蓋印綬·務華絕根")


FIGS = {
    "sh127-a-sanwu": a,
    "sh127-b-sanshi": b,
}
