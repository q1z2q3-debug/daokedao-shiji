# -*- coding: utf-8 -*-
"""SH084《屈原贾生列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　蘭蕙</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M142 288 L142 196" stroke-width="1.2"/>
      <path d="M142 268 Q112 250 96 208 Q118 236 142 252" stroke-width="0.9"/>
      <path d="M142 256 Q170 238 188 200 Q168 232 142 244" stroke-width="0.9"/>
      <path d="M142 236 Q120 222 108 190 Q126 212 142 226" stroke-width="0.7"/>
      <path d="M142 224 Q162 210 172 182 Q158 202 142 214" stroke-width="0.7"/>
      <path d="M142 196 Q136 182 142 170 Q148 182 142 196" stroke-width="0.7"/>
      <path d="M132 200 Q140 190 148 200" stroke-width="0.5"/>
      <path d="M136 176 Q142 182 148 176" stroke-width="0.5"/>
      <path d="M128 288 L128 276 M156 288 L156 276" stroke-width="0.4"/>
      <path d="M96 232 L104 226 M188 226 L196 232" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「其志絜，故其稱物芳」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">香草以喻潔，非以喻美</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　瑾瑜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M330 240 Q380 196 430 240 L430 252 Q380 210 330 252 Z"/>
      <path d="M342 240 Q380 208 418 240" stroke-width="0.6"/>
      <path d="M330 240 L330 252 M430 240 L430 252" stroke-width="0.6"/>
      <circle cx="342" cy="230" r="2"/>
      <circle cx="418" cy="230" r="2"/>
      <path d="M380 252 L380 262" stroke-width="0.6"/>
      <path d="M374 262 L386 262 L386 268 L374 268 Z" stroke-width="0.5"/>
      <path d="M376 268 L370 278 M384 268 L390 278" stroke-width="0.4"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「懷瑾握瑜兮，窮不得余所示」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">玉在手中，無人看見</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　懷石</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M512 226 Q548 218 584 226 Q620 234 656 226 Q678 222 696 228" stroke-width="0.8"/>
      <path d="M512 250 Q548 242 584 250 Q620 258 656 250 Q678 246 696 252" stroke-width="0.5"/>
      <path d="M520 272 Q556 266 592 272 Q628 278 664 272 Q680 268 696 274" stroke-width="0.4"/>
      <path d="M598 218 Q612 196 632 200 Q648 204 650 224 Q650 236 632 240 Q610 242 600 232 Q594 226 598 218 Z"/>
      <path d="M612 214 Q624 208 638 214" stroke-width="0.5"/>
      <path d="M606 226 L616 232 M624 238 L638 232" stroke-width="0.4"/>
      <path d="M638 204 L646 212" stroke-width="0.4"/>
      <path d="M606 226 Q620 232 638 228" stroke-width="0.4"/>
      <path d="M556 288 Q560 278 570 274 M652 288 Q656 280 664 276" stroke-width="0.3"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「於是懷石遂自沈汨羅以死」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不是投水，是抱石而下</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　江濱行吟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M44 236 Q80 228 116 236 Q152 244 188 236 Q214 230 240 236" stroke-width="0.8"/>
      <path d="M44 260 Q80 252 116 260 Q152 268 188 260 Q214 254 240 260" stroke-width="0.5"/>
      <path d="M60 288 Q64 278 74 274 M196 288 Q200 280 208 276" stroke-width="0.3"/>
      <path d="M76 236 L76 190 M76 210 L64 196 M76 200 L88 186" stroke-width="0.6"/>
      <path d="M96 236 L96 196 M96 214 L86 202 M96 206 L106 194" stroke-width="0.5"/>
      <path d="M212 236 L212 202 M212 218 L222 208" stroke-width="0.6"/>
      <circle cx="148" cy="196" r="8"/>
      <path d="M140 194 Q148 190 156 194" stroke-width="0.4"/>
      <path d="M144 202 Q148 208 152 202" stroke-width="0.3"/>
      <path d="M148 204 L148 250" stroke-width="1"/>
      <path d="M148 214 Q134 224 126 244" stroke-width="0.8"/>
      <path d="M148 214 Q162 224 170 244" stroke-width="0.8"/>
      <path d="M148 250 L138 282 M148 250 L158 282" stroke-width="0.8"/>
      <path d="M138 282 L132 288 M158 282 L164 288" stroke-width="0.4"/>
      <path d="M156 204 Q172 210 168 224 Q160 220 156 210" stroke-width="0.5"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「被髪行吟澤畔，顏色憔悴，形容枯槁」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">此後已無事可敘，只有人在水邊走</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　宣室前席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M300 272 L400 272 L400 284 L300 284 Z" stroke-width="0.5"/>
      <path d="M304 276 L396 276 M304 280 L396 280" stroke-width="0.2"/>
      <path d="M414 272 L460 272 L460 284 L414 284 Z" stroke-width="0.8"/>
      <path d="M418 276 L456 276 M418 280 L456 280" stroke-width="0.3"/>
      <path d="M406 272 L406 252" stroke-width="0.4"/>
      <path d="M406 272 L404 270 M406 272 L408 270" stroke-width="0.3"/>
      <circle cx="326" cy="234" r="7"/>
      <path d="M326 241 L330 272 L322 272 M330 272 L340 272" stroke-width="0.7"/>
      <path d="M326 248 L344 254 L340 264" stroke-width="0.6"/>
      <path d="M326 248 L312 256 L314 266" stroke-width="0.6"/>
      <circle cx="408" cy="240" r="7"/>
      <path d="M408 247 L414 272 L404 272 M414 272 L424 272" stroke-width="0.7"/>
      <path d="M408 252 L392 258 L388 268" stroke-width="0.6"/>
      <path d="M408 252 L424 258 L428 266" stroke-width="0.6"/>
      <path d="M436 288 L436 240 M428 240 L444 240" stroke-width="0.6"/>
      <path d="M436 240 Q430 228 436 216 Q442 228 436 240" stroke-width="0.5"/>
      <path d="M404 272 L404 266 M414 272 L414 266" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「至夜半，文帝前席」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">前席是知，任傅是不用</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　服鳥入舍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M520 288 L520 188 L676 188" stroke-width="0.8"/>
      <path d="M520 188 L520 180 M676 188 L676 180" stroke-width="0.4"/>
      <path d="M640 288 L696 288 L696 258 L640 258 Z" stroke-width="0.6"/>
      <path d="M646 258 L646 288 M690 258 L690 288" stroke-width="0.3"/>
      <path d="M632 258 L700 258" stroke-width="0.4"/>
      <path d="M650 218 Q664 210 678 216 Q680 222 664 224 Q650 224 650 218 Z"/>
      <path d="M660 212 Q668 200 680 196 M660 212 Q668 208 678 204" stroke-width="0.6"/>
      <circle cx="682" cy="208" r="5"/>
      <path d="M687 208 L696 210 L687 212"/>
      <path d="M650 218 Q642 224 634 232" stroke-width="0.6"/>
      <path d="M662 224 L660 258 M668 224 L670 258" stroke-width="0.5"/>
      <path d="M656 258 L666 258 M666 258 L674 258" stroke-width="0.3"/>
      <path d="M548 288 L548 262 L596 262 L596 288 Z" stroke-width="0.5"/>
      <path d="M552 266 L552 288 M558 266 L558 288 M564 266 L564 288 M570 266 L570 288 M576 266 L576 288 M582 266 L582 288 M588 266 L588 288" stroke-width="0.25"/>
      <path d="M548 272 L596 272 M548 282 L596 282" stroke-width="0.4"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「有鸮飛入賈生舍，止于坐隅」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">所怕的不是鳥，是鳥帶來的消息</text>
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
        {"k": "一　蘭蕙", "say": "「其志絜，故其稱物芳；其行廉，故死而不容自疏。濯淖汙泥之中，蟬蛻於濁穢。」——香草不是裝飾，是《離騷》的語法：以物之芳，證志之潔。"},
        {"k": "二　瑾瑜", "say": "「懷瑾握瑜兮，窮不得余所示。」——《懷沙》最沉的一句：玉在手中，無人得見。才之為才，有一半是「被看見」才算數。"},
        {"k": "三　懷石", "say": "「於是懷石遂自沈汨羅以死。」——不是投水，是抱石而下：不給自己留退路，也不給旁人留救的機會。"},
    ]
    return page("三物", "列傳二十四　屈原賈生列傳　蘭蕙　瑾瑜　懷石", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：蘭蕙·瑾瑜·懷石")


def b():
    d = [
        {"k": "一　江濱行吟", "say": "「屈原至於江濱，被髪行吟澤畔。顏色憔悴，形容枯槁。」——史公至此不再敘事，只寫形貌：此後已無事可敘。"},
        {"k": "二　宣室前席", "say": "「至夜半，文帝前席。既罷，曰：『吾久不見賈生，自以為過之，今不及也。』居頃之，拜賈生為梁懷王太傅。」——談得半夜前席，用的卻是一個「傅」。"},
        {"k": "三　服鳥入舍", "say": "「有鸮飛入賈生舍，止于坐隅。楚人命鸮曰『服』……乃為賦以自廣。」——鳥止坐隅，如判決書已送到，只等人讀。"},
    ]
    return page("三事", "列傳二十四　屈原賈生列傳　江濱行吟　宣室前席　服鳥入舍", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：江濱行吟·宣室前席·服鳥入舍")


FIGS = {
    "sh084-a-sanwu": a,
    "sh084-b-sanshi": b,
}
