# -*- coding: utf-8 -*-
"""SH090《魏豹彭越列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　魏王璽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M76 236 L132 236 L132 280 L76 280 Z" stroke-width="1"/>
      <path d="M76 248 L132 248" stroke-width="0.4"/>
      <path d="M76 236 L88 210 L120 210 L132 236" stroke-width="0.9"/>
      <path d="M88 210 L120 210 L120 204 L88 204 Z" stroke-width="0.8"/>
      <path d="M94 204 Q104 196 114 204" stroke-width="0.6"/>
      <path d="M88 236 L88 248 M100 236 L100 248 M112 236 L112 248" stroke-width="0.35"/>
      <path d="M162 252 L206 252 L206 282 L162 282 Z" stroke-width="0.55"/>
      <path d="M162 267 L206 267 M184 252 L184 282" stroke-width="0.3"/>
      <path d="M170 260 L198 260 L198 275 L170 275 Z" stroke="#8C2E23" stroke-width="0.7"/>
      <path d="M184 260 L184 275 M170 267 L198 267" stroke="#8C2E23" stroke-width="0.4"/>
      <path d="M150 246 Q156 238 162 246" stroke-width="0.4"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「立咎為魏王」「立豹為魏王」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">其義必立魏王後</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　將軍印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M312 252 L374 252 L374 288 L312 288 Z" stroke-width="1"/>
      <path d="M312 264 L374 264" stroke-width="0.4"/>
      <path d="M320 214 Q340 204 362 212" stroke-width="0.85"/>
      <path d="M322 236 Q342 226 360 232" stroke-width="0.75"/>
      <path d="M358 210 L370 206 L374 218 L364 228" stroke-width="0.8"/>
      <path d="M366 206 L368 197 L372 204" stroke-width="0.5"/>
      <circle cx="368" cy="214" r="1.5" stroke-width="0.4"/>
      <path d="M320 216 Q308 210 310 199 Q313 193 317 200" stroke-width="0.65"/>
      <path d="M326 236 L326 252 M336 231 L336 252 M350 230 L350 252 M360 232 L360 252" stroke-width="0.55"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃使人賜彭越將軍印」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">眾萬餘人毋所屬</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　穀斛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L700 288" stroke-width="0.7"/>
      <path d="M556 226 L640 226 L630 282 L566 282 Z" stroke-width="1"/>
      <path d="M556 226 L566 282 M640 226 L630 282" stroke-width="0.6"/>
      <path d="M552 226 L566 226 L564 234 L554 234 Z" stroke-width="0.6"/>
      <path d="M644 226 L630 226 L632 234 L642 234 Z" stroke-width="0.6"/>
      <path d="M556 238 L640 238" stroke-width="0.3"/>
      <path d="M556 226 Q562 214 572 212 Q578 200 590 204 Q598 192 608 200 Q618 196 626 208 Q636 212 642 226" stroke-width="0.85"/>
      <path d="M570 216 Q578 210 586 214 M596 210 Q604 206 612 212 M620 214 Q628 210 634 218" stroke-width="0.25"/>
      <path d="M660 282 Q668 276 676 282 M650 282 Q656 278 662 282" stroke-width="0.4"/>
      <path d="M534 280 Q540 274 546 280" stroke-width="0.4"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「得穀十餘萬斛，以給漢王食」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">絕其後糧於梁地</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　臨濟約降</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M60 240 L146 240 L146 286 L60 286 Z" stroke-width="0.95"/>
      <path d="M60 252 L146 252" stroke-width="0.25"/>
      <path d="M64 240 L64 228 L76 228 L76 240 M86 240 L86 228 L98 228 L98 240 M108 240 L108 228 L120 228 L120 240 M130 240 L130 228 L142 228 L142 240" stroke-width="0.6"/>
      <path d="M92 286 L92 264 Q103 254 114 264 L114 286" stroke-width="0.8"/>
      <path d="M158 224 L172 224 L172 244 L158 244 Z" stroke-width="0.7"/>
      <path d="M160 228 L170 228 M160 233 L170 233 M160 238 L170 238" stroke-width="0.25"/>
      <circle cx="165" cy="258" r="6" stroke-width="0.8"/>
      <path d="M165 264 L165 282 M158 286 L165 274 L172 286" stroke-width="0.7"/>
      <path d="M150 262 L165 268" stroke-width="0.5"/>
      <path d="M180 258 Q184 246 190 256 Q196 244 200 256" stroke-width="0.4"/>
      <path d="M186 236 Q190 226 196 234" stroke-width="0.3"/>
      <path d="M192 286 L204 258 L216 286" stroke-width="0.7"/>
      <path d="M204 258 L204 286" stroke-width="0.3"/>
      <path d="M222 286 L234 262 L246 286" stroke-width="0.7"/>
      <path d="M234 262 L234 286" stroke-width="0.3"/>
      <path d="M250 252 L250 286" stroke-width="0.55"/>
      <path d="M250 254 L264 248 L264 260 Z" stroke-width="0.45"/>
      <path d="M190 292 Q210 286 230 292" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「咎為其民約降。約定，咎自燒殺」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">章邯圍臨濟</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　壇前斬後期</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <circle cx="352" cy="132" r="12" stroke-width="0.7"/>
      <path d="M352 112 L352 104 M372 132 L380 132 M352 152 L352 160 M332 132 L324 132 M366 118 L372 112 M338 118 L332 112" stroke-width="0.35"/>
      <path d="M316 258 L436 258 L436 286 L316 286 Z" stroke-width="0.95"/>
      <path d="M316 258 L308 268 L444 268 L436 258" stroke-width="0.6"/>
      <path d="M316 268 L436 268" stroke-width="0.3"/>
      <path d="M324 286 L324 274 M424 286 L424 274" stroke-width="0.25"/>
      <circle cx="344" cy="232" r="6" stroke-width="0.85"/>
      <path d="M346 238 L350 250 L338 256" stroke-width="0.7"/>
      <path d="M350 250 L362 252" stroke-width="0.55"/>
      <path d="M350 244 L360 246" stroke-width="0.5"/>
      <circle cx="400" cy="222" r="6" stroke-width="0.85"/>
      <path d="M400 228 L400 246 L404 258" stroke-width="0.7"/>
      <path d="M398 248 L388 254" stroke-width="0.5"/>
      <path d="M402 240 L414 216 L420 222 L408 244" stroke-width="0.6"/>
      <path d="M414 216 L422 210" stroke-width="0.45"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「設壇祭，乃令徒屬」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">誅最後者一人</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　雒陽泣涕</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L700 288" stroke-width="0.7"/>
      <circle cx="566" cy="262" r="16" stroke-width="0.9"/>
      <path d="M566 246 L566 278 M550 262 L582 262 M555 251 L577 273 M577 251 L555 273" stroke-width="0.3"/>
      <path d="M552 248 L598 248 L598 214 L552 214 Z" stroke-width="0.9"/>
      <path d="M552 226 L598 226" stroke-width="0.35"/>
      <path d="M552 248 L536 258" stroke-width="0.7"/>
      <path d="M556 262 Q566 258 576 262" stroke-width="0.3"/>
      <path d="M600 244 L626 250" stroke-width="0.6"/>
      <circle cx="640" cy="230" r="7" stroke-width="0.85"/>
      <path d="M640 237 L641 258" stroke-width="0.7"/>
      <path d="M641 258 L625 262" stroke-width="0.6"/>
      <path d="M625 262 L625 282" stroke-width="0.55"/>
      <path d="M640 246 L628 236 M640 246 L652 240" stroke-width="0.55"/>
      <path d="M654 286 L654 236 M716 286 L716 236" stroke-width="0.75"/>
      <path d="M648 236 L722 236" stroke-width="0.7"/>
      <path d="M662 236 L662 230 L708 230 L708 236" stroke-width="0.4"/>
      <path d="M674 236 L674 286 M696 236 L696 286" stroke-width="0.5"/>
      <path d="M674 250 L696 250" stroke-width="0.25"/>
      <circle cx="681" cy="268" r="1.8" stroke-width="0.35"/>
      <circle cx="689" cy="268" r="1.8" stroke-width="0.35"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「願處故昌邑」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「不如遂誅之」</text>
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
        {"k": "一　魏王璽", "say": "「陳王乃遣立咎為魏王」「豹下魏二十餘城，立豹為魏王」——一塊璽換兩代人。第一次是別人五趟迎來的，第二次是自己打下二十餘城換來的。同一塊印，來路不同。"},
        {"k": "二　將軍印", "say": "「彭越眾萬餘人毋所屬。漢元年秋，齊王田榮畔項王，乃使人賜彭越將軍印，使下濟陰以擊楚。」——有兵而無名，一枚印就能治這個病。此後他得魏相國印，再得梁王璽，柄一次比一次大。"},
        {"k": "三　穀斛", "say": "「彭越復下昌邑旁二十餘城，得穀十餘萬斛，以給漢王食。」——他一邊殺人以立威，一邊輸穀以活人。刀與糧，是同一隻手。"},
    ]
    return page("三物", "列傳三十　魏豹彭越列傳　魏王璽　將軍印　穀斛", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：魏王璽·將軍印·穀斛")


def b():
    d = [
        {"k": "一　臨濟約降", "say": "「章邯遂擊破殺周市等軍，圍臨濟。咎為其民約降。約定，咎自燒殺。」——降是替百姓降的，死是替自己死的。一個「約」字先立，一個「燒」字後了。全篇唯一死得像個君的人。"},
        {"k": "二　壇前斬後期", "say": "「與期旦日日出會，後期者斬。……皆笑曰：何至是？請後不敢。於是越乃引一人斬之，設壇祭，乃令徒屬。」——眾人在笑，刀在落。殺的是「最後」那一個，立的是一軍之期。"},
        {"k": "三　雒陽泣涕", "say": "「彭王為呂后泣涕，自言無罪，願處故昌邑。呂后許諾，與俱東至雒陽。呂后白上曰：彭王壯士……不如遂誅之。」——他要的不是王，是回鉅野澤邊；而這一句「不如遂誅之」，殺他的不是謀反，是「壯士」二字。"},
    ]
    return page("三事", "列傳三十　魏豹彭越列傳　臨濟約降　壇前斬後期　雒陽泣涕", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：臨濟約降·壇前斬後期·雒陽泣涕")


FIGS = {
    "sh090-a-sanwu": a,
    "sh090-b-sanshi": b,
}
