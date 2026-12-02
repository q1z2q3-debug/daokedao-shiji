# -*- coding: utf-8 -*-
"""SH120《汲鄭列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="jza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M112 268 L112 208" stroke-width="0.26"/>
      <path d="M108 250 L116 250 M108 236 L116 236 M108 222 L116 222" stroke-width="0.12"/>
      <path d="M104 208 L120 208" stroke-width="0.2"/>
      <path d="M112 208 L112 196" stroke-width="0.16"/>
      <path d="M104 198 Q100 192 100 184 M108 197 Q106 191 106 183 M112 196 Q111 190 111 182 M116 197 Q118 191 118 183 M120 198 Q124 192 124 184" stroke-width="0.13"/>
      <path d="M100 198 L124 198" stroke-width="0.1"/>
      <path d="M108 268 L112 276 L116 268" stroke-width="0.14"/>
      <path d="M92 262 L132 262" stroke-width="0.1"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「持節發河南倉粟」「臣請歸節」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">節是天子的，用完必須交回</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M336 268 L400 268 L400 232 L336 232 Z" stroke-width="0.3"/>
      <path d="M342 262 L394 262 M342 244 L394 244 M354 236 L354 264 M370 236 L370 264 M386 236 L386 264" stroke-width="0.12"/>
      <path d="M356 232 L356 220 Q368 210 380 220 L380 232" stroke-width="0.22"/>
      <path d="M362 216 L368 226 M374 220 L374 226" stroke-width="0.1"/>
      <path d="M320 276 L414 276" stroke-width="0.1"/>
    </g>
    <text x="368" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「黯伏謝不受印，詔數彊予」</text>
    <text x="368" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">从前耻为令，如今要人强予才受</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　冠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M594 264 L664 264 L662 254 L596 254 Z" stroke-width="0.22"/>
      <path d="M592 254 L596 214 L660 214 L664 254" stroke-width="0.26"/>
      <path d="M596 244 L662 244 M598 234 L661 234 M600 224 L660 224" stroke-width="0.14"/>
      <path d="M596 214 L660 214" stroke-width="0.16"/>
      <path d="M596 214 Q604 206 612 214 M632 214 Q640 206 648 214" stroke-width="0.12"/>
      <path d="M596 254 L593 258 M662 254 L665 258" stroke-width="0.12"/>
      <path d="M594 258 L591 274 M664 258 L667 274" stroke-width="0.12"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「至如黯見，上不冠不見也」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">礼不是给皇帝的，是给汲黯的</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="jzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　武帳避黯</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M64 236 Q74 208 96 202 L164 202 Q186 208 196 236" stroke-width="0.26"/>
      <path d="M64 236 L64 268 M196 236 L196 268" stroke-width="0.22"/>
      <path d="M64 236 Q96 226 128 236 Q160 226 196 236" stroke-width="0.1"/>
      <path d="M70 240 L70 268 M80 242 L80 268 M90 244 L90 268" stroke-width="0.08"/>
      <path d="M170 244 L170 268 M180 242 L180 268 M190 240 L190 268" stroke-width="0.08"/>
      <path d="M120 262 L146 262 L146 272 L120 272 Z" stroke-width="0.16"/>
      <path d="M126 262 L126 252 L140 252 L140 262" stroke-width="0.12"/>
      <path d="M104 276 L162 276" stroke-width="0.1"/>
      <path d="M116 254 L150 254 L150 260 L116 260 Z" stroke-width="0.18"/>
      <path d="M120 254 L124 240 L142 240 L146 254" stroke-width="0.2"/>
      <path d="M124 246 L142 246 M125 250 L143 250" stroke-width="0.1"/>
      <path d="M124 240 L142 240" stroke-width="0.12"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「望見黯，避帳中，使人可其奏」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">帐里有一顶没戴上的冠</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　積薪居上</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M300 272 L448 272 M302 260 L450 260 M304 248 L452 248 M306 236 L454 236" stroke-width="0.18"/>
      <path d="M318 272 L318 260 M336 272 L336 260 M354 272 L354 260 M372 272 L372 260 M390 272 L390 260 M408 272 L408 260 M426 272 L426 260" stroke-width="0.08"/>
      <path d="M320 260 L320 248 M340 260 L340 248 M360 260 L360 248 M380 260 L380 248 M400 260 L400 248 M420 260 L420 248" stroke-width="0.08"/>
      <path d="M322 248 L322 236 M344 248 L344 236 M366 248 L366 236 M388 248 L388 236 M410 248 L410 236 M430 248 L430 236" stroke-width="0.08"/>
      <path d="M382 214 L442 226" stroke-width="0.26"/>
      <path d="M382 214 L386 208 M442 226 L448 226" stroke-width="0.12"/>
      <path d="M398 217 L400 211 M414 220 L416 214 M430 223 L432 217" stroke-width="0.08"/>
      <path d="M360 232 L380 226" stroke-width="0.1"/>
      <circle cx="298" cy="272" r="5" stroke-width="0.14"/>
      <circle cx="298" cy="260" r="5" stroke-width="0.14"/>
      <circle cx="300" cy="248" r="5" stroke-width="0.14"/>
      <circle cx="302" cy="236" r="5" stroke-width="0.14"/>
      <circle cx="450" cy="272" r="5" stroke-width="0.14"/>
      <circle cx="452" cy="260" r="5" stroke-width="0.14"/>
      <circle cx="454" cy="248" r="5" stroke-width="0.14"/>
      <circle cx="456" cy="236" r="5" stroke-width="0.14"/>
    </g>
    <text x="368" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「用群臣如積薪耳，后來者居上」</text>
    <text x="368" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">新柴压在旧柴上面</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　門外雀羅</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M548 200 L664 200" stroke-width="0.26"/>
      <path d="M552 200 L552 268 M660 200 L660 268" stroke-width="0.24"/>
      <path d="M556 206 L656 206 M556 262 L656 262" stroke-width="0.12"/>
      <path d="M566 206 L606 262 M586 206 L626 262 M606 206 L646 262 M626 206 L656 258" stroke-width="0.1"/>
      <path d="M646 206 L606 262 M626 206 L586 262 M606 206 L566 262 M586 206 L556 258" stroke-width="0.1"/>
      <path d="M540 268 L672 268" stroke-width="0.1"/>
      <path d="M572 194 L580 186 M612 194 L620 186 M652 194 L660 186" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「及廢，門外可設雀羅」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">门内一张网，网里没有一个人</text>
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
        {"k": "一　節", "say": "「臣謹以便宜，持節發河南倉粟以振貧民。臣請歸節，伏矯制之罪。」——節是天子的憑信，用完了必須交回，罪也必須自己認。全篇第一個「自重」，就從「歸節」二字起。"},
        {"k": "二　印", "say": "「黯伏謝不受印，詔數彊予，然後奉詔。」——從前「恥為令」，如今要人強予才肯受一枚郡守之印。人老了，位子卻重了；他哭的不是印，是離皇帝遠了。"},
        {"k": "三　冠", "say": "「至如黯見，上不冠不見也。」——冠是禮。天子見衛青可以踞廁，見公孫弘可以不冠，見汲黯卻不能不冠；一次坐在武帳裏，遠遠望見他，竟躲進帳中。禮不是給皇帝的，是給汲黯的。"},
    ]
    return page("三物", "列傳五十九　汲鄭列傳　節　印　冠", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"jza"'),
                height=620, tip="三格：節·印·冠")


def b():
    d = [
        {"k": "一　武帳避黯", "say": "「上嘗坐武帳中，黯前奏事，上不冠，望見黯，避帳中，使人可其奏。」——帳裏有一頂沒戴上的冠。皇帝躲起來，不是怕他，是怕自己失禮。"},
        {"k": "二　積薪居上", "say": "「陛下用群臣如積薪耳，后來者居上。」——一垛柴，新柴壓在舊柴上面。這句話出於委屈，才顯得像真話；史公不替他諱「褊心」。"},
        {"k": "三　門外雀羅", "say": "「始翟公為廷尉，賓客闐門；及廢，門外可設雀羅。」——門內一張網，網裏一個人也沒有。史公引此作結，末二字是「悲夫」：悲的不是勢，是人。"},
    ]
    return page("三事", "列傳五十九　汲鄭列傳　武帳避黯　積薪居上　門外雀羅", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"jzb"'),
                height=620, tip="三格：武帳避黯·積薪居上·門外雀羅")


FIGS = {
    "sh120-a-sanwu": a,
    "sh120-b-sanshi": b,
}
