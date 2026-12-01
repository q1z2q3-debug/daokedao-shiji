# -*- coding: utf-8 -*-
"""SH074《孟子荀卿列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　孟子之簡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M94 210 L94 280 M108 208 L108 280 M122 206 L122 280 M136 206 L136 280 M150 208 L150 280 M164 206 L164 280 M178 208 L178 280" stroke-width="0.9"/>
      <path d="M94 222 L178 222 M94 258 L178 258" stroke-width="1.1"/>
      <path d="M100 232 L104 232 M112 232 L118 232 M126 232 L132 232 M140 232 L146 232 M154 232 L160 232 M168 232 L172 232" stroke-width="0.4"/>
      <path d="M100 242 L104 242 M112 242 L120 242 M126 242 L130 242 M140 242 L148 242 M154 242 L158 242 M168 242 L172 242" stroke-width="0.4"/>
      <path d="M100 268 L104 268 M112 268 L118 268 M126 268 L132 268 M140 268 L146 268 M154 268 L160 268" stroke-width="0.4"/>
    </g>
    <text x="140" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">七篇</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「退而與萬章之徒序詩書，作孟子七篇」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不合於當時，則合於後世</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　方枘圜鑿</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <rect x="316" y="246" width="130" height="34" stroke-width="1.1"/>
      <circle cx="381" cy="263" r="15" stroke-width="1.1"/>
      <path d="M322 252 L370 252 M392 252 L430 252 M322 276 L370 276 M392 276 L430 276" stroke-width="0.35"/>
      <rect x="368" y="150" width="26" height="96" stroke-width="1.2"/>
      <path d="M368 150 L394 150" stroke-width="1.4"/>
      <path d="M376 160 L376 240 M386 160 L386 240" stroke-width="0.35"/>
      <path d="M356 196 L352 208 M406 196 L410 208" stroke-width="0.5"/>
    </g>
    <text x="381" y="140" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">方枘</text>
    <text x="446" y="268" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">圜鑿</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「持方枘欲內圜鑿，其能入乎」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不是枘不好，是鑿不合</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　高門大屋</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M540 288 L540 226 M690 288 L690 226" stroke-width="1.2"/>
      <path d="M532 226 L698 226" stroke-width="1.3"/>
      <path d="M528 220 L560 194 L615 194 L647 220" stroke-width="1"/>
      <path d="M560 194 L615 194" stroke-width="0.6"/>
      <rect x="590" y="230" width="34" height="58" stroke-width="0.8"/>
      <circle cx="600" cy="260" r="2.4" stroke-width="0.5"/>
      <path d="M552 288 L552 250 M566 288 L566 250" stroke-width="0.5"/>
      <path d="M664 288 L664 250 M678 288 L678 250" stroke-width="0.5"/>
      <path d="M538 236 L698 236" stroke-width="0.4"/>
    </g>
    <text x="606" y="186" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">列大夫之第</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「開第康莊之衢，高門大屋」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">學問安置在最貴的地段</text>
  </g>
</svg>
</div>
<div style="max-width:820px;margin:0 auto">
<div id="note" style="padding:10px 12px;border-top:1px solid #B9B1A3;border-bottom:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　梁王之席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M52 262 L216 250 L228 278 L64 290" stroke-width="1.1"/>
      <path d="M56 268 L220 256 M60 274 L224 262 M64 280 L228 268" stroke-width="0.35"/>
      <path d="M96 266 L100 284 M112 265 L116 283 M128 264 L132 282 M144 263 L148 281 M160 262 L164 280" stroke-width="0.3"/>
      <path d="M136 236 L136 258 M146 236 L146 258 M156 236 L156 258 M166 236 L166 258 M176 236 L176 258" stroke-width="0.7"/>
      <path d="M136 242 L176 242 M136 252 L176 252" stroke-width="0.8"/>
    </g>
    <text x="156" y="226" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">簡</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「梁惠王問何以利吾國」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">王問的是利，士答的是義</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　碣石之宮</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M316 288 L316 234 M420 288 L420 234" stroke-width="1.2"/>
      <path d="M310 234 L426 234" stroke-width="1.3"/>
      <path d="M312 228 L340 206 L396 206 L424 228" stroke-width="1"/>
      <rect x="360" y="238" width="30" height="50" stroke-width="0.7"/>
      <path d="M330 240 L330 288 M406 240 L406 288" stroke-width="0.4"/>
      <path d="M452 214 L448 268" stroke-width="1"/>
      <path d="M436 268 L460 268 L464 290 L432 290 Z" stroke-width="0.9"/>
      <path d="M441 272 L439 288 M448 270 L447 289 M455 268 L457 288" stroke-width="0.4"/>
    </g>
    <text x="368" y="198" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">碣石宮</text>
    <text x="466" y="206" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">彗</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「昭王擁彗先驅，筑碣石宮」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">掃門以待，禮越重說越空</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　蘭陵之印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <rect x="596" y="270" width="72" height="14" stroke-width="0.9"/>
      <rect x="606" y="222" width="52" height="48" stroke-width="1.1"/>
      <path d="M612 234 L646 234 M612 246 L642 246 M612 258 L646 258" stroke-width="0.4"/>
      <rect x="616" y="204" width="16" height="18" stroke-width="0.8"/>
      <circle cx="624" cy="213" r="3.2" stroke-width="0.5"/>

    </g>
    <text x="622" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">蘭陵令</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「春申君以為蘭陵令，春申君死而荀卿廢」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">印是別人給的，人一走印就空</text>
  </g>
</svg>
</div>
<div style="max-width:820px;margin:0 auto">
<div id="note" style="padding:10px 12px;border-top:1px solid #B9B1A3;border-bottom:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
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
        {"k": "一　孟子之簡", "say": "「退而与万章之徒序《诗》《书》，述仲尼之意，作《孟子》七篇。其后有驺子之属。」"},
        {"k": "二　方枘圜凿", "say": "「此岂有意阿世俗苟合而已哉！持方枘欲内圜凿，其能入乎？」"},
        {"k": "三　高门大屋", "say": "「自如淳于髡以下，皆命曰列大夫，为开第康庄之衢，高门大屋，尊宠之。」"},
    ]
    return page("三物", "列傳十四　孟子荀卿列傳　孟子之簡　方枘圜鑿　高門大屋", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：孟子之簡·方枘圜鑿·高門大屋")


def b():
    d = [
        {"k": "一　梁王之席", "say": "「余读孟子书，至梁惠王问『何以利吾国』，未尝不废书而叹也。」……「梁惠王不果所言，则见以为迂远而阔于事情。」"},
        {"k": "二　碣石之宫", "say": "「如燕，昭王拥彗先驱，请列弟子之座而受业，筑碣石宫，身亲往师之。」"},
        {"k": "三　兰陵之印", "say": "「齐人或谗荀卿，荀卿乃适楚，而春申君以为兰陵令。春申君死而荀卿废，因家兰陵。」"},
    ]
    return page("三事", "列傳十四　孟子荀卿列傳　梁王之席　碣石之宮　蘭陵之印", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：梁王之席·碣石之宮·蘭陵之印")


FIGS = {
    "sh074-a-sanwu": a,
    "sh074-b-sanshi": b,
}
