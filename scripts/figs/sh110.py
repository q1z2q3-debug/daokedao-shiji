# -*- coding: utf-8 -*-
"""SH110《匈奴列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鳴鏑</text>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鳴鏑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M72 262 L166 200" stroke-width="0.5"/>
      <path d="M166 200 L152 199 M166 200 L159 211" stroke-width="0.32"/>
      <path d="M152 199 L159 211" stroke-width="0.18"/>
      <path d="M126 230 A6 6 0 1 0 138 230 A6 6 0 1 0 126 230" stroke-width="0.3"/>
      <path d="M138 236 L146 240" stroke-width="0.18"/>
      <path d="M78 258 L66 250 M74 252 L62 244 M80 246 L70 238" stroke-width="0.22"/>
    </g>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「鳴鏑所射而不悉射者，斬之」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">箭鏃後綴哨腔，飛則作響；一響則萬箭齊發</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　穹廬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M316 282 L368 200 L420 282" stroke-width="0.45"/>
      <path d="M368 200 L368 176" stroke-width="0.25"/>
      <path d="M368 176 L388 182" stroke-width="0.22"/>
      <path d="M340 282 L352 246 L396 246 L408 282" stroke-width="0.3"/>
      <path d="M352 246 L352 282 M396 246 L396 282" stroke-width="0.18"/>
      <path d="M340 254 L408 254 M356 228 L398 228" stroke-width="0.18"/>
      <path d="M326 268 L344 268 M418 268 L436 268" stroke-width="0.15"/>
      <path d="M436 282 L446 262 L456 282" stroke-width="0.22"/>
    </g>
    <text x="371" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「父子乃同穹廬而臥」</text>
    <text x="371" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一國之政，猶一身也</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　尺二寸牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M566 268 L662 268 L662 194 L566 194 Z" stroke-width="0.35"/>
      <path d="M572 262 L656 262 M572 254 L656 254 M572 246 L640 246 M572 238 L656 238 M572 230 L640 230" stroke-width="0.15"/>
      <path d="M566 210 L662 210" stroke-width="0.2"/>
      <path d="M604 194 L604 178 L624 178 L624 194" stroke-width="0.25"/>
      <path d="M606 188 L622 188" stroke-width="0.15"/>
      <path d="M544 278 L560 278 L560 268 L544 268 Z" stroke-width="0.22"/>
      <path d="M670 250 Q690 242 698 254 Q700 266 682 268" stroke-width="0.2"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「以尺二寸牘，倨傲其辭」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">外交的勝負，有時就在一寸</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　白登之圍</text>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　白登之圍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M74 236 Q74 196 112 190 Q150 184 160 220" stroke-width="0.3"/>
      <path d="M160 244 Q166 262 148 268 Q110 278 92 258 Q82 248 74 236" stroke-width="0.3"/>
      <path d="M104 240 L116 226 L128 240" stroke-width="0.25"/>
      <path d="M110 240 L116 233 L122 240" stroke-width="0.15"/>
      <path d="M124 268 L132 256 L140 268" stroke-width="0.2"/>
      <path d="M64 200 L82 206 M62 214 L80 218" stroke-width="0.22"/>
      <path d="M170 226 L188 230 M170 236 L188 240" stroke-width="0.22"/>
      <path d="M136 180 L138 168 M148 182 L152 170" stroke-width="0.2"/>
      <path d="M94 276 L100 268 M108 278 L112 270" stroke-width="0.18"/>
    </g>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「圍高帝於白登，七日」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">乃解圍之一角</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　幕南無王庭</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M300 284 L318 240 L336 284" stroke-width="0.28"/>
      <path d="M330 284 L352 224 L374 284" stroke-width="0.35"/>
      <path d="M352 224 L362 250 M352 224 L342 250" stroke-width="0.18"/>
      <path d="M370 284 L390 244 L410 284" stroke-width="0.28"/>
      <path d="M410 284 L428 252 L446 284" stroke-width="0.25"/>
      <path d="M416 282 L430 242 L444 282" stroke-width="0.3"/>
      <path d="M430 242 L430 226" stroke-width="0.2"/>
      <path d="M430 226 L444 231" stroke-width="0.16"/>
      <path d="M300 272 Q330 268 360 274" stroke-width="0.18" stroke-dasharray="3 3"/>
      <path d="M440 276 L456 270 M436 268 L452 262" stroke-width="0.16"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「匈奴遠遁，而幕南無王庭」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">帳還在，人已遠</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　狼居胥封禪</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M540 284 L586 216 L620 258 L646 230 L700 284" stroke-width="0.35"/>
      <path d="M586 216 L578 236 L596 240" stroke-width="0.18"/>
      <path d="M610 284 L618 262 L634 262 L642 284 Z" stroke-width="0.32"/>
      <path d="M614 274 L638 274" stroke-width="0.15"/>
      <path d="M600 268 L598 250 L654 250 L652 268" stroke-width="0.2"/>
      <path d="M604 258 L648 258 M604 264 L648 264" stroke-width="0.15"/>
      <path d="M660 284 L660 240" stroke-width="0.22"/>
      <path d="M660 240 L682 246 L682 258 M660 240 L640 246" stroke-width="0.2"/>
      <path d="M672 284 L672 262 L684 262 L684 284" stroke-width="0.18"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「封於狼居胥山，禪姑衍」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">十二個字，漢家武功的頂點</text>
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
        {"k": "一　鳴鏑", "say": "「冒頓乃作為鳴鏑，習勒其騎射，令曰：『鳴鏑所射而不悉射者，斬之。』」——箭頭後有一枚小小的哨腔，飛起來會響，所以叫鳴鏑。它要緊的不是殺傷，是指揮：響聲一處，所有人的箭都往那一處去。此後他先射善馬、再射愛妻，斬盡不敢射的人，最後一箭射向父親。一支響箭，把一支軍隊變成一個人的延長。"},
        {"k": "二　穹廬", "say": "「匈奴父子乃同穹廬而臥……無冠帶之飾，闕庭之禮。」——漢使拿這一句質問中行說，中行說答：「匈奴之俗，人食畜肉，飲其汁，衣其皮；畜食草飲水，隨時轉移……君臣簡易，一國之政猶一身也。」——同一頂帳篷，漢使看見的是「無禮」，他看見的是「一國之政猶一身」。"},
        {"k": "三　尺二寸牘", "say": "「漢遺單于書，牘以尺一寸……中行說令單于遺漢書以尺二寸牘，及印封皆令廣大長，倨傲其辭曰『天地所生日月所置匈奴大單于敬問漢皇帝無恙』。」——一尺一寸對一尺二寸，長一寸，印封也要更大。外交的勝負，有時就在這一寸上。這是一場没有兵的戰爭，打的是一塊木板。"},
    ]
    return page("三物", "列傳五十　匈奴列傳　鳴鏑　穹廬　尺二寸牘", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：鳴鏑·穹廬·尺二寸牘")


def b():
    d = [
        {"k": "一　白登之圍", "say": "「冒頓縱精兵四十萬騎圍高帝於白登，七日，漢兵中外不得相救餉……其西方盡白馬，東方盡青駹馬，北方盡烏驪馬，南方盡騂馬。」——一圈圍，只留一個缺口，「乃解圍之一角」；高帝令士「皆持滿傅矢外鄉」，從那個角一步一步走出去。圍的解，靠的是一句「兩主不相困」和一份厚賂。"},
        {"k": "二　幕南無王庭", "say": "「是後匈奴遠遁，而幕南無王庭。」——山還在，帳篷只剩一頂虚線的；地上有車轍，往北去了。十個字，是一個時代的結束。此後漢的辦法不是追，而是「度河自朔方以西至令居，往往通渠置田」——用渠道與田埂，一寸一寸把邊往前挪。"},
        {"k": "三　狼居胥封禪", "say": "「驃騎封於狼居胥山，禪姑衍，臨翰海而還。」——山頂築壇，壇上置玉牒，祭天曰封、祭地曰禪。十二個字，是漢家武功的頂點；此後兩千年，凡說北伐，都要提這座山。而同一篇裏，太史公的結論只有四個字：擇任將相。"},
    ]
    return page("三事", "列傳五十　匈奴列傳　白登之圍　幕南無王庭　狼居胥封禪", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：白登之圍·幕南無王庭·狼居胥封禪")


FIGS = {
    "sh110-a-sanwu": a,
    "sh110-b-sanshi": b,
}
