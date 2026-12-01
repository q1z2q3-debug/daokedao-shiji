# -*- coding: utf-8 -*-
"""SH075《孟尝君列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　狐白裘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M142 288 L142 208" stroke-width="1"/>
      <path d="M92 208 L194 208" stroke-width="1.2"/>
      <path d="M100 208 L76 244 L88 248 L106 238" stroke-width="1"/>
      <path d="M184 208 L208 244 L196 248 L178 238" stroke-width="1"/>
      <path d="M106 208 L178 208 L186 284 L98 284" stroke-width="1.1"/>
      <path d="M126 208 L142 226 L158 208" stroke-width="1"/>
      <path d="M106 214 L118 214 M120 218 L130 218 M154 218 L164 218 M168 214 L178 214" stroke-width="0.35"/>
      <path d="M100 284 L186 284" stroke-width="0.8"/>
      <path d="M110 262 L114 262 M122 262 L126 262 M134 262 L138 262 M146 262 L150 262 M158 262 L162 262 M170 262 L174 262" stroke-width="0.3"/>
      <path d="M176 236 L180 236 M184 232 L188 232" stroke-width="0.35"/>
    </g>
    <text x="142" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">衣桁</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「一狐白裘，直千金，天下無雙」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一件裘，换一条命</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　雞鳴出關</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M312 288 L312 216 M406 288 L406 216" stroke-width="1.4"/>
      <path d="M306 216 L412 216" stroke-width="1.3"/>
      <path d="M310 210 L338 186 L380 186 L408 210" stroke-width="1"/>
      <path d="M338 186 L380 186" stroke-width="0.6"/>
      <rect x="344" y="238" width="30" height="50" stroke-width="0.8"/>
      <path d="M322 222 L322 288 M394 222 L394 288" stroke-width="0.4"/>
      <path d="M434 276 Q428 252 452 248 Q470 250 472 268 Q473 276 466 276 Q450 278 434 276 Z" stroke-width="1"/>
      <path d="M466 252 L472 244" stroke-width="0.8"/>
      <circle cx="477" cy="240" r="7.5" stroke-width="0.9"/>
      <path d="M470 233 Q472 228 475 232 Q477 227 480 231 Q482 228 483 233" stroke-width="0.6"/>
      <path d="M485 240 L492 242 L485 245" stroke-width="0.7"/>
      <path d="M482 247 Q485 252 481 255" stroke-width="0.5"/>
      <path d="M436 262 Q414 248 410 234" stroke-width="0.9"/>
      <path d="M436 270 Q418 258 412 246" stroke-width="0.8"/>
      <path d="M436 276 Q422 270 416 262" stroke-width="0.7"/>
      <path d="M452 277 L450 288 M462 277 L464 288" stroke-width="0.7"/>
      <path d="M446 288 L454 288 M460 288 L468 288" stroke-width="0.5"/>
    </g>
    <text x="358" y="178" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">函谷關</text>
    <text x="470" y="222" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">雞</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「關法雞鳴而出客」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一声鸡，开一座关</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　長鋏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M606 246 L606 184 L617 172 L628 184 L628 246" stroke-width="1"/>
      <path d="M617 180 L617 240" stroke-width="0.35"/>
      <path d="M588 246 L646 246" stroke-width="1.3"/>
      <path d="M604 246 L604 268 M630 246 L630 268" stroke-width="1"/>
      <path d="M604 252 L604 266 M610 252 L610 266 M617 252 L617 266 M624 252 L624 266 M630 252 L630 266" stroke-width="0.35"/>
      <circle cx="617" cy="274" r="6" stroke-width="0.9"/>
      <path d="M650 200 Q656 206 650 214" stroke-width="0.6"/>
      <path d="M660 194 Q668 206 660 220" stroke-width="0.6"/>
      <path d="M670 188 Q680 206 670 226" stroke-width="0.6"/>
    </g>
    <text x="672" y="180" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">長鋏</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「彈其劍而歌曰長鋏歸來乎」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一柄剑，弹了三次</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　屏後之史</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <rect x="58" y="218" width="30" height="70" stroke-width="1"/>
      <rect x="90" y="214" width="30" height="74" stroke-width="1"/>
      <rect x="122" y="218" width="30" height="70" stroke-width="1"/>
      <path d="M54 218 L152 218" stroke-width="1.6"/>
      <path d="M54 214 L54 288" stroke-width="0.7"/>
      <path d="M56 288 L62 288 M120 288 L154 288" stroke-width="0.6"/>
      <path d="M66 226 L66 276 M82 226 L82 276 M98 222 L98 280 M114 222 L114 280 M130 226 L130 276 M146 226 L146 276" stroke-width="0.3"/>
      <rect x="170" y="236" width="62" height="8" stroke-width="0.9"/>
      <path d="M174 244 L174 286 M232 244 L232 286" stroke-width="0.6"/>
      <path d="M180 210 L180 234 M188 208 L188 234 M196 206 L196 234 M204 208 L204 234 M212 210 L212 234" stroke-width="0.8"/>
      <path d="M180 216 L212 216 M180 226 L212 226" stroke-width="0.9"/>
      <path d="M186 220 L190 220 M196 220 L200 220 M206 220 L208 220" stroke-width="0.35"/>
      <path d="M226 200 L219 234" stroke-width="1"/>
      <path d="M226 200 L230 197" stroke-width="0.6"/>
    </g>
    <text x="88" y="206" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">屏</text>
    <text x="196" y="200" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">簡</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「屏風後常有侍史，主記君所與客語」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">三千人的家事，他都记着</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　焚券之火</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M330 268 L336 288 M430 268 L424 288" stroke-width="0.8"/>
      <path d="M320 250 L440 250 L426 272 L334 272" stroke-width="1.1"/>
      <path d="M340 256 L420 256" stroke-width="0.35"/>
      <path d="M356 250 L352 214 M372 250 L370 208 M388 250 L386 212 M404 250 L402 216" stroke-width="0.8"/>
      <path d="M348 208 Q340 198 346 186 Q348 194 351 187 Q354 197 353 208 Z" stroke-width="0.8"/>
      <path d="M366 202 Q358 192 364 178 Q366 188 369 180 Q372 192 371 202 Z" stroke-width="0.8"/>
      <path d="M386 204 Q380 196 384 184 Q386 194 389 186 Q391 196 390 204 Z" stroke-width="0.8"/>
      <path d="M402 210 Q398 204 401 194 Q403 202 405 196 Q407 204 406 210 Z" stroke-width="0.8"/>
      <path d="M338 244 L342 244 M350 238 L354 238 M406 238 L410 238 M418 244 L422 244" stroke-width="0.4"/>
    </g>
    <text x="380" y="168" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">券</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「貧不能與息者，取其券而燒之」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">烧的是债，留下的是义</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　市朝之門</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M566 288 L566 214 M674 288 L674 214" stroke-width="1.3"/>
      <path d="M560 214 L680 214" stroke-width="1.2"/>
      <path d="M560 214 L566 206 L674 206 L680 214" stroke-width="0.8"/>
      <path d="M582 288 L582 240 L658 240 L658 288" stroke-width="0.7"/>
      <path d="M588 288 L588 246 M598 288 L598 246 M612 288 L612 246 M626 288 L626 246 M638 288 L638 246 M650 288 L650 246" stroke-width="0.35"/>
      <circle cx="628" cy="276" r="6" stroke-width="0.7"/>
      <path d="M688 288 L688 282 Q688 278 694 278 Q700 278 700 282 L700 288" stroke-width="0.6"/>
      <path d="M542 268 L552 274" stroke-width="0.5"/>
    </g>
    <text x="620" y="198" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">市朝</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「日暮之後，過市朝者掉臂而不顧」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">门还是那门，人已掉臂</text>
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
        {"k": "一　狐白裘", "say": "「此时孟尝君有一狐白裘，直千金，天下无双，入秦献之昭王，更无他裘。」……「最下坐有能为狗盗者……乃夜为狗，以入秦宫臧中，取所献狐白裘至。」"},
        {"k": "二　鸡鸣出关", "say": "「关法鸡鸣而出客，孟尝君恐追至，客之居下坐者有能为鸡鸣，而鸡齐鸣，遂发传出。出如食顷，秦追果至关。」"},
        {"k": "三　长铗", "say": "「冯先生甚贫，犹有一剑耳，又蒯缑。弹其剑而歌曰『长铗归来乎，食无鱼』。」"},
    ]
    return page("三物", "列傳十五　孟嘗君列傳　狐白裘　雞鳴出關　長鋏", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：狐白裘·雞鳴出關·長鋏")


def b():
    d = [
        {"k": "一　屏后之史", "say": "「孟尝君待客坐语，而屏风后常有侍史，主记君所与客语，问亲戚居处。客去，孟尝君已使使存问，献遗其亲戚。」"},
        {"k": "二　焚券之火", "say": "「贫不能与息者，取其券而烧之。曰：『孟尝君所以贷钱者……所以求息者，为无以奉客也。』坐者皆起，再拜。」"},
        {"k": "三　市朝之门", "say": "「富贵多士，贫贱寡友，事之固然也。君独不见夫趣市朝者乎？明旦，侧肩争门而入；日暮之后，过市朝者掉臂而不顾。」"},
    ]
    return page("三事", "列傳十五　孟嘗君列傳　屏後之史　焚券之火　市朝之門", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：屏後之史·焚券之火·市朝之門")


FIGS = {
    "sh075-a-sanwu": a,
    "sh075-b-sanshi": b,
}
