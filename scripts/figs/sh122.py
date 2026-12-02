# -*- coding: utf-8 -*-
"""SH122《酷吏列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="kla" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　刀筆</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M80 258 L104 258 L104 278 L80 278 Z" stroke-width="0.2"/>
      <circle cx="71" cy="268" r="7" stroke-width="0.14"/>
      <path d="M104 256 L182 262 Q194 265 194 272 Q182 280 168 278 L104 278" stroke-width="0.26"/>
      <path d="M104 258 L104 278" stroke-width="0.12"/>
      <path d="M118 268 L168 272" stroke-width="0.06"/>
      <path d="M196 176 L206 176 L206 244 L196 244 Z" stroke-width="0.18"/>
      <path d="M195 244 L207 244 L204 274 Q201 284 198 274 L195 244 Z" stroke-width="0.22"/>
      <path d="M199 248 L201 272" stroke-width="0.06"/>
      <path d="M198 168 L204 168 L204 176 L198 176 Z" stroke-width="0.1"/>
      <path d="M198 254 Q201 262 203 254" stroke-width="0.06"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「湯無尺寸功，起刀筆吏」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一把刀，一支筆，是漢代獄吏的全部本錢</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　爰書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M322 176 L410 176 L410 284 L322 284 Z" stroke-width="0.26"/>
      <path d="M330 196 L337 196 M330 209 L337 209 M330 222 L337 222 M330 235 L337 235 M330 248 L337 248 M342 196 L349 196 M342 209 L349 209 M342 222 L349 222 M342 235 L349 235 M342 248 L349 248 M354 196 L361 196 M354 209 L361 209 M354 222 L361 222 M354 235 L361 235 M354 248 L361 248 M366 196 L373 196 M366 209 L373 209 M366 222 L373 222 M366 235 L373 235 M366 248 L373 248 M378 196 L385 196 M378 209 L385 209 M378 222 L385 222 M378 235 L385 235 M378 248 L385 248 M390 196 L397 196 M390 209 L397 209 M390 222 L397 222 M390 235 L397 235 M390 248 L397 248 M402 196 L409 196 M402 209 L409 209 M402 222 L409 222 M402 235 L409 235 M402 248 L409 248" stroke-width="0.08"/>
      <path d="M318 208 L414 208 M318 250 L414 250" stroke-width="0.14"/>
      <path d="M318 208 L316 210 M414 208 L416 210 M318 250 L316 252 M414 250 L416 252" stroke-width="0.1"/>
      <path d="M316 208 L316 216 M416 208 L416 216 M316 250 L316 242 M416 250 L416 242" stroke-width="0.1"/>
      <path d="M340 266 L362 266 L362 276 L340 276 Z" stroke-width="0.16"/>
      <path d="M346 270 L356 270" stroke-width="0.06"/>
      <path d="M370 266 L400 266 M370 274 L400 274" stroke-width="0.06"/>
    </g>
    <text x="366" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「傳爰書，訊鞫論報，具獄磔堂下」</text>
    <text x="366" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一隻老鼠偷肉，也有一份口供與判詞</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　尺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M566 232 L688 232 L688 250 L566 250 Z" stroke-width="0.24"/>
      <path d="M578 232 L578 224 M590 232 L590 224 M602 232 L602 224 M614 232 L614 224 M626 232 L626 224 M638 232 L638 224 M650 232 L650 224 M662 232 L662 224 M674 232 L674 224" stroke-width="0.1"/>
      <path d="M566 232 L566 250 M688 232 L688 250" stroke-width="0.12"/>
      <path d="M574 250 L680 250" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「君為天子決平，不循三尺法」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">三尺之牘，是漢代法吏的信仰</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="klb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　劾鼠具獄</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M60 284 Q60 244 94 244 Q128 244 128 284" stroke-width="0.22"/>
      <path d="M70 284 Q70 254 94 254 Q118 254 118 284" stroke-width="0.1"/>
      <path d="M60 284 L52 292 M68 284 L62 294 M84 284 L80 296 M104 284 L102 296 M118 284 L124 292 M128 284 L136 292" stroke-width="0.07"/>
      <path d="M74 276 L86 264 M86 276 L98 264 M98 276 L110 264" stroke-width="0.06"/>
      <path d="M134 284 L142 246 Q158 236 174 246 L182 284" stroke-width="0.24"/>
      <path d="M134 284 L182 284" stroke-width="0.12"/>
      <path d="M142 254 Q158 246 174 254" stroke-width="0.14"/>
      <path d="M141 266 Q158 258 175 266" stroke-width="0.08"/>
      <path d="M142 254 L130 248 M174 254 L186 248" stroke-width="0.1"/>
      <path d="M130 248 L124 242 M186 248 L192 242" stroke-width="0.08"/>
      <path d="M186 200 L232 200 L232 284 L186 284 Z" stroke-width="0.2"/>
      <path d="M194 212 L194 250 M204 212 L204 250 M214 212 L214 250 M224 212 L224 250" stroke-width="0.08"/>
      <path d="M186 254 L232 254" stroke-width="0.1"/>
      <path d="M196 264 L210 264 L210 274 L196 274 Z" stroke-width="0.12"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「掘窟得盜鼠及餘肉……具獄磔堂下」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">洞、肉、案卷：一隻老鼠也有判決書</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　關門之怒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M292 150 L416 150 L416 160 L292 160 Z" stroke-width="0.24"/>
      <path d="M300 160 L300 284 M408 160 L408 284" stroke-width="0.14"/>
      <path d="M300 168 L376 168 L376 284 L300 284 Z" stroke-width="0.18"/>
      <path d="M310 176 L310 276 M322 176 L322 276 M334 176 L334 276 M346 176 L346 276 M358 176 L358 276 M368 176 L368 276" stroke-width="0.07"/>
      <path d="M382 186 L398 186 L398 252 L382 252 Z" stroke-width="0.2"/>
      <path d="M398 198 L391 203 L398 208 M398 218 L391 223 L398 228 M398 238 L391 243 L398 248" stroke-width="0.1"/>
      <path d="M382 196 L386 198 M382 206 L386 208 M382 216 L386 218 M382 226 L386 228 M382 236 L386 238 M382 246 L386 248" stroke-width="0.07"/>
      <path d="M390 186 L390 172 Q390 166 398 164 L404 164" stroke-width="0.1"/>
      <circle cx="390" cy="192" r="2.6" stroke-width="0.1"/>
    </g>
    <text x="366" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「寧見乳虎，無值寧成之怒」</text>
    <text x="366" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一道關，一枚符：過關的人先過他的臉色</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　律令并立</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M544 196 L604 196 L604 284 L544 284 Z" stroke-width="0.22"/>
      <path d="M554 208 L554 258 M564 208 L564 258 M574 208 L574 258 M584 208 L584 258 M594 208 L594 258" stroke-width="0.07"/>
      <path d="M544 268 L604 268" stroke-width="0.1"/>
      <path d="M620 220 L680 220 L680 284 L620 284 Z" stroke-width="0.22"/>
      <path d="M630 232 L630 272 M640 232 L640 272 M650 232 L650 272 M660 232 L660 272 M670 232 L670 272" stroke-width="0.07"/>
      <path d="M528 184 L696 184 L696 198 L528 198 Z" stroke-width="0.24"/>
      <path d="M540 184 L540 192 M552 184 L552 192 M564 184 L564 192 M576 184 L576 192 M588 184 L588 192 M600 184 L600 192 M612 184 L612 192 M624 184 L624 192 M636 184 L636 192 M648 184 L648 192 M660 184 L660 192 M672 184 L672 192 M684 184 L684 192" stroke-width="0.08"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「前主所是著為律，後主所是疏為令」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">同一把尺，量出兩朝的律與令</text>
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
        {"k": "一　刀筆", "say": "「湯無尺寸功，起刀筆吏，陛下幸致為三公。」——刀是削簡的書刀，筆是寫獄辭的筆。漢代獄吏的全部本錢，就是這兩件東西。張湯死後「家產直不過五百金」，也是這兩件東西掙來的。"},
        {"k": "二　爰書", "say": "「劾鼠掠治，傳爰書，訊鞫論報，并取鼠與肉，具獄磔堂下。」——爰書是囚辭的記錄，訊鞫是審問，論報是判決上報，具獄是全案文卷。一頭老鼠偷了一塊肉，手續一步不少；他父親看見「文辭如老獄吏」，才知道這個兒子該去學法律。"},
        {"k": "三　尺", "say": "「君為天子決平，不循三尺法，專以人主意指為獄。」——漢代法律書於三尺竹簡，故稱「三尺法」。這是法吏的信仰；而杜周一句「三尺安出哉」，把這把尺的來處問倒了。"},
    ]
    return page("三物", "列傳六十二　酷吏列傳　刀筆　爰書　尺", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"kla"'),
                height=620, tip="三格：刀筆·爰書·尺")


def b():
    d = [
        {"k": "一　劾鼠具獄", "say": "「其父為長安丞，出，湯為兒守舍。還而鼠盜肉，其父怒，笞湯。湯掘窟得盜鼠及餘肉，劾鼠掠治，傳爰書，訊鞫論報，并取鼠與肉，具獄磔堂下。」——洞、肉、案卷三件東西擺在一起，就是《酷吏列傳》的開頭：一個孩子把一隻老鼠辦成了一件案子。"},
        {"k": "二　關門之怒", "say": "「上乃拜成為關都尉。歲餘，關東吏隸郡國出入關者，號曰『寧見乳虎，無值寧成之怒』。」——寧成被刑之後，仍能守一國之關；一道門、一枚符，過關的人怕的不是法，是他的臉色。乳虎是方乳之虎，最猛，故以為喻。"},
        {"k": "三　律令并立", "say": "「三尺安出哉？前主所是著為律，後主所是疏為令，當時為是，何古之法乎！」——兩枚牘並立，一枚是律，一枚是令；上面壓着同一把尺。杜周的意思是：尺沒變，量的人換了；前一個皇帝說對就寫成律，後一個皇帝說對就寫成令。"},
    ]
    return page("三事", "列傳六十二　酷吏列傳　劾鼠具獄　關門之怒　律令并立", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"klb"'),
                height=620, tip="三格：劾鼠具獄·關門之怒·律令并立")


FIGS = {
    "sh122-a-sanwu": a,
    "sh122-b-sanshi": b,
}
