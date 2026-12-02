# -*- coding: utf-8 -*-
"""SH008《高祖本紀》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　赤幟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M116 284 L116 112" stroke-width="0.5"/>
      <path d="M111 112 L121 112" stroke-width="0.3"/>
      <path d="M116 126 L116 132 M116 136 L116 142" stroke-width="0.1"/>
      <path d="M120 118 L206 118 L206 172 Q192 184 178 172 Q164 160 150 172 Q136 184 120 172 Z" stroke-width="0.9"/>
      <path d="M123 130 L203 130" stroke-width="0.2"/>
      <path d="M123 150 L203 150" stroke-width="0.2"/>
      <path d="M132 158 L132 170 M146 160 L146 172 M160 158 L160 170 M174 160 L174 172 M188 158 L188 170" stroke-width="0.1"/>
      <path d="M150 136 Q160 132 170 136 Q180 140 190 136" stroke-width="0.3"/>
      <path d="M108 284 Q112 276 116 284 Q120 276 124 284" stroke-width="0.2"/>
      <path d="M126 92 L126 104 M136 92 L136 104" stroke-width="0.08"/>
    </g>
    <text x="163" y="208" text-anchor="middle" font-size="9" fill="#8C2E23" stroke="none">幟皆赤</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「祠黃帝，祭蚩尤於沛庭，釁鼓旗，幟皆赤」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">由所殺蛇白帝子，殺者赤帝子</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　三尺劍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <path d="M360 104 L367 122 L367 206 L353 206 L353 122 Z" stroke-width="0.9"/>
      <path d="M360 112 L360 202" stroke-width="0.12"/>
      <path d="M344 206 L376 206 L376 214 L344 214 Z" stroke-width="0.6"/>
      <path d="M353 214 L367 214 L367 250 L353 250 Z" stroke-width="0.5"/>
      <path d="M353 224 L367 224 M353 234 L367 234 M353 244 L367 244" stroke-width="0.1"/>
      <path d="M360 250 L360 258" stroke-width="0.24"/>
      <circle cx="360" cy="262" r="4.5" stroke-width="0.4"/>
      <path d="M362 266 Q370 276 366 288 Q362 296 356 290" stroke-width="0.14"/>
      <path d="M300 274 L300 278 M420 270 L420 278" stroke-width="0.1"/>
    </g>
    <text x="392" y="120" text-anchor="start" font-size="8" fill="#8C2E23" stroke="none">布衣</text>
    <text x="362" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「吾以布衣提三尺劍取天下」</text>
    <text x="362" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">此非天命乎</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　沛宮之筑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M536 262 L544 244 L548 258" stroke-width="0.24"/>
      <path d="M676 256 L682 240 L686 252" stroke-width="0.24"/>
      <path d="M534 206 L686 200 L686 232 L534 240 Z" stroke-width="0.9"/>
      <path d="M537 214 L683 208" stroke-width="0.22"/>
      <path d="M538 222 L684 216" stroke-width="0.22"/>
      <path d="M539 230 L685 224" stroke-width="0.22"/>
      <path d="M540 238 L686 232" stroke-width="0.22"/>
      <path d="M556 208 L558 230 M580 207 L582 229 M604 206 L606 228 M628 205 L630 227 M652 204 L654 226" stroke-width="0.26"/>
      <path d="M566 206 L566 214" stroke-width="0.12"/>
      <path d="M644 204 L644 212" stroke-width="0.12"/>
      <path d="M590 146 L622 196" stroke-width="0.5"/>
      <path d="M590 146 L584 140" stroke-width="0.12"/>
      <path d="M614 188 Q620 190 622 196" stroke-width="0.18"/>
    </g>
    <text x="616" y="166" text-anchor="start" font-size="8" fill="#8C2E23" stroke="none">擊筑</text>
    <text x="548" y="252" text-anchor="start" font-size="8" fill="#7C6D5C" stroke="none">五弦</text>
    <text x="610" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「酒酣，高祖擊筑，自為歌詩」</text>
    <text x="610" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">發沛中兒百二十人，教之歌</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　約法三章</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <rect x="86" y="142" width="22" height="112" stroke-width="0.4"/>
      <rect x="114" y="138" width="22" height="116" stroke-width="0.4"/>
      <rect x="142" y="140" width="22" height="114" stroke-width="0.4"/>
      <path d="M84 152 L166 150 M84 246 L166 244" stroke-width="0.06"/>
      <path d="M78 176 L172 174 M78 194 L172 192" stroke-width="0.24"/>
      <path d="M78 176 L78 194 M172 174 L172 192" stroke-width="0.24"/>
      <path d="M84 176 L84 194 M110 175 L110 193 M140 175 L140 193" stroke-width="0.1"/>
      <path d="M174 176 L186 174 L186 196 L174 194 Z" stroke-width="0.24"/>
      <path d="M178 176 L178 194" stroke-width="0.08"/>
      <path d="M90 190 L90 208 M120 188 L120 206 M148 190 L148 208" stroke-width="0.3"/>
      <path d="M90 196 L90 202 M120 194 L120 200 M148 196 L148 202" stroke-width="0.08"/>
    </g>
    <text x="142" y="272" text-anchor="middle" font-size="9" fill="#8C2E23" stroke="none">三章</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「殺人者死，傷人及盜抵罪」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">餘悉除去秦法</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鴻門之宴</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <path d="M296 216 L404 216 L404 268 L296 268 Z" stroke-width="0.7"/>
      <path d="M296 238 L404 238" stroke-width="0.12"/>
      <path d="M296 254 L404 254" stroke-width="0.12"/>
      <path d="M310 216 L310 268 M330 216 L330 268 M350 216 L350 268 M370 216 L370 268 M390 216 L390 268" stroke-width="0.06"/>
      <path d="M418 236 L434 236 L434 262 L418 262 Z" stroke-width="0.4"/>
      <path d="M418 244 L410 244 Q406 249 410 254 L418 254" stroke-width="0.3"/>
      <path d="M424 236 L424 230" stroke-width="0.14"/>
      <ellipse cx="330" cy="186" rx="16" ry="15" style="stroke-width:0.5"/>
      <ellipse cx="330" cy="186" rx="9.5" ry="8.5" style="stroke-width:0.2"/>
      <path d="M336 176 L344 180 L334 182" stroke-width="0.3"/>
    </g>
    <text x="330" y="160" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">玉玦</text>
    <text x="426" y="278" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">卮</text>
    <text x="360" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「沛公從百餘騎，驅之鴻門」</text>
    <text x="360" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">舉所佩玉玦以示之者三</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　垓下決勝</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M528 250 L560 250 L560 282 L528 282 Z" stroke-width="0.24"/>
      <path d="M660 250 L684 250 L684 282 L660 282 Z" stroke-width="0.24"/>
      <path d="M580 238 L620 238 L620 282 L580 282 Z" stroke-width="0.5"/>
      <path d="M584 244 L616 244 L616 276 L584 276 Z" stroke-width="0.12"/>
      <path d="M588 248 L612 250 M588 256 L612 258 M588 264 L612 266 M588 272 L612 274" stroke-width="0.08"/>
      <path d="M544 250 L544 228 L562 233 L544 240" stroke-width="0.2"/>
      <path d="M604 238 L604 214 L626 220 L604 228" stroke-width="0.3"/>
      <path d="M672 250 L672 230 L688 235 L672 242" stroke-width="0.2"/>
      <path d="M514 292 L686 292" stroke-width="0.06"/>
    </g>
    <text x="544" y="216" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">孔將軍</text>
    <text x="600" y="204" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">淮陰侯</text>
    <text x="676" y="222" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">費將軍</text>
    <text x="600" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「與項羽決勝垓下」</text>
    <text x="600" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">淮陰侯將三十萬自當之</text>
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
    d=[
      {"k":"一　赤幟","say":"起兵那一天，他「祠黃帝，祭蚩尤於沛庭，釁鼓旗，幟皆赤」。為什麼赤？因為那條被斬的蛇是白帝子，斬蛇的是赤帝子。一個顏色，把神話變成了軍旗。此後漢家尚赤，四百年不改。"},
      {"k":"二　三尺劍","say":"病到起不來，他還記得這句話：「吾以布衣提三尺劍取天下，此非天命乎？」——劍是三尺的常劍，人是布衣的亭長。一生只歸結到六個字：布衣、三尺劍。"},
      {"k":"三　沛宮之筑","say":"筑是漢代的擊弦之器，形如琴而長，以竹尺擊之。十二年後他回到沛縣，「置酒沛宮」，親手擊筑，教一百二十個沛中少年唱那三句。樂器成了這篇本紀的收尾之物。"},
    ]
    return page("三物","本紀八　高祖本紀　赤幟　三尺劍　筑",A_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwa"'),
                height=620,tip="三格：赤幟·三尺劍·沛宮之筑")

def b():
    d=[
      {"k":"一　約法三章","say":"三支簡，一道繩，三個字的位置上刻三道痕。「殺人者死，傷人及盜抵罪」——十一字，換掉一整套秦法。後面接著一句：「餘悉除去秦法，諸吏人皆案堵如故。」法簡了，人安了，秦人「唯恐沛公不為秦王」。"},
      {"k":"二　鴻門之宴","say":"一領席、一隻卮、一枚玉玦。本篇寫鴻門極簡，只記「沛公從百餘騎，驅之鴻門，見謝項羽」與「得解歸」；玉玦三舉、項莊舞劍，都在《項羽本紀》。一席之上，坐着兩個天下。"},
      {"k":"三　垓下決勝","say":"五塊陣位：孔將軍居左，費將軍居右，淮陰侯三十萬自當之，皇帝在後。「項羽之卒可十萬」——十萬對三十萬，再加兩翼與後軍。這一仗之後，天下不再有第二個王。"},
    ]
    return page("三事","本紀八　高祖本紀　約法　鴻門　垓下",B_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwb"'),
                height=620,tip="三格：約法三章·鴻門之宴·垓下決勝")

FIGS={"sh008-a-sanwu":a,"sh008-b-sanshi":b}
