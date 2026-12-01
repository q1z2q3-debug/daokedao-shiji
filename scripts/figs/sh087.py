# -*- coding: utf-8 -*-
"""SH087《李斯列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　倉鼠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M74 214 L142 190 L210 214" stroke-width="0.9"/>
      <path d="M74 214 L210 214" stroke-width="0.9"/>
      <path d="M84 214 L84 286 M200 214 L200 286" stroke-width="0.8"/>
      <path d="M96 214 L96 286 M188 214 L188 286" stroke-width="0.3"/>
      <path d="M128 214 L128 242 L156 242 L156 214" stroke-width="0.5"/>
      <path d="M80 274 Q110 240 142 262 Q172 280 202 270" stroke-width="0.6"/>
      <path d="M90 276 Q116 252 142 270 Q166 282 196 274" stroke-width="0.25"/>
      <path d="M100 268 L104 264 M112 264 L116 260 M124 262 L128 258 M160 268 L164 264 M174 270 L178 266" stroke-width="0.25"/>
      <path d="M112 258 Q132 248 152 256 Q158 268 150 272 L116 272 Q108 266 112 258" stroke-width="0.9"/>
      <circle cx="108" cy="256" r="6" stroke-width="0.8"/>
      <path d="M104 250 Q106 244 110 248 M112 250 Q116 245 118 250" stroke-width="0.4"/>
      <circle cx="105" cy="257" r="1.1" stroke-width="0.3"/>
      <path d="M152 262 Q166 258 172 244" stroke-width="0.5"/>
      <path d="M120 272 L120 278 M134 272 L134 278 M146 272 L146 278" stroke-width="0.4"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「食積粟，居大廡之下」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">在所自處耳</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　簡冊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M300 200 L300 272 M312 200 L312 272 M324 200 L324 272 M336 200 L336 272 M348 200 L348 272 M360 200 L360 272" stroke-width="0.7"/>
      <path d="M298 208 L362 208 M298 262 L362 262" stroke-width="0.35"/>
      <path d="M298 208 L298 262 M362 208 L362 262" stroke-width="0.6"/>
      <path d="M306 218 L306 252 M318 218 L318 252 M330 218 L330 252 M342 218 L342 252 M354 218 L354 252" stroke-width="0.2"/>
      <path d="M296 216 L366 216 M296 256 L366 256" stroke-width="0.55"/>
      <circle cx="300" cy="216" r="2.2" stroke-width="0.4"/>
      <circle cx="300" cy="256" r="2.2" stroke-width="0.4"/>
      <circle cx="362" cy="216" r="2.2" stroke-width="0.4"/>
      <circle cx="362" cy="256" r="2.2" stroke-width="0.4"/>
      <path d="M386 214 L448 206" stroke-width="0.8"/>
      <path d="M386 210 L448 202" stroke-width="0.8"/>
      <path d="M386 214 L386 210 M448 202 L448 206" stroke-width="0.5"/>
      <path d="M386 212 L376 220 M444 204 L452 210" stroke-width="0.5"/>
      <path d="M372 258 Q378 252 386 258 Q378 264 372 258" stroke-width="0.4"/>
      <path d="M404 250 Q414 244 424 250" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「臣聞吏議逐客，竊以為過矣」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一封書換回一個官位</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　璽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M578 240 L646 240 L646 280 L578 280 Z" stroke-width="0.9"/>
      <path d="M586 258 L638 258 M586 270 L638 270 M586 258 L586 270 M600 258 L600 270 M612 258 L612 270 M626 258 L626 270 M638 258 L638 270" stroke-width="0.5"/>
      <path d="M600 240 L600 220 M626 240 L626 220" stroke-width="0.8"/>
      <path d="M598 220 Q613 208 628 220" stroke-width="0.7"/>
      <path d="M604 214 Q613 210 622 214" stroke-width="0.3"/>
      <path d="M660 252 L684 252 L684 276 L660 276 Z" stroke="#8C2E23" stroke-width="0.6"/>
      <path d="M666 258 L678 258 M666 270 L678 270 M672 258 L672 270" stroke="#8C2E23" stroke-width="0.4"/>
      <path d="M554 276 Q548 270 552 262" stroke-width="0.4"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「書及璽皆在趙高所」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">權力是一封信在誰的口袋裡</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　沙丘之謀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M74 246 L164 246 L164 268 L74 268 Z" stroke-width="0.8"/>
      <path d="M74 246 L74 208 L164 208 L164 246" stroke-width="0.9"/>
      <path d="M84 212 L84 268 M96 212 L96 268 M108 212 L108 268 M120 212 L120 268 M132 212 L132 268 M144 212 L144 268 M156 212 L156 268" stroke-width="0.3"/>
      <path d="M74 218 L164 218 M74 258 L164 258" stroke-width="0.4"/>
      <circle cx="104" cy="272" r="14" stroke-width="0.9"/>
      <circle cx="104" cy="272" r="3.4" stroke-width="0.4"/>
      <path d="M104 258 L104 286 M90 272 L118 272 M94 262 L114 282 M114 262 L94 282" stroke-width="0.3"/>
      <path d="M164 256 L212 262" stroke-width="0.6"/>
      <path d="M164 250 L192 250 L192 262 L164 262 Z" stroke-width="0.5"/>
      <path d="M168 254 L188 254 M168 258 L188 258" stroke-width="0.25"/>
      <circle cx="204" cy="232" r="6" stroke-width="0.7"/>
      <path d="M204 238 L204 262 L210 272 M204 262 L198 272" stroke-width="0.7"/>
      <circle cx="220" cy="238" r="6" stroke-width="0.7"/>
      <path d="M220 244 L218 264 L224 272 M218 264 L212 272" stroke-width="0.7"/>
      <path d="M198 246 L208 250 M214 250 L222 246" stroke-width="0.3"/>
      <path d="M60 268 L60 288 M178 268 L178 288" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「書已封，未授使者，始皇崩」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一封信的縫隙，盛世從此轉向</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　上蔡東門</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M300 288 L300 214 M360 288 L360 214" stroke-width="0.9"/>
      <path d="M288 214 L372 214 L372 224 L288 224 Z" stroke-width="0.8"/>
      <path d="M300 224 L300 250 M360 224 L360 250" stroke-width="0.4"/>
      <path d="M306 230 L354 230 M306 238 L354 238 M306 246 L354 246" stroke-width="0.3"/>
      <circle cx="322" cy="238" r="2.2" stroke-width="0.5"/>
      <circle cx="338" cy="238" r="2.2" stroke-width="0.5"/>
      <path d="M312 224 L312 250 M348 224 L348 250" stroke-width="0.5"/>
      <path d="M384 250 Q404 240 424 250 L424 262 Q404 268 384 262 Z" stroke-width="0.9"/>
      <path d="M382 246 Q394 240 408 246 L408 250 Q394 254 382 250 Z" stroke-width="0.5"/>
      <circle cx="380" cy="244" r="7" stroke-width="0.9"/>
      <path d="M376 236 Q380 230 385 236" stroke-width="0.5"/>
      <path d="M373 246 L366 248" stroke-width="0.4"/>
      <path d="M390 256 L390 274 M402 258 L402 274 M412 258 L412 274 M420 256 L420 274" stroke-width="0.5"/>
      <path d="M424 250 Q436 240 434 232" stroke-width="0.5"/>
      <path d="M376 250 Q350 244 340 262 L334 272" stroke-width="0.4"/>
      <path d="M398 250 L398 254" stroke-width="0.3"/>
      <path d="M436 200 Q444 194 452 200 M446 190 Q452 186 458 190" stroke-width="0.3"/>
      <path d="M288 280 L372 280" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「牽黃犬俱出上蔡東門逐狡兔」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">豈可得乎</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　指鹿為馬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M520 268 L700 268" stroke-width="0.4"/>
      <path d="M540 246 Q566 236 592 246 L592 258 Q566 264 540 258 Z" stroke-width="0.8"/>
      <circle cx="546" cy="242" r="6" stroke-width="0.8"/>
      <path d="M541 238 L532 222 M532 222 L524 214 M532 222 L526 228" stroke-width="0.6"/>
      <path d="M546 236 L548 220 L556 210 M548 220 L544 212" stroke-width="0.6"/>
      <path d="M540 248 L532 246 L526 250" stroke-width="0.4"/>
      <path d="M548 258 L548 268 M560 260 L560 268 M574 260 L574 268 M586 258 L586 268" stroke-width="0.5"/>
      <path d="M592 250 L602 244 L600 250 L604 254" stroke-width="0.4"/>
      <path d="M620 250 Q646 240 672 250 L672 262 Q646 268 620 262 Z" stroke-width="0.8"/>
      <circle cx="624" cy="248" r="5.5" stroke-width="0.7"/>
      <path d="M620 244 L614 238 L620 242" stroke-width="0.4"/>
      <path d="M628 252 L630 262 M634 250 L634 262" stroke-width="0.3"/>
      <path d="M636 256 L636 268 M648 258 L648 268 M660 258 L660 268 M670 256 L670 268" stroke-width="0.5"/>
      <path d="M672 250 L680 244 Q684 250 678 256" stroke-width="0.45"/>
      <path d="M616 262 L616 268 M676 262 L676 268" stroke-width="0.3"/>
      <path d="M528 210 L528 262 M692 210 L692 262" stroke-width="0.3"/>
      <path d="M528 210 L692 210" stroke-width="0.3"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「左右皆曰『馬也』」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">他一死，殿上再无人敢说是鹿</text>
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
        {"k": "一　倉鼠", "say": "「見吏舍廁中鼠食不絜，近人犬，數驚恐之。斯入倉，觀倉中鼠，食積粟，居大廡之下，不見人犬之憂。」——兩隻老鼠之差，不在鼠，在「處」。"},
        {"k": "二　簡冊", "say": "「臣聞吏議逐客，竊以為過矣。」——李斯議亦在逐中；這封為自己的書，恰好成了秦並天下的國策。"},
        {"k": "三　璽", "say": "「書已封，未授使者，始皇崩。書及璽皆在趙高所。」——帝制之下，權力的實際形狀常常就是一封信在誰的口袋裡。"},
    ]
    return page("三物", "列傳二十七　李斯列傳　倉鼠　簡冊　璽", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：倉鼠·簡冊·璽")


def b():
    d = [
        {"k": "一　沙丘之謀", "say": "「其年七月，始皇帝至沙丘，病甚，令趙高為書賜公子扶蘇曰……書已封，未授使者，始皇崩。」——一封信寫好了、封好了，就是沒有交出去。"},
        {"k": "二　上蔡東門", "say": "「斯出獄，與其中子俱執，顧謂其中子曰：『吾欲與若復牽黃犬俱出上蔡東門逐狡兔，豈可得乎！』」——三十餘年丞相，最後的願望是牽一條黃狗出城追兔子。"},
        {"k": "三　指鹿為馬", "say": "「高自知權重，乃獻鹿，謂之馬。二世問左右：『此乃鹿也？』左右皆曰『馬也』。」——這一節編在李斯傳末，用意極明：他一死，殿上再無一人敢說「這是鹿」。"},
    ]
    return page("三事", "列傳二十七　李斯列傳　沙丘之謀　上蔡東門　指鹿為馬", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：沙丘之謀·上蔡東門·指鹿為馬")


FIGS = {
    "sh087-a-sanwu": a,
    "sh087-b-sanshi": b,
}
