# -*- coding: utf-8 -*-
"""SH080《乐毅列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　符節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M120 288 L120 168"/>
      <path d="M108 288 L132 288" stroke-width="0.6"/>
      <path d="M114 258 Q120 254 126 258 M114 258 L114 262 M126 258 L126 262" stroke-width="0.6"/>
      <path d="M114 224 Q120 220 126 224 M114 224 L114 228 M126 224 L126 228" stroke-width="0.6"/>
      <path d="M112 166 Q120 158 128 166" stroke-width="0.9"/>
      <path d="M120 168 L120 148"/>
      <path d="M120 148 L112 156 L110 172 L114 188 L120 198 L126 188 L130 172 L128 156 Z" stroke-width="0.7"/>
      <path d="M114 162 L116 180 M120 160 L120 192 M126 162 L124 180" stroke-width="0.3"/>
      <path d="M110 172 L104 186 M114 188 L108 198 M120 198 L120 208 M126 188 L132 198 M130 172 L136 186" stroke-width="0.45"/>
      <path d="M112 148 L128 148" stroke-width="0.6"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「具符節南使臣於趙」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一節在手，五國之兵可合</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　昌國君印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M340 250 L428 250 L428 288 L340 288 Z"/>
      <path d="M340 258 L428 258" stroke-width="0.5"/>
      <path d="M358 250 L364 230 L404 230 L410 250"/>
      <path d="M364 230 L370 220 L398 220 L404 230" stroke-width="0.9"/>
    </g>
    <text x="384" y="282" text-anchor="middle" font-size="17" fill="#8C2E23" stroke="none">昌</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「封樂毅於昌國，號昌國君」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">功之極，亦隙之始</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鴟夷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M594 288 Q568 250 588 212 Q600 200 619 196 Q638 200 650 212 Q670 250 644 288 Z"/>
      <path d="M598 220 Q619 226 640 220" stroke-width="0.3"/>
      <path d="M590 248 Q619 258 648 248" stroke-width="0.3"/>
      <path d="M592 272 Q619 282 646 272" stroke-width="0.3"/>
      <circle cx="619" cy="192" r="4"/>
      <path d="M615 189 L604 176 M623 189 L634 176" stroke-width="0.5"/>
      <path d="M584 246 Q619 256 654 246" stroke-width="0.3"/>
      <path d="M588 274 Q619 284 650 274" stroke-width="0.3"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「賜之鴟夷而浮之江」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">善始者未必善終</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　濟西之師</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M64 288 L64 196 M64 202 L86 206 L86 222 L64 218 Z"/>
      <path d="M98 288 L98 174 M98 180 L124 185 L124 204 L98 199 Z"/>
      <path d="M136 288 L136 158 M136 164 L160 169 L160 186 L136 181 Z"/>
      <path d="M172 288 L172 188 M172 194 L198 199 L198 216 L172 211 Z"/>
      <path d="M208 288 L208 214 M208 220 L228 224 L228 238 L208 234 Z"/>
      <path d="M64 196 L70 186 M98 174 L106 164 M136 158 L142 148 M172 188 L180 178 M208 214 L214 204" stroke-width="0.5"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「并護五國之兵以伐齊」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不以一燕搏一齊</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　二城不下</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M296 288 L296 234 L350 234 L350 288"/>
      <path d="M296 234 L296 224 L306 224 L306 234 M316 234 L316 224 L326 224 L326 234 M336 234 L336 224 L346 224 L346 234" stroke-width="0.6"/>
      <path d="M316 288 L316 262 Q324 254 332 262 L332 288"/>
      <path d="M368 288 L368 244 L428 244 L428 288"/>
      <path d="M368 244 L368 234 L378 234 L378 244 M388 244 L388 234 L398 234 L398 244 M408 244 L408 234 L418 234 L418 244" stroke-width="0.6"/>
      <path d="M392 288 L392 268 Q400 260 408 268 L408 288"/>
      <path d="M440 288 L452 252 L464 240 L476 252 L488 288"/>
      <path d="M464 240 L464 228 M464 228 L474 232" stroke-width="0.6"/>
      <path d="M455 288 L464 266 L473 288" stroke-width="0.5"/>
      <path d="M452 254 L476 254" stroke-width="0.4"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「唯獨莒、即墨未服」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">七十餘城之功，裂於兩城</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　報書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M552 206 L660 206 L660 288 L552 288 Z"/>
      <path d="M552 224 L660 224 M552 268 L660 268" stroke-width="0.6"/>
      <path d="M564 206 L564 288 M576 206 L576 288 M588 206 L588 288 M600 206 L600 288 M612 206 L612 288 M624 206 L624 288 M636 206 L636 288 M648 206 L648 288" stroke-width="0.35"/>
      <path d="M566 244 L582 244 M588 244 L606 244 M612 244 L630 244" stroke-width="0.8"/>
      <path d="M568 254 L590 254 M596 254 L620 254 M626 254 L640 254" stroke-width="0.4"/>
      <path d="M675 288 L689 288 L689 280 L675 280 Z"/>
      <path d="M676 280 L676 250 L688 250 L688 280 Z"/>
      <path d="M676 250 Q682 244 688 250"/>
      <path d="M682 244 Q676 236 679 226 Q685 232 682 244"/>
      <path d="M671 288 L693 288" stroke-width="0.5"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「樂毅報遺燕惠王書」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不辯其叛，辯其所以去</text>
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
        {"k": "一　符節", "say": "「先王以為然，具符節南使臣於趙。」——一節之重，不在其身，在諸侯之約。"},
        {"k": "二　昌國君印", "say": "「燕昭王親至濟上勞軍，封樂毅於昌國，號曰昌國君。」——封之極，亦疑之所自生。"},
        {"k": "三　鴟夷", "say": "「夫差弗是也，賜之鴟夷而浮之江。」——伍子胥之忠，死於一疑；與樂毅同形。"},
    ]
    return page("三物", "列傳二十　樂毅列傳　符節　昌國君印　鴟夷", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：符節·昌國君印·鴟夷")


def b():
    d = [
        {"k": "一　濟西之師", "say": "「樂毅還報，燕昭王悉起兵，使樂毅為上將軍，趙惠文王以相國印授樂毅。樂毅于是并護五國之兵以伐齊，破之濟西。」"},
        {"k": "二　二城不下", "say": "「樂毅留徇齊五歲，下齊七十餘城，皆為郡縣以屬燕，唯獨莒、即墨未服。」——此二城，卽田單反間之柄。"},
        {"k": "三　報書", "say": "「臣聞古之君子，交絕不出惡聲；忠臣去國，不絜其名。」——一紙書，令蒯通、主父偃廢書而泣。"},
    ]
    return page("三事", "列傳二十　樂毅列傳　濟西之師　二城不下　報書", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：濟西之師·二城不下·報書")


FIGS = {
    "sh080-a-sanwu": a,
    "sh080-b-sanshi": b,
}
