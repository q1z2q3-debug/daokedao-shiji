# -*- coding: utf-8 -*-
"""SH082《田单列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鐵籠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M60 246 L200 246 L200 266 L60 266 Z"/>
      <path d="M60 246 L50 256 L60 266" stroke-width="0.6"/>
      <path d="M96 246 L96 266 M136 246 L136 266" stroke-width="0.3"/>
      <path d="M64 256 L196 256" stroke-width="0.3"/>
      <path d="M200 238 L244 238 M200 274 L244 274 M200 238 L200 274 M244 238 L244 274"/>
      <path d="M244 238 L252 246 L252 264 L244 274" stroke-width="0.5"/>
      <path d="M204 244 L238 244 M204 250 L238 250 M204 262 L238 262 M204 268 L238 268" stroke-width="0.4"/>
      <path d="M206 238 L206 274 M216 238 L216 274 M228 238 L228 274" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「斷其車軸末而傅鐵籠」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">先讓自己不死</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　葦束</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M356 288 L372 210 M368 288 L378 214 M380 288 L384 222 M388 288 L390 232"/>
      <path d="M358 240 L384 240 M360 250 L386 250 M362 264 L388 264" stroke-width="0.6"/>
      <path d="M352 272 Q380 264 392 274" stroke-width="0.7"/>
      <path d="M352 280 Q380 274 394 282" stroke-width="0.5"/>
      <path d="M372 212 Q360 194 370 182 Q376 190 376 180 Q384 194 372 212" stroke-width="0.8"/>
      <path d="M368 184 Q358 168 364 152 M376 184 Q386 168 380 150 M372 180 Q372 164 372 148" stroke-width="0.45"/>
      <path d="M362 176 Q358 164 354 156 M382 176 Q386 164 390 156" stroke-width="0.35"/>
      <path d="M370 210 L362 214 M374 212 L382 208" stroke-width="0.4"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「灌脂束葦於尾，燒其端」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一束之火，換一國之復</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　銅器</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M566 214 L622 214 M562 220 L626 220"/>
      <path d="M566 220 Q548 250 574 282 L614 282 Q640 250 622 220"/>
      <path d="M566 240 Q594 250 622 240" stroke-width="0.4"/>
      <path d="M562 220 Q550 232 556 244 M626 220 Q638 232 632 244" stroke-width="0.7"/>
      <path d="M574 282 L574 290 M614 282 L614 290" stroke-width="0.5"/>
      <path d="M648 240 L678 240 L678 262 L648 262 Z"/>
      <path d="M678 248 L694 244 L694 258 L678 254" stroke-width="0.8"/>
      <path d="M646 288 L672 268" stroke-width="0.4"/>
      <path d="M652 236 Q640 216 656 200 M664 236 Q660 212 672 200 M676 238 Q686 220 690 208" stroke-width="0.4"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「老弱皆擊銅器為聲」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">鍋碗也是兵器</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　神師</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M78 288 L78 262 L150 262 L150 288"/>
      <path d="M78 262 L78 254 L150 254 L150 262"/>
      <path d="M92 254 Q92 240 106 240 Q120 240 120 254"/>
      <path d="M106 240 L106 232 L100 226 L112 226"/>
      <path d="M106 232 L106 254" stroke-width="0.4"/>
      <path d="M132 254 Q132 242 144 242 Q156 242 156 254"/>
      <path d="M144 242 L144 234 L138 228 L150 228"/>
      <path d="M144 234 L144 254" stroke-width="0.4"/>
      <path d="M170 288 L170 268 L214 268 L214 288"/>
      <path d="M170 268 L170 260 L214 260 L214 268"/>
      <path d="M180 260 Q180 248 192 248 Q204 248 204 260"/>
      <path d="M192 248 L192 240 L186 234 L198 234"/>
      <path d="M56 180 Q64 170 72 178 Q64 176 64 182"/>
      <path d="M96 150 Q108 138 120 150 Q112 144 112 154"/>
      <path d="M148 170 Q156 160 164 170 Q157 165 156 174"/>
      <path d="M184 142 Q196 130 208 142 Q200 136 200 146"/>
      <path d="M112 208 Q120 198 128 208 Q120 202 120 212"/>
      <path d="M172 196 Q180 186 188 196 Q180 190 180 200"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「食必祭其先祖於庭，飛鳥翔舞下食」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">眾心已憊，所需者一信</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　掘冢</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M296 288 Q342 226 388 288"/>
      <path d="M310 288 Q342 262 374 288" stroke-width="0.4"/>
      <path d="M346 258 L346 216 Q354 208 362 216 L362 258 Z"/>
      <path d="M350 228 L358 228 M350 236 L358 236 M350 244 L358 244" stroke-width="0.3"/>
      <path d="M320 288 L400 288" stroke-width="0.3"/>
      <path d="M418 288 L444 288 L452 282 M444 288 L452 294" stroke-width="0.5"/>
      <path d="M452 216 L428 282"/>
      <path d="M428 282 L414 284 L418 294 L432 290" stroke-width="0.7"/>
      <path d="M446 210 L458 218 L452 224 L440 216" stroke-width="0.6"/>
      <path d="M464 288 L464 252 M454 252 L474 252" stroke-width="0.6"/>
      <path d="M464 252 Q456 238 464 222 Q472 238 464 252" stroke-width="0.5"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「燕軍盡掘壟墓，燒死人」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">怒自十倍</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　火牛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M570 252 Q570 220 604 218 L618 218 Q650 222 650 252 Q650 276 620 278 L592 278 Q570 276 570 252 Z"/>
      <path d="M570 252 L548 244 Q532 236 534 218 L558 210 L572 232"/>
      <path d="M534 218 L520 214 M534 226 L520 228" stroke-width="0.6"/>
      <path d="M520 220 L514 222" stroke-width="0.4"/>
      <circle cx="550" cy="230" r="2"/>
      <path d="M540 216 L532 198 M558 212 L562 194" stroke-width="0.8"/>
      <path d="M532 198 L524 196 M562 194 L558 188" stroke-width="0.4"/>
      <path d="M582 240 Q592 230 604 240 Q614 230 622 240" stroke-width="0.5"/>
      <path d="M590 258 Q600 252 610 258 Q618 252 624 258" stroke-width="0.4"/>
      <path d="M578 278 L574 292 M600 279 L600 292 M622 278 L624 292 M640 274 L644 292" stroke-width="0.7"/>
      <path d="M574 292 L580 292 M600 292 L606 292 M624 292 L630 292 M644 292 L650 292" stroke-width="0.4"/>
      <path d="M650 246 L668 238 Q680 232 686 242" stroke-width="0.8"/>
      <path d="M686 242 Q698 230 692 214 Q702 230 700 250" stroke-width="0.5"/>
      <path d="M692 214 Q688 200 696 188 M700 250 Q706 262 700 272" stroke-width="0.4"/>
      <path d="M676 288 L676 246 L700 246 L700 288" stroke-width="0.6"/>
      <path d="M680 288 L680 266 L690 266 L690 288" stroke-width="0.4"/>
      <path d="M676 246 L676 240 L682 240 L682 246" stroke-width="0.4"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「牛尾熱，怒而奔燕軍」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以形駭目·以物代兵·以聲奪氣</text>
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
        {"k": "一　鐵籠", "say": "「令其宗人盡斷其車軸末而傅鐵籠……唯田單宗人以鐵籠故得脫，東保即墨。」——全篇之奇，先起於一根車軸。"},
        {"k": "二　葦束", "say": "「束兵刃於其角，而灌脂束葦於尾，燒其端。」——葦束灌脂，是火之器；牛是火之身。"},
        {"k": "三　銅器", "say": "「城中鼓譟從之，老弱皆擊銅器為聲，聲動天地。」——一城之鍋碗，皆為戰鼓。"},
    ]
    return page("三物", "列傳二十二　田單列傳　鐵籠　葦束　銅器", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：鐵籠·葦束·銅器")


def b():
    d = [
        {"k": "一　神師", "say": "「乃令城中人食必祭其先祖於庭，飛鳥悉翔舞城中下食……田單因宣言曰：『神來下教我。』」"},
        {"k": "二　掘冢", "say": "「吾懼燕人掘吾城外冢墓，僇先人，可為寒心。」燕軍盡掘壟墓，燒死人。即墨人……皆涕泣，俱欲出戰，怒自十倍。"},
        {"k": "三　火牛", "say": "「牛尾熱，怒而奔燕軍，燕軍夜大驚……所觸盡死傷。」"},
    ]
    return page("三事", "列傳二十二　田單列傳　神師　掘冢　火牛", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：神師·掘冢·火牛")


FIGS = {
    "sh082-a-sanwu": a,
    "sh082-b-sanshi": b,
}
