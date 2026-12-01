# -*- coding: utf-8 -*-
"""SH096《张丞相列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　柱下之籍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L240 284" stroke-width="0.7"/>
      <path d="M58 284 L58 180" stroke-width="0.9"/>
      <path d="M50 180 L66 180 L66 186 L50 186 Z" stroke-width="0.5"/>
      <path d="M48 284 L68 284 L68 278 L48 278 Z" stroke-width="0.5"/>
      <path d="M64 200 Q68 210 64 220" stroke-width="0.25"/>
      <path d="M92 284 L140 284" stroke-width="0.4"/>
      <path d="M92 222 L98 222 L98 284 L92 284 Z" stroke-width="0.45"/>
      <path d="M102 220 L108 220 L108 284 L102 284 Z" stroke-width="0.45"/>
      <path d="M112 222 L118 222 L118 284 L112 284 Z" stroke-width="0.45"/>
      <path d="M122 221 L128 221 L128 284 L122 284 Z" stroke-width="0.45"/>
      <path d="M132 223 L138 223 L138 284 L132 284 Z" stroke-width="0.45"/>
      <path d="M92 238 L140 238 M92 264 L140 264" stroke-width="0.3"/>
      <path d="M176 258 L224 258 L224 284 L176 284 Z" stroke-width="0.75"/>
      <path d="M176 258 L224 258" stroke-width="0.4"/>
      <path d="M182 258 L182 246 M190 258 L190 244 M198 258 L198 246 M206 258 L206 244 M214 258 L214 246" stroke-width="0.4"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「秦時為御史，主柱下方書」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">明習天下圖書計籍</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　御史之印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L478 284" stroke-width="0.7"/>
      <path d="M336 252 L404 252 L404 284 L336 284 Z" stroke-width="0.95"/>
      <path d="M344 258 L396 258 L396 278 L344 278 Z" stroke-width="0.5"/>
      <path d="M356 252 L356 234 M384 252 L384 234" stroke-width="0.6"/>
      <path d="M356 234 L384 234" stroke-width="0.6"/>
      <circle cx="370" cy="226" r="6" stroke-width="0.7"/>
      <path d="M370 220 Q400 196 436 210" stroke-width="0.4"/>
      <path d="M370 220 Q396 204 428 218" stroke-width="0.25"/>
      <path d="M416 268 L466 268 L466 284 L416 284 Z" stroke-width="0.6"/>
      <path d="M424 274 L432 274 L432 282 L424 282 Z" stroke-width="0.35"/>
      <path d="M442 274 L458 274 L458 282 L442 282 Z" stroke-width="0.35"/>
      <path d="M310 284 L310 262 L324 262" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「持御史大夫印弄之」「無以易堯」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一印在手，一個位子在指間轉</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　蹶張之弩</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L728 284" stroke-width="0.7"/>
      <path d="M560 268 L692 268" stroke-width="1.0"/>
      <path d="M678 226 Q694 247 678 268" stroke-width="0.9"/>
      <path d="M678 226 L678 268" stroke-width="0.5"/>
      <path d="M672 226 L684 226 M672 268 L684 268" stroke-width="0.3"/>
      <path d="M596 254 L614 254 L614 268 L596 268 Z" stroke-width="0.7"/>
      <path d="M602 254 L602 244" stroke-width="0.45"/>
      <path d="M602 244 L610 238" stroke-width="0.35"/>
      <path d="M596 262 L614 262" stroke-width="0.25"/>
      <path d="M612 258 L694 258" stroke-width="0.5"/>
      <path d="M694 254 L704 258 L694 262" stroke-width="0.4"/>
      <path d="M574 276 L574 284 M648 276 L648 284" stroke-width="0.3"/>
      <path d="M566 276 L566 284 M660 276 L660 284" stroke-width="0.25"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「以材官蹶張從高帝擊項籍」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">腳踏強弩，一雙腿掙到丞相</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　伏質見赦</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L240 284" stroke-width="0.7"/>
      <path d="M54 284 L122 284 L122 264 L54 264 Z" stroke-width="0.9"/>
      <path d="M54 264 L122 264" stroke-width="0.5"/>
      <path d="M64 264 L64 276 M112 264 L112 276" stroke-width="0.3"/>
      <path d="M62 264 L62 282 Q80 288 100 282 L100 264" stroke-width="0.55"/>
      <path d="M72 266 Q80 270 88 266" stroke-width="0.25"/>
      <path d="M160 284 L160 250" stroke-width="0.6"/>
      <path d="M150 250 L174 250 L174 262 Q160 270 146 262 Z" stroke-width="0.75"/>
      <path d="M160 254 L160 266" stroke-width="0.25"/>
      <path d="M160 244 L160 236" stroke-width="0.3"/>
      <circle cx="188" cy="212" r="6.5" stroke-width="0.85"/>
      <path d="M188 218 L188 254" stroke-width="0.55"/>
      <path d="M188 228 L178 240 M188 228 L198 238" stroke-width="0.35"/>
      <path d="M188 254 L186 272" stroke-width="0.45"/>
      <path d="M180 284 L186 272 L192 284" stroke-width="0.4"/>
      <path d="M188 246 L178 270 M188 246 L198 268" stroke-width="0.3"/>
      <path d="M180 210 Q158 228 128 254" stroke-width="0.3" stroke-dasharray="3 4"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「解衣伏質，身長大，肥白如瓠」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">王陵一言，赦勿斬</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　期期之議</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L478 284" stroke-width="0.7"/>
      <path d="M296 204 L464 204" stroke-width="0.85"/>
      <path d="M296 204 L288 216 M464 204 L472 216" stroke-width="0.4"/>
      <path d="M304 210 L304 220 L316 220 L316 210 Z" stroke-width="0.35"/>
      <path d="M336 210 L336 220 L348 220 L348 210 Z" stroke-width="0.35"/>
      <path d="M368 210 L368 220 L380 220 L380 210 Z" stroke-width="0.35"/>
      <path d="M400 210 L400 220 L412 220 L412 210 Z" stroke-width="0.35"/>
      <path d="M432 210 L432 220 L444 220 L444 210 Z" stroke-width="0.35"/>
      <path d="M310 264 L450 264 M310 274 L450 274" stroke-width="0.4"/>
      <circle cx="358" cy="222" r="6.5" stroke-width="0.85"/>
      <path d="M358 228 L358 258" stroke-width="0.55"/>
      <path d="M358 234 L346 244 M358 234 L370 244" stroke-width="0.35"/>
      <path d="M348 284 L358 258 L368 284" stroke-width="0.5"/>
      <circle cx="424" cy="230" r="6.5" stroke-width="0.85"/>
      <path d="M424 236 L424 268" stroke-width="0.55"/>
      <path d="M424 242 L410 252 M424 242 L438 252" stroke-width="0.35"/>
      <path d="M414 284 L424 268 L434 284" stroke-width="0.5"/>
      <path d="M406 226 Q412 230 406 234" stroke-width="0.3"/>
      <path d="M406 238 Q412 242 406 246" stroke-width="0.3"/>
      <path d="M384 262 L406 262 L406 270 L384 270 Z" stroke-width="0.5"/>
      <path d="M392 262 L392 270 M398 262 L398 270" stroke-width="0.25"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「臣期期知其不可」「臣期期不奉詔」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">口吃的人在最急時把一字頂了兩次</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　府中召通</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L728 284" stroke-width="0.7"/>
      <path d="M538 284 L538 224 M594 284 L594 224" stroke-width="0.85"/>
      <path d="M532 224 L600 224" stroke-width="0.7"/>
      <path d="M532 216 L600 216" stroke-width="0.35"/>
      <path d="M544 284 L544 230 M588 284 L588 230" stroke-width="0.3"/>
      <path d="M644 284 L644 276 M688 284 L688 276" stroke-width="0.4"/>
      <path d="M640 276 L692 276 L692 268 L640 268 Z" stroke-width="0.8"/>
      <path d="M640 268 L692 268" stroke-width="0.4"/>
      <circle cx="706" cy="218" r="6.5" stroke-width="0.85"/>
      <path d="M706 224 L706 260" stroke-width="0.55"/>
      <path d="M706 260 L690 284 M706 260 L722 284" stroke-width="0.45"/>
      <path d="M706 236 L690 264 M706 236 L714 252" stroke-width="0.3"/>
      <circle cx="590" cy="244" r="5.5" stroke-width="0.8"/>
      <path d="M590 250 Q582 264 586 276" stroke-width="0.5"/>
      <path d="M586 276 L602 278" stroke-width="0.45"/>
      <path d="M586 276 L578 280" stroke-width="0.35"/>
      <path d="M596 254 Q604 264 600 272" stroke-width="0.35"/>
      <path d="M604 278 L616 278 L616 271 L604 271 Z" stroke-width="0.5"/>
      <path d="M610 271 Q610 264 605 264 L616 264 Q616 270 610 271" stroke-width="0.3"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「免冠，徒跣，頓首謝」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">嘉坐自如，故不為禮</text>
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
        {"k": "一　柱下之籍", "say": "「張丞相蒼者，陽武人也。好書律歷。秦時為御史，主柱下方書。」——柱下是藏書之處，方書是四方之書。他的官不是治民，是管書。漢家制度的一半，是從這些書裡接出來的：律歷、音律、度量、程品，都由他一手緒正。"},
        {"k": "二　御史之印", "say": "「既行久之，高祖持御史大夫印弄之，曰：『誰可以為御史大夫者？』孰視趙堯，曰：『無以易堯。』」——印在皇帝手裡被把玩，一個位子就在指間轉了一圈。本篇四個主角有三個坐過這把椅子，最後都由這方印決定去留。"},
        {"k": "三　蹶張之弩", "say": "「申屠丞相嘉者，梁人，以材官蹶張從高帝擊項籍，遷為隊率。」——材官是郡國之兵，蹶張是用腳踏開的強弩。前三個人都以吏起，只有他以卒起。一雙腿從隊率掙到丞相，最後嘔血死在一紙文書上。"},
    ]
    return page("三物", "列傳三十六　張丞相列傳　柱下之籍　御史之印　蹶張之弩", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：柱下之籍·御史之印·蹶張之弩")


def b():
    d = [
        {"k": "一　伏質見赦", "say": "「蒼坐法當斬，解衣伏質，身長大，肥白如瓠，時王陵見而怪其美士，乃言沛公，赦勿斬。」——衣裳解下搭在砧上，刀已立好。生死之間只隔著別人多看一眼。這個後來替漢家定歷律、定程品的人，第一次被賞識，賞的是皮相。"},
        {"k": "二　期期之議", "say": "「昌為人吃，又盛怒，曰：『臣口不能言，然臣期期知其不可。陛下雖欲廢太子，臣期期不奉詔。』」——一個「期」字說不出，就說兩遍。殿階之下，說不出話的人把太子的位子頂住了。漢家四百年，有一半是結巴撐起來的。"},
        {"k": "三　府中召通", "say": "「通至丞相府，免冠，徒跣，頓首謝。嘉坐自如，故不為禮。」——冠放在地上，鞋脫在門外。丞相端坐不動，一句「夫朝廷者，高皇帝之朝廷也」。這是漢家相權的最高一刻，也是最後一刻。"},
    ]
    return page("三事", "列傳三十六　張丞相列傳　伏質見赦　期期之議　府中召通", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：伏質見赦·期期之議·府中召通")


FIGS = {
    "sh096-a-sanwu": a,
    "sh096-b-sanshi": b,
}
