# -*- coding: utf-8 -*-
"""SH100《季布欒布列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　衣褐之衣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M96 146 L188 146" stroke-width="0.7"/>
      <path d="M96 146 L96 138 M188 146 L188 138" stroke-width="0.35"/>
      <path d="M116 154 L142 170 L168 154 L180 262 L104 262 Z" stroke-width="1.0"/>
      <path d="M116 154 Q106 190 98 216 L110 222 Q120 190 126 168" stroke-width="0.55"/>
      <path d="M168 154 Q178 190 186 216 L174 222 Q164 190 158 168" stroke-width="0.55"/>
      <path d="M130 164 L142 170 L154 164" stroke-width="0.35"/>
      <path d="M142 170 L142 258" stroke-width="0.25"/>
      <path d="M116 196 L132 212 M132 196 L116 212 M150 196 L166 212 M166 196 L150 212" stroke-width="0.2"/>
      <path d="M104 256 L180 256" stroke-width="0.15"/>
      <path d="M188 146 Q196 162 198 172" stroke-width="0.35"/>
      <circle cx="198" cy="181" r="9.5" stroke-width="0.6"/>
      <circle cx="198" cy="181" r="7.5" stroke-width="0.35"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃髡鉗季布，衣褐衣」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">名將此刻的價錢是一個家僮的價錢</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　廣柳之車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 284 L474 284" stroke-width="0.7"/>
      <circle cx="322" cy="270" r="19" stroke-width="0.7"/>
      <path d="M322 251 L322 289 M303 270 L341 270 M308 256 L336 284 M336 256 L308 284" stroke-width="0.3"/>
      <circle cx="386" cy="270" r="19" stroke-width="0.7"/>
      <path d="M386 251 L386 289 M367 270 L405 270 M372 256 L400 284 M400 256 L372 284" stroke-width="0.3"/>
      <path d="M300 214 L408 214 L408 266 L300 266 Z" stroke-width="0.85"/>
      <path d="M300 232 L408 232 M300 248 L408 248" stroke-width="0.2"/>
      <path d="M300 214 Q354 182 408 214" stroke-width="0.7"/>
      <path d="M310 206 L312 214 M330 196 L332 210 M354 191 L354 206 M378 196 L377 210 M398 206 L396 214" stroke-width="0.25"/>
      <path d="M408 243 L466 239 L466 247 L408 251 Z" stroke-width="0.6"/>
      <path d="M462 236 L468 236 M462 250 L468 250" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「置廣柳車中，并與其家僮數十人」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一車篷柳，藏一個名將</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　湯鑊之器</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M518 288 L714 288" stroke-width="0.7"/>
      <path d="M566 208 L566 248 Q566 264 618 264 Q670 264 670 248 L670 208" stroke-width="0.85"/>
      <path d="M560 208 L676 208" stroke-width="0.55"/>
      <path d="M566 200 Q558 204 560 210" stroke-width="0.5"/>
      <path d="M676 200 Q684 204 682 210" stroke-width="0.5"/>
      <path d="M582 214 L580 232" stroke-width="0.2"/>
      <path d="M654 214 L656 232" stroke-width="0.2"/>
      <path d="M586 264 L582 286 M618 264 L618 286 M650 264 L654 286" stroke-width="0.6"/>
      <path d="M566 288 Q574 278 582 288 Q590 298 598 288 Q606 278 614 288 Q622 298 630 288 Q638 278 646 288 Q654 298 662 288 Q670 278 678 288" stroke-width="0.4"/>
      <path d="M596 282 Q592 272 598 264" stroke-width="0.2"/>
      <path d="M620 282 Q616 272 622 264" stroke-width="0.2"/>
      <path d="M644 282 Q640 272 646 264" stroke-width="0.2"/>
      <path d="M604 196 Q598 182 604 168" stroke-width="0.35"/>
      <path d="M618 192 Q612 178 618 162" stroke-width="0.35"/>
      <path d="M632 196 Q626 182 632 168" stroke-width="0.35"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「趣亨之」「請就亨」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一鼎之水，量一句話的重量</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　一諾之重</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 284 L228 284" stroke-width="0.7"/>
      <path d="M142 284 L142 208" stroke-width="0.7"/>
      <path d="M120 284 L164 284" stroke-width="0.5"/>
      <path d="M96 216 L188 196" stroke-width="0.9"/>
      <circle cx="142" cy="206" r="3.2" stroke-width="0.45"/>
      <path d="M96 216 L96 222 M188 196 L188 202" stroke-width="0.35"/>
      <path d="M96 222 Q88 226 96 232" stroke-width="0.3"/>
      <path d="M78 232 Q96 248 114 232" stroke-width="0.5"/>
      <path d="M90 232 L88 218 L98 218 L100 232" stroke-width="0.55"/>
      <path d="M188 202 Q196 206 188 212" stroke-width="0.3"/>
      <path d="M170 212 Q188 226 206 212" stroke-width="0.5"/>
      <path d="M176 212 L176 204 L182 204 L182 212" stroke-width="0.5"/>
      <path d="M188 212 L188 224" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「得黃金百，不如得季布一諾」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一諾壓過了百金</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　梟頭之哭</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 288 L474 288" stroke-width="0.7"/>
      <path d="M286 288 L286 214 L340 214 L340 288" stroke-width="0.8"/>
      <path d="M288 206 L296 206 L296 214 M302 206 L310 206 L310 214 M316 206 L324 206 L324 214 M330 206 L338 206 L338 214" stroke-width="0.45"/>
      <path d="M304 288 L304 254 L322 254 L322 288" stroke-width="0.4"/>
      <path d="M286 260 L340 260" stroke-width="0.2"/>
      <path d="M368 288 L368 198" stroke-width="0.65"/>
      <path d="M346 198 L390 198" stroke-width="0.45"/>
      <path d="M390 198 L390 208" stroke-width="0.35"/>
      <circle cx="390" cy="216" r="6" stroke-width="0.55"/>
      <path d="M385 220 Q383 230 387 236 M395 220 Q397 230 393 236" stroke-width="0.25"/>
      <circle cx="432" cy="202" r="5.5" stroke-width="0.6"/>
      <path d="M430 208 L424 236" stroke-width="0.55"/>
      <path d="M414 236 L426 236" stroke-width="0.4"/>
      <path d="M414 236 L422 260" stroke-width="0.45"/>
      <path d="M420 260 L428 260" stroke-width="0.35"/>
      <path d="M426 218 L412 226" stroke-width="0.4"/>
      <path d="M410 222 L406 228" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「奏事彭越頭下，祠而哭之」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">詔書說誰收誰捕，他照樣去了</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　兩賢相戹</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M510 288 L716 288" stroke-width="0.7"/>
      <circle cx="592" cy="196" r="5.5" stroke-width="0.6"/>
      <path d="M592 202 L592 236" stroke-width="0.55"/>
      <path d="M586 234 L598 234" stroke-width="0.4"/>
      <path d="M588 236 L586 262 M596 236 L598 262" stroke-width="0.45"/>
      <path d="M580 262 L588 262 M596 262 L604 262" stroke-width="0.35"/>
      <path d="M592 214 L602 208" stroke-width="0.4"/>
      <path d="M592 214 L582 230" stroke-width="0.4"/>
      <circle cx="648" cy="196" r="5.5" stroke-width="0.6"/>
      <path d="M648 202 L648 236" stroke-width="0.55"/>
      <path d="M642 234 L654 234" stroke-width="0.4"/>
      <path d="M644 236 L642 262 M652 236 L654 262" stroke-width="0.45"/>
      <path d="M636 262 L644 262 M652 262 L660 262" stroke-width="0.35"/>
      <path d="M648 214 L638 208" stroke-width="0.4"/>
      <path d="M648 214 L658 230" stroke-width="0.4"/>
      <path d="M606 274 L628 268" stroke-width="0.45"/>
      <path d="M628 268 L634 264" stroke-width="0.35"/>
      <path d="M604 276 L610 280" stroke-width="0.25"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「兩賢豈相戹哉！」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">刀已落地，一句話換一條命</text>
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
        {"k": "一　衣褐之衣", "say": "「乃髡鉗季布，衣褐衣，置廣柳車中。」——髡是剃頭髮，鉗是鐵圈套頸，褐是粗布。楚國的名將，此刻的價錢是一個家僮的價錢。而這一切都是他自己點頭的：先「許之」，才有這一身。太史公後文一句「何其下也」不替他遮；但下一句就翻了——「彼必自負其材，故受辱而不羞」。"},
        {"k": "二　廣柳之車", "say": "「置廣柳車中，并與其家僮數十人，之魯朱家所賣之。」——廣柳車是大牛車，車篷以柳為之。一車篷柳底下坐著一個楚國名將，跟幾十個家僮混在一處，一路拉到魯地賣掉。藏人藏到這一步，靠的不是計謀，是肯把自己當成貨物。"},
        {"k": "三　湯鑊之器", "say": "「趣亨之」——快煮了他；「請就亨」——我自己走過去。同一口鼎，兩個方向：皇帝要用它滅一個人的口，欒布要用它稱一句話的重量。他先說「反形未見」，再說「功臣人人自危」，最後才說「臣生不如死」——三句排好，命才押上去。"},
    ]
    return page("三物", "列傳四十　季布欒布列傳　衣褐之衣　廣柳之車　湯鑊之器", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：衣褐之衣·廣柳之車·湯鑊之器")


def b():
    d = [
        {"k": "一　一諾之重", "say": "「楚人諺曰：得黃金百，不如得季布一諾。」——天平的一端是百金，一端只是一句答應過的話；秤桿是向話那邊沉下去的。這句諺語出自一個季布最瞧不上的辯士之口，卻替他把名傳遍梁楚。諾之所以重於金，是因為諾到極處押上的是命：他許周氏一個諾，就讓人剃了頭、套上鉗、裝進貨車賣掉。"},
        {"k": "二　梟頭之哭", "say": "「已而梟彭越頭於雒陽下，詔曰：有敢收視者，輒捕之。布從齊還，奏事彭越頭下，祠而哭之。」——城頭懸著恩人的頭，詔書寫著誰收誰捕。他回來，先奏事，再祭，再哭，一步沒有少。史公不寫他想什麼，只寫他做什麼——這是最高的寫法。"},
        {"k": "三　兩賢相戹", "say": "「短兵接，高祖急，顧丁公曰：兩賢豈相戹哉！」——刀已經碰到身上，地上這柄短兵落了，一句「兩個賢人何必互相為難」，換回一條命。丁公引兵而還，他放走的是一個皇帝，也是一句承諾。數年後他來見這位皇帝，被拉在軍中示眾，罪名是「為項王臣不忠」。那句話，不算數了。"},
    ]
    return page("三事", "列傳四十　季布欒布列傳　一諾之重　梟頭之哭　兩賢相戹", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：一諾之重·梟頭之哭·兩賢相戹")


FIGS = {
    "sh100-a-sanwu": a,
    "sh100-b-sanshi": b,
}
