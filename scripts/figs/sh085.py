# -*- coding: utf-8 -*-
"""SH085《吕不韦列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　玉符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M72 212 L138 212 L138 252 L130 252 L130 244 L72 244 Z"/>
      <path d="M146 212 L212 212 L212 244 L154 244 L154 252 L146 252 Z"/>
      <path d="M138 212 L146 212" stroke-width="0.3"/>
      <path d="M80 220 L134 220 M80 228 L134 228 M80 236 L134 236" stroke-width="0.3"/>
      <path d="M152 220 L206 220 M152 228 L206 228 M152 236 L206 236" stroke-width="0.3"/>
      <circle cx="92" cy="232" r="2"/>
      <circle cx="192" cy="232" r="2"/>
      <path d="M92 232 Q86 238 90 242" stroke-width="0.4"/>
      <path d="M192 232 Q198 238 194 242" stroke-width="0.4"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「與夫人刻玉符，約以為適嗣」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">千金所買，落在此二片</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　桐輪</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <circle cx="372" cy="228" r="44"/>
      <circle cx="372" cy="228" r="9"/>
      <path d="M372 219 L372 184 M372 237 L372 272 M363 228 L328 228 M381 228 L416 228"/>
      <path d="M366 222 L338 194 M378 222 L406 194 M366 234 L338 262 M378 234 L406 262"/>
      <path d="M420 228 L440 228 M436 224 L444 232 M436 232 L444 224" stroke-width="0.6"/>
      <path d="M352 228 L392 228" stroke-width="0.4"/>
      <path d="M336 262 Q372 272 408 262" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「使毐以其陰關桐輪而行」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">奇貨之極，亦是奇禍之始</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　酖杯</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M540 238 Q556 230 572 238 Q556 246 540 238"/>
      <path d="M540 238 L546 272 Q556 278 566 272 L572 238"/>
      <path d="M540 238 Q532 236 534 230 M572 238 Q580 236 578 230" stroke-width="0.6"/>
      <path d="M548 276 L564 276 M550 282 L562 282 M550 276 L550 282 M562 276 L562 282" stroke-width="0.5"/>
      <path d="M616 262 Q606 246 616 230 Q628 222 640 230 Q650 246 640 262 Q628 270 616 262 Z"/>
      <path d="M624 230 L624 212 M634 230 L634 212" stroke-width="0.5"/>
      <path d="M620 212 L638 212 M620 206 Q629 200 638 206" stroke-width="0.6"/>
      <path d="M622 268 L622 280 L636 280 L636 268" stroke-width="0.5"/>
      <path d="M640 236 Q652 240 654 252 Q648 250 642 244" stroke-width="0.4"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「呂不韋自度稍侵，恐誅，乃飲酖而死」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">最後一筆，賣的是自己</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　邯鄲之見</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M60 240 L60 168 L228 168" stroke-width="0.6"/>
      <path d="M60 168 L54 168 M228 168 L234 162" stroke-width="0.3"/>
      <path d="M104 274 L176 274 L176 282 L104 282 Z" stroke-width="0.5"/>
      <path d="M108 278 L172 278" stroke-width="0.2"/>
      <path d="M124 262 L156 262 L156 274 L124 274 Z" stroke-width="0.5"/>
      <path d="M128 266 L152 266 M128 270 L152 270" stroke-width="0.3"/>
      <circle cx="98" cy="232" r="7"/>
      <path d="M98 239 L102 274 L94 274 M102 274 L112 274" stroke-width="0.6"/>
      <path d="M98 246 L116 252 L118 264" stroke-width="0.5"/>
      <path d="M98 246 L86 254 L84 264" stroke-width="0.5"/>
      <circle cx="182" cy="228" r="7"/>
      <path d="M182 235 L186 274 L178 274 M186 274 L196 274" stroke-width="0.6"/>
      <path d="M182 242 L168 250 L166 262" stroke-width="0.5"/>
      <path d="M182 242 L194 250 L196 262" stroke-width="0.5"/>
      <path d="M196 274 L204 274" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「此奇貨可居」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">看見一個人，先看見其價</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　咸陽市門</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M296 288 L296 168 M452 288 L452 168" stroke-width="0.9"/>
      <path d="M288 168 L460 168 L460 180 L288 180 Z"/>
      <path d="M288 180 L288 168 M460 168 L460 180" stroke-width="0.6"/>
      <path d="M340 180 L340 196 M412 180 L412 196" stroke-width="0.4"/>
      <path d="M340 196 L412 196 L412 240 L340 240 Z" stroke-width="0.6"/>
      <path d="M346 200 L346 236 M356 200 L356 236 M366 200 L366 236 M376 200 L376 236 M386 200 L386 236 M396 200 L396 236 M406 200 L406 236" stroke-width="0.25"/>
      <path d="M340 212 L412 212" stroke-width="0.4"/>
      <circle cx="428" cy="216" r="13"/>
      <circle cx="428" cy="216" r="4"/>
      <path d="M428 203 L428 196 M428 229 L428 236" stroke-width="0.4"/>
      <path d="M296 250 L296 288 M452 250 L452 288" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「布咸陽市門，懸千金其上」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以市門為書架，以千金為封條</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　徙蜀之書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M518 288 Q556 216 596 288" stroke-width="0.6"/>
      <path d="M578 288 Q620 224 664 288" stroke-width="0.5"/>
      <path d="M656 288 Q676 258 696 288" stroke-width="0.4"/>
      <path d="M526 288 Q560 268 596 274 Q636 280 670 288" stroke-width="0.3"/>
      <path d="M600 240 L640 240 L640 268 L600 268 Z" stroke-width="0.6"/>
      <path d="M604 244 L604 264 M610 244 L610 264 M616 244 L616 264 M622 244 L622 264 M628 244 L628 264 M634 244 L634 264" stroke-width="0.25"/>
      <path d="M600 250 L640 250 M600 260 L640 260" stroke-width="0.4"/>
      <path d="M660 264 Q672 256 684 264 Q672 272 660 264"/>
      <path d="M660 264 L666 284 Q672 288 678 284 L684 264"/>
      <path d="M660 264 Q654 262 656 258 M684 264 Q690 262 688 258" stroke-width="0.5"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「君何功於秦？君何親於秦？」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">功是買來的，親也是買來的</text>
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
        {"k": "一　玉符", "say": "「安國君許之，乃與夫人刻玉符，約以為適嗣。」——千金所買，最終落在這兩片玉上；一言而萬世之利，說到底是一句刻在玉上的名分。"},
        {"k": "二　桐輪", "say": "「呂不韋乃私求大陰人嫪毐以為舍人……使毐以其陰關桐輪而行，令太后聞之，以啗太后。」——他推嫪毐入宮，不是為了淫，是為了脫身：以一個更大的禍，蓋住眼前這個禍。"},
        {"k": "三　酖杯", "say": "「呂不韋自度稍侵，恐誅，乃飲酖而死。」——一生販賤賣貴，最後一筆賣的是自己，買的是一個全屍。"},
    ]
    return page("三物", "列傳二十五　呂不韋列傳　玉符　桐輪　酖杯", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：玉符·桐輪·酖杯")


def b():
    d = [
        {"k": "一　邯鄲之見", "say": "「子楚，秦諸庶孽孫，質於諸侯，車乘進用不饒，居處困，不得意。呂不韋賈邯鄲，見而憐之，曰『此奇貨可居』。」——憐與估價同時發生，這是賈人的眼睛。"},
        {"k": "二　咸陽市門", "say": "「布咸陽市門，懸千金其上，延諸侯游士賓客有能增損一字者予千金。」——他要的不是修改，是「無人敢改」這個結果。"},
        {"k": "三　徙蜀之書", "say": "「乃賜文信侯書曰：『君何功於秦？秦封君河南，食十萬戶。君何親於秦？號稱仲父。其與家屬徙處蜀！』」——兩問，把他一生兩件事一筆抹盡。"},
    ]
    return page("三事", "列傳二十五　呂不韋列傳　邯鄲之見　咸陽市門　徙蜀之書", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：邯鄲之見·咸陽市門·徙蜀之書")


FIGS = {
    "sh085-a-sanwu": a,
    "sh085-b-sanshi": b,
}
