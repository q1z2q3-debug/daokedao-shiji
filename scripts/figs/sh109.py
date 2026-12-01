# -*- coding: utf-8 -*-
"""SH109《李將軍列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　沒鏃之石</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M78 282 L86 240 L104 214 L134 200 L164 208 L186 234 L196 270 L198 282" stroke-width="0.55"/>
      <path d="M86 240 L104 250 L134 236 L164 244 L186 234" stroke-width="0.2"/>
      <path d="M104 214 L108 244 M134 200 L132 238 M164 208 L162 246" stroke-width="0.18"/>
      <path d="M168 218 L150 176" stroke-width="0.45"/>
      <path d="M150 176 L144 170 M150 176 L146 182" stroke-width="0.25"/>
      <path d="M160 196 L156 190 M164 206 L160 200" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「中石沒鏃，視之石也」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以為虎，力才到那裏</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　大黃之弩</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M300 258 L448 258 L448 266 L300 266 Z" stroke-width="0.35"/>
      <path d="M300 232 Q272 260 300 282" stroke-width="0.5"/>
      <path d="M300 232 L300 282" stroke-width="0.25"/>
      <path d="M300 240 L300 276 M300 258 L312 258" stroke-width="0.22"/>
      <path d="M434 258 L434 234 M430 234 L438 234" stroke-width="0.25"/>
      <path d="M406 266 L408 274 L414 266" stroke-width="0.25"/>
      <path d="M306 246 L446 246" stroke-width="0.35"/>
      <path d="M306 246 L312 242 M306 246 L312 250" stroke-width="0.2"/>
      <path d="M440 242 L444 246 L440 250" stroke-width="0.2"/>
    </g>
    <text x="371" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「身自以大黃射其裨將」</text>
    <text x="371" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">矢盡而後發，一發則倒</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　桃李之蹊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M604 284 L606 236 L612 216" stroke-width="0.5"/>
      <path d="M606 236 L588 210 M606 236 L628 208 M606 244 L582 242" stroke-width="0.3"/>
      <path d="M588 210 L578 196 M588 210 L598 198 M628 208 L640 196 M628 208 L622 192" stroke-width="0.25"/>
      <path d="M582 242 L568 234 M582 242 L574 252" stroke-width="0.22"/>
      <circle cx="576" cy="192" r="3.4" stroke-width="0.22"/>
      <circle cx="594" cy="194" r="3" stroke-width="0.22"/>
      <circle cx="618" cy="188" r="3.2" stroke-width="0.22"/>
      <circle cx="642" cy="192" r="3" stroke-width="0.22"/>
      <circle cx="568" cy="230" r="2.8" stroke-width="0.2"/>
      <path d="M536 272 Q600 264 706 274" stroke-width="0.28"/>
      <path d="M540 279 Q604 271 700 281" stroke-width="0.28"/>
      <ellipse cx="566" cy="274" rx="3" ry="1.6" stroke-width="0.18"/>
      <ellipse cx="586" cy="272" rx="3" ry="1.6" stroke-width="0.18"/>
      <ellipse cx="642" cy="270" rx="3" ry="1.6" stroke-width="0.18"/>
      <ellipse cx="662" cy="272" rx="3" ry="1.6" stroke-width="0.18"/>
      <ellipse cx="684" cy="274" rx="3" ry="1.6" stroke-width="0.18"/>
      <ellipse cx="554" cy="280" rx="3" ry="1.6" stroke-width="0.18"/>
      <ellipse cx="604" cy="276" rx="3" ry="1.6" stroke-width="0.18"/>
      <ellipse cx="626" cy="275" rx="3" ry="1.6" stroke-width="0.18"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「桃李不言，下自成蹊」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">蹊不是走出來的，是信出來的</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　解鞍之百騎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M76 258 Q88 252 102 258" stroke-width="0.2"/>
      <circle cx="71" cy="268" r="3.2" stroke-width="0.22"/>
      <circle cx="107" cy="268" r="3.2" stroke-width="0.22"/>
      <path d="M78 268 L76 240 M100 268 L102 240" stroke-width="0.26"/>
      <path d="M76 240 Q88 233 102 240" stroke-width="0.26"/>
      <path d="M78 250 L76 250 M100 252 L102 252" stroke-width="0.18"/>
      <path d="M68 270 Q60 278 52 282" stroke-width="0.22"/>
      <path d="M68 266 Q58 272 50 272" stroke-width="0.18"/>
      <path d="M110 270 Q118 278 126 282" stroke-width="0.22"/>
      <path d="M110 266 Q120 272 128 272" stroke-width="0.18"/>
      <path d="M144 282 Q180 258 144 232" stroke-width="0.45"/>
      <path d="M144 232 L144 282" stroke-width="0.25"/>
      <path d="M158 264 L178 258" stroke-width="0.26"/>
      <path d="M178 258 L172 256 M178 258 L176 264" stroke-width="0.2"/>
      <path d="M192 280 L212 252" stroke-width="0.3"/>
      <path d="M212 252 L205 254 M212 252 L212 259" stroke-width="0.2"/>
      <path d="M196 274 L204 276 M190 268 L198 270" stroke-width="0.15"/>
      <path d="M196 282 L210 260" stroke-width="0.3"/>
      <path d="M210 260 L203 262 M210 260 L210 267" stroke-width="0.2"/>
      <path d="M200 276 L208 278 M194 271 L202 273" stroke-width="0.15"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「皆下馬解鞍！」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">鞍一解，就没有要走的意思</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　圜陳之矢盡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M316 252 Q368 244 420 252 Q368 260 316 252 Z" stroke-width="0.3"/>
      <path d="M360 206 L376 206 L378 216 L368 224 L358 216 Z" stroke-width="0.32"/>
      <path d="M362 210 L374 210" stroke-width="0.18"/>
      <path d="M326 226 L342 226 L344 236 L334 244 L324 236 Z" stroke-width="0.32"/>
      <path d="M328 230 L340 230" stroke-width="0.18"/>
      <path d="M394 226 L410 226 L412 236 L402 244 L392 236 Z" stroke-width="0.32"/>
      <path d="M396 230 L408 230" stroke-width="0.18"/>
      <path d="M344 250 L360 250 L362 260 L352 268 L342 260 Z" stroke-width="0.3"/>
      <path d="M346 254 L358 254" stroke-width="0.18"/>
      <path d="M376 250 L392 250 L394 260 L384 268 L374 260 Z" stroke-width="0.3"/>
      <path d="M378 254 L390 254" stroke-width="0.18"/>
      <path d="M348 282 L354 270 L378 270 L384 282" stroke-width="0.3"/>
      <path d="M350 276 L382 276" stroke-width="0.2"/>
      <path d="M356 270 L356 282 M370 270 L370 282" stroke-width="0.15"/>
      <path d="M394 280 L406 276 M400 282 L408 279" stroke-width="0.2"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「廣為圜陳外向，矢下如雨」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">矢盡而不亂發</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　莫府之刀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M516 284 L556 202 L596 284" stroke-width="0.4"/>
      <path d="M556 202 L556 284" stroke-width="0.2" stroke-dasharray="4 3"/>
      <path d="M534 284 L544 250 L566 250 L576 284" stroke-width="0.3"/>
      <path d="M544 250 L544 284 M566 250 L566 284" stroke-width="0.18"/>
      <path d="M604 284 L604 258 L640 258 L640 284 Z" stroke-width="0.3"/>
      <path d="M608 264 L636 264 M608 271 L636 271 M608 278 L636 278" stroke-width="0.15"/>
      <path d="M650 280 L666 254" stroke-width="0.28"/>
      <path d="M666 254 L670 250 L667 258" stroke-width="0.2"/>
      <path d="M686 284 L680 246 L681 224 L691 224 L692 246 Z" stroke-width="0.45"/>
      <path d="M686 278 L685 250" stroke-width="0.18"/>
      <path d="M681 224 L681 212 L691 212 L691 224" stroke-width="0.3"/>
      <path d="M681 218 L691 218" stroke-width="0.2"/>
      <circle cx="686" cy="207" r="6" stroke-width="0.28"/>
      <path d="M676 284 L686 274 L696 284" stroke-width="0.2"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「終不能復對刀筆之吏」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">他怕的不是刀，是筆</text>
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
        {"k": "一　沒鏃之石", "say": "「廣出獵，見草中石，以為虎而射之，中石沒鏃，視之石也。因復更射之，終不能復入石矣。」——草間一塊石，石上一支箭，箭桿露在外面，箭頭没進去了。關鍵是「以為虎」三字：力生於信，不生於力。看清是石，同樣的臂力、同樣的弓，第二箭再也進不去。史公寫這一筆，寫的不是神射，是一個人在當真時候的那股勁。"},
        {"k": "二　大黃之弩", "say": "「漢矢且盡。廣乃令士持滿毋發，而廣身自以大黃射其裨將，殺數人，胡虜益解。」——弩身長、弩臂闊、望山在後，是漢軍最強的一種弩。此格畫的是「持滿毋發」四個字：矢要盡了，還不亂放；要放，就射那個能叫住全軍的人。一箭殺裨將，圍就鬆了。"},
        {"k": "三　桃李之蹊", "say": "「諺曰『桃李不言，下自成蹊』。此言雖小，可以諭大也。」——一株樹，樹下一道踩出足跡的小路。樹没有說過一句招人的話，人卻自己走到它下面來。這是全篇的收句，也是司馬遷對李廣最後的辯護：不評他打了多少仗、該不該封侯，只說他没說過話，而天下人為他哭。"},
    ]
    return page("三物", "列傳四十九　李將軍列傳　沒鏃之石　大黃之弩　桃李之蹊", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：沒鏃之石·大黃之弩·桃李之蹊")


def b():
    d = [
        {"k": "一　解鞍之百騎", "say": "「廣令諸騎曰：『前！』前未到匈奴陳二里所，止，令曰：『皆下馬解鞍！』」——左邊一副卸下的轡（銜、鑣、韁），中間一張弓，右邊兩支箭。鞍一解、轡一卸，就没有要走的意思；没有要走的意思，數千騎就不敢動。此後又射殺白馬將、又解鞍、令士縱馬臥，一路把「不走」做到底。夜半胡兵自以為有伏，引兵去——一百騎贏的不是勇，是這口氣。"},
        {"k": "二　圜陳之矢盡", "say": "「廣為圜陳外向，胡急擊之，矢下如雨。漢兵死者過半，漢矢且盡。」——一圈盾面朝外，中間一隻空箭箙。圜陳是守勢裏最硬的陣：四面都對著敵人，没有一面是背。矢盡了，他令士「持滿毋發」，自己拿大黃弩射裨將。「吏士皆無人色，而廣意氣自如」——這一格畫的是「空」：空箙裏没有箭，人還站著。"},
        {"k": "三　莫府之刀", "say": "「至莫府，廣謂其麾下曰：『……且廣年六十餘矣，終不能復對刀筆之吏。』遂引刀自剄。」——左邊幕府的帳，中間一方案牘與一支筆，右邊一柄環首刀植在地上。「刀筆之吏」四個字是全篇最冷的一處：他一輩子躲過了匈奴的刀，最後躲不過漢家的一支筆。刀是自己帶的，筆是別人拿的。"},
    ]
    return page("三事", "列傳四十九　李將軍列傳　解鞍之百騎　圜陳之矢盡　莫府之刀", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：解鞍之百騎·圜陳之矢盡·莫府之刀")


FIGS = {
    "sh109-a-sanwu": a,
    "sh109-b-sanshi": b,
}
