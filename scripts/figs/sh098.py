# -*- coding: utf-8 -*-
"""SH098《傅靳蒯成列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　剖符之信</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M68 140 L98 140 L98 170 L92 174 L98 178 L98 194 L92 198 L98 202 L98 218 L92 222 L98 226 L98 262 L68 262 Z" stroke-width="1.0"/>
      <path d="M156 168 L126 168 L126 198 L120 202 L126 206 L126 222 L120 226 L126 230 L126 246 L120 250 L126 254 L126 284 L156 284 Z" stroke-width="1.0"/>
      <path d="M68 146 L98 146 M68 152 L98 152" stroke-width="0.3"/>
      <path d="M80 146 L80 152 M88 146 L88 152" stroke-width="0.25"/>
      <path d="M126 176 L156 176 M126 182 L156 182" stroke-width="0.3"/>
      <path d="M138 176 L138 182 M146 176 L146 182" stroke-width="0.25"/>
      <path d="M78 240 L78 256 M84 242 L84 258 M90 240 L90 256" stroke-width="0.3"/>
      <path d="M136 266 L136 280 M142 266 L142 280 M148 266 L148 280" stroke-width="0.3"/>
      <path d="M98 172 L92 174 M120 202 L126 206" stroke-width="0.2"/>
      <path d="M60 268 L60 284 M164 274 L164 284" stroke-width="0.35"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「因定齊地，剖符世世勿絕」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">齒能合，話能信，獨不能傳</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　功次之牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L474 284" stroke-width="0.7"/>
      <path d="M298 150 L298 272 M316 150 L316 272 M334 150 L334 272 M352 150 L352 272 M370 150 L370 272" stroke-width="0.75"/>
      <path d="M322 150 L322 272 M340 150 L340 272 M358 150 L358 272" stroke-width="0.3"/>
      <path d="M298 172 L370 172 M298 244 L370 244" stroke-width="0.4"/>
      <path d="M298 168 L298 176 M370 168 L370 176" stroke-width="0.5"/>
      <path d="M304 186 L310 186 M304 196 L310 196 M304 206 L310 206 M304 216 L310 216 M304 226 L310 226" stroke-width="0.35"/>
      <path d="M322 186 L328 186 M322 196 L328 196 M322 206 L328 206 M322 216 L328 216" stroke-width="0.35"/>
      <path d="M340 186 L346 186 M340 196 L346 196 M340 206 L346 206 M340 216 L346 216 M340 226 L346 226 M340 236 L346 236" stroke-width="0.35"/>
      <path d="M358 186 L364 186 M358 196 L364 196 M358 206 L364 206" stroke-width="0.35"/>
      <path d="M298 254 L370 254 M298 262 L370 262" stroke-width="0.2"/>
      <path d="M378 270 L378 284 M394 270 L394 284" stroke-width="0.35"/>
      <path d="M294 272 L294 284 M374 272 L374 284" stroke-width="0.4"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「凡斬首九十級，虜百三十二人」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一級一畫，一畫一命</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　殿門之制</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 284 L714 284" stroke-width="0.7"/>
      <path d="M552 126 L700 126 L700 138 L552 138 Z" stroke-width="0.85"/>
      <path d="M552 138 L552 284 M700 138 L700 284" stroke-width="0.9"/>
      <path d="M564 150 L564 284 M688 150 L688 284" stroke-width="0.45"/>
      <path d="M564 150 L620 150 L620 274 L564 274 Z" stroke-width="0.8"/>
      <path d="M632 150 L688 150 L688 274 L632 274 Z" stroke-width="0.8"/>
      <path d="M594 205 Q602 212 594 219 Q586 212 594 205" stroke-width="0.55"/>
      <path d="M594 219 L594 226 M588 226 Q594 234 600 226" stroke-width="0.45"/>
      <path d="M660 205 Q668 212 660 219 Q652 212 660 205" stroke-width="0.55"/>
      <path d="M660 219 L660 226 M654 226 Q660 234 666 226" stroke-width="0.45"/>
      <path d="M552 274 L700 274 L700 284 L552 284 Z" stroke-width="0.6"/>
      <path d="M558 280 L694 280" stroke-width="0.2"/>
      <path d="M528 160 L528 284" stroke-width="1.0"/>
      <path d="M528 148 L523 160 L533 160 Z" stroke-width="0.6"/>
      <path d="M528 190 L546 194 L546 201 L528 197 Z" stroke-width="0.6"/>
      <path d="M528 197 L528 214" stroke-width="0.45"/>
      <path d="M528 200 L534 200 M528 206 L534 206" stroke-width="0.2"/>
      <path d="M522 282 L534 282" stroke-width="0.45"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「賜入殿門不趨，殺人不死」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">門有定制，恩無定數</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　剖符與國除</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M64 250 L228 250 L228 258 L64 258 Z" stroke-width="0.85"/>
      <path d="M70 258 L70 284 M222 258 L222 284" stroke-width="0.7"/>
      <path d="M92 148 L124 148 L124 176 L114 181 L124 186 L124 198 L114 203 L124 208 L124 250 L92 250 Z" stroke-width="1.0"/>
      <path d="M92 156 L124 156 M92 162 L124 162" stroke-width="0.35"/>
      <path d="M100 156 L100 162 M110 156 L110 162" stroke-width="0.25"/>
      <path d="M96 224 L96 242 M102 226 L102 244 M108 224 L108 242 M114 226 L114 244" stroke-width="0.3"/>
      <path d="M146 246 L188 238 L192 250 L150 258 Z" stroke-width="0.85"/>
      <path d="M156 249 L188 242" stroke-width="0.2"/>
      <path d="M154 252 L176 246" stroke-width="0.15"/>
      <path d="M202 243 L218 240 L222 252 L206 255 Z" stroke-width="0.85"/>
      <path d="M202 243 L196 247 L202 249 L196 253 L202 255" stroke-width="0.45"/>
      <path d="M166 266 L172 276 M180 264 L186 274 M194 268 L198 276" stroke-width="0.25"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「剖符世世勿絕」對「國除」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一半猶立，一半已斷</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　乍利乍不利</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L474 284" stroke-width="0.7"/>
      <circle cx="330" cy="270" r="18" stroke-width="0.8"/>
      <circle cx="330" cy="270" r="5" stroke-width="0.35"/>
      <circle cx="392" cy="270" r="18" stroke-width="0.8"/>
      <circle cx="392" cy="270" r="5" stroke-width="0.35"/>
      <path d="M316 236 L406 236 L406 252 L316 252 Z" stroke-width="0.85"/>
      <path d="M316 240 L406 240" stroke-width="0.2"/>
      <path d="M406 238 L406 212" stroke-width="0.8"/>
      <path d="M394 212 L416 212" stroke-width="0.85"/>
      <path d="M366 184 L366 220" stroke-width="0.55"/>
      <circle cx="366" cy="178" r="5.5" stroke-width="0.6"/>
      <path d="M358 216 L374 216" stroke-width="0.45"/>
      <path d="M362 220 L361 236 M370 220 L371 236" stroke-width="0.5"/>
      <path d="M356 236 L364 236 M368 236 L376 236" stroke-width="0.4"/>
      <path d="M366 188 L398 206 L406 212" stroke-width="0.45"/>
      <path d="M366 196 L352 214" stroke-width="0.4"/>
      <path d="M296 176 L296 284" stroke-width="0.7"/>
      <path d="M296 178 L322 196 L316 208 L296 192 Z" stroke-width="0.55"/>
      <path d="M296 186 L316 200" stroke-width="0.2"/>
      <path d="M448 160 L448 284" stroke-width="0.7"/>
      <path d="M448 164 L472 178 L466 190 L448 180 Z" stroke-width="0.55"/>
      <path d="M448 172 L466 184" stroke-width="0.2"/>
      <path d="M288 282 L304 282 M440 282 L456 282" stroke-width="0.4"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「軍乍利乍不利，終無離上心」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">旗可偃可揚，人不可去</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　臨行而泣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 284 L714 284" stroke-width="0.7"/>
      <path d="M548 146 L706 146 L706 156 L548 156 Z" stroke-width="0.85"/>
      <path d="M548 146 L548 284 M706 146 L706 284" stroke-width="0.8"/>
      <path d="M548 156 L548 168 Q560 176 572 168 Q584 176 596 168 Q608 176 620 168 Q632 176 644 168 Q656 176 668 168 Q680 176 692 168 L706 168 L706 156" stroke-width="0.6"/>
      <path d="M560 168 Q566 220 558 284" stroke-width="0.4"/>
      <path d="M596 168 Q602 216 594 284" stroke-width="0.4"/>
      <path d="M632 168 Q626 216 634 284" stroke-width="0.4"/>
      <path d="M668 168 Q674 220 666 284" stroke-width="0.4"/>
      <circle cx="616" cy="206" r="5.5" stroke-width="0.65"/>
      <path d="M616 212 L616 246" stroke-width="0.55"/>
      <path d="M608 244 L624 244" stroke-width="0.45"/>
      <path d="M610 246 L609 276 M622 246 L623 276" stroke-width="0.5"/>
      <path d="M605 276 L613 276 M620 276 L628 276" stroke-width="0.4"/>
      <path d="M618 220 L613 210" stroke-width="0.45"/>
      <circle cx="611" cy="207" r="3" stroke-width="0.45"/>
      <path d="M616 224 L628 240" stroke-width="0.4"/>
      <path d="M526 160 L526 284" stroke-width="0.95"/>
      <path d="M526 148 L522 160 L530 160 Z" stroke-width="0.6"/>
      <path d="M526 190 L544 194 L544 201 L526 197 Z" stroke-width="0.6"/>
      <path d="M526 197 L526 214" stroke-width="0.4"/>
      <path d="M520 282 L532 282" stroke-width="0.4"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「今上常自行，是為無人可使者乎」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">哭着说的，是最硬的话</text>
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
        {"k": "一　剖符之信", "say": "「因定齊地，剖符世世勿絕，封為陽陵侯。」——符是一塊剖成兩半的東西：一半在朝廷，一半在侯家。合得上，才算數。所以「世世勿絕」不是一句話，是一件器物：它有齒、有銘、有繩。而全篇兩見此語，四見「國除」：齒還是能合的，話還是能信的，只有傳不下去。"},
        {"k": "二　功次之牘", "say": "「凡斬首九十級，虜百三十二人；別破軍十四，降城五十九。」——功勞記在簡上，一級畫一畫。史公把賬房的原件抄進列傳：五欄、二繩、滿簡的小橫。這張牘上最重的一筆不是九十，是那個「凡」字——凡者，總共；人生可以總共。"},
        {"k": "三　殿門之制", "say": "「上以為『愛我』，賜入殿門不趨，殺人不死。」——門有定制：入殿門當趨，這是禮。不趨，是把禮免了；殺人不死，是把法免了。這兩條恩都落在「身」上，一條也落不到「世」上。所以周家兩次續封、兩次國除：寵可以給一個人，給不了一族人。"},
    ]
    return page("三物", "列傳三十八　傅靳蒯成列傳　剖符之信　功次之牘　殿門之制", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：剖符之信·功次之牘·殿門之制")


def b():
    d = [
        {"k": "一　剖符與國除", "say": "「剖符世世勿絕」說了兩遍，「國除」寫了四遍。圖上：一半符還在匣裏，一半符已經掉在地上，斷口朝著天。漢家封侯的時候是認真的——符剖了，誓說了，戶數定了；後來除國的時候也是認真的——一句「有罪」「坐事」「謀反」，符就作廢了。兩件事都不假，只是「世世」這兩個字，本來就沒有人能保。"},
        {"k": "二　乍利乍不利", "say": "「遇淮陰侯兵襄國，軍乍利乍不利，終無離上心。」——左邊那面旗倒了，右邊那面旗揚著，車還是那輛車，車右還是那個人。這一格畫的不是戰功，是戰功記不下的一樣東西：形勢反覆的時候，人沒有走。功勞簿能記斬首幾級，記不了這一件事。"},
        {"k": "三　臨行而泣", "say": "「上欲自擊陳豨，蒯成侯泣曰：『始秦攻破天下，未嘗自行。今上常自行，是為無人可使者乎？』」——帳下跪著的人以袖掩面。他不是勸皇帝保重，是問滿朝無人。哭著說最硬的話，皇帝卻聽成了「愛我」，於是賜他入殿門不趨、殺人不死：一句真話，換來兩條特權，也換來一個「篤厚君子」。"},
    ]
    return page("三事", "列傳三十八　傅靳蒯成列傳　剖符與國除　乍利乍不利　臨行而泣", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：剖符與國除·乍利乍不利·臨行而泣")


FIGS = {
    "sh098-a-sanwu": a,
    "sh098-b-sanshi": b,
}
