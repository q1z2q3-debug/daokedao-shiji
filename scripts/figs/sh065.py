# -*- coding: utf-8 -*-
"""SH065《孙子吴起列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　十三篇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M84 286 L84 206 M96 286 L96 202 M108 286 L108 206 M120 286 L120 202 M132 286 L132 206 M144 286 L144 202 M156 286 L156 206" stroke-width="0.9"/>
      <path d="M76 216 L164 216 M76 240 L164 240" stroke-width="0.6"/>
      <path d="M76 216 Q72 214 76 212 M164 216 Q168 214 164 212" stroke-width="0.4"/>
      <path d="M88 250 L152 250 M88 262 L152 262 M88 274 L138 274" stroke-width="0.4"/>
      <path d="M176 286 L206 286 L206 268 L176 268 Z" stroke-width="0.7"/>
      <path d="M180 268 L180 258 M190 268 L190 258 M200 268 L200 258" stroke-width="0.3"/>
    </g>
    <text x="120" y="196" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">十三篇</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「子之十三篇，吾盡觀之矣」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">世俗所稱師旅，皆道孫子十三篇</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　灶</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M300 288 L300 268 Q312 258 324 268 L324 288" stroke-width="1"/>
      <path d="M304 272 L320 272" stroke-width="0.3"/>
      <path d="M300 258 L296 246 M306 256 L304 242 M316 256 L318 244 M322 258 L326 248" stroke-width="0.4"/>
      <path d="M348 288 L348 272 Q357 264 366 272 L366 288" stroke-width="1"/>
      <path d="M351 276 L363 276" stroke-width="0.3"/>
      <path d="M348 264 L345 254 M354 262 L352 250 M362 264 L364 254" stroke-width="0.3"/>
      <path d="M390 288 L390 278 Q397 272 404 278 L404 288" stroke-width="1"/>
      <path d="M390 272 L389 264 M398 270 L397 262" stroke-width="0.3"/>
      <path d="M300 288 L324 288 M348 288 L366 288 M390 288 L404 288" stroke-width="0.2"/>
      <path d="M430 288 L430 250 L444 250 L444 288" stroke-width="0.5"/>
      <path d="M430 258 L444 258" stroke-width="0.3"/>
    </g>
    <text x="312" y="236" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">十萬</text>
    <text x="357" y="244" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">五萬</text>
    <text x="397" y="258" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">三萬</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">使齊軍入魏地為十萬灶，明日五萬，又明日三萬</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「我固知齊軍怯，入吾地三日，士卒亡者過半矣」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　舟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 276 L716 276" stroke-width="0.5"/>
      <path d="M528 232 L556 190 L584 232 Z" stroke-width="0.8"/>
      <path d="M566 232 L594 198 L622 232 Z" stroke-width="0.7"/>
      <path d="M546 214 L558 214 M584 220 L596 220" stroke-width="0.3"/>
      <path d="M540 236 L716 236" stroke-width="0.4"/>
      <path d="M548 262 Q548 276 562 278 Q582 282 602 278 Q616 276 616 262" stroke-width="1"/>
      <path d="M544 260 L548 262 M616 262 L620 260" stroke-width="0.6"/>
      <path d="M548 262 L616 262" stroke-width="0.8"/>
      <path d="M566 262 L558 250" stroke-width="0.5"/>
      <path d="M640 268 L676 268" stroke-width="0.3" stroke-dasharray="7 6"/>
      <path d="M646 276 L690 276" stroke-width="0.3" stroke-dasharray="6 7"/>
      <path d="M520 284 L716 284" stroke-width="0.3" stroke-dasharray="4 5"/>
    </g>
    <text x="576" y="182" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">山河</text>
    <text x="524" y="258" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">舟</text>
    <text x="616" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">武侯浮西河而下：「美哉乎山河之固」</text>
    <text x="616" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「在德不在險」「舟中之人盡為敵國也」</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　教戰</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M112 288 L112 216" stroke-width="1"/>
      <path d="M112 216 L106 230 M112 216 L118 230" stroke-width="0.6"/>
      <path d="M112 226 Q132 218 134 232 L112 236" stroke-width="0.8"/>
      <path d="M152 288 L152 216" stroke-width="1"/>
      <path d="M152 214 L180 218 L178 240 L152 242 Z" stroke-width="0.9"/>
      <path d="M160 220 L158 238" stroke-width="0.3"/>
      <path d="M64 288 L64 240 L84 240 L84 288" stroke-width="0.9"/>
      <path d="M64 252 L84 252 M64 266 L84 266" stroke-width="0.3"/>
      <path d="M60 240 L88 240" stroke-width="0.5"/>
      <path d="M180 288 L212 288" stroke-width="0.5" stroke-dasharray="4 4"/>
    </g>
    <text x="120" y="204" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">戟</text>
    <text x="168" y="204" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">鈇鉞</text>
    <text x="74" y="230" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">臺</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「約束既布，乃設鈇鉞，即三令五申之」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「既已明而不如法者，吏士之罪也」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　白書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M366 288 L366 232 L368 210" stroke-width="1.2"/>
      <path d="M368 226 L348 208 M368 216 L392 198 M368 240 L344 232 M368 246 L392 228" stroke-width="0.7"/>
      <path d="M356 264 L380 264 L380 246 L356 246 Z" stroke-width="0.9"/>
      <path d="M360 254 L376 254 M360 260 L372 260" stroke-width="0.3"/>
      <path d="M312 272 L352 272" stroke-width="0.9"/>
      <path d="M352 258 Q362 272 352 286" stroke-width="0.8"/>
      <path d="M352 260 L336 272 M352 284 L336 272" stroke-width="0.3"/>
      <path d="M330 266 L346 272" stroke-width="0.4"/>
      <path d="M414 288 L450 288" stroke-width="0.4" stroke-dasharray="4 4"/>
      <path d="M420 280 L444 280 M424 272 L440 272" stroke-width="0.3"/>
    </g>
    <text x="368" y="190" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">樹</text>
    <text x="330" y="256" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">弩</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">斫大樹白而書之曰「龐涓死于此樹之下」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「暮見火舉而俱發」——龐涓自剄</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　伏尸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M552 288 L700 288" stroke-width="0.5" stroke-dasharray="5 5"/>
      <path d="M566 272 L688 272" stroke-width="0.9"/>
      <path d="M566 272 L566 280 M688 272 L688 280" stroke-width="0.5"/>
      <path d="M584 258 Q584 250 592 250 L664 250 Q672 250 672 258 L672 266 L584 266 Z" stroke-width="0.9"/>
      <path d="M592 250 L592 244 Q600 240 610 244" stroke-width="0.5"/>
      <path d="M612 240 Q624 234 640 240" stroke-width="0.7"/>
      <path d="M630 246 L652 242" stroke-width="0.4"/>
      <path d="M590 258 L590 264 M596 258 L596 264" stroke-width="0.3"/>
      <path d="M536 286 Q528 276 538 268 Q550 264 556 272 L556 286 Z" stroke-width="0.9"/>
      <circle cx="542" cy="258" r="4"/>
      <path d="M544 262 L566 266" stroke-width="0.5"/>
      <path d="M700 210 L716 228 M700 210 L706 226" stroke-width="0.6"/>
      <path d="M676 196 L700 214 M676 196 L682 212" stroke-width="0.6"/>
      <path d="M660 216 L684 234" stroke-width="0.6"/>
    </g>
    <text x="630" y="230" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">王尸</text>
    <text x="540" y="250" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">起</text>
    <text x="694" y="190" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">射</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「吳起走之王尸而伏之」，射起者并中王尸</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">坐射起而夷宗死者七十餘家</text>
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
        {"k": "一　十三篇", "say": "孙子武者，齐人也。以兵法见于吴王阖庐。阖庐曰：「子之十三篇，吾尽观之矣，可以小试勒兵乎？」对曰：「可。」世俗所称师旅，皆道孙子十三篇、吴起兵法，世多有，故弗论，论其行事所施设者。"},
        {"k": "二　灶", "say": "孙子谓田忌曰：「彼三晋之兵素悍勇而轻齐，齐号为怯，善战者因其势而利导之。使齐军入魏地为十万灶，明日为五万灶，又明日为三万灶。」庞涓行三日，大喜，曰：「我固知齐军怯，入吾地三日，士卒亡者过半矣。」"},
        {"k": "三　舟", "say": "魏武侯浮西河而下，中流，顾而谓吴起曰：「美哉乎山河之固，此魏国之宝也！」起对曰：「在德不在险。……若君不修德，舟中之人尽为敌国也。」"},
    ]
    return page("三物", "列传五　孫子吳起列傳　十三篇　灶　舟", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：十三篇·灶·舟")


def b():
    d = [
        {"k": "一　教战", "say": "约束既布，乃设鈇钺，即三令五申之。于是鼓之右，妇人大笑。孙子曰：「约束不明，申令不熟，将之罪也。」复三令五申而鼓之左，妇人复大笑。孙子曰：「约束不明，申令不熟，将之罪也；既已明而不如法者，吏士之罪也。」乃欲斩左右队长。"},
        {"k": "二　白书", "say": "孙子度其行，暮当至马陵。马陵道陜，而旁多阻隘，可伏兵，乃斫大树白而书之曰「庞涓死于此树之下」。于是令齐军善射者万弩，夹道而伏，期曰「暮见火举而俱发」。庞涓果夜至斫木下，见白书，乃钻火烛之。读其书未毕，齐军万弩俱发。"},
        {"k": "三　伏尸", "say": "及悼王死，宗室大臣作乱而攻吴起，吴起走之王尸而伏之。击起之徒因射刺吴起，并中悼王。悼王既葬，太子立，乃使令尹尽诛射吴起而并中王尸者。坐射起而夷宗死者七十余家。"},
    ]
    return page("三事", "列传五　孫子吳起列傳　教戰　白書　伏尸", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：教战·白书·伏尸")


FIGS = {
    "sh065-a-sanwu": a,
    "sh065-b-sanshi": b,
}
