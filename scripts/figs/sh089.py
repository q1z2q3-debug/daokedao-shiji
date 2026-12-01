# -*- coding: utf-8 -*-
"""SH089《张耳陈馀列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　印綬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M78 232 L128 232 L128 274 L78 274 Z" stroke-width="0.9"/>
      <path d="M78 244 L78 274 M91 244 L91 274 M104 244 L104 274 M117 244 L117 274" stroke-width="0.5"/>
      <path d="M78 244 L128 244" stroke-width="0.5"/>
      <path d="M94 232 L94 214 M112 232 L112 214" stroke-width="0.8"/>
      <path d="M92 214 Q103 202 114 214" stroke-width="0.7"/>
      <path d="M103 214 L118 190 Q130 176 146 186" stroke-width="0.8"/>
      <path d="M110 212 L126 192 Q138 180 152 192" stroke-width="0.4"/>
      <path d="M146 186 Q158 196 156 214" stroke-width="0.6"/>
      <path d="M152 192 Q164 200 162 216" stroke-width="0.3"/>
      <circle cx="158" cy="222" r="5" stroke-width="0.7"/>
      <path d="M155 227 L152 254 M161 227 L164 254" stroke-width="0.5"/>
      <path d="M150 240 L166 240" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃脫解印綬，推予張耳」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">急取之</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　馬箠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M318 262 L362 268 L360 276 L316 270 Z" stroke-width="0.9"/>
      <path d="M326 264 L330 274 M338 265 L342 275 M350 266 L354 276" stroke-width="0.3"/>
      <path d="M362 268 Q392 248 420 240 Q446 232 474 230" stroke-width="0.9"/>
      <path d="M360 276 Q392 258 420 250 Q446 243 474 236" stroke-width="0.9"/>
      <path d="M474 230 Q484 236 476 240" stroke-width="0.5"/>
      <path d="M326 258 L276 250" stroke-width="0.3"/>
      <path d="M376 256 L382 268 M394 250 L400 262 M412 244 L418 256" stroke-width="0.2"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「杖馬箠下趙數十城」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">此亦各欲南面而王</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鉗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <ellipse cx="604" cy="220" rx="30" ry="16" stroke-width="1.1"/>
      <ellipse cx="604" cy="220" rx="20" ry="8" stroke-width="0.4"/>
      <path d="M594 232 L614 232 L614 248 L594 248 Z" stroke-width="0.85"/>
      <path d="M598 232 Q604 222 610 232" stroke-width="0.5"/>
      <path d="M564 220 L548 214 M644 220 L660 214" stroke-width="0.4"/>
      <path d="M604 248 L604 260" stroke-width="0.5"/>
      <ellipse cx="604" cy="268" rx="5" ry="7" stroke-width="0.7"/>
      <ellipse cx="604" cy="281" rx="5" ry="7" stroke-width="0.7"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「皆自髡鉗，為王家奴」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">誰白王不反者</text>
  </g>
</svg>
</div>
<div id="note" style="max-width:820px;margin:10px auto 0;font-size:13px;line-height:1.9;color:#3B3630"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　桑下之數</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M80 286 L80 214" stroke-width="1.1"/>
      <path d="M80 236 L58 216 M80 228 L102 206 M80 220 L64 198" stroke-width="0.7"/>
      <path d="M56 214 Q62 202 74 200 Q80 210 74 218 Q64 222 56 214" stroke-width="0.4"/>
      <path d="M98 204 Q106 192 118 190 Q120 202 110 208 Q102 212 98 204" stroke-width="0.4"/>
      <path d="M62 196 Q68 184 80 182 Q82 194 72 200" stroke-width="0.4"/>
      <path d="M88 218 Q96 208 106 210 Q104 220 94 222" stroke-width="0.35"/>
      <path d="M74 244 Q82 236 92 238" stroke-width="0.3"/>
      <circle cx="128" cy="196" r="7" stroke-width="0.9"/>
      <path d="M120 190 L136 190 L134 182 L122 182 Z" stroke-width="0.6"/>
      <path d="M128 203 L128 244" stroke-width="0.8"/>
      <path d="M128 214 L146 226 M128 218 L114 228" stroke-width="0.5"/>
      <path d="M128 244 L118 284 M128 244 L138 284" stroke-width="0.7"/>
      <path d="M168 208 L168 244" stroke-width="0.8"/>
      <circle cx="168" cy="200" r="6.5" stroke-width="0.8"/>
      <path d="M168 244 L160 284 M168 244 L176 284" stroke-width="0.6"/>
      <path d="M168 214 L184 220" stroke-width="0.4"/>
      <path d="M196 286 L206 250" stroke-width="0.5"/>
      <path d="M202 258 L212 256" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「今見小辱而欲死一吏乎」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">引陳餘之桑下而數之</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鉅鹿之圍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M288 238 L396 238 L396 286 L288 286 Z" stroke-width="0.95"/>
      <path d="M288 250 L396 250" stroke-width="0.25"/>
      <path d="M292 238 L292 226 L302 226 L302 238 M312 238 L312 226 L322 226 L322 238 M332 238 L332 226 L342 226 L342 238 M352 238 L352 226 L362 226 L362 238 M372 238 L372 226 L382 226 L382 238 M388 238 L388 226 L394 226" stroke-width="0.6"/>
      <path d="M330 286 L330 262 Q342 252 354 262 L354 286" stroke-width="0.8"/>
      <path d="M340 274 L340 286" stroke-width="0.3"/>
      <path d="M404 286 L404 254 M436 286 L436 254" stroke-width="0.55"/>
      <path d="M404 254 L436 254" stroke-width="0.4"/>
      <path d="M407 264 L433 264 M407 274 L433 274" stroke-width="0.25"/>
      <path d="M410 254 L410 228 L420 234 L420 254" stroke-width="0.5"/>
      <path d="M444 252 L444 286" stroke-width="0.5"/>
      <path d="M444 254 L460 246 L460 258 Z" stroke-width="0.4"/>
      <path d="M398 286 Q416 278 434 286 Q452 294 470 286" stroke-width="0.45"/>
      <path d="M398 276 Q416 268 434 276 Q452 284 470 276" stroke-width="0.25"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「城中食盡兵少」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以肉委餓虎</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　箯輿對獄</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M540 272 L656 272 M540 282 L656 282" stroke-width="0.6"/>
      <path d="M550 272 L546 288 M646 272 L650 288" stroke-width="0.5"/>
      <path d="M556 264 L644 264 L644 272 L556 272 Z" stroke-width="0.8"/>
      <path d="M566 264 L566 272 M578 264 L578 272 M590 264 L590 272 M602 264 L602 272 M614 264 L614 272 M626 264 L626 272" stroke-width="0.3"/>
      <circle cx="562" cy="256" r="6" stroke-width="0.8"/>
      <path d="M568 259 L624 264" stroke-width="0.7"/>
      <path d="M624 264 L640 258" stroke-width="0.4"/>
      <path d="M596 252 L620 258" stroke-width="0.4"/>
      <path d="M578 252 L578 264" stroke-width="0.3"/>
      <path d="M662 202 L662 286" stroke-width="0.85"/>
      <path d="M656 198 L668 198 L666 190 L658 190 Z" stroke-width="0.5"/>
      <path d="M662 216 L646 216 M662 222 L678 218" stroke-width="0.45"/>
      <path d="M662 214 Q676 204 686 214 Q678 228 664 224" stroke-width="0.4"/>
      <path d="M662 240 L648 286 M662 240 L676 286" stroke-width="0.6"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「身無可擊者，終不復言」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">豈以王易吾親哉</text>
  </g>
</svg>
</div>
<div id="note" style="max-width:820px;margin:10px auto 0;font-size:13px;line-height:1.9;color:#3B3630"></div>
"""

