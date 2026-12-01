# -*- coding: utf-8 -*-
"""SH078《春申君列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　玳簪</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M64 262 L146 262 M64 272 L146 272" stroke-width="1"/>
      <path d="M64 262 L64 272" stroke-width="0.9"/>
      <path d="M146 262 Q156 254 168 258 L164 268 Q154 278 146 272" stroke-width="1.1"/>
      <path d="M164 268 Q174 272 176 260" stroke-width="0.9"/>
      <circle cx="178" cy="254" r="4.5" stroke-width="0.9"/>
      <path d="M64 267 L48 267" stroke-width="0.8"/>
      <path d="M48 267 L42 262" stroke-width="0.5"/>
      <path d="M100 262 L100 272 M124 262 L124 272" stroke-width="0.3"/>
      <path d="M70 267 L88 267 M132 267 L142 267" stroke-width="0.25"/>
    </g>
    <text x="168" y="242" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">玳瑁頭</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「為玳簪，刀劍室以珠玉飾之」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一支簪，是赵使的全部家当</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　珠履</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M302 280 Q336 292 372 268 Q386 256 392 240" stroke-width="0.8"/>
      <circle cx="310" cy="276" r="5.5" stroke-width="1"/>
      <circle cx="325" cy="283" r="5.5" stroke-width="1"/>
      <circle cx="340" cy="285" r="5.5" stroke-width="1"/>
      <circle cx="355" cy="281" r="5.5" stroke-width="1"/>
      <circle cx="368" cy="272" r="5.5" stroke-width="1"/>
      <circle cx="379" cy="259" r="5" stroke-width="1"/>
      <circle cx="387" cy="245" r="4.5" stroke-width="1"/>
      <path d="M306 273 Q308 276 306 279" stroke-width="0.3"/>
      <path d="M321 280 Q323 283 321 286" stroke-width="0.3"/>
      <path d="M336 282 Q338 285 336 288" stroke-width="0.3"/>
      <path d="M351 278 Q353 281 351 284" stroke-width="0.3"/>
      <path d="M364 269 Q366 272 364 275" stroke-width="0.3"/>
    </g>
    <text x="404" y="238" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">珠</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「其上客皆躡珠履以見趙使」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">三千客的用处，全在一双鞋上</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　相印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M572 246 L640 246 L640 286 L572 286 Z" stroke-width="1.2"/>
      <path d="M576 250 L636 250 L636 282 L576 282 Z" stroke-width="0.5"/>
      <path d="M592 246 L602 228 L616 228 L626 246" stroke-width="1.1"/>
      <path d="M600 228 L600 246 M618 228 L618 246" stroke-width="0.4"/>
      <path d="M596 244 L622 244" stroke-width="0.5"/>
      <path d="M576 262 L636 262" stroke-width="0.3"/>
    </g>
    <text x="606" y="278" font-size="12" fill="#8C2E23" text-anchor="middle" stroke="none">相</text>
    <text x="606" y="216" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">覆斗紐</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「何以保相印江東之封乎」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">二十五年，就为这一方印</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　上書止兵</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M64 236 Q54 252 58 268 Q54 282 64 288" stroke-width="1"/>
      <path d="M64 240 Q59 252 62 264 Q60 276 66 284" stroke-width="0.5"/>
      <path d="M66 236 L66 288" stroke-width="1"/>
      <path d="M78 234 L78 288 M90 234 L90 288 M102 234 L102 288 M114 234 L114 288
            M126 234 L126 288 M138 234 L138 288 M150 234 L150 288 M162 234 L162 288
            M174 234 L174 288 M186 234 L186 288 M196 234 L196 288" stroke-width="1.1"/>
      <path d="M70 248 L196 248 M70 272 L196 272" stroke-width="0.9"/>
      <path d="M84 256 L94 256 M84 264 L94 264 M110 256 L120 256 M110 264 L120 264
            M138 256 L148 256 M138 264 L148 264 M166 256 L176 256 M166 264 L176 264" stroke-width="0.35"/>
    </g>
    <text x="146" y="222" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">書</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「歇乃上書說秦昭王」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一封信，退了一场兵</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　變服出關</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M290 288 L290 218 L342 218 L342 288" stroke-width="1.1"/>
      <path d="M286 218 L346 218" stroke-width="1.3"/>
      <path d="M294 288 L294 228 L318 233 L318 288" stroke-width="0.8"/>
      <path d="M338 288 L338 228 L322 233 L322 288" stroke-width="0.8"/>
      <path d="M298 284 L298 242 M334 284 L334 242" stroke-width="0.3"/>
      <circle cx="404" cy="266" r="15" stroke-width="1.2"/>
      <circle cx="404" cy="266" r="2.4" stroke-width="0.5"/>
      <path d="M382 232 L424 232 L421 254 L385 254 Z" stroke-width="1"/>
      <path d="M382 232 L382 254 M424 232 L424 254" stroke-width="0.8"/>
      <path d="M404 232 L404 208" stroke-width="0.9"/>
      <path d="M388 208 Q404 198 420 208" stroke-width="1"/>
      <path d="M388 208 L386 214 M420 208 L422 214" stroke-width="0.4"/>
      <path d="M380 260 L422 260" stroke-width="0.5"/>
      <path d="M366 250 L346 262" stroke-width="0.9"/>
    </g>
    <text x="312" y="210" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">關</text>
    <text x="404" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">車</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「變衣服為楚使者御以出關」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一国储君，去当赶车人</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　棘門</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M528 288 L528 216 L578 216 L578 288" stroke-width="1.1"/>
      <path d="M524 216 L582 216" stroke-width="1.3"/>
      <path d="M532 288 L532 228 L554 233 L554 288" stroke-width="0.8"/>
      <path d="M574 288 L574 228 L558 233 L558 288" stroke-width="0.8"/>
      <path d="M528 210 L532 202 M534 210 L538 201 M540 210 L544 202" stroke-width="0.4"/>
      <path d="M600 288 L632 218" stroke-width="1.4"/>
      <path d="M632 218 L638 202 L646 220" stroke-width="1.1"/>
      <path d="M630 226 L646 222 L646 232 L632 234" stroke-width="1"/>
      <path d="M612 288 L646 218" stroke-width="1.4"/>
      <path d="M646 218 L652 202 L660 220" stroke-width="1.1"/>
      <path d="M644 226 L660 222 L660 232 L646 234" stroke-width="1"/>
      <path d="M648 220 L656 208" stroke-width="1.2"/>
      <path d="M642 224 L656 226" stroke-width="0.8"/>
      <path d="M672 250 L672 238 L686 230 L700 234 L698 250 Z" stroke-width="0.9"/>
      <path d="M700 236 Q710 240 714 250" stroke-width="0.45"/>
      <path d="M674 262 L700 258" stroke-width="0.5"/>
    </g>
    <text x="552" y="208" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">棘門</text>
    <text x="626" y="204" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">戟</text>
    <text x="684" y="222" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">冠</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「伏死士於棘門之內，斬其頭，投之棘門外」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">他自己走进去</text>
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
        {"k": "一　玳簪", "say": "「赵平原君使人于春申君，春申君舍之于上舍。赵使欲夸楚，为玳簪，刀剑室以珠玉饰之，请命春申君客。」"},
        {"k": "二　珠履", "say": "「春申君客三千余人，其上客皆蹑珠履以见赵使，赵使大惭。」三千客的用处，全在让一个人惭愧。"},
        {"k": "三　相印", "say": "「君贵用事久，多失礼于王兄弟，兄弟诚立，祸且及身，何以保相印江东之封乎？」——劝他进孕妇的那一番话，用的就是这一方印。"},
    ]
    return page("三物", "列傳十八　春申君列傳　玳簪　珠履　相印", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：玳簪·珠履·相印")


def b():
    d = [
        {"k": "一　上书止兵", "say": "「歇乃上书说秦昭王曰：『天下莫强于秦、楚……』」「昭王曰：『善。』于是乃止白起而谢韩、魏，发使赂楚，约为与国。」"},
        {"k": "二　变服出关", "say": "「楚太子因变衣服为楚使者御以出关，而黄歇守舍，常为谢病……歇乃自言秦昭王曰：『楚太子已归，出远矣。歇当死，愿赐死。』」"},
        {"k": "三　棘门", "say": "「李园果先入，伏死士于棘门之内。春申君入棘门，园死士侠刺春申君，斩其头，投之棘门之外。」后十七日。"},
    ]
    return page("三事", "列傳十八　春申君列傳　上書止兵　變服出關　棘門之死", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：上書止兵·變服出關·棘門之死")


FIGS = {
    "sh078-a-sanwu": a,
    "sh078-b-sanshi": b,
}
