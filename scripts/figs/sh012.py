# -*- coding: utf-8 -*-
"""SH012《孝武本紀》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　泰畤之壇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M48 284 L232 284" stroke-width="0.7"/>
      <path d="M84 284 L96 262 L168 262 L180 284" stroke-width="0.5"/>
      <path d="M100 262 L110 244 L154 244 L164 262" stroke-width="0.4"/>
      <path d="M114 244 L122 228 L142 228 L150 244" stroke-width="0.3"/>
      <path d="M146 228 L146 218" stroke-width="0.2"/>
      <path d="M138 218 L154 218" stroke-width="0.14"/>
      <path d="M84 284 L52 284 M180 284 L212 284" stroke-width="0.16"/>
      <path d="M96 262 L60 262 M164 262 L200 262" stroke-width="0.14"/>
      <path d="M90 272 L58 276 M172 272 L204 276" stroke-width="0.1"/>
      <path d="M110 250 L72 254 M154 250 L192 254" stroke-width="0.1"/>
      <path d="M118 232 L86 236 M142 232 L174 236" stroke-width="0.1"/>
      <rect x="64" y="266" width="14" height="8" stroke-width="0.2"/>
      <rect x="212" y="266" width="12" height="7" stroke-width="0.2"/>
      <rect x="84" y="246" width="12" height="7" stroke-width="0.2"/>
      <rect x="186" y="246" width="10" height="6" stroke-width="0.2"/>
    </g>
    <text x="146" y="210" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">三垓</text>
    <text x="72" y="252" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">五帝壇</text>
    <text x="146" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「壇三垓，除八通鬼道」</text>
    <text x="146" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">泰一壇，放薄忌之制</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　玉牒之匱</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M286 284 L462 284" stroke-width="0.7"/>
      <path d="M320 284 L320 202 L416 202 L416 284" stroke-width="0.6"/>
      <path d="M320 202 L336 190 L432 190 L416 202" stroke-width="0.4"/>
      <path d="M416 202 L432 190 L432 278 L416 284" stroke-width="0.4"/>
      <path d="M320 216 L336 204 M320 242 L336 230" stroke-width="0.14"/>
      <path d="M394 202 L394 190" stroke-width="0.12"/>
      <path d="M382 236 L398 236 M382 244 L398 244 M382 252 L394 252" stroke-width="0.14"/>
      <rect x="344" y="216" width="56" height="26" stroke-width="0.4"/>
      <path d="M350 224 L386 224 M350 232 L380 232 M350 238 L372 238" stroke-width="0.12"/>
      <path d="M344 216 L352 208 L408 208 L400 216" stroke-width="0.3"/>
      <path d="M320 262 L336 250 L432 250" stroke-width="0.12"/>
      <circle cx="380" cy="196" r="5" stroke-width="0.2"/>
    </g>
    <text x="374" y="200" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">玉牒</text>
    <text x="404" y="232" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">匱</text>
    <text x="362" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「其下則有玉牒書，書祕」</text>
    <text x="362" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">封廣丈二尺，高九尺</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　建章之闕</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M508 284 L700 284" stroke-width="0.7"/>
      <path d="M548 284 L548 208 L572 208 L572 284" stroke-width="0.5"/>
      <path d="M630 284 L630 208 L654 208 L654 284" stroke-width="0.5"/>
      <path d="M538 208 L582 208 L572 188 L548 188 Z" stroke-width="0.4"/>
      <path d="M620 208 L664 208 L654 188 L630 188 Z" stroke-width="0.4"/>
      <path d="M556 216 L564 216 M556 226 L564 226 M556 236 L564 236" stroke-width="0.1"/>
      <path d="M638 216 L646 216 M638 226 L646 226 M638 236 L646 236" stroke-width="0.1"/>
      <path d="M572 284 L630 284" stroke-width="0.2"/>
      <path d="M584 284 L584 250 L618 284 L618 250" stroke-width="0.16"/>
      <path d="M578 250 L624 250 L614 236 L588 236 Z" stroke-width="0.3"/>
      <path d="M592 250 L592 244 M608 250 L608 244" stroke-width="0.1"/>
      <path d="M586 236 L586 226 M614 236 L614 226" stroke-width="0.1"/>
      <path d="M526 284 L526 268 M676 284 L676 268" stroke-width="0.1"/>
    </g>
    <text x="558" y="172" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">闕</text>
    <text x="601" y="216" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">千門萬戶</text>
    <text x="600" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「其東則鳳闕，高二十餘丈」</text>
    <text x="600" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">度為千門萬戶</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　帛書飯牛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M48 284 L232 284" stroke-width="0.7"/>
      <path d="M64 284 L64 236 L120 236 L120 284" stroke-width="0.5"/>
      <path d="M60 236 L124 236" stroke-width="0.4"/>
      <path d="M70 284 L70 246 M84 284 L84 246 M98 284 L98 246 M112 284 L112 246" stroke-width="0.12"/>
      <path d="M70 262 L112 262" stroke-width="0.1"/>
      <path d="M146 246 L198 236 L206 258 L154 268 Z" stroke-width="0.5"/>
      <path d="M146 246 L154 268 M198 236 L206 258" stroke-width="0.2"/>
      <path d="M160 250 L194 243 M164 258 L198 251" stroke-width="0.12"/>
      <path d="M163 272 L163 282 M190 268 L190 278" stroke-width="0.1"/>
      <path d="M206 254 L226 254 M206 264 L226 264" stroke-width="0.14"/>
      <path d="M60 214 L92 214" stroke-width="0.1"/>
    </g>
    <text x="176" y="230" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">帛書</text>
    <text x="92" y="226" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">芻槽</text>
    <text x="146" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃為帛書以飯牛」</text>
    <text x="146" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">詳弗知也，言牛腹中有奇</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　汾陰出鼎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M284 284 L462 284" stroke-width="0.7"/>
      <path d="M320 284 Q352 268 384 284 Q412 296 442 284" stroke-width="0.4"/>
      <path d="M352 232 Q354 258 380 264 Q406 258 408 232 Z" stroke-width="0.5"/>
      <path d="M348 232 L412 232" stroke-width="0.45"/>
      <path d="M362 232 Q362 218 372 232" stroke-width="0.26"/>
      <path d="M390 232 Q400 218 400 232" stroke-width="0.26"/>
      <path d="M366 262 L362 280 M380 266 L380 282 M396 262 L400 280" stroke-width="0.3"/>
      <path d="M356 250 L364 252 M398 252 L406 250" stroke-width="0.14"/>
      <path d="M300 274 L316 274 M430 274 L448 274" stroke-width="0.1"/>
      <path d="M330 288 L336 280 M396 288 L390 280" stroke-width="0.14"/>
    </g>
    <text x="382" y="208" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">鼎</text>
    <text x="322" y="266" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">土坑</text>
    <text x="378" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「見地如鉤狀，掊視得鼎」</text>
    <text x="378" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">文鏤毋款識</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　封禪上山</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M510 284 L702 284" stroke-width="0.7"/>
      <path d="M514 284 L636 176 L700 284" stroke-width="0.5"/>
      <path d="M580 216 L566 284 M636 176 L660 284" stroke-width="0.1"/>
      <rect x="622" y="150" width="28" height="26" stroke-width="0.5"/>
      <path d="M622 160 L650 160 M622 168 L644 168" stroke-width="0.12"/>
      <path d="M616 176 L656 176" stroke-width="0.24"/>
      <path d="M586 252 L670 252" stroke-width="0.1"/>
      <path d="M552 268 L580 268 M654 260 L680 260" stroke-width="0.14"/>
      <path d="M522 250 L530 244 M544 236 L552 230" stroke-width="0.1"/>
      <path d="M690 240 L698 232 M676 226 L684 218" stroke-width="0.1"/>
    </g>
    <text x="636" y="144" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">封</text>
    <text x="676" y="230" text-anchor="middle" font-size="7" fill="#7C6D5C" stroke="none">泰山</text>
    <text x="600" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「封泰山下東方」</text>
    <text x="600" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">天子獨與侍中奉車子侯上</text>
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
      {"k":"一　泰畤之壇","say":"「令祠官寬舒等具泰一祠壇，壇放薄忌泰一壇，壇三垓。五帝壇環居其下，各如其方，黃帝西南，除八通鬼道。」三層壇、八方道、五帝各據一方——一座壇，就是一套神的秩序圖。這是漢家第一次為泰一立專畤。"},
      {"k":"二　玉牒之匱","say":"「封廣丈二尺，高九尺，其下則有玉牒書，書祕。」玉牒上的字，誰也沒看見。一隻石匱埋在封土之下，裏面是皇帝寫給天的話。封禪流傳兩千年，這一句最像謎。"},
      {"k":"三　建章之闕","say":"「於是作建章宮，度為千門萬戶。其東則鳳闕，高二十餘丈。」求仙求到最後，求出的是一座千門萬戶的宮、一座二十丈的闕。方士說仙人好樓居，於是樓越起越高。"},
    ]
    return page("三物","本紀十二　孝武本紀　泰畤　玉牒　建章",A_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwa"'),
                height=620,tip="三格：泰畤之壇·玉牒之匱·建章之闕")

def b():
    d=[
      {"k":"一　帛書飯牛","say":"「乃為帛書以飯牛，詳弗知也，言此牛腹中有奇。殺而視之，得書。」少翁把帛書混進草料，讓牛吞下，再殺牛取書，說是天書。一頭牛、一卷帛、一句「詳弗知也」——這是全篇最不堪的一幕，也是方士手法的縮影。"},
      {"k":"二　汾陰出鼎","say":"「見地如鉤狀，掊視得鼎。鼎大異於眾鼎，文鏤毋款識。」巫錦在祠旁看見地裂如鉤，挖出一隻沒有銘文的鼎。有司說這是「一統」之象，於是一隻來歷不明的銅器，成了天命。"},
      {"k":"三　封禪上山","say":"「封泰山下東方，如郊祠泰一之禮。封廣丈二尺，高九尺，其下則有玉牒書，書祕。禮畢，天子獨與侍中奉車子侯上泰山，亦有封。其事皆禁。」一場天下仰望的大典，上山的最後只有一個人。"},
    ]
    return page("三事","本紀十二　孝武本紀　飯牛　得鼎　封禪",B_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwb"'),
                height=620,tip="三格：帛書飯牛·汾陰出鼎·封禪上山")

FIGS={"sh012-a-sanwu":a,"sh012-b-sanshi":b}