JS = r"""
const svg=document.getElementById("ID"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

def a():
    d = [
        {"k": "一　印綬", "say": "「乃脫解印綬，推予張耳。張耳亦愕不受。陳餘起如廁。客有說張耳曰：臣聞『天與不取，反受其咎』……急取之！」——陳餘一怒解印，去的是廁所；張耳一聽門客，印便掛上了。交之斷，斷在兩個動作之間。"},
        {"k": "二　馬箠", "say": "「夫武臣、張耳、陳餘杖馬箠下趙數十城，此亦各欲南面而王，豈欲為卿相終己邪？」——拄一根馬鞭下了幾十座城。這話不是賢人說的，是軍中炊養的廝役說的。"},
        {"k": "三　鉗", "say": "「貫高與客孟舒等十餘人，皆自髡鉗，為王家奴，從來。」——剃髮戴鉗，扮成家奴，只為跟著一個不能救的王。十幾個人的義，都在這一只鐵圈上。"},
    ]
    return page("三物", "列傳二十九　張耳陳餘列傳　印綬　馬箠　鉗", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：印綬·馬箠·鉗")


def b():
    d = [
        {"k": "一　桑下之數", "say": "「里吏嘗有過笞陳餘，陳餘欲起，張耳躡之，使受笞。吏去，張耳乃引陳餘之桑下而數之曰：始吾與公言何如？今見小辱而欲死一吏乎？」——一腳按住，一頓責備，是張耳一生的方法論；而日後鉅鹿按兵，用的正是這一套。"},
        {"k": "二　鉅鹿之圍", "say": "「鉅鹿城中食盡兵少，張耳數使人召前陳餘，陳餘自度兵少，不敵秦，不敢前。」「今必俱死，如以肉委餓虎，何益？」——城在裡面，兵在外面；一句「以肉委餓虎」，把五千人送了出去。"},
        {"k": "三　箯輿對獄", "say": "「吏治榜笞數千，刺剟，身無可擊者，終不復言。」「豈以王易吾親哉！」——被打到沒有一塊好肉，仍不肯用一句誣告去換三族的命。全篇之厚，盡在這一副竹輿上。"},
    ]
    return page("三事", "列傳二十九　張耳陳餘列傳　桑下之數　鉅鹿之圍　箯輿對獄", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：桑下之數·鉅鹿之圍·箯輿對獄")


FIGS = {
    "sh089-a-sanwu": a,
    "sh089-b-sanshi": b,
}
