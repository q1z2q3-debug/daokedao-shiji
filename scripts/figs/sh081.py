# -*- coding: utf-8 -*-
"""SH081《廉颇蔺相如列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　和氏璧</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <circle cx="142" cy="230" r="46"/>
      <circle cx="142" cy="230" r="15"/>
      <circle cx="142" cy="230" r="31" stroke-width="0.5"/>
      <circle cx="142" cy="184" r="2.6" stroke-width="0.6"/>
      <circle cx="175" cy="197" r="2.6" stroke-width="0.6"/>
      <circle cx="184" cy="230" r="2.6" stroke-width="0.6"/>
      <circle cx="175" cy="263" r="2.6" stroke-width="0.6"/>
      <circle cx="142" cy="276" r="2.6" stroke-width="0.6"/>
      <circle cx="109" cy="263" r="2.6" stroke-width="0.6"/>
      <circle cx="100" cy="230" r="2.6" stroke-width="0.6"/>
      <circle cx="109" cy="197" r="2.6" stroke-width="0.6"/>
      <path d="M142 289 L142 297" stroke-width="0.4"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「得楚和氏璧」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一璧之曲直，十五城之重</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　盆缻</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M334 206 L426 206 M334 212 L426 212"/>
      <path d="M340 212 Q320 248 342 286 L418 286 Q440 248 420 212"/>
      <path d="M340 234 Q380 244 420 234" stroke-width="0.4"/>
      <path d="M342 262 Q380 272 418 262" stroke-width="0.4"/>
      <path d="M342 286 L342 292 M418 286 L418 292" stroke-width="0.5"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「請奏盆缻秦王」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">五步之內，國勢不論</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　荊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M600 288 L646 198 M610 288 L654 214 M592 288 L630 190 M606 288 L640 224 M598 288 L626 206"/>
      <path d="M590 288 L578 210 M614 288 L622 204"/>
      <path d="M594 282 L612 282 M596 274 L612 274 M597 266 L611 266" stroke-width="0.7"/>
      <path d="M603 266 Q609 258 605 250" stroke-width="0.5"/>
      <path d="M620 232 L630 228 M630 220 L640 216 M638 250 L648 246 M644 236 L654 232 M604 220 L614 216 M612 208 L622 204 M586 234 L596 230 M578 216 L588 212 M626 270 L636 266 M600 248 L610 244" stroke-width="0.5"/>
      <path d="M646 198 L650 190 M654 214 L658 206 M630 190 L634 182 M622 204 L626 196 M640 224 L644 216" stroke-width="0.4"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「肉袒負荊」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">背著刺去認錯</text>
  </g>
</svg>
<div id="note" style="max-width:760px;margin:10px auto 0;padding:10px 12px;border-top:1px solid #D6CDBD;font-size:13px;line-height:1.8;color:#3B3630"></div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　章臺睨柱</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M196 288 L196 170 L210 170 L210 288"/>
      <path d="M184 288 L222 288 M182 170 L224 170"/>
      <path d="M196 162 L224 162" stroke-width="0.6"/>
      <circle cx="112" cy="200" r="7"/>
      <path d="M112 193 L106 186 M112 193 L112 184 M112 193 L118 186" stroke-width="0.5"/>
      <path d="M112 207 L114 246 L108 288 M114 246 L124 288"/>
      <path d="M108 288 L104 288 M124 288 L128 288" stroke-width="0.5"/>
      <path d="M112 214 L136 218"/>
      <path d="M112 214 L96 224 L92 240" stroke-width="0.6"/>
      <circle cx="150" cy="220" r="13" stroke-width="1"/>
      <circle cx="150" cy="220" r="4.5" stroke-width="0.6"/>
      <path d="M138 220 L136 218" stroke-width="0.4"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「持璧卻立，倚柱」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">頭與璧俱碎</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　澠池擊缻</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M300 252 L460 252"/>
      <path d="M312 252 L306 288 M448 252 L454 288"/>
      <path d="M344 222 L376 222 M344 226 L376 226"/>
      <path d="M348 226 Q336 240 350 252 L370 252 Q384 240 372 226"/>
      <path d="M396 234 L452 234 L452 248 L396 248 Z"/>
      <path d="M400 234 L400 231 M448 234 L448 231" stroke-width="0.5"/>
      <path d="M404 238 L444 238 M404 242 L444 242 M404 245 L444 245" stroke-width="0.3"/>
      <path d="M396 248 L452 248" stroke-width="0.4"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「秦王為趙王擊缻」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一擊之辱，兩國之史</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　長平之阬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M524 288 L524 240 L568 240 L568 288"/>
      <path d="M524 240 L524 230 L534 230 L534 240 M544 240 L544 230 L554 230 L554 240 M564 240 L564 230 L568 230" stroke-width="0.6"/>
      <path d="M540 288 L540 266 Q548 258 556 266 L556 288" stroke-width="0.5"/>
      <path d="M580 288 Q620 306 660 288" stroke-width="0.8"/>
      <path d="M604 290 L610 250 M616 292 L622 256 M632 291 L638 262"/>
      <path d="M602 251 L616 247 M616 258 L630 254 M630 265 L646 261" stroke-width="0.8"/>
      <path d="M646 292 Q664 300 680 292" stroke-width="0.4"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「秦悉阬之，四十五萬」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">易言之禍</text>
  </g>
</svg>
<div id="note" style="max-width:760px;margin:10px auto 0;padding:10px 12px;border-top:1px solid #D6CDBD;font-size:13px;line-height:1.8;color:#3B3630"></div>
</div>
"""

JS = r"""
const svg=document.getElementById("ID"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""


def a():
    d = [
        {"k": "一　和氏璧", "say": "「趙惠文王時，得楚和氏璧。秦昭王聞之，使人遺趙王書，願以十五城請易璧。」——一璧之價，不在十五城，在誰擔「曲」。"},
        {"k": "二　盆缻", "say": "「趙王竊聞秦王善為秦聲，請奏盆缻秦王，以相娛樂。」——缻是瓦器，以瓦器辱一國之君，故秦王怒。"},
        {"k": "三　荊", "say": "「廉頗聞之，肉袒負荊，因賓客至藺相如門謝罪。」——荊是有刺之木，負之者自知當受刺。"},
    ]
    return page("三物", "列傳二十一　廉頗藺相如列傳　和氏璧　盆缻　荊", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：和氏璧·盆缻·荊")


def b():
    d = [
        {"k": "一　章臺睨柱", "say": "「相如因持璧卻立，倚柱，怒髪上沖冠……臣頭今與璧俱碎於柱矣！」「相如持其璧睨柱，欲以擊柱。」"},
        {"k": "二　澠池擊缻", "say": "「秦王不肯擊缻。相如曰：『五步之內，相如請得以頸血濺大王矣！』……於是秦王不懌，為一擊缻。」"},
        {"k": "三　長平之阬", "say": "「趙括既代廉頗，悉更約束，易置軍吏……數十萬之眾遂降秦，秦悉阬之。趙前後所亡凡四十五萬。」"},
    ]
    return page("三事", "列傳二十一　廉頗藺相如列傳　章臺睨柱　澠池擊缻　長平之阬", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：章臺睨柱·澠池擊缻·長平之阬")


FIGS = {
    "sh081-a-sanwu": a,
    "sh081-b-sanshi": b,
}
