# -*- coding: utf-8 -*-
"""SH068《商君列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　律簡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <rect x="86" y="214" width="14" height="74" stroke-width="0.7"/>
      <rect x="104" y="210" width="14" height="78" stroke-width="0.7"/>
      <rect x="122" y="214" width="14" height="74" stroke-width="0.7"/>
      <rect x="140" y="210" width="14" height="78" stroke-width="0.7"/>
      <rect x="158" y="214" width="14" height="74" stroke-width="0.7"/>
      <path d="M82 232 L176 232 M82 266 L176 266" stroke-width="0.5"/>
      <path d="M90 242 L96 242 M90 250 L97 250 M90 258 L95 258" stroke-width="0.4"/>
      <path d="M108 238 L114 238 M108 246 L115 246 M108 254 L113 254 M108 260 L114 260" stroke-width="0.4"/>
      <path d="M126 242 L132 242 M126 250 L133 250 M126 258 L131 258" stroke-width="0.4"/>
      <path d="M144 238 L150 238 M144 246 L151 246 M144 260 L149 260" stroke-width="0.4"/>
      <path d="M162 242 L168 242 M162 250 L169 250 M162 258 L167 258" stroke-width="0.4"/>
      <path d="M186 240 L228 240 L224 262 L190 262 Z" stroke-width="0.4"/>
      <path d="M192 251 L218 251" stroke-width="0.3"/>
    </g>
    <text x="131" y="202" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">法令</text>
    <text x="208" y="236" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">左庶長</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「以衛鞅為左庶長，卒定變法之令」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">什伍連坐・軍功爵・抑末・廢世卿</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　徙木</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M320 288 L320 196 M328 288 L328 196" stroke-width="1"/>
      <path d="M314 196 L334 196" stroke-width="0.6"/>
      <path d="M310 288 L338 288" stroke-width="0.6"/>
      <path d="M312 280 L336 280" stroke-width="0.3"/>
      <circle cx="384" cy="256" r="13" stroke-width="0.9"/>
      <rect x="381" y="253" width="7" height="7" stroke-width="0.35"/>
      <circle cx="412" cy="266" r="13" stroke-width="0.9"/>
      <rect x="409" y="263" width="7" height="7" stroke-width="0.35"/>
      <circle cx="442" cy="266" r="13" stroke-width="0.9"/>
      <rect x="439" y="263" width="7" height="7" stroke-width="0.35"/>
      <path d="M436 288 L472 288" stroke-width="0.3" stroke-dasharray="6 6"/>
    </g>
    <text x="324" y="180" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">三丈之木</text>
    <text x="414" y="238" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">五十金</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「能徙者予五十金」——「以明不欺」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「有一人徙之，輒予五十金」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　方升</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M582 238 L680 238 L676 246 L574 246 Z" stroke-width="0.9"/>
      <path d="M574 246 L574 276 L676 276 L680 238" stroke-width="1"/>
      <path d="M574 276 L676 276" stroke-width="0.7"/>
      <path d="M574 258 L676 258 M574 268 L676 268" stroke-width="0.3"/>
      <path d="M682 250 Q700 250 700 262 Q700 274 682 274" stroke-width="0.7"/>
      <path d="M590 252 L654 252" stroke-width="0.35"/>
      <path d="M628 232 L628 246" stroke-width="0.4"/>
      <path d="M700 288 L700 262 L716 262" stroke-width="0.5"/>
    </g>
    <text x="628" y="224" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">平斗桶權衡丈尺</text>
    <text x="628" y="292" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">商鞅方升</text>
    <text x="628" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「為田開阡陌封疆，而賦稅平」</text>
    <text x="628" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「平斗桶權衡丈尺」</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　徙木予金</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M76 288 L76 194 M84 288 L84 194" stroke-width="1"/>
      <path d="M70 194 L90 194" stroke-width="0.6"/>
      <path d="M70 288 L90 288" stroke-width="0.6"/>
      <path d="M72 280 L88 280" stroke-width="0.3"/>
      <path d="M100 270 L112 262" stroke-width="0.5"/>
      <circle cx="140" cy="250" r="13" stroke-width="0.9"/>
      <path d="M134 250 L146 250 M140 244 L140 256" stroke-width="0.3"/>
      <circle cx="176" cy="264" r="12" stroke-width="0.9"/>
      <path d="M170 264 L182 264 M176 258 L176 270" stroke-width="0.3"/>
      <circle cx="204" cy="264" r="12" stroke-width="0.9"/>
      <path d="M198 264 L210 264 M204 258 L204 270" stroke-width="0.3"/>
      <path d="M150 276 L166 270" stroke-width="0.3" stroke-dasharray="5 4"/>
    </g>
    <text x="80" y="184" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">三丈之木</text>
    <text x="190" y="238" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">五十金</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「有一人徙之，輒予五十金」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「以明不欺。卒下令」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　刑其傅</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M340 262 Q340 210 380 208 Q420 210 420 262 Q420 284 380 288 Q340 284 340 262" stroke-width="1"/>
      <path d="M360 240 L368 236 M392 236 L400 240" stroke-width="0.5"/>
      <path d="M380 244 L380 256 Q374 258 370 262" stroke-width="0.4"/>
      <path d="M364 270 Q380 276 396 270" stroke-width="0.4"/>
      <path d="M352 248 L352 254 M352 260 L352 266 M356 254 L356 260" stroke-width="0.5"/>
      <path d="M436 292 L456 240 L464 242 L446 294 Z" stroke-width="0.9"/>
      <path d="M436 292 L424 296 L440 300" stroke-width="0.6"/>
      <path d="M400 262 L430 254" stroke-width="0.3" stroke-dasharray="5 4"/>
    </g>
    <text x="352" y="234" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">黥</text>
    <text x="462" y="230" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">刑</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「太子，君嗣也，不可施刑，刑其傅」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「黥其師公孫賈」——「明日，秦人皆趨令」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　客舍無驗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M566 288 L566 214 L688 214 L688 288" stroke-width="1"/>
      <path d="M566 214 L627 190 L688 214" stroke-width="0.7"/>
      <path d="M566 288 L688 288" stroke-width="0.4"/>
      <path d="M576 240 L620 240 M634 240 L678 240" stroke-width="0.3"/>
      <circle cx="620" cy="254" r="4" stroke-width="0.6"/>
      <circle cx="634" cy="254" r="4" stroke-width="0.6"/>
      <path d="M520 278 L552 278 L552 288 L520 288 Z" stroke-width="0.5"/>
      <path d="M538 278 L538 288" stroke-width="0.4"/>
      <path d="M528 282 L532 282" stroke-width="0.3"/>
      <path d="M508 268 L516 264 M508 272 L514 274" stroke-width="0.3"/>
    </g>
    <text x="627" y="184" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">客舍</text>
    <text x="532" y="272" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">無驗</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「商君之法，舍人無驗者坐之」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「嗟乎，為法之敝一至此哉！」</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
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
        {"k": "一　律简", "say": "孝公曰：「善。」以衛鞅為左庶長，卒定變法之令。令民為什伍，而相牧司連坐……宗室非有軍功論，不得為屬籍。"},
        {"k": "二　徙木", "say": "令既具，未布，恐民之不信，已乃立三丈之木於國都市南門，募民有能徙置北門者予十金。民怪之，莫敢徙。復曰「能徙者予五十金」。有一人徙之，輒予五十金，以明不欺。卒下令。"},
        {"k": "三　方升", "say": "而集小鄉邑聚為縣，置令、丞，凡三十一縣。為田開阡陌封疆，而賦稅平。平斗桶權衡丈尺。"},
    ]
    return page("三物", "列傳八　商君列傳　法令　徙木　方升", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：律简·徙木·方升")


def b():
    d = [
        {"k": "一　徙木予金", "say": "有一人徙之，輒予五十金，以明不欺。卒下令。"},
        {"k": "二　刑其傅", "say": "令行於民朞年……於是太子犯法。衛鞅曰：「法之不行，自上犯之。」將法太子。太子，君嗣也，不可施刑，刑其傅公子虔，黥其師公孫賈。明日，秦人皆趨令。"},
        {"k": "三　客舍無驗", "say": "商君亡至關下，欲舍客舍。客人不知其是商君也，曰：「商君之法，舍人無驗者坐之。」商君喟然嘆曰：「嗟乎，為法之敝一至此哉！」"},
    ]
    return page("三事", "列傳八　商君列傳　徙木予金　刑其傅　客舍無驗", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：徙木予金·刑其傅·客舍无验")


FIGS = {
    "sh068-a-sanwu": a,
    "sh068-b-sanshi": b,
}
