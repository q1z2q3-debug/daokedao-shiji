# -*- coding: utf-8 -*-
"""SH070《张仪列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　舌</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <ellipse cx="140" cy="200" rx="58" ry="36" stroke-width="1.2"/>
      <path d="M92 196 C110 186 172 186 188 196" stroke-width="0.6"/>
      <path d="M102 192 L102 185 M112 188 L112 181 M122 185 L122 178 M132 183 L132 176 M142 183 L142 176 M152 183 L152 176 M162 185 L162 178 M172 188 L172 181" stroke-width="0.5"/>
      <path d="M108 216 Q140 200 172 216 Q140 240 108 216" stroke-width="1"/>
      <path d="M118 214 Q140 206 162 214" stroke-width="0.4"/>
      <path d="M186 228 L172 222" stroke-width="0.4"/>
    </g>
    <text x="196" y="232" font-size="10" fill="#8C2E23" stroke="none">舌</text>
    <text x="70" y="176" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">齒</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「視吾舌尚在不？」「舌在也」「足矣」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">掠笞數百之後，只問這一樣</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　金斗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M304 236 L374 236 L364 272 Q340 282 314 272 Z" stroke-width="1.2"/>
      <path d="M308 240 L370 240" stroke-width="0.4"/>
      <path d="M374 236 L456 194" stroke-width="2"/>
      <path d="M374 232 L456 190" stroke-width="0.6"/>
      <path d="M452 190 L462 184 L466 192 L456 197 Z" stroke-width="0.9"/>
      <path d="M330 250 Q340 254 350 250" stroke-width="0.4"/>
    </g>
    <text x="330" y="226" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">斗</text>
    <text x="446" y="178" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">長其尾</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「令工人作為金斗，長其尾，令可以擊人」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">斟酒之器，改作凶器</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　摩笄</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M528 288 L556 258 L580 286" stroke-width="0.8"/>
      <path d="M596 288 L622 254 L650 288" stroke-width="0.8"/>
      <path d="M560 258 L566 288 M618 258 L612 288" stroke-width="0.35"/>
      <path d="M584 270 L700 200" stroke-width="2.2"/>
      <path d="M700 200 C708 190 716 192 714 202 C712 210 704 208 700 200" stroke-width="1.2"/>
      <path d="M596 262 L600 258 M608 256 L612 252" stroke-width="0.35"/>
    </g>
    <text x="586" y="234" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">摩笄之山</text>
    <text x="700" y="180" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">笄</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「其姊聞之，因摩笄以自刺」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一根簪子，一座以她命名的山</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　亡璧掠笞</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <circle cx="110" cy="210" r="40" stroke-width="1.3"/>
      <circle cx="110" cy="210" r="11" stroke-width="1"/>
      <path d="M110 170 L102 184 L114 198 L104 212 L116 226 L106 240 L112 250" stroke-width="0.9"/>

      <path d="M156 288 L206 208" stroke-width="1.1"/>
      <path d="M168 294 L218 214" stroke-width="1.1"/>
      <path d="M156 288 L168 294 M206 208 L218 214" stroke-width="1.1"/>
      <path d="M172 274 L184 280 M188 248 L200 254" stroke-width="0.8"/>
      <path d="M156 288 L206 208" stroke-width="0.35"/>
    </g>
    <text x="104" y="164" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">璧</text>
    <text x="180" y="194" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">笞</text>
    <text x="134" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「儀貧無行，必此盜相君之璧」</text>
    <text x="134" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「共執張儀，掠笞數百，不服，釋之」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　商於六里</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <rect x="292" y="196" width="80" height="88" stroke-width="1"/>
      <path d="M308 210 L356 210 M308 266 L356 266" stroke-width="0.4"/>
      <path d="M314 224 L314 254 M350 224 L350 254" stroke-width="0.4"/>
      <rect x="382" y="208" width="72" height="72" stroke-width="1"/>
      <path d="M394 222 L442 222 M394 264 L442 264" stroke-width="0.4"/>
      <path d="M400 236 L400 252 M436 236 L436 252" stroke-width="0.4"/>
      <path d="M366 240 L380 240" stroke-width="0.8"/>
      <path d="M372 234 L378 240 L372 246" stroke-width="0.7"/>
    </g>
    <text x="332" y="242" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">六百里</text>
    <text x="418" y="248" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">六里</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「臣有奉邑六里，願以獻大王左右」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">六百里到六里，只少一個字</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　革車入梁</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <rect x="630" y="180" width="60" height="108" stroke-width="1"/>
      <path d="M630 180 L690 180" stroke-width="1.6"/>
      <path d="M630 172 L690 172" stroke-width="0.6"/>
      <path d="M642 288 L642 232 Q642 217 656 217 Q670 217 670 232 L670 288" stroke-width="1"/>
      <path d="M646 288 L646 234 M666 288 L666 234" stroke-width="0.35"/>
      <circle cx="556" cy="272" r="13" stroke-width="1.1"/>
      <path d="M543 272 L569 272 M556 259 L556 285 M547 263 L565 281 M565 263 L547 281" stroke-width="0.35"/>
      <circle cx="606" cy="272" r="13" stroke-width="1.1"/>
      <path d="M593 272 L619 272 M606 259 L606 285 M597 263 L615 281 M615 263 L597 281" stroke-width="0.35"/>
      <rect x="550" y="232" width="62" height="30" stroke-width="1"/>
      <path d="M556 238 L606 238 M556 256 L606 256" stroke-width="0.4"/>
      <path d="M550 246 L520 250" stroke-width="1.3"/>
      <path d="M520 244 L520 256" stroke-width="1"/>
      <path d="M612 240 L630 240" stroke-width="0.5"/>
    </g>
    <text x="660" y="212" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">梁</text>
    <text x="580" y="222" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">車</text>
    <text x="616" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「具革車三十乘，入儀之梁」</text>
    <text x="616" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">把自己當餌，換秦國一個「間」</text>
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
        {"k": "一　舌", "say": "张仪谓其妻曰：「视吾舌尚在不？」其妻笑曰：「舌在也。」仪曰：「足矣。」——先此，「共执张仪，掠笞数百，不服，释之」。"},
        {"k": "二　金斗", "say": "「昔赵襄子尝以其姊为代王妻，欲并代，约与代王遇于句注之塞。乃令工人作为金斗，长其尾，令可以击人。……厨人进斟，因反斗以击代王，杀之，王脑涂地。」"},
        {"k": "三　摩笄", "say": "「其姊闻之，因摩笄以自刺，故至今有摩笄之山。」——一件酒器，一根簪子，两条命。"},
    ]
    return page("三物", "列傳十　張儀列傳　舌　金斗　摩笄", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：舌·金斗·摩笄")


def b():
    d = [
        {"k": "一　亡璧掠笞", "say": "「尝从楚相饮，已而楚相亡璧，门下意张仪，曰：『仪贫无行，必此盗相君之璧。』共执张仪，掠笞数百，不服，释之。」"},
        {"k": "二　商於六里", "say": "「张仪至秦，详失绥堕车，不朝三月。……仪曰：『臣有奉邑六里，愿以献大王左右。』楚使者曰：『臣受令于王，以商於之地六百里，不闻六里。』」"},
        {"k": "三　革车入梁", "say": "「秦王以为然，乃具革车三十乘，入仪之梁。齐果兴师伐之。……张仪曰：『王勿患也，请令罢齐兵。』」"},
    ]
    return page("三事", "列傳十　張儀列傳　亡璧掠笞　商於六里　革車入梁", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：亡璧掠笞·商於六里·革車入梁")


FIGS = {
    "sh070-a-sanwu": a,
    "sh070-b-sanshi": b,
}
