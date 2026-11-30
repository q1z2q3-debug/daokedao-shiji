# -*- coding: utf-8 -*-
"""SH067《仲尼弟子列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　束脩</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <rect x="76" y="228" width="14" height="56" rx="7" stroke-width="0.8"/>
      <rect x="98" y="224" width="14" height="62" rx="7" stroke-width="0.8"/>
      <rect x="120" y="226" width="14" height="58" rx="7" stroke-width="0.8"/>
      <rect x="142" y="224" width="14" height="62" rx="7" stroke-width="0.8"/>
      <rect x="164" y="228" width="14" height="56" rx="7" stroke-width="0.8"/>
      <path d="M72 252 Q120 258 172 252" stroke-width="0.5"/>
      <path d="M68 254 L72 252 M176 252 L180 254" stroke-width="0.4"/>
      <circle cx="128" cy="256" r="3" stroke-width="0.5"/>
      <path d="M126 259 L120 268 M130 259 L136 268" stroke-width="0.4"/>
    </g>
    <text x="196" y="222" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">脯十挺</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「自行束脩以上，吾未嘗無誨焉」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">弟子之禮，自束脩始</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　弟子籍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <rect x="300" y="218" width="15" height="70" stroke-width="0.7"/>
      <rect x="321" y="214" width="15" height="74" stroke-width="0.7"/>
      <rect x="342" y="218" width="15" height="70" stroke-width="0.7"/>
      <rect x="363" y="214" width="15" height="74" stroke-width="0.7"/>
      <rect x="384" y="218" width="15" height="70" stroke-width="0.7"/>
      <path d="M296 240 L403 240 M296 272 L403 272" stroke-width="0.5"/>
      <path d="M304 250 L310 250 M304 258 L311 258 M304 264 L309 264" stroke-width="0.4"/>
      <path d="M325 246 L331 246 M325 254 L332 254 M325 262 L330 262 M325 268 L331 268" stroke-width="0.4"/>
      <path d="M346 250 L352 250 M346 258 L353 258 M346 264 L351 264" stroke-width="0.4"/>
      <path d="M367 246 L373 246 M367 254 L374 254 M367 268 L373 268" stroke-width="0.4"/>
      <path d="M388 250 L394 250 M388 258 L395 258 M388 264 L393 264" stroke-width="0.4"/>
      <path d="M405 236 L452 236 L448 250 L409 250 Z" stroke-width="0.4"/>
      <path d="M412 243 L444 243" stroke-width="0.3"/>
    </g>
    <text x="352" y="206" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">弟子籍</text>
    <text x="428" y="232" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">七十有七</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「余以弟子名姓文字悉取論語弟子問并次為篇」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「疑者闕焉」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　瑚璉</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M566 246 L690 246" stroke-width="0.9"/>
      <path d="M570 246 Q570 274 600 278 L656 278 Q686 274 686 246" stroke-width="1"/>
      <path d="M600 278 L600 284 L656 284 L656 278" stroke-width="0.8"/>
      <path d="M602 262 L654 262" stroke-width="0.4"/>
      <path d="M566 246 Q552 246 552 258 Q552 270 566 272" stroke-width="0.7"/>
      <path d="M690 246 Q704 246 704 258 Q704 270 690 272" stroke-width="0.7"/>
      <path d="M566 252 L690 252" stroke-width="0.3"/>
    </g>
    <text x="628" y="232" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">瑚璉</text>
    <text x="628" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「汝器也」——「何器也？」——「瑚璉也」</text>
    <text x="628" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">宗廟盛黍稷之器</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　結纓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M92 244 Q92 222 118 222 L166 222 Q192 222 192 244 L192 250 L92 250 Z" stroke-width="1"/>
      <path d="M96 244 L188 244" stroke-width="0.5"/>
      <path d="M118 222 L118 208 Q142 200 166 208 L166 222" stroke-width="0.7"/>
      <path d="M108 250 L108 272 Q108 280 120 280" stroke-width="0.6"/>
      <path d="M176 250 L176 272 Q176 280 164 280" stroke-width="0.6"/>
      <path d="M120 280 Q142 288 164 280" stroke-width="0.8"/>
      <circle cx="142" cy="283" r="3.5" stroke-width="0.6"/>
      <path d="M200 232 L216 236 M200 244 L214 248" stroke-width="0.4" stroke-dasharray="4 3"/>
    </g>
    <text x="142" y="200" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">冠</text>
    <text x="142" y="300" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">纓</text>
    <text x="212" y="226" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">纓斷</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「君子死而冠不免」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「遂結纓而死」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　弦歌</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M292 288 L292 234 L372 234 L372 288" stroke-width="0.9"/>
      <path d="M296 234 L296 224 L306 224 L306 234" stroke-width="0.6"/>
      <path d="M318 234 L318 224 L328 224 L328 234" stroke-width="0.6"/>
      <path d="M340 234 L340 224 L350 224 L350 234" stroke-width="0.6"/>
      <path d="M314 288 L314 252 L350 252 L350 288" stroke-width="0.6"/>
      <path d="M322 258 L322 288 M332 258 L332 288 M342 258 L342 288" stroke-width="0.3"/>
      <path d="M386 270 Q428 266 470 270 L470 280 Q428 284 386 280 Z" stroke-width="1"/>
      <path d="M396 268 L396 282 M460 268 L460 282" stroke-width="0.9"/>
      <path d="M390 272 L466 272 M390 275 L466 275 M390 277.5 L466 277.5" stroke-width="0.3"/>
      <circle cx="412" cy="276" r="1.2" stroke-width="0.4"/>
      <circle cx="428" cy="276" r="1.2" stroke-width="0.4"/>
      <circle cx="444" cy="276" r="1.2" stroke-width="0.4"/>
    </g>
    <text x="332" y="208" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">武城</text>
    <text x="428" y="258" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">弦歌</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「割雞焉用牛刀？」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「偃之言是也。前言戲之耳」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　貧非病</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M526 230 L610 230" stroke-width="0.9"/>
      <path d="M526 230 L526 288 M610 230 L610 288" stroke-width="0.5"/>
      <path d="M540 232 Q534 250 534 262 L534 280 L598 280 L598 262 Q598 250 592 232" stroke-width="1"/>
      <path d="M540 232 L546 244 M592 232 L586 244" stroke-width="0.5"/>
      <path d="M552 252 L566 252 L566 268 L552 268 Z" stroke-width="0.4"/>
      <path d="M574 256 L588 256 L588 270 L574 270 Z" stroke-width="0.4"/>
      <circle cx="672" cy="266" r="18" stroke-width="0.9"/>
      <circle cx="672" cy="266" r="4" stroke-width="0.5"/>
      <path d="M672 248 L672 284 M654 266 L690 266 M659 253 L685 279 M685 253 L659 279" stroke-width="0.3"/>
      <path d="M636 268 L650 262 L648 274 Z" stroke-width="0.4"/>
      <path d="M616 288 L700 288" stroke-width="0.3" stroke-dasharray="7 6"/>
    </g>
    <text x="566" y="214" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">敝衣冠</text>
    <text x="664" y="234" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">結駟連騎</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「若憲，貧也，非病也」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">子貢慚，終身恥其言之過</text>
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
        {"k": "一　束脩", "say": "孔子曰：「自行束脩以上，吾未嘗無誨焉。」（《論語·述而》）束脩，十挺脯也，弟子之禮自此始。"},
        {"k": "二　弟子籍", "say": "太史公曰：「余以弟子名姓文字悉取論語弟子問并次為篇，疑者闕焉。」篇中「顯有年名及受業見于書傳」者三十五人，其餘四十二人「無年及不見書傳」。"},
        {"k": "三　瑚璉", "say": "子貢既已受業，問曰：「賜何人也？」孔子曰：「汝器也。」曰：「何器也？」曰：「瑚璉也。」瑚璉，宗廟盛黍稷之器。"},
    ]
    return page("三物", "列傳七　仲尼弟子列傳　束脩　弟子籍　瑚璉", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：束脩·弟子籍·瑚琏")


def b():
    d = [
        {"k": "一　結纓", "say": "（衛亂）石乞、壺黶攻子路，擊斷子路之纓。子路曰：「君子死而冠不免。」遂結纓而死。"},
        {"k": "二　弦歌", "say": "子游既已受業，為武城宰。孔子過，聞弦歌之聲。孔子莞爾而笑曰：「割雞焉用牛刀？」子游曰：「昔者偃聞諸夫子曰，君子學道則愛人，小人學道則易使。」孔子曰：「二三子，偃之言是也。前言戲之耳。」"},
        {"k": "三　貧非病", "say": "孔子卒，原憲遂亡在草澤中。子貢相衛，而結駟連騎，排藜藿入窮閻，過謝原憲。憲攝敝衣冠見子貢。子貢恥之，曰：「夫子豈病乎？」原憲曰：「吾聞之，無財者謂之貧，學道而不能行者謂之病。若憲，貧也，非病也。」子貢慚，不懌而去，終身恥其言之過也。"},
    ]
    return page("三事", "列傳七　仲尼弟子列傳　結纓　弦歌　貧非病", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：结缨·弦歌·贫非病")


FIGS = {
    "sh067-a-sanwu": a,
    "sh067-b-sanshi": b,
}
