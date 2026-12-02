# -*- coding: utf-8 -*-
"""SH011《孝景本紀》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　陽陵之土</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M48 284 L232 284" stroke-width="0.7"/>
      <path d="M92 284 L118 230 L168 230 L194 284" stroke-width="0.5"/>
      <path d="M118 230 L104 284 M168 230 L182 284" stroke-width="0.16"/>
      <path d="M118 244 L168 244 M112 258 L174 258 M106 272 L180 272" stroke-width="0.12"/>
      <path d="M48 284 L48 272 M64 284 L64 272 M80 284 L80 272" stroke-width="0.1"/>
      <path d="M88 272 L92 272 M194 272 L200 272" stroke-width="0.1"/>
      <rect x="198" y="232" width="34" height="30" stroke-width="0.4"/>
      <path d="M198 252 L232 252 M215 232 L215 262" stroke-width="0.16"/>
      <path d="M204 232 L204 226 M226 232 L226 226" stroke-width="0.14"/>
      <circle cx="66" cy="240" r="10" stroke-width="0.4"/>
      <rect x="61" y="235" width="10" height="10" stroke-width="0.24"/>
      <path d="M66 228 L66 232" stroke-width="0.2"/>
      <path d="M52 258 L84 258" stroke-width="0.12"/>
    </g>
    <text x="143" y="220" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">陵</text>
    <text x="215" y="222" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">陵邑</text>
    <text x="66" y="222" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">二十萬</text>
    <text x="146" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「募徙陽陵，予錢二十萬」</text>
    <text x="146" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">五年三月，作陽陵、渭橋</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　津關之傳</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M284 284 L462 284" stroke-width="0.7"/>
      <path d="M312 284 L312 196 M436 284 L436 196" stroke-width="0.7"/>
      <path d="M304 196 L444 196" stroke-width="0.5"/>
      <path d="M304 188 L304 196 M444 188 L444 196" stroke-width="0.24"/>
      <path d="M300 204 L300 284 M448 204 L448 284" stroke-width="0.24"/>
      <path d="M340 284 L340 200 M408 284 L408 200" stroke-width="0.24"/>
      <path d="M340 200 L374 200 M374 200 L374 284" stroke-width="0.3"/>
      <path d="M344 216 L370 216 M344 232 L370 232 M344 248 L370 248 M344 264 L364 264" stroke-width="0.1"/>
      <path d="M374 212 L408 212 M374 240 L408 240" stroke-width="0.1"/>
      <path d="M378 196 L378 150" stroke-width="0.24"/>
      <rect x="356" y="112" width="44" height="38" stroke-width="0.5"/>
      <path d="M364 126 L392 126 M364 136 L392 136 M364 146 L386 146" stroke-width="0.14"/>
      <path d="M368 112 L368 104 M388 112 L388 104" stroke-width="0.18"/>
      <circle cx="378" cy="102" r="7" stroke-width="0.24"/>
    </g>
    <text x="378" y="96" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">封泥</text>
    <text x="336" y="120" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">傳</text>
    <text x="320" y="252" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">關</text>
    <text x="360" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「復置津關，用傳出入」</text>
    <text x="360" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">傳者，符信也</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　七緵之布</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L704 284" stroke-width="0.7"/>
      <path d="M548 284 L548 210 L614 210 L614 284" stroke-width="0.5"/>
      <path d="M548 210 L556 202 L622 202 L614 210" stroke-width="0.4"/>
      <path d="M556 202 L556 284" stroke-width="0.3"/>
      <path d="M548 226 L614 226 M548 242 L614 242 M548 258 L614 258 M548 274 L614 274" stroke-width="0.14"/>
      <path d="M548 284 Q560 290 572 284" stroke-width="0.16"/>
      <path d="M548 268 Q556 264 562 268" stroke-width="0.12"/>
      <path d="M628 284 L642 284" stroke-width="0.18"/>
      <path d="M634 284 L634 202" stroke-width="0.4"/>
      <path d="M626 210 L642 210 M626 220 L642 220 M626 230 L642 230 M626 240 L642 240 M626 250 L642 250 M626 260 L642 260 M626 270 L642 270" stroke-width="0.1"/>
    </g>
    <text x="582" y="194" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">七緵</text>
    <text x="652" y="240" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">尺</text>
    <text x="600" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「令徒隸衣七緵布」</text>
    <text x="600" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">粗布七縷，省其費</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　朝衣東市</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M48 284 L236 284" stroke-width="0.7"/>
      <path d="M96 284 L96 196 M192 284 L192 196" stroke-width="0.24"/>
      <path d="M92 196 L196 196" stroke-width="0.7"/>
      <path d="M92 190 L92 196 M196 190 L196 196" stroke-width="0.2"/>
      <path d="M144 200 L128 208 L110 228 L110 252 Q118 258 126 252 L126 278 Q144 284 162 278 L162 252 Q170 258 178 252 L178 228 L160 208 Z" stroke-width="0.5"/>
      <path d="M144 200 L134 210 M144 200 L154 210" stroke-width="0.3"/>
      <path d="M144 212 L144 244" stroke-width="0.16"/>
      <path d="M126 270 L126 278 M162 270 L162 278" stroke-width="0.16"/>
      <path d="M196 236 L214 236 M196 246 L214 246" stroke-width="0.14"/>
      <path d="M190 262 L214 262" stroke-width="0.1"/>
    </g>
    <text x="150" y="186" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">朝衣</text>
    <text x="212" y="228" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">東市</text>
    <text x="146" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「天子為誅晁錯」</text>
    <text x="146" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">朝衣斬東市</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　梁分為五</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M284 284 L470 284" stroke-width="0.7"/>
      <rect x="296" y="196" width="164" height="76" stroke-width="0.5"/>
      <path d="M296 234 L460 234" stroke-width="0.2"/>
      <path d="M352 196 L352 234 M408 196 L408 234" stroke-width="0.2"/>
      <path d="M386 234 L386 272" stroke-width="0.2"/>
      <rect x="312" y="206" width="10" height="10" stroke-width="0.24"/>
      <rect x="368" y="206" width="10" height="10" stroke-width="0.24"/>
      <rect x="424" y="206" width="10" height="10" stroke-width="0.24"/>
      <rect x="330" y="246" width="10" height="10" stroke-width="0.24"/>
      <rect x="424" y="246" width="10" height="10" stroke-width="0.24"/>
      <path d="M386 284 L386 272" stroke-width="0.14"/>
      <path d="M296 268 L292 268" stroke-width="0.12"/>
    </g>
    <text x="378" y="188" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">梁地五分</text>
    <text x="378" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「梁分為五」</text>
    <text x="378" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">五子皆王，一封而盡</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　遺詔戶錢</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M516 284 L704 284" stroke-width="0.7"/>
      <rect x="536" y="196" width="52" height="76" stroke-width="0.5"/>
      <path d="M544 210 L580 210 M544 222 L580 222 M544 234 L580 234 M544 246 L574 246 M544 258 L568 258" stroke-width="0.16"/>
      <path d="M562 196 L562 190 M548 190 L576 190" stroke-width="0.2"/>
      <path d="M536 204 L528 204 M588 204 L596 204" stroke-width="0.12"/>
      <circle cx="646" cy="222" r="13" stroke-width="0.4"/>
      <rect x="640" y="216" width="12" height="12" stroke-width="0.2"/>
      <circle cx="646" cy="252" r="13" stroke-width="0.4"/>
      <rect x="640" y="246" width="12" height="12" stroke-width="0.2"/>
      <circle cx="646" cy="272" r="10" stroke-width="0.3"/>
      <rect x="641" y="267" width="10" height="10" stroke-width="0.16"/>
      <path d="M646 210 L646 206" stroke-width="0.2"/>
      <path d="M664 240 Q670 246 668 254 M664 262 Q670 270 666 276" stroke-width="0.14"/>
      <circle cx="562" cy="196" r="6" stroke-width="0.24"/>
      <path d="M600 200 L700 200" stroke-width="0.1"/>
    </g>
    <text x="562" y="188" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">詔版</text>
    <text x="672" y="220" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">戶百錢</text>
    <text x="600" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「天下戶百錢」</text>
    <text x="600" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">賜至民為父後者</text>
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
      {"k":"一　陽陵之土","say":"「五年三月，作陽陵、渭橋。五月，募徙陽陵，予錢二十萬。」景帝為自己起陵，又出錢請人搬到陵旁去住。一座土丘、一片陵邑、每戶二十萬錢——這是漢家徙陵的老辦法，也是這一朝最實在的一筆支出。"},
      {"k":"二　津關之傳","say":"「復置津關，用傳出入。」文帝時曾除關禁，景帝元年又復置。一塊木傳、一丸封泥，出入關要驗。天下的門一扇扇關回來，與同一年「以趙國為邯鄲郡」是同一個方向的動作。"},
      {"k":"三　七緵之布","say":"「令徒隸衣七緵布。」七緵是粗布，縷數少，價賤。詔書管到囚徒身上穿幾縷的布——這是最節省的一條詔，也是把天下的用度一寸寸往下壓的一條詔。"},
    ]
    return page("三物","本紀十一　孝景本紀　陽陵　津關　七緵",A_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwa"'),
                height=620,tip="三格：陽陵之土·津關之傳·七緵之布")

def b():
    d=[
      {"k":"一　朝衣東市","say":"「天子為誅晁錯，遣袁盎諭告，不止。」七國起，朝廷先殺自己的御史大夫。一件朝衣掛在東市的架子上，衣還在，人已不在——史公只寫「誅晁錯」三字，不寫血。"},
      {"k":"二　梁分為五","say":"「立梁孝王子明為濟川王，子彭離為濟東王，子定為山陽王，子不識為濟陰王。梁分為五。」一國之地，五個兒子各得一份。這是後來主父偃推恩令的先行版：不削，只分。"},
      {"k":"三　遺詔戶錢","say":"「遺詔賜諸侯王以下至民為父後爵一級，天下戶百錢。」一篇二十三年的本紀，遺詔只兩行：一級爵、一百錢，再加一句「出宮人歸其家」。沒有大話，只有結帳。"},
    ]
    return page("三事","本紀十一　孝景本紀　東市　梁分　遺詔",B_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwb"'),
                height=620,tip="三格：朝衣東市·梁分為五·遺詔戶錢")

FIGS={"sh011-a-sanwu":a,"sh011-b-sanshi":b}
