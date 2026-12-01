# -*- coding: utf-8 -*-
"""SH071《樗里子甘茂列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　智囊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M112 206 Q88 232 94 256 Q102 280 142 282 Q182 280 190 256 Q196 232 172 206" stroke-width="1.3"/>
      <path d="M112 206 L124 196 M172 206 L160 196" stroke-width="1.1"/>
      <path d="M124 196 L160 196" stroke-width="1.1"/>
      <path d="M124 196 L124 206 M160 196 L160 206" stroke-width="0.7"/>
      <path d="M120 210 L164 204" stroke-width="1.4"/>
      <path d="M164 202 L172 196 L176 202" stroke-width="0.7"/>
      <path d="M108 240 Q116 258 112 274 M176 240 Q168 258 172 274" stroke-width="0.35"/>
    </g>
    <text x="146" y="164" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">智囊</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「樗里子滑稽多智，秦人號曰智囊」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">腦子被裝進一隻袋子</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　息壤之盟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M320 272 Q380 292 440 272" stroke-width="1.1"/>
      <path d="M314 272 L446 272" stroke-width="0.7"/>
      <rect x="330" y="206" width="94" height="46" stroke-width="1"/>
      <path d="M340 218 L414 218 M340 232 L414 232 M340 244 L406 244" stroke-width="0.4"/>
      <rect x="318" y="202" width="10" height="54" rx="3" stroke-width="0.9"/>
      <rect x="426" y="202" width="10" height="54" rx="3" stroke-width="0.9"/>
      <path d="M318 202 L318 256 M430 202 L430 256" stroke-width="0.4"/>
    </g>
    <text x="370" y="200" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">盟書</text>
    <text x="456" y="268" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">盤</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「寡人不聽也，請與子盟」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">信寫在書上，書放在盤上</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　上卿印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <rect x="586" y="268" width="72" height="14" stroke-width="0.9"/>
      <rect x="596" y="222" width="52" height="46" stroke-width="1"/>
      <path d="M602 232 L642 232 M602 243 L638 243 M602 254 L642 254" stroke-width="0.4"/>
      <rect x="614" y="204" width="16" height="18" stroke-width="0.8"/>
      <circle cx="622" cy="213" r="3.4" stroke-width="0.5"/>
    </g>
    <text x="622" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">上卿</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃封甘羅以為上卿」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">十二歲的人，拿的是上卿之印</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　車百乘入周</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <circle cx="86" cy="270" r="12" stroke-width="1"/>
      <circle cx="134" cy="270" r="12" stroke-width="1"/>
      <path d="M74 270 L98 270 M86 258 L86 282 M79 262 L93 278 M93 262 L79 278" stroke-width="0.3"/>
      <path d="M122 270 L146 270 M134 258 L134 282 M127 262 L141 278 M141 262 L127 278" stroke-width="0.3"/>
      <rect x="80" y="234" width="62" height="26" stroke-width="1"/>
      <path d="M86 240 L136 240 M86 254 L136 254" stroke-width="0.35"/>
      <path d="M80 244 L58 248" stroke-width="1.2"/>
      <path d="M58 240 L58 256" stroke-width="0.9"/>
      <path d="M166 288 L166 200" stroke-width="1.2"/>
      <path d="M166 186 L172 200 L160 200 Z" stroke-width="0.9"/>
      <path d="M166 206 L184 206 L188 210 L184 214 L166 214" stroke-width="0.9"/>
      <path d="M166 214 L166 224" stroke-width="0.7"/>
      <path d="M162 288 L170 288" stroke-width="0.6"/>
      <path d="M198 266 L246 266" stroke-width="1.3"/>
      <path d="M246 246 Q236 266 246 286" stroke-width="1"/>
      <path d="M246 246 L246 286" stroke-width="0.5"/>
      <path d="M214 262 L214 252 M214 252 L224 252" stroke-width="0.6"/>
      <path d="M198 262 L198 270" stroke-width="0.6"/>
    </g>
    <text x="110" y="226" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">車</text>
    <text x="156" y="186" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">戟</text>
    <text x="228" y="232" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">弩</text>
    <text x="134" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「長戟居前，強弩在後」</text>
    <text x="134" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「名曰衛疾，而實囚之」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　曾參三告</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M298 288 L298 214 M298 214 L398 214 M398 214 L398 288" stroke-width="1.1"/>
      <path d="M298 240 L398 240" stroke-width="0.7"/>
      <path d="M310 242 L310 284 M326 242 L326 284 M342 242 L342 284 M358 242 L358 284 M374 242 L374 284" stroke-width="0.45"/>

      <path d="M298 214 L282 208 M398 214 L414 208" stroke-width="0.5"/>
      <path d="M322 282 Q336 272 350 282 Q336 288 322 282" stroke-width="0.9"/>
      <path d="M404 288 L404 190 L452 190 L452 288" stroke-width="1"/>
      <path d="M404 206 L452 206 M404 224 L452 224 M404 242 L452 242" stroke-width="0.45"/>
      <path d="M412 206 L412 224 M428 206 L428 224 M444 206 L444 224 M408 224 L408 242 M420 224 L420 242 M436 224 L436 242" stroke-width="0.3"/>
      <path d="M404 190 L396 184 M452 190 L460 184" stroke-width="0.5"/>
    </g>
    <text x="344" y="204" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">機</text>
    <text x="336" y="300" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">杼</text>
    <text x="428" y="182" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">牆</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「其母投杼下機，踰牆而走」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">三個人說同一句話，母親就不信兒子</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　五城廣河間</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <rect x="528" y="248" width="34" height="40" stroke-width="0.7"/>
      <path d="M528 248 L528 240 L538 240 L538 248 L548 248 L548 240 L558 240 L558 248 L562 248" stroke-width="0.5"/>
      <rect x="566" y="248" width="34" height="40" stroke-width="0.7"/>
      <path d="M566 248 L566 240 L576 240 L576 248 L586 248 L586 240 L596 240 L596 248 L600 248" stroke-width="0.5"/>
      <rect x="604" y="248" width="34" height="40" stroke-width="0.7"/>
      <path d="M604 248 L604 240 L614 240 L614 248 L624 248 L624 240 L634 240 L634 248 L638 248" stroke-width="0.5"/>
      <rect x="642" y="248" width="34" height="40" stroke-width="0.7"/>
      <path d="M642 248 L642 240 L652 240 L652 248 L662 248 L662 240 L672 240 L672 248 L676 248" stroke-width="0.5"/>
      <rect x="680" y="248" width="30" height="40" stroke-width="0.7"/>
      <path d="M680 248 L680 240 L690 240 L690 248 L700 248 L700 240 L710 240 L710 248" stroke-width="0.5"/>
      <path d="M536 264 L536 280 M574 264 L574 280 M612 264 L612 280 M650 264 L650 280 M688 264 L688 280" stroke-width="0.4"/>

    </g>
    <text x="619" y="212" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">五城</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「趙王立自割五城以廣河閒」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">五城買一句話，一句話換十一城</text>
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
        {"k": "一　智囊", "say": "「樗里子者，名疾，秦惠王之弟也，与惠王异母。母，韩女也。樗里子滑稽多智，秦人号曰『智囊』。」"},
        {"k": "二　息壤之盟", "say": "「王曰：『寡人不听也，请与子盟。』卒使丞相甘茂将兵伐宜阳。五月而不拔……甘茂曰：『息壤在彼。』王曰：『有之。』因大悉起兵。」"},
        {"k": "三　上卿印", "say": "「甘罗还报秦，乃封甘罗以为上卿，复以始甘茂田宅赐之。」"},
    ]
    return page("三物", "列傳十一　樗里子甘茂列傳　智囊　息壤之盟　上卿印", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：智囊·息壤之盟·上卿印")


def b():
    d = [
        {"k": "一　車百乘入周", "say": "「使樗里子以车百乘入周。周以卒迎之，意甚敬。……周以仇犹、蔡观焉，故使长戟居前，强弩在后，名曰卫疾，而实囚之。」"},
        {"k": "二　曾參三告", "say": "「昔曾参之处费，鲁人有与曾参同姓名者杀人，人告其母曰『曾参杀人』，其母织自若也。顷之，一人又告之……顷又一人告之，其母投杼下机，逾墙而走。」"},
        {"k": "三　五城廣河間", "say": "「王不如赍臣五城以广河间，请归燕太子，与强赵攻弱燕。」赵王立自割五城以广河间。……赵攻燕，得上谷三十城，令秦有十一。"},
    ]
    return page("三事", "列傳十一　樗里子甘茂列傳　車百乘入周　曾參三告　五城廣河間", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：車百乘入周·曾參三告·五城廣河間")


FIGS = {
    "sh071-a-sanwu": a,
    "sh071-b-sanshi": b,
}
