# -*- coding: utf-8 -*-
"""SH107《魏其武安侯列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　賜金之廊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M68 160 L200 160" stroke-width="0.6"/>
      <path d="M78 160 L78 250 L94 250 L94 160" stroke-width="0.45"/>
      <path d="M176 160 L176 250 L192 250 L192 160" stroke-width="0.45"/>
      <path d="M68 160 L60 152 L200 152 L200 160" stroke-width="0.3"/>
      <path d="M78 250 L78 284 M94 250 L94 284" stroke-width="0.2"/>
      <path d="M176 250 L176 284 M192 250 L192 284" stroke-width="0.2"/>
      <ellipse cx="108" cy="266" rx="9" ry="4" stroke-width="0.4"/>
      <ellipse cx="108" cy="258" rx="9" ry="4" stroke-width="0.4"/>
      <ellipse cx="108" cy="250" rx="9" ry="4" stroke-width="0.4"/>
      <ellipse cx="130" cy="268" rx="9" ry="4" stroke-width="0.4"/>
      <ellipse cx="130" cy="260" rx="9" ry="4" stroke-width="0.4"/>
      <ellipse cx="152" cy="266" rx="9" ry="4" stroke-width="0.4"/>
      <ellipse cx="152" cy="258" rx="9" ry="4" stroke-width="0.4"/>
      <ellipse cx="152" cy="250" rx="9" ry="4" stroke-width="0.4"/>
      <ellipse cx="174" cy="268" rx="9" ry="4" stroke-width="0.4"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「所賜金，陳之廊廡下」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">金不入家：要它變成人</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　城南之田</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M302 266 L438 266 M314 252 L426 252 M326 238 L414 238 M338 224 L402 224" stroke-width="0.3"/>
      <path d="M302 266 L338 224 M438 266 L402 224" stroke-width="0.35"/>
      <path d="M310 262 L308 250 M332 262 L330 250 M354 262 L352 250 M376 262 L374 250 M398 262 L396 250 M420 262 L418 250" stroke-width="0.2"/>
      <path d="M316 248 Q320 242 324 248 M328 248 Q332 242 336 248 M340 248 Q344 242 348 248 M352 248 Q356 242 360 248 M364 248 Q368 242 372 248 M376 248 Q380 242 384 248 M388 248 Q392 242 396 248 M400 248 Q404 242 408 248 M412 248 Q416 242 420 248" stroke-width="0.15"/>
      <path d="M326 234 Q330 228 334 234 M338 234 Q342 228 346 234 M350 234 Q354 228 358 234 M362 234 Q366 228 370 234 M374 234 Q378 228 382 234 M386 234 Q390 228 394 234 M398 234 Q402 228 406 234" stroke-width="0.15"/>
      <path d="M336 220 Q340 214 344 220 M348 220 Q352 214 356 220 M360 220 Q364 214 368 220 M372 220 Q376 214 380 220 M384 220 Q388 214 392 220" stroke-width="0.15"/>
      <path d="M432 282 L436 258 L446 258 L448 282" stroke-width="0.35"/>
      <path d="M436 262 L446 262" stroke-width="0.15"/>
      <path d="M300 274 L312 274 L312 280 L300 280 Z" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「寧可以勢奪乎！」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">幾頃田，一紙索求</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　一卮之酒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M556 256 L700 256" stroke-width="0.5"/>
      <path d="M566 256 L562 284 M690 256 L694 284" stroke-width="0.4"/>
      <path d="M604 226 L604 258 Q620 262 636 258 L636 226" stroke-width="0.5"/>
      <path d="M604 226 Q620 222 636 226" stroke-width="0.35"/>
      <path d="M636 236 Q646 240 646 246 Q646 252 636 254" stroke-width="0.35"/>
      <path d="M612 234 Q620 232 628 234" stroke-width="0.2"/>
      <path d="M608 240 Q620 238 632 240" stroke-width="0.2"/>
      <path d="M660 246 L662 234 M668 246 L670 234" stroke-width="0.2"/>
      <path d="M660 250 L684 250 L684 258 L660 258 Z" stroke-width="0.3"/>
      <path d="M662 238 Q672 234 682 238 L682 248 L662 248 Z" stroke-width="0.3"/>
      <path d="M676 238 L684 232" stroke-width="0.2"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「夫從坐上語侵之」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一卮未滿，全案由此起</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　帳具至旦</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M60 262 L148 262 L148 272 L60 272 Z" stroke-width="0.5"/>
      <path d="M64 272 L62 282 M144 272 L146 282" stroke-width="0.35"/>
      <ellipse cx="78" cy="254" rx="12" ry="5" stroke-width="0.4"/>
      <path d="M72 254 Q78 250 84 254" stroke-width="0.2"/>
      <ellipse cx="108" cy="254" rx="12" ry="5" stroke-width="0.4"/>
      <path d="M104 250 L104 240 M112 250 L112 240" stroke-width="0.2"/>
      <path d="M120 246 Q132 242 142 246 L142 260 L120 260 Z" stroke-width="0.35"/>
      <path d="M130 242 L136 236" stroke-width="0.2"/>
      <path d="M186 206 L186 262" stroke-width="0.4"/>
      <path d="M180 262 L192 262 M178 268 L194 268" stroke-width="0.25"/>
      <path d="M186 262 L168 280 M186 262 L175 281 M186 262 L182 281 M186 262 L190 281 M186 262 L197 281 M186 262 L204 280" stroke-width="0.22"/>
      <path d="M186 206 L180 198 M186 206 L192 197 M180 198 L192 197" stroke-width="0.18"/>
      <path d="M158 282 L158 246" stroke-width="0.3"/>
      <path d="M150 246 L166 246 L164 252 L152 252 Z" stroke-width="0.25"/>
      <path d="M158 242 Q161 234 158 226 Q155 234 158 242" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「夜灑埽，早帳具至旦」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一整套，等一句戲許</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　東朝廷辯</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M300 200 L300 282 M310 200 L310 282" stroke-width="0.4"/>
      <path d="M296 196 L314 196 L314 202 L296 202 Z" stroke-width="0.3"/>
      <path d="M420 200 L420 282 M430 200 L430 282" stroke-width="0.4"/>
      <path d="M416 196 L434 196 L434 202 L416 202 Z" stroke-width="0.3"/>
      <path d="M328 256 L380 256 L380 268 L328 268 Z" stroke-width="0.45"/>
      <path d="M332 268 L330 282 M376 268 L378 282" stroke-width="0.3"/>
      <path d="M336 248 L356 248 L356 262 L336 262 Z" stroke-width="0.35"/>
      <path d="M340 251 L340 259 M346 251 L346 259 M352 251 L352 259" stroke-width="0.15"/>
      <path d="M392 248 L412 248 L412 262 L392 262 Z" stroke-width="0.35"/>
      <path d="M396 251 L396 259 M402 251 L402 259 M408 251 L408 259" stroke-width="0.15"/>
      <path d="M356 234 L384 234 L384 256 L356 256 Z" stroke-width="0.4"/>
      <path d="M361 239 L361 251 M368 239 L368 251 M375 239 L375 251" stroke-width="0.15"/>
      <path d="M364 256 L362 266 M376 256 L378 266" stroke-width="0.2"/>
      <path d="M366 266 Q370 272 374 266" stroke-width="0.15"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「東朝廷辯之」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">兩班俱列，一牘在中</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　渭城棄市</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M530 248 L700 248 L700 282 L530 282 Z" stroke-width="0.5"/>
      <path d="M530 248 L530 240 L544 240 L544 248" stroke-width="0.3"/>
      <path d="M556 248 L556 240 L570 240 L570 248" stroke-width="0.3"/>
      <path d="M582 248 L582 240 L596 240 L596 248" stroke-width="0.3"/>
      <path d="M608 248 L608 240 L622 240 L622 248" stroke-width="0.3"/>
      <path d="M634 248 L634 240 L648 240 L648 248" stroke-width="0.3"/>
      <path d="M660 248 L660 240 L674 240 L674 248" stroke-width="0.3"/>
      <path d="M686 248 L686 240 L700 240 L700 248" stroke-width="0.3"/>
      <path d="M584 282 L584 262 L606 262 L606 282" stroke-width="0.35"/>
      <path d="M590 282 L590 268 L600 268 L600 282" stroke-width="0.2"/>
      <path d="M534 280 L580 280 L580 286 L534 286 Z" stroke-width="0.3"/>
      <path d="M534 276 L548 276 L548 280 L534 280 Z" stroke-width="0.2"/>
      <circle cx="562" cy="283" r="3.6" stroke-width="0.25"/>
      <path d="M548 283 L556 283" stroke-width="0.15"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「以十二月晦論棄市渭城」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">城牆之下，一部舊詔成了罪</text>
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
        {"k": "一　賜金之廊", "say": "「乃拜嬰為大將軍，賜金千斤。……所賜金，陳之廊廡下，軍吏過，輒令財取為用，金無入家者。」——廊下兩柱，階前一堆金餅。千斤金不入家門，擺在過道上讓軍吏自己取。**這不是清高，是明白**：漢初的軍吏缺的是現錢，天子賜的是現錢；錢留在自己家裏，只是錢；擺在廊下讓人取，才變成日後的「諸游士賓客爭歸魏其侯」。勢的第一級，就是這樣用錢換來的。"},
        {"k": "二　城南之田", "say": "「丞相嘗使籍福請魏其城南田。魏其大望曰：『老僕雖棄，將軍雖貴，寧可以勢奪乎！』不許。」——城角幾塊田，界石與木牘立着，一紙索求就伸過來。田不多，爭的不在田。魏其這一句，是全篇的骨：**他認得這是「勢」，所以不肯認**。認了田，就等於認了自己已經無勢；不認，就得罪了丞相。此後的一切，都從這幾頃田長出來。"},
        {"k": "三　一卮之酒", "say": "「及飲酒酣，夫起舞屬丞相，丞相不起，夫從坐上語侵之。」——案上一隻卮，旁邊一樽，酒面有紋。這一點酒什麼都不足以成事，却成了全案的引線：起舞是禮，人不起是輕；被輕的人開口相侵，於是婚宴上的「不能滿觴」、罵臨汝侯、劾罵坐不敬，一路下來。**漢代最重的案子，常常起於最輕的一杯酒**；太史公收以「杯酒責望」四字，正是此意。"},
    ]
    return page("三物", "列傳四十七　魏其武安侯列傳　賜金之廊　城南之田　一卮之酒", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：賜金之廊·城南之田·一卮之酒")


def b():
    d = [
        {"k": "一　帳具至旦", "say": "「魏其與其夫人益市牛酒，夜灑埽，早帳具至旦。平明，令門下候伺。至日中，丞相不來。」——案上牛酒，牆邊一把帚，帷帳垂着。買、掃、備、候，四樣做足，只為等一個人。**輕重不對等，就從這裏開始**：丞相那一句「吾欲與仲孺過魏其侯」是戲許，魏其却當成詔令。太史公補一句「丞相特前戲許灌夫，殊無意往」，把兩邊的心都寫出來了。"},
        {"k": "二　東朝廷辯", "say": "「魏其之東朝，盛推灌夫之善……武安又盛毀灌夫所為橫恣……於是上問朝臣：『兩人孰是？』」——殿柱兩雙，左右各兩席，中央一案置牘。兩班俱列，一牘在中：韓安國「魏其言是也」「丞相言亦是」，汲黯是魏其，鄭當時「後不敢堅對」，餘皆莫敢對。**這一場辯，誰都對，誰都沒錯**；它把「勢」擺在殿上，讓所有人看見自己站在哪一邊。"},
        {"k": "三　渭城棄市", "say": "「乃劾魏其矯先帝詔，罪當棄市。五年十月，悉論灌夫及家屬。……故以十二月晦論棄市渭城。」——城牆一排垛口，城下一具枷，一隻木匣。魏其拿出的遺詔「事有不便，以便宜論上」，尚書查不到，只藏在他家，於是「矯詔」。**真假已不重要：查不到，就是矯詔**。灌夫先死於十月，魏其死於十二月晦——一年的最後一天，一個侯爵死在城下。"},
    ]
    return page("三事", "列傳四十七　魏其武安侯列傳　帳具至旦　東朝廷辯　渭城棄市", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：帳具至旦·東朝廷辯·渭城棄市")


FIGS = {
    "sh107-a-sanwu": a,
    "sh107-b-sanshi": b,
}
