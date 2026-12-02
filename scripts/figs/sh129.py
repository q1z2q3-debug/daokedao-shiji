# -*- coding: utf-8 -*-
"""SH129《貨殖列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　平糶之斛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M104 158 L180 158 L172 256 L112 256 Z" stroke-width="0.46"/>
      <path d="M100 152 L184 152 L186 162 L98 162 Z" stroke-width="0.3"/>
      <path d="M108 168 L114 248 M126 168 L128 250 M142 168 L142 252 M158 168 L156 250 M170 168 L164 248" stroke-width="0.12"/>
      <path d="M112 256 L172 256 M112 262 L172 262" stroke-width="0.2"/>
      <path d="M142 158 L142 138" stroke-width="0.24"/>
      <path d="M132 138 L152 138" stroke-width="0.2"/>
      <path d="M104 172 Q142 166 180 172" stroke-width="0.16"/>
      <path d="M150 132 L196 106" stroke-width="0.24"/>
      <path d="M150 128 L196 102" stroke-width="0.1"/>
      <path d="M104 148 Q142 142 180 148" stroke-width="0.1"/>
      <circle cx="118" cy="146" r="1.6" stroke-width="0.06"/>
      <circle cx="128" cy="143" r="1.6" stroke-width="0.06"/>
      <circle cx="164" cy="144" r="1.6" stroke-width="0.06"/>
      <circle cx="172" cy="147" r="1.6" stroke-width="0.06"/>
    </g>
    <text x="196" y="98" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">概</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「平糶齊物，關市不乏」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">上不過八十，下不減三十</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鴟夷之囊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <path d="M366 132 L394 132" stroke-width="0.24"/>
      <path d="M370 132 Q352 148 342 186 Q332 226 348 252 Q360 266 380 266 Q400 266 412 252 Q428 226 418 186 Q408 148 390 132" stroke-width="0.5"/>
      <path d="M362 124 L398 124" stroke-width="0.3"/>
      <path d="M368 124 L366 112 M392 124 L394 110" stroke-width="0.16"/>
      <path d="M370 126 Q374 140 372 152 M390 126 Q386 140 388 152" stroke-width="0.12"/>
      <path d="M344 196 Q340 222 350 246 M416 196 Q420 222 410 246" stroke-width="0.14"/>
      <path d="M348 200 Q380 210 412 200" stroke-width="0.1"/>
      <path d="M340 226 Q380 238 420 226" stroke-width="0.1"/>
      <path d="M350 250 Q380 260 410 250" stroke-width="0.1"/>
      <path d="M356 266 L356 274 M404 266 L404 274" stroke-width="0.08"/>
    </g>
    <text x="404" y="196" text-anchor="start" font-size="9" fill="#8C2E23" stroke="none">革囊</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「適齊為鴟夷子皮」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">皮囊盛酒，束口懸之，可以浮於江湖</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　素封之牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M556 146 L560 246 M572 146 L574 246 M584 146 L586 246 M596 146 L596 246 M608 146 L608 246 M620 146 L620 246 M632 146 L630 246 M642 146 L640 246 M652 146 L656 246" stroke-width="0.3"/>
      <path d="M556 146 L656 146 M560 246 L640 246" stroke-width="0.12"/>
      <path d="M560 176 L654 176" stroke-width="0.2"/>
      <path d="M560 214 L654 214" stroke-width="0.2"/>
      <path d="M564 160 L566 166 M576 160 L578 166 M588 160 L590 166 M600 158 L600 166 M612 158 L612 166 M624 158 L624 166 M636 160 L636 166 M648 160 L648 166" stroke-width="0.06"/>
      <path d="M564 196 L566 202 M576 196 L578 202 M588 194 L590 202 M600 194 L600 202 M612 194 L612 202 M624 194 L624 202 M636 196 L636 202 M648 196 L648 202" stroke-width="0.06"/>
      <path d="M566 232 L568 238 M578 232 L580 238 M590 230 L592 238 M602 230 L602 238 M614 230 L614 238 M626 230 L626 238" stroke-width="0.06"/>
      <path d="M554 176 Q550 172 552 166 M654 176 Q660 172 658 166" stroke-width="0.1"/>
      <path d="M604 250 L604 274" stroke-width="0.12"/>
      <path d="M594 272 L614 272 L614 282 L594 282 Z" stroke-width="0.18"/>
      <path d="M598 277 L610 277" stroke-width="0.06"/>
    </g>
    <text x="604" y="132" text-anchor="middle" font-size="9" fill="#8C2E23" stroke="none">券</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「命曰素封」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">無爵邑之入，而坐收千戶之實</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　倉廩</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M88 268 L88 190 L196 190 L196 268" stroke-width="0.46"/>
      <path d="M80 190 L142 146 L204 190" stroke-width="0.5"/>
      <path d="M88 190 L142 154 L196 190" stroke-width="0.14"/>
      <path d="M100 182 L104 176 M116 170 L120 164 M142 156 L142 150 M164 168 L168 162 M180 180 L184 174" stroke-width="0.08"/>
      <path d="M126 268 L126 212 L158 212 L158 268" stroke-width="0.3"/>
      <path d="M126 212 L142 204 L158 212" stroke-width="0.16"/>
      <path d="M130 268 L130 216 L154 216 L154 268" stroke-width="0.08"/>
      <path d="M96 222 L118 222 M96 238 L118 238 M96 254 L118 254" stroke-width="0.08"/>
      <path d="M166 222 L190 222 M166 238 L190 238 M166 254 L190 254" stroke-width="0.08"/>
      <path d="M88 268 L196 268 M88 274 L196 274" stroke-width="0.16"/>
      <path d="M196 268 L216 268 L216 278 L196 278 Z" stroke-width="0.14"/>
      <path d="M196 256 L210 256 L210 266 L196 266 Z" stroke-width="0.1"/>
      <path d="M84 272 Q76 264 82 256" stroke-width="0.12"/>
      <circle cx="86" cy="266" r="1.5" stroke-width="0.06"/>
      <circle cx="94" cy="268" r="1.5" stroke-width="0.06"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「倉廩實而知禮節」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">任氏窖倉粟，米石至萬而金玉盡歸</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　旱舟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <path d="M288 282 L436 282" stroke-width="0.06"/>
      <path d="M288 280 L298 272 L308 280 L318 270 L330 280 L342 272 L354 280 L366 270 L378 280 L390 272 L402 280 L414 270 L426 280 L438 274" stroke-width="0.14"/>
      <path d="M304 244 Q340 232 380 234 Q414 236 430 246 Q426 268 384 272 Q336 276 306 264 Z" stroke-width="0.5"/>
      <path d="M310 250 Q346 240 380 242 Q408 244 422 250" stroke-width="0.14"/>
      <path d="M318 260 L322 268 M344 258 L346 270 M370 258 L370 270 M396 258 L394 268" stroke-width="0.08"/>
    <text x="372" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「旱則資舟，水則資車」</text>
    <text x="372" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">田已坼，舟已備：物之理也</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　糞土與珠玉</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <ellipse cx="562" cy="256" rx="48" ry="10" style="stroke-width:0.3"/>
      <path d="M514 256 Q562 242 610 256" stroke-width="0.12"/>
      <circle cx="542" cy="248" r="7" stroke-width="0.24"/>
      <circle cx="542" cy="248" r="2.6" stroke-width="0.1"/>
      <circle cx="568" cy="242" r="4.6" stroke-width="0.2"/>
      <circle cx="568" cy="242" r="1.7" stroke-width="0.08"/>
      <circle cx="588" cy="250" r="5.2" stroke-width="0.2"/>
      <circle cx="588" cy="250" r="1.8" stroke-width="0.08"/>
      <path d="M622 240 L662 240 L674 274 L630 274 Z" stroke-width="0.4"/>
      <path d="M622 240 L630 274" stroke-width="0.12"/>
      <path d="M636 252 Q639 247 643 252 Q645 259 639 260 Q633 259 636 252 Z" stroke-width="0.16"/>
      <path d="M650 250 Q654 245 658 250 Q660 257 654 258 Q648 257 650 250 Z" stroke-width="0.14"/>
      <path d="M652 266 Q655 262 659 266 Q661 272 655 273 Q649 272 652 266 Z" stroke-width="0.14"/>
      <path d="M610 236 L630 232" stroke-width="0.26"/>
      <path d="M630 232 L622 228 M630 232 L623 237" stroke-width="0.2"/>
      <text x="620" y="226" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">貴出</text>
      <path d="M636 264 L612 268" stroke-width="0.26"/>
      <path d="M612 268 L620 264 M612 268 L621 273" stroke-width="0.2"/>
    <text x="562" y="234" text-anchor="middle" font-size="9" fill="#8C2E23" stroke="none">珠玉</text>
    <text x="682" y="270" text-anchor="start" font-size="9" fill="#8C2E23" stroke="none">糞土</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「貴出如糞土，賤取如珠玉」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">貴極則賤，賤極則貴</text>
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
    d=[
      {"k":"一　平糶之斛","say":"「上不過八十，下不減三十，則農末俱利，平糶齊物。」——斛是量器，概是刮平斗面的一根木條。八十與三十之間，是一段價格的區間：太低傷農，太高傷商。量器平了，價才平；價平了，關市才不乏。"},
      {"k":"二　鴟夷之囊","say":"「乃乘扁舟浮於江湖，變名易姓，適齊為鴟夷子皮。」——鴟夷是革囊，盛酒可以浮水，人死了也可以裹屍（伍子胥即賜鴟夷而浮之江）。范蠡取此為名，是把「可浮、可棄、可藏」三樣都收進一個囊裏。"},
      {"k":"三　素封之牘","say":"「今有無秩祿之奉，爵邑之入，而樂與之比者，命曰素封。」——牘是券書：無爵而食千戶之實，只憑一本賬。故史公末句問「豈所謂素封者邪？非也？」——這本賬能不能算封，他留給人答。"},
    ]
    return page("三物","列傳六十九　貨殖列傳　斛　囊　牘",A_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwa"'),
                height=620,tip="三格：平糶之斛·鴟夷之囊·素封之牘")

def b():
    d=[
      {"k":"一　倉廩","say":"「倉廩實而知禮節，衣食足而知榮辱。」——囷倉是圓的，上有錐頂，下有門戶。任氏在秦亡時不搶金玉而窖倉粟，三個月後米石至萬，豪傑的金玉全歸了他。這一句古話，被他用一窖糧食兑現了。"},
      {"k":"二　旱舟","say":"「旱則資舟，水則資車，物之理也。」——田已龜裂，舟卻備在岸上。旱久了必有大水，船在旱天最便宜：這就是「賤取如珠玉」的具體動作。"},
      {"k":"三　糞土與珠玉","say":"「貴出如糞土，賤取如珠玉。」——貴到極處，要像扔垃圾一樣賣掉；賤到極處，要像買珠玉一樣買進。圖上簸箕裏是糞土，几上是珠玉，中間一支箭：同一件東西，價到極處，名就反過來。"},
    ]
    return page("三事","列傳六十九　貨殖列傳　倉廩　旱舟　糞土珠玉",B_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwb"'),
                height=620,tip="三格：倉廩·旱舟·糞土與珠玉")

FIGS={"sh129-a-sanwu":a,"sh129-b-sanshi":b}
