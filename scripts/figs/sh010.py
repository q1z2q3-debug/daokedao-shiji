# -*- coding: utf-8 -*-
"""SH010《孝文本紀》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　露臺之基</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L224 284" stroke-width="0.7"/>
      <path d="M84 284 L84 266 L204 266" stroke-width="0.5"/>
      <path d="M96 266 L96 250 L204 250" stroke-width="0.5"/>
      <path d="M108 250 L108 236 L204 236" stroke-width="0.5"/>
      <path d="M84 276 L204 276 M96 258 L204 258" stroke-width="0.1"/>
      <path d="M132 236 L132 218 M182 236 L182 218" stroke-width="0.24"/>
      <path d="M126 218 L138 218 M176 218 L188 218" stroke-width="0.14"/>
      <path d="M58 270 L96 270" stroke-width="0.3"/>
      <path d="M58 264 L58 276 M70 264 L70 276 M82 264 L82 276 M94 264 L94 276" stroke-width="0.1"/>
    </g>
    <text x="157" y="212" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">未成</text>
    <text x="78" y="260" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">直百金</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「百金中民十家之產」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">何以臺為</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　籍田之耒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <path d="M356 178 L356 268" stroke-width="0.6"/>
      <path d="M356 178 Q344 170 338 182" stroke-width="0.5"/>
      <path d="M356 178 Q368 170 374 182" stroke-width="0.5"/>
      <path d="M356 268 L344 278 M356 268 L368 278" stroke-width="0.4"/>
      <path d="M338 278 L380 278" stroke-width="0.2"/>
      <path d="M344 278 L352 284 L360 278" stroke-width="0.3"/>
      <path d="M352 284 L360 284" stroke-width="0.2"/>
      <path d="M392 262 Q412 256 432 262 M392 272 Q412 266 432 272 M392 282 Q412 276 432 282" stroke-width="0.24"/>
      <path d="M300 282 L326 282" stroke-width="0.1"/>
      <path d="M356 200 L356 262" stroke-width="0.1"/>
    </g>
    <text x="390" y="244" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">畎畝</text>
    <text x="336" y="196" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">耒</text>
    <text x="362" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「朕親率耕，以給宗廟粢盛」</text>
    <text x="362" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">農，天下之本</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　霸陵之瓦</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M534 284 Q610 264 690 284" stroke-width="0.4"/>
      <circle cx="576" cy="214" r="26" stroke-width="0.6"/>
      <circle cx="576" cy="214" r="19" stroke-width="0.24"/>
      <path d="M576 198 L576 230 M560 214 L592 214" stroke-width="0.18"/>
      <path d="M564 202 Q576 210 588 202 M564 226 Q576 218 588 226" stroke-width="0.16"/>
      <path d="M602 200 Q660 208 682 244" stroke-width="0.5"/>
      <path d="M602 228 Q654 236 672 256" stroke-width="0.5"/>
      <path d="M602 200 L602 228 M620 203 L620 232 M640 209 L640 238 M660 218 L660 246" stroke-width="0.14"/>
      <path d="M682 244 Q690 252 690 260 M672 256 Q678 262 678 268" stroke-width="0.2"/>
      <path d="M540 272 L566 272" stroke-width="0.1"/>
    </g>
    <text x="576" y="174" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">瓦當</text>
    <text x="664" y="196" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">筒瓦</text>
    <text x="600" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「皆以瓦器，不得以金銀銅錫為飾」</text>
    <text x="600" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">欲為省，毋煩民</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　渭橋上璽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L224 284" stroke-width="0.7"/>
      <path d="M60 240 L218 240" stroke-width="0.6"/>
      <path d="M78 240 L78 220 L200 220 L200 240" stroke-width="0.4"/>
      <path d="M78 230 L200 230" stroke-width="0.1"/>
      <path d="M86 240 Q142 206 198 240" stroke-width="0.4"/>
      <path d="M56 270 Q80 264 104 270 Q128 276 152 270 Q176 264 200 270 Q214 274 222 271" stroke-width="0.3"/>
      <path d="M56 278 Q80 272 104 278 Q128 284 152 278 Q176 272 200 278 Q214 282 222 279" stroke-width="0.2"/>
      <path d="M122 200 L130 194 L166 194 L158 200 Z" stroke-width="0.3"/>
      <path d="M122 200 L122 226 L158 226 L158 200" stroke-width="0.6"/>
      <path d="M158 200 L166 194 L166 220 L158 226" stroke-width="0.4"/>
      <path d="M132 182 Q142 174 152 182 L152 194 L132 194 Z" stroke-width="0.4"/>
      <path d="M134 226 L134 232 M150 226 L150 232" stroke-width="0.1"/>
      <path d="M126 208 L152 208 M126 216 L152 216" stroke-width="0.12"/>
    </g>
    <text x="144" y="170" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">天子璽符</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「至代邸而議之」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">所言私，王者不受私</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　緹縈上書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <path d="M332 196 L390 196 L390 258 L332 258 Z" stroke-width="0.5"/>
      <path d="M342 176 L380 176 L380 196 L342 196 Z" stroke-width="0.4"/>
      <path d="M340 190 L382 190" stroke-width="0.1"/>
      <path d="M330 212 L392 212 M330 238 L392 238" stroke-width="0.3"/>
      <circle cx="361" cy="212" r="6" stroke-width="0.24"/>
      <path d="M340 224 L340 244 M350 222 L350 246 M360 222 L360 246 M370 222 L370 246 M380 222 L380 244" stroke-width="0.12"/>
      <path d="M336 228 L336 234 M346 226 L346 232 M356 226 L356 232 M366 226 L366 232 M376 226 L376 232 M386 226 L386 232" stroke-width="0.08"/>
      <path d="M338 240 L338 244 M348 238 L348 244 M358 238 L358 244 M368 238 L368 244 M378 238 L378 244" stroke-width="0.08"/>
      <path d="M318 268 L410 268" stroke-width="0.1"/>
      <path d="M300 250 L312 244" stroke-width="0.1"/>
    </g>
    <text x="361" y="170" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">上書</text>
    <text x="404" y="216" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">封泥</text>
    <text x="362" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「死者不可復生，刑者不可復屬」</text>
    <text x="362" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">其除肉刑</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　遺詔釋服</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M534 164 L604 164 L604 248 L534 248 Z" stroke-width="0.5"/>
      <path d="M540 178 L598 178 M540 196 L598 196 M540 214 L598 214 M540 232 L598 232" stroke-width="0.1"/>
      <path d="M540 186 L540 190 M548 186 L548 190 M556 186 L556 190 M564 186 L564 190" stroke-width="0.08"/>
      <path d="M540 204 L540 208 M548 204 L548 208 M556 204 L556 208 M564 204 L564 208" stroke-width="0.08"/>
      <path d="M534 248 L604 248" stroke-width="0.2"/>
      <path d="M624 226 L664 220 L686 244 L646 250 Z" stroke-width="0.5"/>
      <path d="M634 232 L664 228 M640 240 L672 236" stroke-width="0.1"/>
      <path d="M636 206 L676 206 L670 220 L642 220 Z" stroke-width="0.4"/>
      <path d="M638 214 L674 214" stroke-width="0.14"/>
      <path d="M624 262 Q656 254 690 262" stroke-width="0.3"/>
      <path d="M626 270 Q656 262 688 270" stroke-width="0.14"/>
      <path d="M634 262 L634 272 M648 260 L648 270 M662 258 L662 270 M676 260 L676 270" stroke-width="0.1"/>
    </g>
    <text x="568" y="156" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">遺詔</text>
    <text x="656" y="198" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">冠·衰絰</text>
    <text x="600" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「令到出臨三日，皆釋服」</text>
    <text x="600" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">毋禁取婦嫁女</text>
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
    d=[
      {"k":"一　露臺之基","say":"召匠計算，直百金。皇帝說：「百金中民十家之產，吾奉先帝宮室，常恐羞之，何以臺為！」——一個看風景的臺，等於十家人的家產。臺基沒有起，這一節就成了全篇的秤。"},
      {"k":"二　籍田之耒","say":"「農，天下之本，其開籍田，朕親率耕，以給宗廟粢盛。」耒是木叉加耜，天子親執，耕的不是田，是天下人對「本」的信心。十三年後又有一詔：「其除田之租稅。」"},
      {"k":"三　霸陵之瓦","say":"「治霸陵皆以瓦器，不得以金銀銅錫為飾，不治墳，欲為省，毋煩民。」瓦當上一圈雲紋，是漢家帝陵最寒的一座；遺詔末句還說「霸陵山川因其故，毋有所改」。"},
    ]
    return page("三物","本紀十　孝文本紀　露臺　籍田　霸陵",A_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwa"'),
                height=620,tip="三格：露臺之基·籍田之耒·霸陵之瓦")

def b():
    d=[
      {"k":"一　渭橋上璽","say":"太尉跪上天子璽符，代王謝曰「至代邸而議之」。宋昌擋在前面：所言公則公言之，所言私則王者不受私。璽符在橋上，位子還沒接——程序先於權柄。"},
      {"k":"二　緹縈上書","say":"一封奏書，封泥未開。她寫的不是「我父冤枉」，是「死者不可復生，刑者不可復屬，雖復欲改過自新，其道無由」——說的是法，所以改的是法：其除肉刑。"},
      {"k":"三　遺詔釋服","say":"遺詔一篇，通篇教人少哭：三日釋服、毋禁娶婦嫁女祠祀飲酒食肉、毋發民男女哭臨宮殿。冠與衰絰疊在一邊，喪服的日子縮到以日計。「靡不有死」四個字，是他留給天下的第一句。"},
    ]
    return page("三事","本紀十　孝文本紀　渭橋　上書　遺詔",B_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwb"'),
                height=620,tip="三格：渭橋上璽·緹縈上書·遺詔釋服")

FIGS={"sh010-a-sanwu":a,"sh010-b-sanshi":b}
