# -*- coding: utf-8 -*-
"""SH115《朝鮮列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鄣塞</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M64 212 L64 284 M96 212 L96 284 M176 212 L176 284 M208 212 L208 284" stroke-width="0.28"/>
      <path d="M64 212 L96 212 M176 212 L208 212" stroke-width="0.2"/>
      <path d="M64 226 L96 226 M176 226 L208 226" stroke-width="0.12"/>
      <path d="M60 246 L212 246 M60 262 L212 262" stroke-width="0.2"/>
      <path d="M60 246 L60 284 M212 246 L212 284" stroke-width="0.2"/>
      <path d="M120 284 L120 264 Q142 250 164 264 L164 284" stroke-width="0.24"/>
      <path d="M70 206 L70 196 L90 196 L90 206" stroke-width="0.18"/>
      <path d="M74 196 L74 184 M86 196 L86 184 M80 184 Q80 172 92 168" stroke-width="0.12"/>
      <path d="M78 204 L82 204 M82 200 L86 200" stroke-width="0.08"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「筑鄣塞」「復修遼東故塞」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">燕築、秦因、漢修，三代一塞</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　浿水之界</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M294 238 Q318 228 342 238 Q366 248 390 238 Q414 228 438 238 Q456 246 466 240" stroke-width="0.3"/>
      <path d="M294 268 Q318 258 342 268 Q366 278 390 268 Q414 258 438 268 Q456 276 466 270" stroke-width="0.3"/>
      <path d="M308 250 Q330 244 352 250 M368 250 Q390 244 412 250" stroke-width="0.14"/>
      <path d="M340 224 L340 180 L352 174 L364 180 L364 224 Z" stroke-width="0.26"/>
      <path d="M344 190 L360 190 M344 202 L360 202 M344 214 L360 214" stroke-width="0.12"/>
      <path d="M330 284 L372 284" stroke-width="0.14"/>
      <path d="M420 230 L420 216" stroke-width="0.2"/>
      <path d="M414 216 L426 216" stroke-width="0.1"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「至浿水為界」「渡浿水」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一條水，兩個國</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　王險城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M522 284 Q546 258 566 252 M712 284 Q690 258 664 252" stroke-width="0.3"/>
      <path d="M566 250 L694 250" stroke-width="0.28"/>
      <path d="M566 250 L566 284 M694 250 L694 284" stroke-width="0.24"/>
      <path d="M572 250 L572 236 M584 250 L584 236 M668 250 L668 236 M680 250 L680 236" stroke-width="0.16"/>
      <path d="M618 284 L618 262 Q630 250 642 262 L642 284" stroke-width="0.22"/>
      <path d="M600 226 L600 210 L620 210 L620 226" stroke-width="0.2"/>
      <path d="M604 210 L604 198 M616 210 L616 198" stroke-width="0.1"/>
      <path d="M648 226 L648 214 L664 214 L664 226" stroke-width="0.16"/>
      <path d="M560 264 L570 258 M696 264 L688 258" stroke-width="0.1"/>
      <path d="M556 274 L566 270 M700 274 L692 270" stroke-width="0.08"/>
    </g>
    <text x="612" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「王之，都王險」「王險城未下」</text>
    <text x="612" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">王死、相降，城仍未下</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　魋結出塞</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M64 284 L64 210 L76 210 L76 284" stroke-width="0.22"/>
      <path d="M64 210 L110 210 L110 284" stroke-width="0.2"/>
      <path d="M72 218 L102 218" stroke-width="0.12"/>
      <ellipse cx="150" cy="212" rx="5.5" ry="5.5" stroke-width="0.32"/>
      <ellipse cx="150" cy="202" rx="3" ry="3" stroke-width="0.24"/>
      <path d="M150 208 L150 210" stroke-width="0.1"/>
      <path d="M150 218 L152 258" stroke-width="0.3"/>
      <path d="M152 258 L146 284 M152 258 L160 284" stroke-width="0.26"/>
      <path d="M151 230 L134 246 M151 230 L170 244" stroke-width="0.2"/>
      <path d="M112 244 L126 244" stroke-width="0.1"/>
      <path d="M186 232 L200 250" stroke-width="0.14"/>
      <path d="M96 268 L110 264 M180 272 L196 266" stroke-width="0.08"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「魋結蠻夷服而東走出塞」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">逃人出塞，六步成王</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　信節與軍糧</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M306 186 L306 268" stroke-width="0.3"/>
      <path d="M292 194 Q306 182 320 194" stroke-width="0.22"/>
      <path d="M294 200 Q306 190 318 200" stroke-width="0.18"/>
      <path d="M298 202 L296 224 M306 202 L306 226 M314 202 L316 224" stroke-width="0.1"/>
      <path d="M296 246 L316 246" stroke-width="0.12"/>
      <path d="M344 244 L344 284 M344 244 Q356 234 368 244 L368 284" stroke-width="0.26"/>
      <path d="M350 246 L362 246 M346 254 L346 276" stroke-width="0.1"/>
      <path d="M392 252 L392 284 M392 252 Q404 244 416 252 L416 284" stroke-width="0.24"/>
      <path d="M398 254 L410 254 M394 262 L394 278" stroke-width="0.1"/>
      <path d="M428 258 L428 284 M428 258 Q440 250 452 258 L452 284" stroke-width="0.22"/>
      <path d="M434 260 L446 260 M430 268 L430 280" stroke-width="0.1"/>
      <path d="M326 272 L466 272" stroke-width="0.12"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「今見信節，請服降」「饋軍糧」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一節難信，兩疑相激</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　兩軍俱辱</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M540 262 L578 252 L578 268 L540 276 Z" stroke-width="0.26"/>
      <path d="M578 252 L588 250 L588 266 L578 268" stroke-width="0.18"/>
      <path d="M546 276 L544 288 M552 275 L550 287" stroke-width="0.1"/>
      <path d="M606 262 L644 252 L644 268 L606 276 Z" stroke-width="0.26"/>
      <path d="M644 252 L654 250 L654 266 L644 268" stroke-width="0.18"/>
      <path d="M612 276 L610 288 M618 275 L616 287" stroke-width="0.1"/>
      <path d="M528 246 L546 208" stroke-width="0.2"/>
      <path d="M528 246 L536 240" stroke-width="0.12"/>
      <path d="M546 208 L552 214" stroke-width="0.1"/>
      <path d="M672 250 L700 250 L700 276 L672 276 Z" stroke-width="0.2"/>
      <path d="M674 254 L698 256 M672 272 L700 254" stroke-width="0.16"/>
      <path d="M566 244 L584 240 M632 244 L650 240" stroke-width="0.08"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「兩軍俱辱，將率莫侯矣」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一棄市、一贖為庶人</text>
  </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「兩軍俱辱，將率莫侯矣」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一棄市、一贖為庶人</text>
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
        {"k": "一　鄣塞", "say": "「自始全燕時嘗略屬真番、朝鮮，為置吏，筑鄣塞」「漢興……復修遼東故塞，至浿水為界」——土垣、垛口、障城、烽燧，是秦漢邊塞的形制。燕築、秦因、漢修，三代用同一條塞；衛滿不是畫塞的人，是從塞裏出去的人。"},
        {"k": "二　浿水之界", "say": "「至浿水為界，屬燕」「東走出塞，渡浿水」——浿水是漢與朝鮮的界水，界石立在岸上。同一個字「界」，漢畫在水上，衛滿跨在水上；此後一百年，所有的事都發生在這條水的兩邊。"},
        {"k": "三　王險城", "say": "「王之，都王險」「右渠遂堅守城，數月未能下」「王險城未下，故右渠之大臣成巳又反」——山城、城門、二樓。王險不是一座城，是一個塞的盡頭：城在山險之上，所以叫王險。"},
    ]
    return page("三物", "列傳五十五　朝鮮列傳　鄣塞　浿水之界　王險城", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：鄣塞·浿水之界·王險城")


def b():
    d = [
        {"k": "一　魋結出塞", "say": "「滿亡命，聚黨千餘人，魋結蠻夷服而東走出塞，渡浿水。」——魋結是越人的椎髻：頭上一個髻，不冠。一個漢朝的逃人，先改髮式、再改衣服、再出境；出塞的時候，他已經不是漢人了。"},
        {"k": "二　信節與軍糧", "say": "「右渠見使者頓首謝：願降，恐兩將詐殺臣；今見信節，請服降。遣太子入謝，獻馬五千匹，及饋軍糧。」——節是使者的憑信，糧是降人的誠意。一邊遞節，一邊遞糧，兩邊卻都在猜對方要殺自己；信節信不過，軍糧也白送了。"},
        {"k": "三　兩軍俱辱", "say": "「左將軍徵至，坐爭功相嫉，乖計，棄市」「樓船將軍亦坐……贖為庶人」「兩軍俱辱，將率莫侯矣」——地上放着兩頂冠：免冠，就是去位。左邊一把刀（棄市），右邊一方削去之印（贖為庶人）；滅一國、封五侯，而帶兵的一個不侯。"},
    ]
    return page("三事", "列傳五十五　朝鮮列傳　魋結出塞　信節與軍糧　兩軍俱辱", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：魋結出塞·信節與軍糧·兩軍俱辱")


FIGS = {
    "sh115-a-sanwu": a,
    "sh115-b-sanshi": b,
}
