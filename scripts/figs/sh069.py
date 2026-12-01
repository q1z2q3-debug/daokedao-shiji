# -*- coding: utf-8 -*-
"""SH069《苏秦列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　六國相印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <rect x="108" y="270" width="68" height="14" stroke-width="0.9"/>
      <rect x="118" y="224" width="48" height="46" stroke-width="1"/>
      <path d="M124 234 L160 234 M124 244 L156 244 M124 254 L160 254" stroke-width="0.4"/>
      <rect x="134" y="206" width="16" height="18" stroke-width="0.8"/>
      <circle cx="142" cy="215" r="3.4" stroke-width="0.5"/>
      <rect x="74" y="212" width="15" height="15" stroke-width="0.6"/>
      <path d="M78 219 L85 219 M78 222 L82 222" stroke-width="0.3"/>
      <rect x="74" y="238" width="15" height="15" stroke-width="0.6"/>
      <path d="M78 245 L85 245 M78 248 L82 248" stroke-width="0.3"/>
      <rect x="74" y="264" width="15" height="15" stroke-width="0.6"/>
      <path d="M78 271 L85 271 M78 274 L82 274" stroke-width="0.3"/>
      <rect x="192" y="212" width="15" height="15" stroke-width="0.6"/>
      <path d="M196 219 L203 219 M196 222 L200 222" stroke-width="0.3"/>
      <rect x="192" y="238" width="15" height="15" stroke-width="0.6"/>
      <path d="M196 245 L203 245 M196 248 L200 248" stroke-width="0.3"/>
      <rect x="192" y="264" width="15" height="15" stroke-width="0.6"/>
      <path d="M196 271 L203 271 M196 274 L200 274" stroke-width="0.3"/>
    </g>
    <text x="142" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">相印</text>
    <text x="81" y="204" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">六國</text>
    <text x="199" y="204" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">六國</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「蘇秦為從約長，并相六國」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「投從約書於秦，秦兵不敢窺函谷關十五年」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　負郭田二頃</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M304 288 L440 288 L450 264 L314 264 Z" stroke-width="1"/>
      <path d="M314 264 L450 264 L458 240 L322 240 Z" stroke-width="1"/>
      <path d="M322 288 L330 264 M350 288 L358 264 M378 288 L386 264 M406 288 L414 264" stroke-width="0.35"/>
      <path d="M330 264 L338 240 M358 264 L366 240 M386 264 L394 240 M414 264 L422 240" stroke-width="0.35"/>
      <path d="M322 240 L458 240" stroke-width="0.7"/>
      <path d="M304 288 L322 240" stroke-width="0.5"/>
      <path d="M440 288 L458 240" stroke-width="0.5"/>
      <path d="M462 288 L462 250 L472 250" stroke-width="0.5"/>
    </g>
    <text x="380" y="232" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">二頃</text>
    <text x="466" y="246" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">界</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「使我有雒陽負郭田二頃」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「吾豈能佩六國相印乎」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　烏喙</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <ellipse cx="628" cy="278" rx="12" ry="8" stroke-width="0.9"/>
      <path d="M626 270 Q620 250 628 232 Q636 218 630 204" stroke-width="1"/>
      <path d="M627 256 Q613 250 605 241 Q619 244 627 256" stroke-width="0.8"/>
      <path d="M629 246 Q644 239 653 228 Q639 231 629 246" stroke-width="0.8"/>
      <path d="M626 230 Q612 224 604 215 Q618 218 626 230" stroke-width="0.8"/>
      <path d="M631 214 Q646 207 655 196 Q641 199 631 214" stroke-width="0.8"/>
      <path d="M630 204 L620 194 M630 204 L636 192 M630 204 L646 196" stroke-width="0.6"/>
      <path d="M628 204 L628 194" stroke-width="0.4"/>
      <path d="M616 282 L618 286 M640 282 L638 286" stroke-width="0.3"/>
    </g>
    <text x="628" y="186" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">烏喙（毒草）</text>
    <text x="628" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「饑人不食烏喙」</text>
    <text x="628" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「為其愈充腹而與餓死同患也」</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　說秦不用</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M106 280 L106 288 M122 280 L122 288" stroke-width="0.5"/>
      <path d="M100 288 L110 288 M118 288 L128 288" stroke-width="0.4"/>
      <ellipse cx="114" cy="264" rx="26" ry="17" stroke-width="1"/>
      <circle cx="139" cy="241" r="11" stroke-width="0.9"/>
      <path d="M149 241 L162 245 L149 248" stroke-width="0.7"/>
      <circle cx="143" cy="238" r="1.4" stroke-width="0.5"/>
      <path d="M90 256 L68 246 M90 261 L66 256 M92 267 L70 272" stroke-width="0.5"/>
      <path d="M112 256 Q120 262 112 270" stroke-width="0.6"/>
      <path d="M120 250 L124 256 M128 251 L132 257 M126 268 L130 274" stroke-width="0.3"/>
      <rect x="172" y="228" width="74" height="60" stroke-width="1"/>
      <path d="M172 235 L246 235" stroke-width="0.4"/>
      <path d="M196 288 L196 258 Q196 246 208 246 Q220 246 220 258 L220 288" stroke-width="0.9"/>
      <path d="M208 250 L208 288" stroke-width="0.4"/>
      <path d="M172 246 L196 246 M220 246 L246 246" stroke-width="0.4"/>
    </g>
    <text x="104" y="232" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">毛羽未成</text>
    <text x="208" y="222" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">秦廷</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「毛羽未成，不可以高蜚」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「方誅商鞅，疾辯士，弗用」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　投從約書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M304 288 L304 250 L440 250 L440 288" stroke-width="1"/>
      <path d="M340 288 L340 264 Q340 256 356 256 Q372 256 372 264 L372 288" stroke-width="1"/>
      <path d="M330 250 L330 214 L414 214 L414 250" stroke-width="0.8"/>
      <path d="M322 214 L372 198 L422 214" stroke-width="1"/>
      <path d="M340 220 L340 246 M372 220 L372 246 M404 220 L404 246" stroke-width="0.3"/>
      <path d="M304 250 L318 250 M426 250 L440 250" stroke-width="0.4"/>
      <path d="M330 256 L374 256 L374 280 L330 280" stroke-width="1"/>
      <ellipse cx="374" cy="268" rx="4.6" ry="12" stroke-width="0.6"/>
      <ellipse cx="330" cy="268" rx="4.6" ry="12" stroke-width="0.6"/>
      <path d="M344 256 L344 280 M360 256 L360 280" stroke-width="0.4"/>
      <path d="M340 254 L348 254 M356 254 L364 254" stroke-width="0.25"/>
    </g>
    <text x="372" y="190" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">函谷關</text>
    <text x="452" y="270" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">從約書</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「投從約書於秦」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「秦兵不敢窺函谷關十五年」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　車裂以徇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M578 288 L578 196 M588 288 L588 196" stroke-width="1"/>
      <rect x="548" y="196" width="70" height="48" stroke-width="1"/>
      <path d="M556 210 L610 210 M556 220 L604 220 M556 230 L610 230" stroke-width="0.4"/>
      <path d="M566 236 L566 210 M596 236 L596 210" stroke-width="0.25"/>
      <rect x="659" y="232" width="12" height="19" stroke-width="0.8"/>
      <path d="M659 238 L671 238 M659 245 L671 245" stroke-width="0.3"/>
      <path d="M650 252 L672 252" stroke-width="0.7"/>
      <path d="M656 252 L652 278 L661 288 L670 278 L666 252 Z" stroke-width="0.9"/>
      <path d="M661 256 L661 282" stroke-width="0.3"/>
    </g>
    <text x="583" y="190" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">徇於市</text>
    <text x="696" y="240" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">匕首</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「車裂臣以徇於市」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「而殺蘇秦者果自出，齊王因而誅之」</text>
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
        {"k": "一　六國相印", "say": "於是六國從合而并力焉。蘇秦為從約長，并相六國。……蘇秦喟然嘆曰：「此一人之身，富貴則親戚畏懼之，貧賤則輕易之，況眾人乎！且使我有雒陽負郭田二頃，吾豈能佩六國相印乎！」"},
        {"k": "二　負郭田二頃", "say": "兄弟嫂妹妻妾竊皆笑之，曰：「周人之俗，治產業，力工商，逐什二以為務。今子釋本而事口舌，困，不亦宜乎！」……且使我有雒陽負郭田二頃，吾豈能佩六國相印乎！"},
        {"k": "三　烏喙", "say": "蘇秦曰：「臣聞饑人所以饑而不食烏喙者，為其愈充腹而與餓死同患也。今燕雖弱小，即秦王之少婿也。大王利其十城而長與彊秦為仇。」……王曰：「善。」於是乃歸燕之十城。"},
    ]
    return page("三物", "列傳九　蘇秦列傳　六國相印　負郭田　烏喙", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：六国相印·负郭田二顷·乌喙")


def b():
    d = [
        {"k": "一　說秦不用", "say": "乃西至秦。秦孝公卒。說惠王曰：「秦四塞之國……此天府也。以秦士民之眾，兵法之教，可以吞天下，稱帝而治。」秦王曰：「毛羽未成，不可以高蜚；文理未明，不可以并兼。」方誅商鞅，疾辯士，弗用。"},
        {"k": "二　投從約書", "say": "蘇秦既約六國從親，歸趙，趙肅侯封為武安君，乃投從約書於秦。秦兵不敢闚函谷關十五年。"},
        {"k": "三　車裂以徇", "say": "蘇秦且死，乃謂齊王曰：「臣即死，車裂臣以徇於市，曰『蘇秦為燕作亂於齊』，如此則臣之賊必得矣。」於是如其言，而殺蘇秦者果自出，齊王因而誅之。"},
    ]
    return page("三事", "列傳九　蘇秦列傳　說秦不用　投從約書　車裂以徇", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：说秦不用·投从约书·车裂以徇")


FIGS = {
    "sh069-a-sanwu": a,
    "sh069-b-sanshi": b,
}
