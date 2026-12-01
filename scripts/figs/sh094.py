# -*- coding: utf-8 -*-
"""SH094《田儋列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　狄城之廷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L240 284" stroke-width="0.7"/>
      <path d="M48 284 L172 284" stroke-width="0.5"/>
      <path d="M56 284 L164 284" stroke-width="0.2"/>
      <path d="M54 276 L166 276" stroke-width="0.3"/>
      <path d="M54 200 L72 180 L140 180 L158 200" stroke-width="0.95"/>
      <path d="M50 198 L162 198" stroke-width="0.8"/>
      <path d="M64 198 L64 284 M148 198 L148 284" stroke-width="0.8"/>
      <path d="M88 198 L88 284 M124 198 L124 284" stroke-width="0.55"/>
      <path d="M88 210 L124 210" stroke-width="0.45"/>
      <ellipse cx="106" cy="272" rx="10" ry="4" stroke-width="0.5"/>
      <path d="M116 272 Q122 266 124 258" stroke-width="0.4"/>
      <circle cx="176" cy="212" r="3.4" stroke-width="0.6"/>
      <path d="M176 215 L176 236" stroke-width="0.7"/>
      <path d="M173 238 L179 238 L180 272 L176 282 L172 272 Z" stroke-width="0.75"/>
      <path d="M176 240 L176 274" stroke-width="0.25"/>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「詳為縛其奴，欲謁殺奴」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">見狄令，因擊殺令／齊，古之建國</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　三齊之印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L478 284" stroke-width="0.7"/>
      <path d="M300 236 L348 236 L348 284 L300 284 Z" stroke-width="0.95"/>
      <path d="M312 236 L312 262 M300 262 L348 262 M324 262 L324 284 M300 262 L300 284" stroke-width="0.3"/>
      <path d="M314 224 L330 224 L330 236 L314 236 Z" stroke-width="0.6"/>
      <path d="M314 220 L330 220" stroke-width="0.4"/>
      <path d="M322 212 Q314 204 304 206" stroke-width="0.35"/>
      <path d="M360 242 L402 242 L402 284 L360 284 Z" stroke-width="0.9"/>
      <path d="M372 242 L372 265 M360 265 L402 265 M381 265 L381 284" stroke-width="0.3"/>
      <path d="M372 232 L386 232 L386 242 L372 242 Z" stroke-width="0.55"/>
      <path d="M379 226 L379 232" stroke-width="0.3"/>
      <path d="M414 248 L450 248 L450 284 L414 284 Z" stroke-width="0.85"/>
      <path d="M424 248 L424 268 M414 268 L450 268 M432 268 L432 284" stroke-width="0.3"/>
      <path d="M423 240 L435 240 L435 248 L423 248 Z" stroke-width="0.5"/>
      <path d="M429 234 L429 240" stroke-width="0.3"/>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「盡并三齊之地」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">膠東·臨淄·濟北／一齊剖三</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　海島之廬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M508 284 Q520 280 532 284 Q544 288 556 284" stroke-width="0.5"/>
      <path d="M664 284 Q676 280 688 284 Q700 288 712 284 Q722 281 728 283" stroke-width="0.5"/>
      <path d="M560 284 Q572 258 596 254 Q620 258 634 284" stroke-width="0.95"/>
      <path d="M546 284 L556 284 M638 284 L650 284" stroke-width="0.3"/>
      <path d="M566 276 Q580 270 594 276" stroke-width="0.25"/>
      <path d="M578 254 L598 236 L618 254" stroke-width="0.8"/>
      <path d="M584 254 L584 276 M612 254 L612 276" stroke-width="0.65"/>
      <path d="M584 276 L612 276" stroke-width="0.4"/>
      <path d="M594 276 L594 262 Q598 258 602 262 L602 276" stroke-width="0.4"/>
      <path d="M512 280 Q528 289 546 280" stroke-width="0.8"/>
      <path d="M512 280 L546 280" stroke-width="0.35"/>
      <path d="M530 280 L530 256" stroke-width="0.45"/>
      <path d="M530 258 L544 272 L530 272" stroke-width="0.35"/>
      <path d="M522 276 L510 284" stroke-width="0.3"/>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「與其徒屬五百餘人入海，居島中」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">五百人非兵，是五百徒屬</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　尸鄉止留</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L240 284" stroke-width="0.7"/>
      <path d="M50 250 L124 250 L124 284 L50 284 Z" stroke-width="0.9"/>
      <path d="M44 250 L58 234 L116 234 L130 250" stroke-width="0.9"/>
      <path d="M56 250 L56 284 M118 250 L118 284" stroke-width="0.3"/>
      <path d="M76 284 L76 258 Q88 252 100 258 L100 284" stroke-width="0.7"/>
      <path d="M44 244 L136 244" stroke-width="0.3"/>
      <circle cx="154" cy="268" r="10" stroke-width="0.85"/>
      <path d="M154 258 L154 278 M144 268 L164 268" stroke-width="0.3"/>
      <circle cx="198" cy="268" r="10" stroke-width="0.85"/>
      <path d="M198 258 L198 278 M188 268 L208 268" stroke-width="0.3"/>
      <path d="M150 250 L202 250 L202 268 L150 268 Z" stroke-width="0.75"/>
      <path d="M152 244 Q176 234 200 244" stroke-width="0.6"/>
      <path d="M152 250 L152 244 M200 250 L200 244" stroke-width="0.4"/>
      <path d="M202 258 L224 250" stroke-width="0.45"/>
      <path d="M150 258 L136 252" stroke-width="0.35"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「人臣見天子當洗沐」止留</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">未至三十里，至尸鄉廄置</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　奉頭馳奏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L478 284" stroke-width="0.7"/>
      <path d="M282 274 L478 274" stroke-width="0.3"/>
      <path d="M300 274 L312 274 M336 274 L348 274 M372 274 L384 274 M408 274 L420 274 M444 274 L456 274" stroke-width="0.25"/>
      <circle cx="360" cy="212" r="7" stroke-width="0.9"/>
      <path d="M360 219 L360 250" stroke-width="0.6"/>
      <path d="M360 250 L355 276 M360 250 L365 276" stroke-width="0.5"/>
      <path d="M360 228 L346 236 M360 228 L374 236" stroke-width="0.35"/>
      <path d="M342 232 L378 232" stroke-width="0.6"/>
      <path d="M342 232 Q360 242 378 232" stroke-width="0.4"/>
      <circle cx="360" cy="226" r="4.6" stroke-width="0.7"/>
      <path d="M356 222 Q360 219 364 222" stroke-width="0.3"/>
      <path d="M394 284 L394 246" stroke-width="0.6"/>
      <path d="M386 238 L402 238 L402 246 L386 246 Z" stroke-width="0.55"/>
      <path d="M388 242 L400 242" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「令客奉其頭，從使者馳奏之高帝」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">形容尚未能敗，猶可觀也</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　穿冢下從</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L728 284" stroke-width="0.7"/>
      <path d="M514 284 L514 256 L530 256 L530 284" stroke-width="0.7"/>
      <path d="M518 262 L526 262 M518 270 L526 270" stroke-width="0.25"/>
      <path d="M536 284 Q578 226 620 284" stroke-width="0.95"/>
      <path d="M536 284 L620 284" stroke-width="0.3"/>
      <path d="M550 268 Q578 252 606 268" stroke-width="0.2"/>
      <path d="M626 284 L626 262 L654 262 L654 284" stroke-width="0.75"/>
      <path d="M630 266 L640 280 M636 266 L646 280 M642 266 L650 276" stroke-width="0.25"/>
      <circle cx="684" cy="232" r="5.5" stroke-width="0.8"/>
      <path d="M684 238 L684 258" stroke-width="0.5"/>
      <path d="M684 258 L680 276 M684 258 L688 276" stroke-width="0.45"/>
      <path d="M684 243 L677 250 M684 243 L691 250" stroke-width="0.3"/>
      <circle cx="708" cy="238" r="5" stroke-width="0.75"/>
      <path d="M708 243 L708 260" stroke-width="0.45"/>
      <path d="M708 260 L705 276 M708 260 L711 276" stroke-width="0.4"/>
      <path d="M708 247 L702 254 M708 247 L714 254" stroke-width="0.28"/>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「二客穿其冢旁孔，皆自剄」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">五百人在海中，聞橫死亦皆自殺</text>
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
        {"k": "一　狄城之廷", "say": "「田儋詳為縛其奴，從少年之廷，欲謁殺奴。見狄令，因擊殺令。」——秦法殺奴須謁官，這條規矩本來是管奴隸的，田儋把它當作刀鞘：挾着一個「該殺的奴」，一路走進縣廷，走到令的身邊。全篇第一刀不落在戰場，落在縣廷。"},
        {"k": "二　三齊之印", "say": "「項羽乃徙齊王田市更王膠東……立都為齊王，治臨淄……立田安為濟北王，治博陽。」一齊剖三，三枚印。田榮一枚也沒有。他後來把三枚都搶到手——殺田市、殺田安、逐田都，「盡并三齊之地」。印是死的，搶印的人也是死的。"},
        {"k": "三　海島之廬", "say": "「田橫懼誅，而與其徒屬五百餘人入海，居島中。」——不是五百兵，是五百徒屬。他帶走的是一群家臣，帶不走一個國。這一座島上的廬舍，是他最後的齊。"},
    ]
    return page("三物", "列傳三十四　田儋列傳　狄城之廷　三齊之印　海島之廬", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：狄城之廷·三齊之印·海島之廬")


def b():
    d = [
        {"k": "一　尸鄉止留", "say": "「未至三十里，至尸鄉廄置，橫謝使者曰：人臣見天子當洗沐。止留。」——車已經到了驛舍，離洛陽只剩三十里。他請停一停，說要洗沐。三十里，是他一生最後要走、又決定不走的一段路。"},
        {"k": "二　奉頭馳奏", "say": "「今斬吾頭，馳三十里閒，形容尚未能敗，猶可觀也。」遂自剄，令客奉其頭，從使者馳奏之高帝。」——他要人捧着自己的頭，替他把那三十里跑完。這是他對「陛下欲一見吾面貌」的回答：臉給你看，人不給你。"},
        {"k": "三　穿冢下從", "say": "「既葬，二客穿其冢旁孔，皆自剄，下從之。」——在墳旁挖一個洞，然後自剄，貼着主人躺下。繼之者五百人聞訊亦皆自殺。太史公只留一句：「於是乃知田橫兄弟能得士也」。"},
    ]
    return page("三事", "列傳三十四　田儋列傳　尸鄉止留　奉頭馳奏　穿冢下從", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：尸鄉止留·奉頭馳奏·穿冢下從")


FIGS = {
    "sh094-a-sanwu": a,
    "sh094-b-sanshi": b,
}
