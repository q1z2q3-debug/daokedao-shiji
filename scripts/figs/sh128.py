# -*- coding: utf-8 -*-
"""SH128《龜策列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　龜甲</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M104 144 Q104 122 142 116 Q180 122 180 144 Q180 250 142 266 Q104 250 104 144 Z" stroke-width="0.46"/>
      <path d="M110 146 Q110 128 142 122 Q174 128 174 146 Q174 246 142 260 Q110 246 110 146 Z" stroke-width="0.14"/>
      <path d="M142 116 L142 266" stroke-width="0.42"/>
      <path d="M106 166 Q142 160 178 166" stroke-width="0.2"/>
      <path d="M107 192 Q142 186 177 192" stroke-width="0.2"/>
      <path d="M108 218 Q142 212 176 218" stroke-width="0.2"/>
      <path d="M110 244 Q142 238 174 244" stroke-width="0.2"/>
      <path d="M126 132 L126 256 M158 132 L158 256" stroke-width="0.12"/>
      <circle cx="142" cy="180" r="5" stroke-width="0.16"/>
      <circle cx="142" cy="180" r="1.8" stroke-width="0.08"/>
      <circle cx="130" cy="206" r="4.4" stroke-width="0.16"/>
      <circle cx="130" cy="206" r="1.5" stroke-width="0.08"/>
      <circle cx="154" cy="206" r="4.4" stroke-width="0.16"/>
      <circle cx="154" cy="206" r="1.5" stroke-width="0.08"/>
      <path d="M142 180 L142 192 M142 180 L134 172 M130 206 L124 214 M154 206 L160 214" stroke-width="0.1"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「吉日剔取其腹下甲」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">中縫一道，盾片四列，灼三處</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　兆坼</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <path d="M380 130 L380 266" stroke-width="0.6"/>
      <path d="M380 130 Q370 116 358 110" stroke-width="0.4"/>
      <path d="M380 130 Q390 116 402 110" stroke-width="0.4"/>
      <path d="M380 266 Q370 278 360 282" stroke-width="0.4"/>
      <path d="M380 266 Q390 278 400 282" stroke-width="0.4"/>
      <path d="M380 168 L352 160 M380 168 L408 160" stroke-width="0.3"/>
      <path d="M380 204 L356 212 M380 204 L404 212" stroke-width="0.3"/>
      <path d="M380 232 L370 236 M380 232 L390 236" stroke-width="0.18"/>
    </g>
    <text x="352" y="112" text-anchor="end" font-size="9" fill="#8C2E23" stroke="none">首仰</text>
    <text x="408" y="272" text-anchor="start" font-size="9" fill="#8C2E23" stroke="none">足開</text>
    <text x="344" y="164" text-anchor="end" font-size="9" fill="#8C2E23" stroke="none">內</text>
    <text x="414" y="164" text-anchor="start" font-size="9" fill="#8C2E23" stroke="none">外</text>
    <text x="414" y="238" text-anchor="start" font-size="8" fill="#7C6D5C" stroke="none">干</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「外者人也，內者自我也」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">直者為干，旁出為枝；首足內外各有名</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　蓍策</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M546 276 L544 138 M556 276 L555 142 M566 276 L566 134 M576 276 L576 136" stroke-width="0.18"/>
      <path d="M586 276 L587 138 M596 276 L598 134 M606 276 L608 142 M616 276 L619 136" stroke-width="0.18"/>
      <path d="M626 276 L630 138 M636 276 L641 142 M646 276 L652 136 M656 276 L663 140" stroke-width="0.18"/>
      <path d="M666 276 L674 136 M676 276 L685 142 M686 276 L696 138" stroke-width="0.18"/>
      <path d="M540 192 L700 196" stroke-width="0.3"/>
      <path d="M540 202 L700 206" stroke-width="0.3"/>
      <path d="M540 192 L540 202 M700 196 L700 206" stroke-width="0.1"/>
      <circle cx="706" cy="200" r="3.6" stroke-width="0.14"/>
      <path d="M706 204 Q710 212 706 218 M706 204 Q702 212 704 218" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「摓策定數，灼龜觀兆」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">五十根一束，古法取百莖，世取八十莖</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　伏靈兔絲</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 234 L216 234" stroke-width="0.7"/>
      <path d="M104 234 Q112 210 104 188 Q98 170 108 158 Q116 148 122 154" stroke-width="0.26"/>
      <path d="M126 234 Q134 212 128 192 Q124 176 134 166" stroke-width="0.26"/>
      <path d="M108 158 Q114 152 118 146 M104 188 Q96 186 92 182 M134 166 Q140 162 144 158" stroke-width="0.12"/>
      <circle cx="112" cy="174" r="2" stroke-width="0.12"/>
      <circle cx="120" cy="156" r="2" stroke-width="0.12"/>
      <circle cx="100" cy="196" r="2" stroke-width="0.12"/>
      <circle cx="132" cy="184" r="2" stroke-width="0.12"/>
      <circle cx="124" cy="204" r="2" stroke-width="0.12"/>
      <path d="M62 236 L206 236" stroke-width="0.6"/>
      <path d="M120 240 Q112 258 122 270 Q134 280 146 270 Q152 258 146 248 Q138 238 126 242 Z" stroke-width="0.46"/>
      <path d="M126 268 Q114 278 102 280 M142 274 Q154 280 166 280 M132 280 Q130 288 128 290 M136 250 Q132 262 134 272" stroke-width="0.24"/>
      <path d="M182 236 L182 210 M190 236 L190 210 M182 236 L190 236" stroke-width="0.2"/>
      <path d="M186 210 Q184 202 186 194 Q189 202 186 210 Z" stroke-width="0.2"/>
      <path d="M186 194 Q186 190 187 188" stroke-width="0.08"/>
    </g>
    <text x="104" y="140" text-anchor="middle" font-size="9" fill="#8C2E23" stroke="none">兔絲</text>
    <text x="196" y="234" text-anchor="start" font-size="8" fill="#8C2E23" stroke="none">燭</text>
    <text x="176" y="272" text-anchor="start" font-size="9" fill="#8C2E23" stroke="none">伏靈</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「下有伏靈，上有兔絲」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">雨後無風之夜，燭記其處，新布四丈環之</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　端門延頸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <path d="M316 280 L316 140 M408 280 L408 140" stroke-width="0.46"/>
      <path d="M308 140 L416 140" stroke-width="0.46"/>
      <path d="M308 148 L416 148" stroke-width="0.14"/>
      <path d="M308 140 L302 146 M416 140 L422 146" stroke-width="0.16"/>
      <path d="M316 280 L324 274 M408 280 L400 274" stroke-width="0.1"/>
      <path d="M334 280 L334 178 L390 178 L390 280" stroke-width="0.26"/>
      <path d="M334 178 L362 168 L390 178" stroke-width="0.2"/>
      <path d="M340 280 L340 186 M384 280 L384 186" stroke-width="0.06"/>
      <path d="M318 124 Q328 110 342 118 Q354 106 366 114 Q378 104 390 116 Q400 110 406 122" stroke-width="0.2"/>
      <path d="M330 134 Q338 126 348 130 Q356 124 366 128 Q374 122 384 130" stroke-width="0.12"/>
      <path d="M336 248 Q336 224 362 219 Q388 224 388 248 Q388 270 362 275 Q336 270 336 248 Z" stroke-width="0.46"/>
      <path d="M362 219 L362 275" stroke-width="0.2"/>
      <path d="M340 240 Q362 234 384 240 M341 257 Q362 251 383 257" stroke-width="0.1"/>
      <path d="M362 232 Q350 230 338 226" stroke-width="0.4"/>
      <path d="M338 226 L326 222" stroke-width="0.24"/>
      <path d="M326 222 L334 216 M326 222 L334 228" stroke-width="0.16"/>
      <path d="M362 254 Q374 252 386 250" stroke-width="0.3"/>
      <path d="M386 250 L398 248" stroke-width="0.2"/>
      <path d="M398 248 L390 242 M398 248 L390 254" stroke-width="0.14"/>
    </g>
    <text x="322" y="212" text-anchor="end" font-size="9" fill="#8C2E23" stroke="none">延頸</text>
    <text x="400" y="238" text-anchor="start" font-size="9" fill="#8C2E23" stroke="none">縮頸</text>
    <text x="362" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「入於端門，見於東箱」</text>
    <text x="362" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">前為謝，卻為去：三步而止</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　不成三瓦</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M540 152 Q599 132 662 152" stroke-width="0.46"/>
      <path d="M536 262 Q599 246 666 262" stroke-width="0.46"/>
      <path d="M552 156 L544 258 M566 168 L558 254 M582 172 L578 250 M600 174 L600 248 M618 172 L622 250 M640 168 L644 254 M652 156 L662 258" stroke-width="0.1"/>
      <path d="M540 178 Q599 158 662 178" stroke-width="0.26"/>
      <path d="M538 206 Q599 186 664 206" stroke-width="0.26"/>
      <path d="M537 234 Q599 214 665 234" stroke-width="0.26"/>
      <path d="M560 168 L556 264 M580 172 L576 258 M600 174 L600 254 M620 172 L624 258 M640 168 L646 264" stroke-width="0.3"/>
      <path d="M552 190 L550 258 M574 192 L572 252 M596 194 L596 250 M620 192 L622 252 M642 190 L646 258" stroke-width="0.3"/>
      <path d="M594 238 L594 262 M596 238 L596 262" stroke-width="0.08"/>
      <path d="M584 240 L590 242 M600 242 L606 240" stroke-width="0.08"/>
      <path d="M544 266 L566 266 L566 278 L544 278 Z" stroke-width="0.22"/>
      <path d="M548 270 L562 270 M548 274 L562 274" stroke-width="0.08"/>
      <path d="M570 270 L582 270 L582 278 L570 278 Z" stroke-width="0.18"/>
      <path d="M586 273 L597 273 L597 278 L586 278 Z" stroke-width="0.14"/>
      <path d="M674 284 L674 250 L688 250 L688 284" stroke-width="0.26"/>
      <path d="M676 242 Q682 234 688 242" stroke-width="0.14"/>
      <path d="M678 284 L678 256 M684 284 L684 256" stroke-width="0.08"/>
    </g>
    <text x="600" y="228" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">空</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「不成三瓦而陳之，以應之天」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">屋頂空三片，三片陳在階下</text>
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
        {"k":"一　龜甲","say":"「太卜官因以吉日剔取其腹下甲。」——取的是腹甲，不是背甲。腹甲平直，中縫一道，盾片四列，兩側有甲橋。尺二寸是王者之龜的尺寸；民人得七八寸，亦可寶。一件器物先有尺寸、有部位名，才談得上「法」。"},
        {"k":"二　兆坼","say":"「灼龜觀兆」——灼的是甲，看的是裂。直者為干，旁出為枝；上部曰首，下部曰足，向內曰內，向外曰外。於是「首仰」「足肣」「內外相應」這些詞才有了著落：不是玄談，是一套看裂縫的術語。"},
        {"k":"三　蓍策","say":"「摓策定數」——五十根蓍草，抽、掛、揲、扐，四營成一爻。古法要「百莖共一根」「莖長丈」，世不能得，乃取八十莖、六十莖。器物降格而法度猶存，這一節最見漢人的務實。"},
    ]
    return page("三物", "列傳六十八　龜策列傳　龜甲　兆坼　蓍策", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"dwa"'),
                height=620, tip="三格：龜甲·兆坼·蓍策")


def b():
    d = [
        {"k":"一　伏靈兔絲","say":"「下有伏靈，上有兔絲；上有擣蓍，下有神龜。」——伏靈是千歲松根，兔絲是它上面的纏草。找它的法子極具體：新雨之後、天清無風、夜裏割去兔絲、以燭照地、記下位置、新布四丈圍住，明日掘四尺至七尺。神物也要按步驟找，這是漢人的耐性。"},
        {"k":"二　端門延頸","say":"「入於端門，見於東箱……延頸而前，三步而止，縮頸而卻，復其故處。」——四個動作，衛平譯成兩句話：前是謝，卻是走。全篇最動人的一幕，不是龜有多神，是一隻被困的龜在殿上進退有度。"},
        {"k":"三　不成三瓦","say":"「天尚不全，故世為屋，不成三瓦而陳之，以應之天。」——屋頂故意空三片瓦，把三片陳在階下。不是偷工，是讓房子「不全」，好與不全的天相應。這一句是全部論證的支點：連天都不全，人何必求全。"},
    ]
    return page("三事", "列傳六十八　龜策列傳　伏靈　端門　三瓦", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"dwb"'),
                height=620, tip="三格：伏靈兔絲·端門延頸·不成三瓦")


FIGS = {
    "sh128-a-sanwu": a,
    "sh128-b-sanshi": b,
}
