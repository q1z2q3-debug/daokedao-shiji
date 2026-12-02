# -*- coding: utf-8 -*-
"""SH118《淮南衡山列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鐵椎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M96 226 L150 214 L156 240 L102 252 Z" stroke-width="0.3"/>
      <path d="M120 220 L126 246" stroke-width="0.1"/>
      <path d="M126 233 L176 221" stroke-width="0.26"/>
      <path d="M126 233 L124 243" stroke-width="0.14"/>
      <path d="M176 221 L184 214 L188 224 L180 230 Z" stroke-width="0.18"/>
      <path d="M104 244 L146 234" stroke-width="0.1"/>
      <path d="M88 252 L116 246 M160 226 L172 223" stroke-width="0.08"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「自袖鐵椎椎辟陽侯」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">袖中之椎，十三个字的一个动作</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　輿地圖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M300 214 L452 208 L452 262 L300 268 Z" stroke-width="0.24"/>
      <path d="M300 214 L300 200 L312 200" stroke-width="0.16"/>
      <path d="M452 208 L464 208 L464 220" stroke-width="0.16"/>
      <path d="M308 262 L308 254 M316 268 L316 258 M324 267 L324 256 M332 266 L332 254 M340 264 L340 252 M348 263 L348 250 M356 262 L356 248 M364 261 L364 246 M372 260 L372 244 M380 259 L380 242 M388 258 L388 240 M396 257 L396 238 M404 256 L404 236 M412 255 L412 234 M420 254 L420 232 M428 253 L428 230 M436 251 L436 228 M444 250 L444 226" stroke-width="0.08"/>
      <path d="M332 246 Q348 232 372 242 Q392 250 410 236" stroke-width="0.16"/>
      <path d="M336 236 Q354 226 376 234" stroke-width="0.1"/>
      <path d="M400 252 Q414 244 428 250" stroke-width="0.12"/>
      <path d="M352 262 L352 216 M404 258 L404 212" stroke-width="0.12"/>
      <path d="M352 216 L346 210 M404 212 L410 206" stroke-width="0.1"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「案輿地圖，部署兵所從入」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一图在手，山川皆成入口</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　璽印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M556 226 L608 226 L608 268 L556 268 Z" stroke-width="0.26"/>
      <path d="M566 226 L566 214 Q582 204 598 214 L598 226" stroke-width="0.22"/>
      <path d="M582 214 L582 226" stroke-width="0.1"/>
      <path d="M566 240 L598 240 M566 252 L598 252 M574 232 L574 262 M590 232 L590 262" stroke-width="0.12"/>
      <path d="M636 240 L676 240 L676 268 L636 268 Z" stroke-width="0.24"/>
      <path d="M646 240 L646 230 L666 230 L666 240" stroke-width="0.16"/>
      <path d="M646 252 L666 252 M656 244 L656 262" stroke-width="0.1"/>
      <path d="M530 276 L544 272" stroke-width="0.1"/>
      <path d="M608 246 L620 240" stroke-width="0.1"/>
      <path d="M556 268 L608 268" stroke-width="0.12"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「作皇帝璽」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke-none">读书鼓琴的人，最后在宫里刻印</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　一尺布一斗粟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M62 238 L122 234 L122 260 L62 264 Z" stroke-width="0.24"/>
      <path d="M66 240 L118 236 M66 246 L118 242 M66 252 L118 248 M66 258 L118 254" stroke-width="0.1"/>
      <path d="M132 284 L184 284 L178 248 L138 248 Z" stroke-width="0.28"/>
      <path d="M136 248 L180 248" stroke-width="0.16"/>
      <path d="M144 246 Q160 232 176 246" stroke-width="0.14"/>
      <path d="M150 244 L148 238 M158 240 L156 234 M166 240 L164 234" stroke-width="0.1"/>
      <path d="M148 254 L172 254 M148 262 L172 262" stroke-width="0.1"/>
      <path d="M128 272 L188 272" stroke-width="0.1"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「一尺布，尚可縫；一斗粟，尚可舂」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">二十个字的民歌，是全篇的判词</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　東宮之諫</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M300 268 L368 268 L362 240 L306 240 Z" stroke-width="0.2"/>
      <path d="M306 240 L322 226 L348 226 L362 240" stroke-width="0.2"/>
      <path d="M344 240 L344 268" stroke-width="0.1"/>
      <path d="M306 254 L362 254" stroke-width="0.1"/>
      <path d="M392 218 L432 218 L432 264 L392 264 Z" stroke-width="0.24"/>
      <path d="M396 226 L428 226 M396 234 L428 234 M396 242 L428 242 M396 250 L428 250" stroke-width="0.1"/>
      <path d="M400 258 L420 258" stroke-width="0.08"/>
      <path d="M440 278 L452 250" stroke-width="0.22"/>
      <path d="M445 270 L438 268 M448 262 L441 260 M451 254 L446 252" stroke-width="0.14"/>
      <path d="M444 266 L438 260 M449 258 L443 252 M453 251 L449 245" stroke-width="0.1"/>
      <path d="M452 250 L458 240" stroke-width="0.12"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「宮中生荊棘，露霑衣也」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">空座、谏书、荆棘</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　昆弟約束</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M540 236 L578 236 L578 264 L540 264 Z" stroke-width="0.24"/>
      <path d="M550 236 L550 226 L568 226 L568 236" stroke-width="0.14"/>
      <path d="M548 246 L570 246 M548 256 L570 256" stroke-width="0.1"/>
      <path d="M620 236 L658 236 L658 264 L620 264 Z" stroke-width="0.24"/>
      <path d="M630 236 L630 226 L648 226 L648 236" stroke-width="0.14"/>
      <path d="M628 246 L650 246 M628 256 L650 256" stroke-width="0.1"/>
      <path d="M584 250 Q600 240 616 250" stroke-width="0.14"/>
      <path d="M592 244 L590 238 M600 241 L598 235 M608 244 L610 238" stroke-width="0.08"/>
      <path d="M584 220 L616 220 L616 236 L584 236 Z" stroke-width="0.18"/>
      <path d="M588 226 L612 226 M588 232 L612 232" stroke-width="0.1"/>
      <path d="M600 236 L600 250" stroke-width="0.1"/>
      <path d="M590 256 L610 256 L610 268 L590 268 Z" stroke-width="0.18"/>
      <path d="M594 262 L606 262" stroke-width="0.08"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「除前卻，約束反具」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">两枚王印相对，中间一条约</text>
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
        {"k": "一　鐵椎", "say": "「厲王有材力，力能扛鼎，乃往請辟陽侯。辟陽侯出見之，即自袖鐵椎椎辟陽侯，令從者魏敬剄之。」——椎是铁制的锤，藏在一只袖子里。十三个字写完一个诸侯王在长安街上杀人；快，是因为他早想好了。"},
        {"k": "二　輿地圖", "say": "「王日夜與伍被、左吳等案輿地圖，部署兵所從入。」——图上是山川与关隘，他一条一条标出入口。全篇最像谋反的画面，不是刀兵，是一张摊开的图。"},
        {"k": "三　璽印", "say": "「於是王乃令官奴入宮，作皇帝璽，丞相、御史、大將軍、軍吏、中二千石、都官令、丞印，及旁近郡太守、都尉印。」——一个读书鼓琴的人，最后在宫里刻印。反具里最要紧的不是兵器，是这几方印。"},
    ]
    return page("三物", "列傳五十八　淮南衡山列傳　鐵椎　輿地圖　璽印", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：鐵椎·輿地圖·璽印")


def b():
    d = [
        {"k": "一　一尺布一斗粟", "say": "「民有作歌歌淮南厲王曰：一尺布，尚可縫；一斗粟，尚可舂。兄弟二人不能相容。」——一匹布、一斗粟，都是可以合在一起用的东西；兄弟反而不能。二十个字，逼出一个皇帝的自辩，也定了全篇的调。"},
        {"k": "二　東宮之諫", "say": "「今臣亦見宮中生荊棘，露霑衣也。」——空着的座位、一卷谏书、几枝荆棘。伍被把亡国写成两句景语；王怒而囚其父母三月，可他没有改。"},
        {"k": "三　昆弟約束", "say": "「淮南王乃昆弟語，除前卻，約束反具。」——两枚王印相对，中间一条约。「除前却」是消去前嫌，「约束反具」是约定一起准备；兄弟和好，是为了合谋。"},
    ]
    return page("三事", "列傳五十八　淮南衡山列傳　一尺布　東宮之諫　昆弟約束", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：一尺布一斗粟·東宮之諫·昆弟約束")


FIGS = {
    "sh118-a-sanwu": a,
    "sh118-b-sanshi": b,
}
