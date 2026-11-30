# -*- coding: utf-8 -*-
"""SH064《司马穰苴列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　表</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <circle cx="82" cy="150" r="9" stroke-width="0.9"/>
      <path d="M82 136 L82 130 M82 164 L82 170 M68 150 L62 150 M96 150 L102 150" stroke-width="0.4"/>
      <path d="M70 138 L65 133 M94 138 L99 133 M70 162 L65 167 M94 162 L99 167" stroke-width="0.3"/>
      <path d="M148 288 L148 198 M154 288 L154 198" stroke-width="0.9"/>
      <path d="M138 198 L164 198" stroke-width="1"/>
      <path d="M148 208 L154 208 M148 226 L154 226 M148 244 L154 244 M148 262 L154 262" stroke-width="0.4"/>
      <path d="M156 288 L214 288" stroke-width="0.5" stroke-dasharray="5 5"/>
      <path d="M156 288 L156 284 M214 288 L214 284" stroke-width="0.3"/>
    </g>
    <text x="188" y="182" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">日影</text>
    <text x="151" y="190" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">表</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">立表下漏，待賈</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「旦日日中會於軍門」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　漏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M366 226 Q360 250 362 268 Q364 284 380 286 L406 286 Q422 284 424 268 Q426 250 420 226 Z" stroke-width="1.1"/>
      <path d="M362 236 L424 236 M363 246 L423 246 M364 256 L422 256 M364 266 L422 266 M366 276 L420 276" stroke-width="0.3"/>
      <path d="M392 226 L392 208" stroke-width="0.9"/>
      <path d="M386 212 L392 204 L398 212" stroke-width="0.5"/>
      <path d="M430 254 Q426 270 430 284 Q434 288 448 288 Q462 288 464 282 Q466 268 460 254 Z" stroke-width="0.9"/>
      <path d="M430 262 L460 262" stroke-width="0.3"/>
      <path d="M424 268 L428 272 M422 276 L426 280" stroke-width="0.3"/>
      <path d="M382 286 L382 288 M404 286 L404 288" stroke-width="0.4"/>
    </g>
    <text x="392" y="198" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">箭</text>
    <text x="310" y="230" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">漏</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">日中而賈不至，則仆表決漏</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">入，行軍勒兵，申明約束</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M616 288 L616 194" stroke-width="1"/>
      <path d="M612 240 L620 240 M612 262 L620 262" stroke-width="0.5"/>
      <path d="M616 194 L600 176 M616 194 L616 172 M616 194 L632 176" stroke-width="0.8"/>
      <path d="M604 178 L596 168 M610 176 L606 164 M622 176 L626 164 M628 178 L636 168" stroke-width="0.5"/>
      <path d="M616 206 L640 210 L640 224 L616 220 Z" stroke-width="0.7"/>
      <path d="M622 213 L634 215" stroke-width="0.3"/>
      <path d="M616 288 L616 280 M604 286 L628 286" stroke-width="0.4"/>
    </g>
    <text x="616" y="162" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">旄</text>
    <text x="650" y="228" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">符</text>
    <text x="616" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">景公遣使者持節赦賈，馳入軍中</text>
    <text x="616" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「將在軍，君令有所不受」</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　斬賈</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M76 288 L76 210 M124 288 L124 210" stroke-width="0.9"/>
      <path d="M68 210 L132 210 L132 200 L68 200 Z" stroke-width="1"/>
      <path d="M184 288 L184 212" stroke-width="1"/>
      <path d="M186 204 L214 210 L212 232 L186 234 Z" stroke-width="1"/>
      <path d="M186 204 L186 234" stroke-width="0.8"/>
      <path d="M196 210 L194 232" stroke-width="0.3"/>
      <path d="M176 288 L176 214" stroke-width="0.3"/>
      <path d="M196 288 L196 276 Q206 271 216 276 L216 288" stroke-width="0.8"/>
      <path d="M192 276 L220 276" stroke-width="0.5"/>
      <path d="M144 288 L216 288" stroke-width="0.5" stroke-dasharray="5 5"/>
    </g>
    <text x="200" y="196" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">斧</text>
    <text x="206" y="266" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">冠</text>
    <text x="100" y="342" font-size="0" stroke="none"> </text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">召軍正問曰「軍法期而後至者云何」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">對曰「當斬」——遂斬莊賈以徇三軍</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　斬僕與驂</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <circle cx="336" cy="266" r="16" stroke-width="0.9"/>
      <path d="M336 250 L336 282 M320 266 L352 266 M325 255 L347 277 M347 255 L325 277" stroke-width="0.4"/>
      <path d="M318 244 L336 232 L392 232 L392 254 L318 254 Z" stroke-width="0.9"/>
      <path d="M318 254 L300 262 L296 256" stroke-width="0.6"/>
      <path d="M386 288 L386 258 M404 288 L404 258" stroke-width="0.5"/>
      <path d="M404 262 Q408 250 420 248 L440 248 Q452 250 454 260 L454 274 Q454 280 446 280 L414 280 Q404 278 404 268 Z" stroke-width="1"/>
      <path d="M404 264 L388 260 L382 266" stroke-width="0.6"/>
      <path d="M454 256 L462 244" stroke-width="0.9"/>
      <path d="M458 240 Q462 236 470 238 Q478 240 479 246 Q480 252 474 254 Q466 254 460 250 Z" stroke-width="1"/>
      <path d="M462 240 L462 232 M470 238 L472 231" stroke-width="0.4"/>
      <path d="M479 247 L484 249" stroke-width="0.3"/>
      <path d="M414 280 L414 288 M426 280 L426 288 M442 280 L442 288 M450 280 L450 288" stroke-width="0.5"/>
      <path d="M392 258 L398 254" stroke-width="0.3" stroke-dasharray="2 3"/>
    </g>
    <text x="486" y="228" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">左驂</text>
    <text x="352" y="222" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">車</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「君之使不可殺之」乃斬其僕</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">車之左駙，馬之左驂，以徇三軍</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　分食</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M586 250 Q580 268 584 280 Q588 286 604 286 L636 286 Q652 286 656 280 Q660 268 654 250 Z" stroke-width="1.1"/>
      <path d="M586 250 L654 250" stroke-width="0.8"/>
      <path d="M586 250 Q576 242 578 234 M654 250 Q664 242 662 234" stroke-width="0.5"/>
      <path d="M596 258 L596 280 M606 258 L606 280 M616 258 L616 280" stroke-width="0.3"/>
      <path d="M564 266 Q564 280 578 282 Q592 280 592 266 Z" stroke-width="0.8"/>
      <path d="M560 266 L596 266" stroke-width="0.5"/>
      <path d="M676 266 Q676 280 690 282 Q704 280 704 266 Z" stroke-width="0.8"/>
      <path d="M672 266 L708 266" stroke-width="0.5"/>
      <path d="M640 240 L640 226 M636 232 Q640 228 644 232" stroke-width="0.4"/>
      <path d="M700 288 L700 262" stroke-width="0.7"/>
      <circle cx="700" cy="256" r="4"/>
      <path d="M700 262 L696 272 M700 262 L704 272" stroke-width="0.5"/>
      <path d="M698 272 L698 288 M702 272 L702 288" stroke-width="0.4"/>
      <path d="M710 288 L710 262" stroke-width="0.4"/>
    </g>
    <text x="620" y="238" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">釜</text>
    <text x="142" y="342" font-size="0" stroke="none"> </text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">身與士卒平分糧食，問疾醫藥</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">病者皆求行，爭奮出為之赴戰</text>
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
        {"k": "一　表", "say": "穰苴既辞，与庄贾约曰：「旦日日中会于军门。」穰苴先驰至军，立表下漏待贾。贾素骄贵，以为将己之军而己为监，不甚急；亲戚左右送之，留饮。日中而贾不至。"},
        {"k": "二　漏", "say": "穰苴则仆表决漏，入，行军勒兵，申明约束。约束既定，夕时，庄贾乃至。"},
        {"k": "三　节", "say": "久之，景公遣使者持节赦贾，驰入军中。穰苴曰：「将在军，君令有所不受。」问军正曰：「驰三军法何？」正曰：「当斩。」使者大惧。穰苴曰：「君之使不可杀之。」乃斩其仆，车之左驸，马之左骖，以徇三军。"},
    ]
    return page("三物", "列传四　司馬穰苴列傳　表　漏　節", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：表·漏·节")


def b():
    d = [
        {"k": "一　斩贾", "say": "穰苴曰：「将受命之日则忘其家，临军约束则忘其亲，援枹鼓之急则忘其身。今敌国深侵，邦内骚动，士卒暴露于境，君寝不安席，食不甘味，百姓之命皆悬于君，何谓相送乎！」召军正问曰：「军法期而后至者云何？」对曰：「当斩。」……于是遂斩庄贾以徇三军。三军之士皆振栗。"},
        {"k": "二　斩仆与骖", "say": "穰苴曰：「君之使不可杀之。」乃斩其仆，车之左驸，马之左骖，以徇三军。遣使者还报，然后行。"},
        {"k": "三　分食", "say": "士卒次舍井灶饮食问疾医药，身自拊循之。悉取将军之资粮享士卒，身与士卒平分粮食。最比其羸弱者，三日而后勒兵。病者皆求行，争奋出为之赴战。"},
    ]
    return page("三事", "列传四　司馬穰苴列傳　斬賈　斬僕　分食", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：斩贾·斩仆与骖·分食")


FIGS = {
    "sh064-a-sanwu": a,
    "sh064-b-sanshi": b,
}
