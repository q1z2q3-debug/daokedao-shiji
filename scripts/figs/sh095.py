# -*- coding: utf-8 -*-
"""SH095《樊郦滕灌列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　屠狗之刀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L240 284" stroke-width="0.7"/>
      <path d="M58 268 L124 268 L124 284 L58 284 Z" stroke-width="0.9"/>
      <path d="M58 276 L124 276" stroke-width="0.3"/>
      <path d="M70 268 L70 284 M88 268 L88 284 M106 268 L106 284" stroke-width="0.25"/>
      <circle cx="152" cy="234" r="3.4" stroke-width="0.6"/>
      <path d="M152 237 L152 258" stroke-width="0.7"/>
      <path d="M145 260 L159 260 L159 280 L152 284 L145 280 Z" stroke-width="0.8"/>
      <path d="M152 262 L152 280" stroke-width="0.25"/>
      <path d="M180 284 L180 238 M224 284 L224 238" stroke-width="0.55"/>
      <path d="M174 238 L230 238" stroke-width="0.6"/>
      <path d="M174 238 Q174 232 182 232" stroke-width="0.3"/>
      <path d="M192 238 L192 252 Q192 262 199 262 Q206 262 206 252" stroke-width="0.4"/>
      <path d="M212 238 L212 250 Q212 258 218 258 Q224 258 224 250" stroke-width="0.35"/>
      <path d="M196 262 L196 280 L202 280" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「以屠狗為事，與高祖俱隱」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">舞陽侯樊噲，沛人也</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　廄中之車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L478 284" stroke-width="0.7"/>
      <circle cx="322" cy="268" r="11" stroke-width="0.85"/>
      <path d="M322 257 L322 279 M311 268 L333 268" stroke-width="0.3"/>
      <circle cx="368" cy="268" r="11" stroke-width="0.85"/>
      <path d="M368 257 L368 279 M357 268 L379 268" stroke-width="0.3"/>
      <path d="M316 248 L374 248 L374 268 L316 268 Z" stroke-width="0.8"/>
      <path d="M316 240 Q345 230 374 240" stroke-width="0.6"/>
      <path d="M316 248 L316 240 M374 248 L374 240" stroke-width="0.4"/>
      <path d="M374 258 L398 250" stroke-width="0.45"/>
      <path d="M316 258 L300 252" stroke-width="0.35"/>
      <path d="M408 284 L462 284 L462 270 L408 270 Z" stroke-width="0.75"/>
      <path d="M408 270 L462 270" stroke-width="0.4"/>
      <path d="M414 274 L430 280 M424 274 L440 280 M434 274 L450 280 M444 274 L458 280" stroke-width="0.25"/>
      <path d="M398 250 Q404 256 408 262" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「為沛廄司御」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">每送使客還，與高祖語，未嘗不移日</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　販繒之帛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L728 284" stroke-width="0.7"/>
      <path d="M540 284 L540 244 Q554 238 568 244 L568 284" stroke-width="0.85"/>
      <path d="M540 244 Q554 236 568 244" stroke-width="0.5"/>
      <path d="M546 246 Q554 241 562 246" stroke-width="0.3"/>
      <path d="M584 254 Q592 249 600 254" stroke-width="0.3"/>
      <path d="M548 246 L548 282 M556 244 L556 282" stroke-width="0.25"/>
      <path d="M580 284 L580 252 Q592 247 604 252 L604 284" stroke-width="0.8"/>
      <path d="M580 252 Q592 245 604 252" stroke-width="0.45"/>
      <path d="M588 254 L588 282 M596 252 L596 282" stroke-width="0.25"/>
      <path d="M616 284 L616 262 Q626 258 636 262 L636 284" stroke-width="0.75"/>
      <path d="M616 262 Q626 256 636 262" stroke-width="0.4"/>
      <path d="M622 264 L622 282 M630 262 L630 282" stroke-width="0.22"/>
      <path d="M640 252 L724 252" stroke-width="0.5"/>
      <path d="M656 252 L656 282 Q666 287 676 282 L676 252" stroke-width="0.7"/>
      <path d="M662 254 L662 280 M670 254 L670 280" stroke-width="0.22"/>
      <path d="M688 264 L720 264 L720 284 L688 284 Z" stroke-width="0.6"/>
      <path d="M696 264 L696 284 M706 264 L706 284 M714 264 L714 284" stroke-width="0.22"/>
      <path d="M640 252 Q640 246 648 246" stroke-width="0.3"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「潁陰侯灌嬰者，睢陽販繒者也」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">戰疾力／戰疾鬬／疾力</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鴻門撞營</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L240 284" stroke-width="0.7"/>
      <path d="M46 284 L46 250 Q46 226 71 222 Q96 226 96 250 L96 284" stroke-width="0.9"/>
      <path d="M66 216 L76 216 L76 222 L66 222 Z" stroke-width="0.4"/>
      <path d="M58 284 L58 268 Q71 262 84 268 L84 284" stroke-width="0.55"/>
      <path d="M46 258 Q71 250 96 258" stroke-width="0.25"/>
      <path d="M100 284 L100 256 Q100 236 122 232 Q144 236 144 256 L144 284" stroke-width="0.8"/>
      <path d="M120 227 L126 227" stroke-width="0.3"/>
      <path d="M110 284 L110 270 Q122 264 134 270 L134 284" stroke-width="0.45"/>
      <path d="M156 284 L156 254 L159 246 L162 254 L162 284" stroke-width="0.45"/>
      <path d="M170 284 L170 252 L173 244 L176 252 L176 284" stroke-width="0.45"/>
      <path d="M184 284 L184 254 L187 246 L190 254 L190 284" stroke-width="0.45"/>
      <path d="M198 284 L198 252 L201 244 L204 252 L204 284" stroke-width="0.45"/>
      <path d="M156 268 L204 268" stroke-width="0.3"/>
      <path d="M156 278 L204 278" stroke-width="0.3"/>
      <circle cx="216" cy="216" r="6" stroke-width="0.85"/>
      <path d="M216 222 L216 254" stroke-width="0.55"/>
      <path d="M216 254 L211 276 M216 254 L221 276" stroke-width="0.5"/>
      <path d="M216 228 L204 236" stroke-width="0.35"/>
      <path d="M204 232 L204 264 L214 264 L214 232 Z" stroke-width="0.8"/>
      <path d="M204 248 L214 248" stroke-width="0.3"/>
      <path d="M152 284 L152 276 M206 284 L206 276" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「持鐵盾入，噲直撞入，立帳下」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">是日微樊噲，沛公事幾殆</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　下邑收兒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L478 284" stroke-width="0.7"/>
      <circle cx="300" cy="256" r="4.5" stroke-width="0.7"/>
      <path d="M300 261 L300 274" stroke-width="0.45"/>
      <path d="M300 274 L297 284 M300 274 L303 284" stroke-width="0.35"/>
      <path d="M300 264 L295 269 M300 264 L305 269" stroke-width="0.25"/>
      <circle cx="316" cy="262" r="4" stroke-width="0.65"/>
      <path d="M316 266 L316 276" stroke-width="0.4"/>
      <path d="M316 276 L313 284 M316 276 L319 284" stroke-width="0.3"/>
      <path d="M316 269 L312 273 M316 269 L320 273" stroke-width="0.22"/>
      <circle cx="352" cy="268" r="11" stroke-width="0.85"/>
      <path d="M352 257 L352 279 M341 268 L363 268" stroke-width="0.3"/>
      <circle cx="398" cy="268" r="11" stroke-width="0.85"/>
      <path d="M398 257 L398 279 M387 268 L409 268" stroke-width="0.3"/>
      <path d="M346 248 L404 248 L404 268 L346 268 Z" stroke-width="0.8"/>
      <path d="M346 240 Q375 230 404 240" stroke-width="0.6"/>
      <path d="M346 248 L346 240 M404 248 L404 240" stroke-width="0.4"/>
      <path d="M404 258 L426 252" stroke-width="0.45"/>
      <circle cx="440" cy="222" r="6" stroke-width="0.85"/>
      <path d="M440 228 L440 256" stroke-width="0.55"/>
      <path d="M440 256 L436 278 M440 256 L444 278" stroke-width="0.5"/>
      <path d="M440 234 L426 244" stroke-width="0.4"/>
      <path d="M424 244 L424 252" stroke-width="0.3"/>
      <path d="M346 258 L330 264" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「常蹶兩兒欲棄之，嬰常收，竟載之」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">漢王怒，行欲斬嬰者十餘</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　滎陽止兵</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L728 284" stroke-width="0.7"/>
      <path d="M528 216 L618 216 L618 284 L528 284 Z" stroke-width="0.95"/>
      <path d="M530 202 L542 202 L542 216 L530 216 Z" stroke-width="0.5"/>
      <path d="M550 202 L562 202 L562 216 L550 216 Z" stroke-width="0.5"/>
      <path d="M570 202 L582 202 L582 216 L570 216 Z" stroke-width="0.5"/>
      <path d="M590 202 L602 202 L602 216 L590 216 Z" stroke-width="0.5"/>
      <path d="M528 240 L618 240 M528 264 L618 264" stroke-width="0.3"/>
      <path d="M544 240 L544 264 M562 240 L562 264 M580 240 L580 264 M598 240 L598 264" stroke-width="0.25"/>
      <path d="M556 264 L556 284 M590 264 L590 284" stroke-width="0.25"/>
      <path d="M552 284 L552 266 L570 266 L570 284" stroke-width="0.55"/>
      <path d="M634 284 L634 240" stroke-width="0.5"/>
      <path d="M634 244 L644 241" stroke-width="0.4"/>
      <path d="M634 244 L643 254" stroke-width="0.35"/>
      <path d="M656 284 L656 240" stroke-width="0.5"/>
      <path d="M656 244 L666 241" stroke-width="0.4"/>
      <path d="M656 244 L665 254" stroke-width="0.35"/>
      <path d="M678 284 L678 240" stroke-width="0.5"/>
      <path d="M678 244 L688 241" stroke-width="0.4"/>
      <path d="M678 244 L687 254" stroke-width="0.35"/>
      <path d="M700 284 L700 234" stroke-width="0.6"/>
      <path d="M700 236 L724 246 L700 256 Z" stroke-width="0.6"/>
      <path d="M700 240 L718 246" stroke-width="0.25"/>
      <path d="M632 284 L646 284 M654 284 L668 284 M676 284 L690 284" stroke-width="0.3"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「屯兵滎陽，風齊王以誅呂氏事」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">齊兵止不前／誅呂之功在腳不在刀</text>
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
        {"k": "一　屠狗之刀", "say": "「舞陽侯樊噲者，沛人也。以屠狗為事，與高祖俱隱。」——開國元勳的出身，史公四個字寫完：屠狗。刀、案、鉤，就是他的全部家當。四十年後這個人持鐵盾撞進項羽的軍帳，那把刀換成了一面盾，力氣還是同一副力氣。"},
        {"k": "二　廄中之車", "say": "「汝陰侯夏侯嬰，沛人也。為沛廄司御。」——管馬車的。他一生沒有換過差事：高祖時太僕，孝惠時太僕，高后時太僕，文帝時還是太僕。四朝不動一個位子，這在漢初只此一人。車是他的本行，最後他趕的那一輛，是迎代王的天子法駕。"},
        {"k": "三　販繒之帛", "say": "「潁陰侯灌嬰者，睢陽販繒者也。」——賣布的。史公給他兩個字：「疾力」。賣布的人算得快，上陣也快。後來他做騎兵主將、御史大夫、車騎將軍、太尉、丞相，一路都是「疾」字挣來的。四將之中，他的官做得最大。"},
    ]
    return page("三物", "列傳三十五　樊酈滕灌列傳　屠狗之刀　廄中之車　販繒之帛", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：屠狗之刀·廄中之車·販繒之帛")


def b():
    d = [
        {"k": "一　鴻門撞營", "say": "「樊噲在營外，聞事急，乃持鐵盾入到營。營衛止噲，噲直撞入，立帳下。」——帳裡是項莊的劍，帳外是營衛的戟。他一手持盾，一路撞進去，站在項羽面前。這一撞，撞出漢家四百年。史公的判語只有五個字：「是日微樊噲。」"},
        {"k": "二　下邑收兒", "say": "「漢王急，馬罷，虜在後，常蹶兩兒欲棄之，嬰常收，竟載之。」——父親把孩子踢下車，御者一次次抱上來。車上還有追兵，馬已經跑不動。這一格裡沒有英雄，只有一雙小腳和一個不肯放手的人。"},
        {"k": "三　滎陽止兵", "say": "「嬰行至滎陽，乃與絳侯等謀，因屯兵滎陽，風齊王以誅呂氏事，齊兵止不前。」——呂祿派他去打齊王，他走到滎陽就停住。不打齊，也不打呂，只是把八萬兵擺在那裡。停住，就是一票：齊兵不敢西，周勃得以入北軍。誅呂之功，灌嬰不在刀上，在腳上。"},
    ]
    return page("三事", "列傳三十五　樊酈滕灌列傳　鴻門撞營　下邑收兒　滎陽止兵", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：鴻門撞營·下邑收兒·滎陽止兵")


FIGS = {
    "sh095-a-sanwu": a,
    "sh095-b-sanshi": b,
}
