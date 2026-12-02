# -*- coding: utf-8 -*-
"""SH119《循吏列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lxa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　幣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <circle cx="112" cy="196" r="38" stroke-width="0.3"/>
      <circle cx="112" cy="196" r="34" stroke-width="0.12"/>
      <path d="M104 188 L120 188 L120 204 L104 204 Z" stroke-width="0.18"/>
      <circle cx="172" cy="226" r="24" stroke-width="0.26"/>
      <path d="M166 220 L178 220 L178 232 L166 232 Z" stroke-width="0.14"/>
      <path d="M60 250 L92 244" stroke-width="0.08"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「更以小為大，百姓不便」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一枚錢的大小，是一國人的生計</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　魚</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M300 224 Q306 202 344 200 Q384 200 396 220 Q386 244 344 242 Q310 242 300 224 Z" stroke-width="0.28"/>
      <path d="M396 220 L424 202 L420 222 L424 238 Z" stroke-width="0.2"/>
      <path d="M330 204 Q340 190 352 206" stroke-width="0.14"/>
      <path d="M312 226 Q326 232 340 226" stroke-width="0.1"/>
      <path d="M318 216 L318 234" stroke-width="0.1"/>
      <path d="M330 212 L330 236" stroke-width="0.1"/>
      <path d="M344 214 L344 232" stroke-width="0.1"/>
      <path d="M358 214 L358 230" stroke-width="0.1"/>
      <path d="M372 216 L372 228" stroke-width="0.1"/>
      <path d="M386 214 L386 228" stroke-width="0.1"/>
      <circle cx="378" cy="214" r="2.4" stroke-width="0.18"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「以嗜魚，故不受也」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">最愛之物，是最難拒之物</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　劍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <circle cx="536" cy="246" r="7" stroke-width="0.2"/>
      <path d="M543 242 L566 241 L566 251 L543 250 Z" stroke-width="0.18"/>
      <path d="M549 242 L549 250 M556 242 L556 250" stroke-width="0.1"/>
      <path d="M566 224 L570 224 L570 268 L566 268 Z" stroke-width="0.2"/>
      <path d="M570 238 L702 234 L710 240 L702 246 L570 252 Z" stroke-width="0.28"/>
      <path d="M584 245 L698 240" stroke-width="0.1"/>
      <path d="M610 244 L610 249 M636 243 L636 248 M662 242 L662 246" stroke-width="0.08"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「伏劍而死」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">法不是給人用的，是給自己用的</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lxb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　郢市復</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M64 194 L162 194" stroke-width="0.26"/>
      <path d="M70 194 L70 270 M156 194 L156 270" stroke-width="0.24"/>
      <path d="M78 194 L84 206 M96 194 L100 206 M112 194 L116 206 M128 194 L132 206 M146 194 L150 206" stroke-width="0.1"/>
      <path d="M80 236 L80 262 L110 262 L110 236 Z" stroke-width="0.16"/>
      <path d="M86 236 L86 224 L104 224 L104 236" stroke-width="0.14"/>
      <path d="M86 224 L104 240 M104 224 L86 240" stroke-width="0.1"/>
      <path d="M120 240 L120 262 L148 262 L148 240 Z" stroke-width="0.16"/>
      <path d="M124 240 L138 228 L152 240" stroke-width="0.14"/>
      <path d="M128 246 L128 262 M134 246 L134 262 M140 246 L140 262 M146 246 L146 262" stroke-width="0.08"/>
      <circle cx="176" cy="268" r="9" stroke-width="0.18"/>
      <path d="M173 265 L179 265 L179 271 L173 271 Z" stroke-width="0.1"/>
      <path d="M186 258 L200 252" stroke-width="0.08"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「下令三日而市復如故」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">城门内列肆，三日而复</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　門不夜關</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M296 198 L342 198" stroke-width="0.26"/>
      <path d="M300 198 L300 268 M338 198 L338 268" stroke-width="0.22"/>
      <path d="M302 204 L320 204 L320 266 L302 266 Z" stroke-width="0.18"/>
      <path d="M306 210 L316 210 M306 250 L316 250" stroke-width="0.1"/>
      <path d="M320 204 L334 190 L334 252 L320 266 Z" stroke-width="0.22"/>
      <path d="M324 208 L330 202 M324 248 L330 244" stroke-width="0.1"/>
      <path d="M356 266 L398 266" stroke-width="0.12"/>
      <path d="M364 266 L364 248 Q364 242 372 242 L382 242 Q390 242 390 248 L390 266" stroke-width="0.2"/>
      <path d="M370 242 Q372 234 378 234 Q384 234 384 242" stroke-width="0.16"/>
      <path d="M372 250 L372 266 M382 250 L382 266" stroke-width="0.1"/>
      <path d="M364 256 L390 256" stroke-width="0.08"/>
      <circle cx="414" cy="262" r="7" stroke-width="0.16"/>
      <path d="M411 259 L417 259 L417 265 L411 265 Z" stroke-width="0.1"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「三年，門不夜關，道不拾遺」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一扇开着的门，一件没人捡的东西</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　拔葵燔機</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M536 268 L536 238" stroke-width="0.16"/>
      <path d="M536 238 Q528 226 518 232 Q530 236 536 240" stroke-width="0.14"/>
      <path d="M536 242 Q540 226 552 226 Q544 240 536 248" stroke-width="0.14"/>
      <path d="M536 248 Q528 240 522 246 Q532 252 536 252" stroke-width="0.12"/>
      <path d="M556 268 L556 244" stroke-width="0.16"/>
      <path d="M556 244 Q546 234 538 238 Q550 246 556 248" stroke-width="0.12"/>
      <path d="M556 246 Q562 230 574 232 Q564 246 556 252" stroke-width="0.12"/>
      <path d="M536 268 L536 276 M556 268 L556 276" stroke-width="0.1"/>
      <path d="M592 266 L592 224 M650 266 L650 224" stroke-width="0.2"/>
      <path d="M592 224 L650 224" stroke-width="0.18"/>
      <path d="M586 270 L656 270" stroke-width="0.12"/>
      <path d="M598 230 L598 258 M606 230 L606 258 M614 230 L614 258 M622 230 L622 258 M630 230 L630 258 M638 230 L638 258" stroke-width="0.08"/>
      <path d="M598 240 L638 240 M598 250 L638 250" stroke-width="0.1"/>
      <path d="M584 258 L592 258 M650 258 L658 258" stroke-width="0.12"/>
      <path d="M596 224 L596 214 L606 214" stroke-width="0.1"/>
      <path d="M660 272 Q650 250 664 236 Q678 250 668 272" stroke-width="0.2"/>
      <path d="M674 272 Q666 246 678 228 Q690 246 682 272" stroke-width="0.22"/>
      <path d="M684 272 Q678 258 690 244 Q700 258 692 272" stroke-width="0.16"/>
      <path d="M664 278 L700 278" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「拔其園葵而棄之」「燔其機」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">官家不该有好菜，也不该有好布</text>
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
        {"k": "一　幣", "say": "「莊王以為幣輕，更以小為大，百姓不便，皆去其業。」——一枚錢改大改小，百姓先丢了飯碗。全篇第一件「不便」，出自一個好心的決定；循吏要做的，是把這枚錢改回去。"},
        {"k": "二　魚", "say": "「客有遺相魚者，相不受。客曰：聞君嗜魚，遺君魚，何故不受也？相曰：以嗜魚，故不受也。」——最愛的東西最難拒；他用最愛它的理由拒掉了它。"},
        {"k": "三　劍", "say": "「李離曰：失刑則刑，失死則死。遂不受令，伏劍而死。」——全篇最後一個動作是伏劍。法不是給百姓用的，最後是給自己用的。"},
    ]
    return page("三物", "列傳五十九　循吏列傳　幣　魚　劍", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lxa"'),
                height=620, tip="三格：幣·魚·劍")


def b():
    d = [
        {"k": "一　郢市復", "say": "「下令三日而市復如故。」——市門、列肆、一枚錢。改回來只要三天；他先忍了三個月，才等到一句「臣請遂令復如故」。"},
        {"k": "二　門不夜關", "say": "「三年，門不夜關，道不拾遺。」——一扇開著的門，一件沒人撿的東西。治安不是靠捕，是靠不必捕。"},
        {"k": "三　拔葵燔機", "say": "「食茹而美，拔其園葵而棄之。見其家織布好，而疾出其家婦，燔其機。」——菜與布都是自家所出，而他一併毀掉，只因「受大者不得取小」。"},
    ]
    return page("三事", "列傳五十九　循吏列傳　郢市復　門不夜關　拔葵燔機", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lxb"'),
                height=620, tip="三格：郢市復·門不夜關·拔葵燔機")


FIGS = {
    "sh119-a-sanwu": a,
    "sh119-b-sanshi": b,
}
