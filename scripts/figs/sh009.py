# -*- coding: utf-8 -*-
"""SH009《呂太后本紀》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　永巷之門</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M64 284 L106 206 M208 284 L166 206" stroke-width="0.5"/>
      <path d="M80 284 L112 216 M194 284 L160 216" stroke-width="0.2"/>
      <path d="M96 284 L118 232 M178 284 L156 232" stroke-width="0.1"/>
      <path d="M102 204 L170 204 L170 250 L102 250 Z" stroke-width="0.6"/>
      <path d="M136 204 L136 250" stroke-width="0.3"/>
      <path d="M98 200 L174 200" stroke-width="0.3"/>
      <path d="M72 262 Q88 256 104 262 Q100 278 88 278 Q76 278 72 262" stroke-width="0.5"/>
      <path d="M88 258 L88 236" stroke-width="0.3"/>
      <path d="M82 236 L94 236" stroke-width="0.2"/>
      <path d="M110 268 L128 268" stroke-width="0.1"/>
    </g>
    <text x="136" y="194" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">永巷門</text>
    <text x="88" y="290" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">臼·杵</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃令永巷囚戚夫人」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">髡鉗，衣赭衣，令舂</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　南北軍符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <path d="M330 166 L360 166 L354 178 L360 190 L354 202 L360 214 L354 226 L360 238 L360 250 L330 250 Z" stroke-width="0.6"/>
      <path d="M372 166 L402 166 L402 250 L372 250 L372 238 L378 226 L372 214 L378 202 L372 190 L378 178 L372 166" stroke-width="0.6"/>
      <path d="M336 182 L352 182 M336 196 L352 196 M336 210 L352 210 M336 224 L352 224" stroke-width="0.12"/>
      <path d="M342 182 L342 224" stroke-width="0.1"/>
      <path d="M380 182 L396 182 M380 196 L396 196 M380 210 L396 210 M380 224 L396 224" stroke-width="0.12"/>
      <path d="M388 182 L388 224" stroke-width="0.1"/>
      <path d="M318 258 L414 258" stroke-width="0.2"/>
      <path d="M340 258 L340 264 M392 258 L392 264" stroke-width="0.1"/>
    </g>
    <text x="344" y="157" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">南軍</text>
    <text x="388" y="157" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">北軍</text>
    <text x="362" y="278" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">剖符為二</text>
    <text x="362" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「將兵居南北軍」</text>
    <text x="362" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">呂臺、呂產、呂祿為將</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　白馬之盟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M526 160 L538 160 L538 252 L526 252 Z" stroke-width="0.6"/>
      <path d="M546 160 L558 160 L558 252 L546 252 Z" stroke-width="0.6"/>
      <path d="M566 160 L578 160 L578 252 L566 252 Z" stroke-width="0.6"/>
      <path d="M522 182 L582 182 M522 220 L582 220" stroke-width="0.24"/>
      <path d="M530 192 L530 210 M536 192 L536 210" stroke-width="0.1"/>
      <path d="M550 168 L550 178 M550 192 L550 210 M550 230 L550 244" stroke-width="0.1"/>
      <path d="M570 168 L570 178 M570 192 L570 210 M570 230 L570 244" stroke-width="0.1"/>
      <path d="M604 210 Q644 200 684 210 Q688 226 684 234 Q644 244 604 234 Q600 226 604 210 Z" stroke-width="0.6"/>
      <path d="M610 214 Q644 206 678 214 Q680 226 678 230 Q644 240 610 230 Q608 226 610 214 Z" stroke-width="0.2"/>
      <path d="M624 220 Q640 214 658 218 Q664 224 660 230 L628 231 Q618 226 624 220 Z" stroke-width="0.24"/>
      <path d="M634 222 L650 224 M632 227 L654 228" stroke-width="0.12"/>
      <path d="M644 208 Q650 214 644 218 Q638 214 644 208" stroke-width="0.3"/>
      <path d="M600 236 L612 236" stroke-width="0.1"/>
    </g>
    <text x="552" y="150" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">盟書三簡</text>
    <text x="668" y="252" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">槃</text>
    <text x="610" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「非劉氏而王，天下共擊之」</text>
    <text x="610" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">高帝刑白馬盟</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　兩卮酖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M66 248 L206 248 M66 254 L206 254" stroke-width="0.5"/>
      <path d="M74 254 L74 284 M198 254 L198 284" stroke-width="0.4"/>
      <path d="M74 268 L198 268" stroke-width="0.1"/>
      <path d="M92 196 L120 196 L116 248 L96 248 Z" stroke-width="0.6"/>
      <path d="M92 196 L120 196" stroke-width="0.4"/>
      <path d="M120 206 L130 206 Q134 212 130 218 L120 218" stroke-width="0.3"/>
      <path d="M98 204 L98 212 M108 204 L108 212" stroke-width="0.1"/>
      <path d="M94 216 L114 216 M96 232 L112 232" stroke-width="0.1"/>
      <path d="M148 232 L176 222 L186 246 L156 252 Z" stroke-width="0.6"/>
      <path d="M176 222 L186 246" stroke-width="0.4"/>
      <path d="M186 244 Q196 248 204 246" stroke-width="0.24"/>
      <path d="M188 250 Q198 253 206 250" stroke-width="0.1"/>
      <path d="M140 238 L146 240" stroke-width="0.1"/>
    </g>
    <text x="136" y="188" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">酖</text>
    <text x="204" y="240" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">泛</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃令酌兩卮酖，置前」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">自起泛孝惠卮</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　日食晝晦</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <circle cx="352" cy="192" r="44" stroke-width="0.7"/>
      <path d="M352 132 L352 120 M352 252 L352 264 M292 192 L280 192 M412 192 L424 192" stroke-width="0.24"/>
      <path d="M322 162 L314 154 M382 162 L390 154 M322 222 L314 230 M382 222 L390 230" stroke-width="0.24"/>
      <path d="M352 148 L352 236 M308 192 L396 192" stroke-width="0.1"/>
      <circle cx="370" cy="184" r="30" stroke-width="0.5"/>
      <path d="M348 168 L392 168 M344 174 L394 174 M342 180 L396 180 M342 186 L396 186 M344 192 L394 192 M348 198 L392 198 M352 204 L388 204" stroke-width="0.18"/>
      <path d="M352 158 Q370 152 388 160" stroke-width="0.12"/>
      <path d="M296 266 L408 266" stroke-width="0.2"/>
    </g>
    <text x="352" y="128" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">日</text>
    <text x="398" y="172" font-size="7" fill="#8C2E23" stroke="none">月</text>
    <text x="352" y="280" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">晝晦</text>
    <text x="362" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「己丑，日食，晝晦」</text>
    <text x="362" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">太后曰：此為我也</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　除宮</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M540 186 L652 186 M544 194 L648 194" stroke-width="0.5"/>
      <path d="M556 194 L556 284 M636 194 L636 284" stroke-width="0.5"/>
      <path d="M570 194 L570 284 M622 194 L622 284" stroke-width="0.4"/>
      <path d="M570 212 L622 212 L622 284 M570 212 L570 284" stroke-width="0.24"/>
      <path d="M596 212 L596 284" stroke-width="0.14"/>
      <path d="M556 232 L570 232 M622 232 L636 232" stroke-width="0.1"/>
      <path d="M534 284 L534 212" stroke-width="0.3"/>
      <path d="M534 220 L546 220 M544 216 L548 224" stroke-width="0.24"/>
      <path d="M526 280 L542 280" stroke-width="0.1"/>
      <path d="M656 250 L700 250 L700 268 L656 268 Z" stroke-width="0.4"/>
      <path d="M656 250 Q678 236 700 250" stroke-width="0.4"/>
      <circle cx="666" cy="274" r="8" stroke-width="0.4"/>
      <circle cx="692" cy="274" r="8" stroke-width="0.4"/>
      <path d="M700 258 L714 250" stroke-width="0.24"/>
      <path d="M664 256 L692 256 M664 262 L692 262" stroke-width="0.1"/>
    </g>
    <text x="596" y="178" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">端門</text>
    <text x="528" y="206" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">戟</text>
    <text x="678" y="234" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">乘輿</text>
    <text x="600" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「奉天子法駕，迎代王於邸」</text>
    <text x="600" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">宮謹除</text>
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
      {"k":"一　永巷之門","say":"永巷是宮中長巷，也是幽禁之所。戚夫人被「髡鉗，衣赭衣，令舂」——剃髮、鐵圈束頸、穿罪人之衣、每日舂米。一扇巷門，關住了一個寵妃。"},
      {"k":"二　南北軍符","say":"南軍衛宮城，北軍護京城，漢初兵柄盡在此。張辟彊年十五，一句「拜呂臺、呂產、呂祿為將，將兵居南北軍」，太后「其哭乃哀」。兩半剖符，換一個太后的眼淚。"},
      {"k":"三　白馬之盟","say":"「高帝刑白馬盟曰：非劉氏而王，天下共擊之。」盟書三簡在前，槃血在側。此後王陵抱着它不放，陳平周勃繞過它，呂后一步一步把它挪成活口——一篇的律法，就在這一紙上。"},
    ]
    return page("三物","本紀九　呂太后本紀　永巷　南北軍　白馬盟",A_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwa"'),
                height=620,tip="三格：永巷之門·南北軍符·白馬之盟")

def b():
    d=[
      {"k":"一　兩卮酖","say":"兩杯都下了毒，一齊放在齊王面前。齊王起為壽，孝惠也起，取卮欲俱為壽——太后「恐」，「自起泛孝惠卮」。一席家宴，三個人都在賭命；一個「泛」字，把酒倒了，也把這篇的親情倒了。"},
      {"k":"二　日食晝晦","say":"「己丑，日食，晝晦。太后惡之，心不樂，乃謂左右曰：此為我也。」——她知道天在說誰。史公把這一日記下來，不加一字評論。"},
      {"k":"三　除宮","say":"端門十人持戟：「天子在也，足下何為者而入？」太尉往諭，十人皆掊兵而去。滕公以乘輿車載少帝出，法駕迎代王於邸。一夜之間，宮換了主人，年號還沒換。"},
    ]
    return page("三事","本紀九　呂太后本紀　酖　日食　除宮",B_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwb"'),
                height=620,tip="三格：兩卮酖·日食晝晦·除宮")

FIGS={"sh009-a-sanwu":a,"sh009-b-sanshi":b}
