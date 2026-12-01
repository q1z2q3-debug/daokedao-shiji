# -*- coding: utf-8 -*-
"""SH083《鲁仲连邹阳列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　矢與書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M58 214 L196 250"/>
      <path d="M196 250 L184 244 L188 258 Z"/>
      <path d="M58 214 L48 208 M58 214 L50 220 M58 214 L62 204 M58 214 L66 210" stroke-width="0.6"/>
      <path d="M204 254 L218 258 M204 254 L212 246" stroke-width="0.5"/>
      <path d="M96 222 L128 230 L120 262 L88 254 Z"/>
      <path d="M100 228 L124 234 M98 236 L122 242 M96 244 L120 250" stroke-width="0.3"/>
      <path d="M92 232 Q108 238 116 258" stroke-width="0.5"/>
      <path d="M84 250 L96 254 M92 258 L104 262" stroke-width="0.4"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「為書，約之矢以射城中」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">無門而入，則以矢為郵</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　千金</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M310 264 Q380 280 450 264" stroke-width="0.8"/>
      <path d="M310 264 L310 274 Q380 292 450 274 L450 264" stroke-width="0.6"/>
      <path d="M330 252 Q380 264 430 252" stroke-width="0.4"/>
      <path d="M330 252 Q330 236 348 232 Q380 226 412 232 Q430 236 430 252" stroke-width="1"/>
      <path d="M330 240 Q380 250 430 240" stroke-width="0.4"/>
      <path d="M348 232 Q380 226 412 232" stroke-width="0.4"/>
      <path d="M356 220 Q380 214 404 220 Q404 210 380 206 Q356 210 356 220 Z" stroke-width="0.8"/>
      <path d="M368 210 L380 220 M392 210 L380 220" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「以千金為魯連壽」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「即有所取，是商賈之事」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　東海</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M512 232 Q556 222 600 232 Q632 240 660 232 Q680 228 696 234" stroke-width="0.8"/>
      <path d="M512 252 Q548 244 584 252 Q620 260 656 252 Q676 246 696 252" stroke-width="0.5"/>
      <path d="M520 272 Q556 266 592 272 Q628 278 664 272 Q680 268 696 274" stroke-width="0.4"/>
      <path d="M556 288 Q560 276 570 272" stroke-width="0.3"/>
      <path d="M620 288 Q624 278 632 274" stroke-width="0.3"/>
      <path d="M540 210 Q548 200 560 206" stroke-width="0.4"/>
      <path d="M584 202 Q592 194 602 200" stroke-width="0.4"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「連有蹈東海而死耳」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">布衣最後的資本</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　帝秦之議</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M56 288 L56 268 L88 268 L88 288"/>
      <path d="M88 288 L88 250 L120 250 L120 288"/>
      <path d="M120 288 L120 232 L154 232 L154 288"/>
      <path d="M154 232 L216 232 L216 240 L154 240"/>
      <path d="M154 240 L154 288" stroke-width="0.5"/>
      <path d="M160 200 L160 232 M212 200 L212 232" stroke-width="0.7"/>
      <path d="M154 200 L218 200 L218 174 L154 174 Z"/>
      <path d="M158 178 L214 178" stroke-width="0.4"/>
    </g>
    <text x="186" y="194" text-anchor="middle" font-size="15" fill="#8C2E23" stroke="none">帝</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M84 268 L128 268" stroke-width="0.4"/>
      <circle cx="96" cy="276" r="5"/>
      <path d="M96 281 L112 284 L118 288"/>
      <path d="M118 288 L106 288"/>
      <circle cx="136" cy="276" r="5"/>
      <path d="M136 281 L152 284 L158 288 M158 288 L146 288"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「尊秦昭王為帝」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以一名換一城</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　獄中上書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M304 288 L304 208 L364 208 L364 288"/>
      <path d="M312 216 L312 288 M324 216 L324 288 M336 216 L336 288 M348 216 L348 288 M358 216 L358 288" stroke-width="0.5"/>
      <path d="M304 232 L364 232 M304 260 L364 260" stroke-width="0.6"/>
      <path d="M388 288 L388 252 L442 252 L442 288 Z"/>
      <path d="M388 252 Q396 246 404 252 Q412 246 420 252 Q428 246 442 252" stroke-width="0.6"/>
      <path d="M390 264 L440 264 M390 280 L440 280" stroke-width="0.6"/>
      <path d="M392 258 L392 288 M400 258 L400 288 M408 258 L408 288 M416 258 L416 288 M424 258 L424 288 M432 258 L432 288" stroke-width="0.3"/>
      <path d="M448 288 L448 246 M440 246 L456 246" stroke-width="0.6"/>
      <path d="M448 246 Q440 232 448 216 Q456 232 448 246" stroke-width="0.5"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃從獄中上書」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一紙自明，比物連類</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　逃隱海上</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M520 250 Q564 240 608 250 Q644 258 676 250" stroke-width="0.8"/>
      <path d="M524 268 Q560 260 596 268 Q630 276 664 268" stroke-width="0.5"/>
      <path d="M536 284 Q566 278 596 284" stroke-width="0.4"/>
      <path d="M556 252 L592 252 L592 288" stroke-width="0.5"/>
      <circle cx="576" cy="212" r="7"/>
      <path d="M576 219 L578 250 L570 276 M578 250 L588 276"/>
      <path d="M576 228 L596 236 M560 238 L556 214" stroke-width="0.7"/>
      <path d="M578 250 Q588 262 596 274" stroke-width="0.3"/>
      <path d="M556 214 Q552 206 556 198" stroke-width="0.4"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「吾與富貴而詘於人，寧貧賤而輕世肆志焉」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不受其爵，不受其制</text>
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
        {"k": "一　矢與書", "say": "「魯連乃為書，約之矢以射城中，遺燕將。」——無使節、無門路，唯以一支箭作郵。"},
        {"k": "二　千金", "say": "「平原君乃置酒，酒酣起前，以千金為魯連壽。魯連笑曰：『所貴於天下之士者，為人排患釋難解紛亂而無取也。即有取者，是商賈之事也。』」"},
        {"k": "三　東海", "say": "「彼即肆然而為帝，過而為政於天下，則連有蹈東海而死耳，吾不忍為之民也。」"},
    ]
    return page("三物", "列傳二十三　魯仲連鄒陽列傳　矢與書　千金　東海", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：矢與書·千金·東海")


def b():
    d = [
        {"k": "一　帝秦之議", "say": "「魏王使客將軍新垣衍間入邯鄲，因平原君謂趙王曰：『趙誠發使尊秦昭王為帝，秦必喜，罷兵去。』」"},
        {"k": "二　獄中上書", "say": "「鄒陽客游，以讒見禽，恐死而負累，乃從獄中上書曰：『臣聞忠無不報，信不見疑，臣常以為然，徒虛語耳。』」"},
        {"k": "三　逃隱海上", "say": "「田單歸而言魯連，欲爵之。魯連逃隱於海上，曰：『吾與富貴而詘於人，寧貧賤而輕世肆志焉。』」"},
    ]
    return page("三事", "列傳二十三　魯仲連鄒陽列傳　帝秦之議　獄中上書　逃隱海上", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：帝秦之議·獄中上書·逃隱海上")


FIGS = {
    "sh083-a-sanwu": a,
    "sh083-b-sanshi": b,
}
