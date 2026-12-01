# -*- coding: utf-8 -*-
"""SH099《劉敬叔孫通列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　羊裘之褐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M142 132 L142 172" stroke-width="0.45"/>
      <path d="M106 142 L178 142" stroke-width="0.7"/>
      <path d="M142 142 Q142 130 149 130 Q156 130 156 142" stroke-width="0.35"/>
      <path d="M110 152 L142 168 L174 152 L186 258 L98 258 Z" stroke-width="1.0"/>
      <path d="M110 152 Q102 186 92 212 L104 218 Q114 188 120 166" stroke-width="0.55"/>
      <path d="M174 152 Q182 186 192 212 L180 218 Q170 188 164 166" stroke-width="0.55"/>
      <path d="M142 168 L142 250" stroke-width="0.3"/>
      <path d="M130 160 L142 168 L154 160" stroke-width="0.35"/>
      <path d="M126 158 L122 152 M134 162 L130 155 M150 162 L154 155 M158 158 L162 152" stroke-width="0.25"/>
      <path d="M100 254 L112 254 M150 254 L184 254" stroke-width="0.15"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「臣衣帛，衣帛見；衣褐，衣褐見」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">見天子而終不敢易衣</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　輓輅之木</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 284 L474 284" stroke-width="0.7"/>
      <path d="M318 250 L442 250 L442 260 L318 260 Z" stroke-width="1.0"/>
      <path d="M334 254 L358 254 M374 256 L392 256 M408 253 L426 253" stroke-width="0.2"/>
      <path d="M318 255 Q310 255 306 258" stroke-width="0.4"/>
      <path d="M442 255 Q450 255 454 258" stroke-width="0.4"/>
      <ellipse cx="304" cy="262" rx="13" ry="7" stroke-width="0.55"/>
      <ellipse cx="294" cy="264" rx="10" ry="5" stroke-width="0.45"/>
      <path d="M291 260 Q298 258 304 259" stroke-width="0.2"/>
      <ellipse cx="458" cy="262" rx="13" ry="7" stroke-width="0.55"/>
      <ellipse cx="468" cy="264" rx="10" ry="5" stroke-width="0.45"/>
      <path d="M461 259 Q466 258 471 260" stroke-width="0.2"/>
      <ellipse cx="396" cy="255" rx="9" ry="7" stroke-width="0.5"/>
      <path d="M388 251 Q396 248 404 251 M388 259 Q396 262 404 259" stroke-width="0.2"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「婁敬脫輓輅，衣其羊裘」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">放下橫木，才有手指天下</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　綿蕞之位</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 288 L714 288" stroke-width="0.7"/>
      <path d="M548 262 L684 262 M548 272 L684 272" stroke-width="0.5"/>
      <path d="M542 262 Q546 256 548 262 M684 262 Q688 256 690 262 M542 272 Q546 266 548 272 M684 272 Q688 266 690 272" stroke-width="0.3"/>
      <path d="M548 262 L543 226 M548 262 L547 222 M548 262 L553 226 M548 262 L550 220" stroke-width="0.6"/>
      <path d="M544 244 L552 244 M544 247 L552 247" stroke-width="0.35"/>
      <path d="M582 262 L577 226 M582 262 L581 222 M582 262 L587 226 M582 262 L584 220" stroke-width="0.6"/>
      <path d="M578 244 L586 244 M578 247 L586 247" stroke-width="0.35"/>
      <path d="M616 262 L611 226 M616 262 L615 222 M616 262 L621 226 M616 262 L618 220" stroke-width="0.6"/>
      <path d="M612 244 L620 244 M612 247 L620 247" stroke-width="0.35"/>
      <path d="M650 262 L645 226 M650 262 L649 222 M650 262 L655 226 M650 262 L652 220" stroke-width="0.6"/>
      <path d="M646 244 L654 244 M646 247 L654 247" stroke-width="0.35"/>
      <path d="M684 262 L679 226 M684 262 L683 222 M684 262 L689 226 M684 262 L686 220" stroke-width="0.6"/>
      <path d="M680 244 L688 244 M680 247 L688 247" stroke-width="0.35"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「為綿蕞野外，習之月餘」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以茅束地，以繩引位</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　四塞之關</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 284 L228 284" stroke-width="0.7"/>
      <path d="M44 284 L60 206 L72 240 L84 220 L96 284" stroke-width="0.7"/>
      <path d="M170 284 L182 220 L194 240 L206 206 L222 284" stroke-width="0.7"/>
      <path d="M58 250 L66 216 M82 252 L90 224 M184 252 L192 224 M206 250 L214 216" stroke-width="0.2"/>
      <path d="M106 234 L160 234 L160 246 L106 246 Z" stroke-width="0.7"/>
      <path d="M110 246 L120 246 L120 284 M146 246 L156 246 L156 284" stroke-width="0.7"/>
      <path d="M120 250 L133 250 L133 284 M133 250 L146 250" stroke-width="0.45"/>
      <path d="M124 284 L124 258 M142 284 L142 258" stroke-width="0.2"/>
      <path d="M116 240 L150 240" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「被山帶河，四塞以為固」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">搤天下之亢而拊其背</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　殿上傳趨</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 288 L474 288" stroke-width="0.7"/>
      <path d="M338 284 L338 272 L358 272 L358 260 L378 260 L378 248 L398 248 L398 236 L418 236 L418 284" stroke-width="0.85"/>
      <path d="M340 272 L356 272 M360 260 L376 260 M380 248 L396 248 M400 236 L416 236" stroke-width="0.2"/>
      <circle cx="316" cy="214" r="6" stroke-width="0.6"/>
      <path d="M316 220 L326 246" stroke-width="0.55"/>
      <path d="M320 246 L332 246" stroke-width="0.4"/>
      <path d="M330 246 L337 268 M324 246 L315 268" stroke-width="0.5"/>
      <path d="M334 268 L341 268 M312 268 L319 268" stroke-width="0.35"/>
      <path d="M319 230 L336 238" stroke-width="0.45"/>
      <path d="M317 230 L307 240" stroke-width="0.45"/>
      <path d="M300 206 L292 206 M298 214 L290 214 M302 198 L294 198" stroke-width="0.25"/>
      <circle cx="398" cy="190" r="6" stroke-width="0.6"/>
      <path d="M398 196 L398 218" stroke-width="0.55"/>
      <path d="M392 218 L404 218" stroke-width="0.4"/>
      <path d="M394 218 L393 236 M402 218 L403 236" stroke-width="0.45"/>
      <path d="M390 236 L397 236 M400 236 L407 236" stroke-width="0.35"/>
      <path d="M398 204 L389 218 M398 204 L407 218" stroke-width="0.45"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「傳言『趨』」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">快走幾步，君臣的距離就出來了</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　本搖天下</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M510 288 L716 288" stroke-width="0.7"/>
      <path d="M596 288 Q618 276 640 288" stroke-width="0.45"/>
      <path d="M612 288 L614 200 M624 288 L622 200" stroke-width="0.85"/>
      <path d="M614 200 L622 200" stroke-width="0.5"/>
      <path d="M616 212 L596 192 M620 206 L642 190 M617 234 L598 222" stroke-width="0.5"/>
      <path d="M596 192 L590 186 M596 192 L594 184 M596 192 L599 185" stroke-width="0.25"/>
      <path d="M642 190 L648 184 M642 190 L640 182 M642 190 L645 183" stroke-width="0.25"/>
      <path d="M598 222 L591 218 M598 222 L597 215" stroke-width="0.25"/>
      <path d="M600 288 L594 280 M636 288 L642 280 M618 288 L618 280" stroke-width="0.35"/>
      <path d="M586 196 Q578 180 586 164" stroke-width="0.4"/>
      <path d="M652 198 Q660 182 652 166" stroke-width="0.4"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「太子天下本，本一搖天下振動」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">勢可易，文可易，本不可易</text>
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
        {"k": "一　羊裘之褐", "say": "「虞將軍欲與之鮮衣，婁敬曰：『臣衣帛，衣帛見；衣褐，衣褐見：終不敢易衣。』」——全篇第一個「易」字，是他拒絕的那一個。見天子該換一身好衣，這是常情；他不換。不是傲：穿羊裘去，人主記住的是羊裘；換一身鮮衣，人主記住的是衣裳。此後「易」與「不易」就成了這篇的尺子。"},
        {"k": "二　輓輅之木", "say": "「婁敬脫輓輅，衣其羊裘。」——輓輅是拉車的橫木，脫下來，車就不走了。一根橫木橫在地上，兩頭各盤一盤繩：車停了，人才有空。太史公在末段又提一次「劉敬脫輓輅一說，建萬世之安」，可見這三字是他給劉敬的畫像——一個戍卒停在洛陽的車道上，然後整個帝國的都城向西挪了三百里。"},
        {"k": "三　綿蕞之位", "say": "「為綿蕞野外，習之月餘。」——綿蕞，是用繩索捆茅草作位次。天下第一套漢家朝儀，不是在殿上編的，是在一片野地裏用草束排出來的，排了一個月，才敢拿到長樂宮去。禮先長在草上，然後才長在金殿上。"},
    ]
    return page("三物", "列傳三十九　劉敬叔孫通列傳　羊裘之褐　輓輅之木　綿蕞之位", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：羊裘之褐·輓輅之木·綿蕞之位")


def b():
    d = [
        {"k": "一　四塞之關", "say": "「秦地被山帶河，四塞以為固，卒然有急，百萬之眾可具也。」——周的答案在德（有德則易以王，無德則易以亡），漢的答案在險。兩山夾一關：這不是風景，是一句形勢論。「夫與人鬬，不搤其亢，拊其背，未能全其勝也」——入關而都，就是掐住天下的喉嚨、按住天下的後背。群臣爭言都周，理由只有「數百年」與「二世即亡」；劉敬看的是門在哪裏、河在哪裏。"},
        {"k": "二　殿上傳趨", "say": "「傳言『趨』。」——一個字。快走幾步，君臣的距離就出來了。左邊那個前傾疾行的人，一個月前還在殿上拔劍砍柱子；右邊那個端立階上的人，一個月前只是他的同僚。禮不改人心，禮改動作；動作改了，位置就定了。所以高帝說：吾乃今日知為皇帝之貴也。"},
        {"k": "三　本搖天下", "say": "「太子天下本，本一搖天下振動，柰何以天下為戲！」——全篇兩次「易」的底線就在這一格：婁敬易都、易邊、易民，所易者是勢；叔孫通易服、易儀，所易者是文；而「本」不可易。樹幹站著不動，樹冠兩側的弧線是搖動的痕跡——樹沒有倒，天下已經震了。"},
    ]
    return page("三事", "列傳三十九　劉敬叔孫通列傳　四塞之關　殿上傳趨　本搖天下", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：四塞之關·殿上傳趨·本搖天下")


FIGS = {
    "sh099-a-sanwu": a,
    "sh099-b-sanshi": b,
}
