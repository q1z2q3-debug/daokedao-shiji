# -*- coding: utf-8 -*-
"""SH105《扁鵲倉公列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　禁方之書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M96 190 L190 190 L190 262 L96 262 Z" stroke-width="0.6"/>
      <path d="M104 190 L104 262 M114 190 L114 262 M124 190 L124 262 M134 190 L134 262 M144 190 L144 262 M154 190 L154 262 M164 190 L164 262 M174 190 L174 262 M184 190 L184 262" stroke-width="0.15"/>
      <path d="M92 204 L194 204 M92 248 L194 248" stroke-width="0.5"/>
      <path d="M92 204 L88 208 M92 248 L88 252 M194 204 L198 208 M194 248 L198 252" stroke-width="0.2"/>
      <path d="M190 196 Q200 200 200 212 Q200 224 190 228" stroke-width="0.5"/>
      <path d="M190 236 Q198 240 198 250 Q198 260 190 262" stroke-width="0.35"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃悉取其禁方書盡與扁鵲」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">先要一句「毋泄」，才肯給書</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　上池之水</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 284 L470 284" stroke-width="0.7"/>
      <path d="M318 250 Q380 236 442 250 Q380 264 318 250 Z" stroke-width="0.6"/>
      <path d="M324 252 Q380 266 436 252 L430 272 Q380 280 330 272 Z" stroke-width="0.5"/>
      <path d="M330 272 L328 282 M430 272 L432 282" stroke-width="0.35"/>
      <path d="M344 248 Q360 242 376 248 M384 248 Q400 242 416 248" stroke-width="0.25"/>
      <path d="M296 240 L318 240 L318 264 L296 264 Z" stroke-width="0.45"/>
      <path d="M296 240 L318 264 M318 240 L296 264" stroke-width="0.3"/>
      <path d="M305 240 L305 234 M311 240 L311 234" stroke-width="0.25"/>
      <path d="M305 234 Q308 230 311 234" stroke-width="0.2"/>
      <path d="M448 254 Q458 250 462 258 Q456 268 446 264" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「飲是以上池之水，三十日當知物矣」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">先換身體，再受文字</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　診籍之牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M530 284 L710 284" stroke-width="0.7"/>
      <path d="M570 198 L660 198 L660 230 L570 230 Z" stroke-width="0.6"/>
      <path d="M576 202 L576 226 M586 202 L586 226 M596 202 L596 226 M606 202 L606 226 M616 202 L616 226 M626 202 L626 226 M636 202 L636 226 M646 202 L646 226" stroke-width="0.15"/>
      <path d="M566 234 L656 234 L656 266 L566 266 Z" stroke-width="0.6"/>
      <path d="M572 238 L572 262 M582 238 L582 262 M592 238 L592 262 M602 238 L602 262 M612 238 L612 262 M622 238 L622 262 M632 238 L632 262 M642 238 L642 262" stroke-width="0.15"/>
      <path d="M566 240 L660 240 M566 260 L660 260" stroke-width="0.3"/>
      <path d="M562 266 L570 270 M660 266 L668 270" stroke-width="0.2"/>
      <path d="M562 270 L560 276" stroke-width="0.2"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「今臣意所診者，皆有診籍」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">信不立於必中，而立於可查</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　尸蹷之起</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M64 258 L172 258 L172 268 L64 268 Z" stroke-width="0.6"/>
      <path d="M68 268 L66 282 M168 268 L170 282" stroke-width="0.45"/>
      <circle cx="78" cy="248" r="5" stroke-width="0.5"/>
      <path d="M83 251 L86 253" stroke-width="0.2"/>
      <path d="M86 253 L138 254" stroke-width="0.45"/>
      <path d="M138 254 L154 252 M138 254 L152 257" stroke-width="0.3"/>
      <path d="M98 252 L96 258 M118 252 L119 258" stroke-width="0.2"/>
      <path d="M106 254 L104 251 M128 254 L130 251" stroke-width="0.2"/>
      <circle cx="196" cy="212" r="5.5" stroke-width="0.6"/>
      <path d="M196 218 L196 250" stroke-width="0.5"/>
      <path d="M188 222 L204 222" stroke-width="0.4"/>
      <path d="M196 250 L188 268 M196 250 L204 268" stroke-width="0.4"/>
      <path d="M184 268 L194 268 M200 268 L210 268" stroke-width="0.25"/>
      <path d="M192 226 L172 244" stroke-width="0.35"/>
      <path d="M172 244 L158 250" stroke-width="0.3"/>
      <path d="M158 250 L150 253" stroke-width="0.2"/>
      <path d="M158 246 L158 254" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「此所謂『尸蹷』者也……太子未死也」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">形靜如死，而氣未絕</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　望而退走</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 284 L470 284" stroke-width="0.7"/>
      <path d="M300 202 L300 276 M356 202 L356 276" stroke-width="0.6"/>
      <path d="M294 196 L362 196 L362 202 L294 202 Z" stroke-width="0.5"/>
      <path d="M308 208 L308 276 L330 276 L330 208 Z" stroke-width="0.5"/>
      <path d="M338 208 L338 276 L350 276 L350 208 Z" stroke-width="0.5"/>
      <path d="M318 216 L318 270 M344 216 L344 270" stroke-width="0.15"/>
      <circle cx="424" cy="212" r="5.5" stroke-width="0.6"/>
      <path d="M424 218 L420 248" stroke-width="0.5"/>
      <path d="M414 224 L428 222" stroke-width="0.4"/>
      <path d="M420 248 L404 268 M420 248 L434 266" stroke-width="0.4"/>
      <path d="M400 268 L410 268 M430 266 L440 266" stroke-width="0.25"/>
      <path d="M416 228 L404 240 M428 224 L438 236" stroke-width="0.3"/>
      <path d="M398 232 L392 226 M396 238 L390 234" stroke-width="0.2"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「望見桓侯而退走」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">病在骨髓，來了也無用</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　上書贖刑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M530 284 L710 284" stroke-width="0.7"/>
      <circle cx="572" cy="212" r="5.5" stroke-width="0.6"/>
      <path d="M566 209 Q572 204 578 209" stroke-width="0.2"/>
      <path d="M572 218 L572 246" stroke-width="0.5"/>
      <path d="M562 222 L582 222" stroke-width="0.4"/>
      <path d="M572 246 L554 256 M554 256 L568 260" stroke-width="0.4"/>
      <path d="M572 246 L588 256 M588 256 L574 260" stroke-width="0.4"/>
      <path d="M552 260 L568 260" stroke-width="0.2"/>
      <path d="M548 264 L566 264 M574 264 L592 264" stroke-width="0.2"/>
      <path d="M566 226 L586 236" stroke-width="0.35"/>
      <path d="M586 236 L592 232" stroke-width="0.25"/>
      <path d="M592 222 L616 222 L616 248 L592 248 Z" stroke-width="0.5"/>
      <path d="M596 226 L596 244 M602 226 L602 244 M608 226 L608 244" stroke-width="0.15"/>
      <path d="M596 222 L592 220 M612 222 L616 220" stroke-width="0.15"/>
      <path d="M634 256 L700 256 L700 262 L634 262 Z" stroke-width="0.5"/>
      <path d="M634 266 L700 266 L700 272 L634 272 Z" stroke-width="0.5"/>
      <circle cx="664" cy="264" r="6" stroke-width="0.4"/>
      <path d="M640 264 L658 264 M670 264 L694 264" stroke-width="0.2"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「妾願入身為官婢，以贖父刑罪」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一句少女之言，除了一部肉刑</text>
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
        {"k": "一　禁方之書", "say": "「出入十餘年，乃呼扁鵲私坐，閒與語曰：『我有禁方，年老，欲傳與公，公毋泄。』……乃悉取其禁方書盡與扁鵲。」——竹簡一束，兩道繩編着。十餘年才開口，開口先要一句「毋泄」。禁方之「禁」不在祕密，在「不輕與人」：給書之前，先試人。這一句應了後文陽慶「慎毋令我子孫知若學我方也」——兩次授方，兩次先說「不要傳」。醫之傳，從來帶着條件。"},
        {"k": "二　上池之水", "say": "「乃出其懷中藥予扁鵲：『飲是以上池之水，三十日當知物矣。』」——水盂一隻，藥囊一具。書是死的，藥是活的；先換身體，再給文字。三十日之後「視見垣一方人」，然後「以此視病，盡見五藏癥結，特以診脈為名耳」。脈是給外人看的名，見是自己用的實——這一句，是讀扁鵲那半篇的鑰匙。"},
        {"k": "三　診籍之牘", "say": "「今臣意所診者，皆有診籍。所以別之者……期決死生，觀所失所得者合脈法，以故至今知之。」——兩方木牘，繩編成冊，簡上滿是行格。倉公之信不在「我必中」，而在「我可以查」：每一案記脈、記色、記所得、記所失。二十五案裏有斷錯的（破石言十日而死於十一日），他也照樣記下。信從這裏來：不是從不犯錯來，是從肯把錯留在紙上。"},
    ]
    return page("三物", "列傳四十五　扁鵲倉公列傳　禁方之書　上池之水　診籍之牘", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：禁方之書·上池之水·診籍之牘")


def b():
    d = [
        {"k": "一　尸蹷之起", "say": "「扁鵲曰：『若太子病，所謂「尸蹷」者也……太子未死也。』」——榻上的人形靜如死，一旁醫者持鍼俯身。中庶子說太子已死半日，扁鵲只給三個可驗之徵：耳鳴、鼻張、股陰尚溫。三徵既合，然後「厲鍼砥石，以取外三陽五會」，太子蘇。**「形靜如死狀」五字最要緊**：死樣子不等於死。醫之能，先在不被「樣子」騙住。"},
        {"k": "二　望而退走", "say": "「後五日，扁鵲復見，望見桓侯而退走。桓侯使人問其故。」——宮門之内，醫者已轉身走遠。這是第四次相見：前三次說腠理、說血脈、說腸胃，第四次一句不說，掉頭就走。因為「其在骨髓，雖司命無柰之何」。逃不是怕，是知道來了也無用。**醫之逃，是對「不信」的最後一句回答**；五日後桓侯體病，使人召之，扁鵲已逃去，桓侯遂死。"},
        {"k": "三　上書贖刑", "say": "「於是少女緹縈傷父之言，乃隨父西。上書曰：『妾父為吏，齊中稱其廉平，今坐法當刑。妾切痛死者不可復生而刑者不可復續……』」——跪着的女子雙手舉牘，旁邊一副刑具擱在地上。她求的不是替父親開脫，是替天下受刑的人說一句：斷了的接不回去。書上，「上悲其意，此歲中亦除肉刑法」。**醫者之家，以女之言改了一部法**——本篇由醫入法，正在這一轉。"},
    ]
    return page("三事", "列傳四十五　扁鵲倉公列傳　尸蹷之起　望而退走　上書贖刑", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：尸蹷之起·望而退走·上書贖刑")


FIGS = {
    "sh105-a-sanwu": a,
    "sh105-b-sanshi": b,
}
