# -*- coding: utf-8 -*-
"""SH091《黥布列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　斧質</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M76 256 L166 256 L166 282 L76 282 Z" stroke-width="0.95"/>
      <path d="M76 256 L70 264 L172 264 L166 256" stroke-width="0.6"/>
      <path d="M88 270 L154 270" stroke-width="0.3"/>
      <path d="M78 236 L148 230 L148 240 L78 246 Z" stroke-width="0.85"/>
      <path d="M148 226 L164 224 L164 248 L148 244 Z" stroke-width="0.9"/>
      <path d="M164 224 L184 236 L164 248 Z" stroke-width="0.85"/>
      <path d="M148 234 L164 236" stroke-width="0.3"/>
      <path d="M182 250 L182 282 M196 250 L196 282 M182 250 L196 250" stroke-width="0.4"/>
      <path d="M186 262 L192 262" stroke-width="0.25"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「使何等二十人伏斧質淮南市」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">言之而是邪／言之而非邪</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　板筑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M310 206 L322 206 L322 284 L310 284 Z" stroke-width="0.85"/>
      <path d="M348 206 L360 206 L360 284 L348 284 Z" stroke-width="0.85"/>
      <path d="M322 220 L348 220 M322 244 L348 244 M322 268 L348 268" stroke-width="0.5"/>
      <path d="M326 226 L334 232 M340 232 L346 238 M326 250 L334 256 M340 256 L346 262 M326 274 L334 280" stroke-width="0.25"/>
      <path d="M306 214 L364 214 M306 246 L364 246 M306 276 L364 276" stroke-width="0.45"/>
      <path d="M304 214 L306 210 M304 214 L306 218 M366 214 L364 210 M366 214 L364 218" stroke-width="0.3"/>
      <path d="M300 284 Q316 274 332 284 Q348 274 364 284" stroke-width="0.4"/>
      <path d="M396 208 L398 256" stroke-width="0.85"/>
      <path d="M392 202 L402 202 L402 210 L392 210 Z" stroke-width="0.5"/>
      <ellipse cx="398" cy="266" rx="10" ry="12" stroke-width="0.85"/>
      <path d="M388 266 L408 266" stroke-width="0.25"/>
      <path d="M372 284 Q380 278 388 284" stroke-width="0.35"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「項王伐齊，身負板筑，以為士卒先」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke-none="" stroke="none">固若是乎</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　醢器</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L700 288" stroke-width="0.7"/>
      <path d="M570 214 L618 214 L618 220 L570 220 Z" stroke-width="0.8"/>
      <path d="M582 214 L582 204 L606 204 L606 214" stroke-width="0.6"/>
      <path d="M588 200 L600 200" stroke-width="0.4"/>
      <path d="M572 220 Q556 244 560 266 Q564 282 594 282 Q624 282 628 266 Q632 244 616 220" stroke-width="1"/>
      <path d="M560 236 Q548 232 556 226" stroke-width="0.6"/>
      <path d="M628 236 Q640 232 632 226" stroke-width="0.6"/>
      <path d="M566 252 L622 252" stroke-width="0.3"/>
      <path d="M572 262 Q594 254 616 262" stroke-width="0.3"/>
      <path d="M650 282 L650 264 Q656 258 662 264 L662 282" stroke-width="0.55"/>
      <path d="M644 264 L668 264" stroke-width="0.3"/>
      <path d="M542 280 Q548 274 554 280" stroke-width="0.35"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「醢之，盛其醢遍賜諸侯」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">見醢，因大恐</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　當刑而王</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <circle cx="128" cy="212" r="11" stroke-width="1"/>
      <path d="M124 208 L124 216 M128 206 L128 218 M132 208 L132 216" stroke-width="0.5"/>
      <path d="M128 223 L128 236 L136 252" stroke-width="0.7"/>
      <path d="M122 240 L140 240" stroke-width="0.5"/>
      <path d="M128 236 L118 246 L116 254" stroke-width="0.55"/>
      <path d="M136 252 L120 258" stroke-width="0.5"/>
      <path d="M140 240 Q152 234 150 224" stroke-width="0.4"/>
      <path d="M116 254 L110 260 M120 258 L124 264" stroke-width="0.35"/>
      <circle cx="182" cy="204" r="8" stroke-width="0.9"/>
      <path d="M182 212 L180 240 L176 262 M180 240 L190 260" stroke-width="0.65"/>
      <path d="M180 222 L166 230 M180 222 L194 232" stroke-width="0.5"/>
      <path d="M194 210 L206 186 L212 190 L200 214" stroke-width="0.6"/>
      <path d="M206 186 L216 180" stroke-width="0.45"/>
      <path d="M152 262 L152 286 M164 262 L164 286 M152 262 L164 262" stroke-width="0.35"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「坐法黥」「人相我當刑而王」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">布欣然笑曰：幾是乎</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　踞床洗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M300 246 L408 246 L408 256 L300 256 Z" stroke-width="0.95"/>
      <path d="M300 256 L304 282 M408 256 L404 282" stroke-width="0.6"/>
      <path d="M310 256 L310 282 M398 256 L398 282" stroke-width="0.4"/>
      <path d="M300 260 L408 260" stroke-width="0.3"/>
      <circle cx="332" cy="212" r="9" stroke-width="0.95"/>
      <path d="M332 221 L334 246" stroke-width="0.7"/>
      <path d="M334 246 L352 250 M334 246 L318 250" stroke-width="0.55"/>
      <path d="M332 228 L318 236 M332 228 L346 238" stroke-width="0.5"/>
      <ellipse cx="382" cy="266" rx="18" ry="6" stroke-width="0.7"/>
      <path d="M364 266 Q362 282 380 282 Q400 282 400 266" stroke-width="0.75"/>
      <path d="M370 272 Q378 266 386 272 M374 278 Q382 273 390 278" stroke-width="0.3"/>
      <circle cx="440" cy="216" r="8" stroke-width="0.9"/>
      <path d="M440 224 L440 256 L434 282 M440 256 L446 282" stroke-width="0.65"/>
      <path d="M440 230 L426 240 M440 230 L454 240" stroke-width="0.5"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「上方踞床洗，召布入見」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">布大怒，悔來，欲自殺</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　番陽田舍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L700 288" stroke-width="0.7"/>
      <path d="M536 240 L580 210 L624 240" stroke-width="0.9"/>
      <path d="M544 240 L544 284 L616 284 L616 240" stroke-width="0.85"/>
      <path d="M544 252 L616 252" stroke-width="0.25"/>
      <path d="M560 284 L560 262 L574 262 L574 284" stroke-width="0.6"/>
      <path d="M594 276 L594 262 L608 262 L608 276" stroke-width="0.45"/>
      <path d="M526 284 Q538 278 550 284 M610 284 Q622 278 634 284" stroke-width="0.35"/>
      <path d="M630 272 Q640 268 650 272 Q660 276 670 272" stroke-width="0.7"/>
      <circle cx="626" cy="270" r="6" stroke-width="0.8"/>
      <path d="M632 274 L670 274" stroke-width="0.6"/>
      <path d="M640 278 L644 284 M656 278 L658 284" stroke-width="0.35"/>
      <path d="M670 272 L678 264" stroke-width="0.4"/>
      <circle cx="684" cy="238" r="7" stroke-width="0.85"/>
      <path d="M684 245 L682 268 L678 284 M682 268 L690 284" stroke-width="0.6"/>
      <path d="M682 250 L670 258 M682 250 L694 262" stroke-width="0.5"/>
      <path d="M694 240 L706 218 L712 222 L700 244" stroke-width="0.55"/>
      <path d="M706 218 L716 212" stroke-width="0.4"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「番陽人殺布茲鄉民田舍」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">長沙哀王使人紿布</text>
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
        {"k": "一　斧質", "say": "「使何得見，言之而是邪，是大王所欲聞也；言之而非邪，使何等二十人伏斧質淮南市，以明王倍漢而與楚也。」——二十條命押在一個「見」字上。說客的第一句話，先把自己的人頭擺上砧板。"},
        {"k": "二　板筑", "say": "「項王伐齊，身負板筑，以為士卒先，大王宜悉淮南之眾，身自將之，為楚軍前鋒，今乃發四千人以助楚。夫北面而臣事人者，固若是乎？」——拿項王親自築牆，照出英布只發四千人。稱臣而不親行，這是隨何戳的第一刀。"},
        {"k": "三　醢器", "say": "「夏，漢誅梁王彭越，醢之，盛其醢遍賜諸侯。至淮南，淮南王方獵，見醢，因大恐。」——殺一人，還要讓所有人嘗一口。全篇的轉折不在戰場，在這一罐肉醬。"},
    ]
    return page("三物", "列傳三十一　黥布列傳　斧質　板筑　醢器", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：斧質·板筑·醢器")


def b():
    d = [
        {"k": "一　當刑而王", "say": "「少年，有客相之曰：當刑而王。及壯，坐法黥。布欣然笑曰：人相我當刑而王，幾是乎？」——受刑而喜。他聽得見的只有「王」字；而此後一生，正是「刑—王—刑」三步。"},
        {"k": "二　踞床洗", "say": "「淮南王至，上方踞床洗，召布入見，布大怒，悔來，欲自殺。出就舍，帳御飲食從官如漢王居，布又大喜過望。」——一國之王進來，主子坐著洗腳。一輕一重之間，這個人就歸了你。"},
        {"k": "三　番陽田舍", "say": "「布故與番君婚，以故長沙哀王使人紿布，偽與亡，誘走越，故信而隨之番陽。番陽人殺布茲鄉民田舍。」——殺他的不是漢軍，是那層舊親。第一個婚姻給他兵，最後一個婚姻給他死。"},
    ]
    return page("三事", "列傳三十一　黥布列傳　當刑而王　踞床洗　番陽田舍", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：當刑而王·踞床洗·番陽田舍")


FIGS = {
    "sh091-a-sanwu": a,
    "sh091-b-sanshi": b,
}
