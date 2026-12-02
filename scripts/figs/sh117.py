# -*- coding: utf-8 -*-
"""SH117《司馬相如列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　琴</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M58 248 Q58 232 74 232 L206 232 Q222 234 222 246 Q220 264 206 266 L74 266 Q58 262 58 248 Z" stroke-width="0.34"/>
      <path d="M84 232 L84 266" stroke-width="0.16"/>
      <path d="M198 232 L198 266" stroke-width="0.16"/>
      <path d="M88 238 L196 238 M88 242 L196 242 M88 246 L196 246 M88 250 L196 250 M88 254 L196 254 M88 258 L196 258 M88 262 L196 262" stroke-width="0.12"/>
      <path d="M118 250 L152 250" stroke-width="0.12"/>
      <path d="M118 258 L152 258" stroke-width="0.12"/>
      <path d="M58 248 L48 244 M58 258 L48 262" stroke-width="0.12"/>
      <path d="M96 220 L96 232 M138 220 L138 232 M180 220 L180 232" stroke-width="0.1"/>
      <path d="M172 216 L176 232" stroke-width="0.1"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「以琴心挑之」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">七弦、两岳山，以文挑人</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　犢鼻褌</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M318 196 L344 190 L344 210 L318 216 Z" stroke-width="0.2"/>
      <path d="M344 190 L376 190 L376 210 L344 210" stroke-width="0.2"/>
      <path d="M318 216 L322 268 L338 268 L344 214 M344 214 L358 268 L374 268 L376 214" stroke-width="0.3"/>
      <path d="M326 236 L334 236 M362 236 L370 236" stroke-width="0.1"/>
      <path d="M318 268 L326 268 M366 268 L374 268" stroke-width="0.14"/>
      <path d="M398 252 L398 284 Q418 274 438 284 L438 252" stroke-width="0.28"/>
      <path d="M402 252 L402 262 Q418 254 434 262 L434 252" stroke-width="0.16"/>
      <path d="M412 240 L406 252" stroke-width="0.14"/>
      <path d="M446 244 L462 244 L462 258 L446 258 Z" stroke-width="0.16"/>
      <path d="M450 250 L458 250" stroke-width="0.08"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「著犢鼻褌……滌器於市」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">酒瓮、涤器、短围裙</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　筆札</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M548 244 L660 236 L660 256 L548 264 Z" stroke-width="0.26"/>
      <path d="M548 256 L660 248" stroke-width="0.1"/>
      <path d="M556 250 L652 244 M560 260 L656 254" stroke-width="0.08"/>
      <path d="M604 236 L604 264" stroke-width="0.12"/>
      <path d="M600 216 L672 178" stroke-width="0.26"/>
      <path d="M600 216 L608 212 L612 220 Z" stroke-width="0.16"/>
      <path d="M602 214 L606 218" stroke-width="0.08"/>
      <path d="M672 178 L678 174" stroke-width="0.1"/>
      <path d="M540 270 L552 266 M660 260 L672 256" stroke-width="0.08"/>
      <path d="M566 206 L582 236" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「令尚書給筆札」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">木札与笔，一篇赋的全部工具</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　琴挑文君</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M74 190 L94 190 L94 262 L74 262" stroke-width="0.2"/>
      <path d="M82 196 L86 256" stroke-width="0.1"/>
      <ellipse cx="112" cy="204" rx="5" ry="5" stroke-width="0.28"/>
      <path d="M112 210 L112 244" stroke-width="0.26"/>
      <path d="M112 244 L106 268 M112 244 L118 268" stroke-width="0.22"/>
      <path d="M112 218 L100 232" stroke-width="0.16"/>
      <ellipse cx="192" cy="200" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M192 206 L192 246" stroke-width="0.28"/>
      <path d="M184 246 L200 246" stroke-width="0.2"/>
      <path d="M188 246 L182 270 M196 246 L202 270" stroke-width="0.24"/>
      <path d="M192 218 L172 234" stroke-width="0.2"/>
      <path d="M172 234 L164 242" stroke-width="0.16"/>
      <path d="M136 272 Q136 264 144 264 L180 261 Q188 261 188 268 Q187 276 179 276 L144 278 Q136 278 136 272 Z" stroke-width="0.2"/>
      <path d="M142 268 L182 265 M142 272 L182 269 M142 275 L182 272" stroke-width="0.1"/>
      <path d="M120 278 L200 278" stroke-width="0.08"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「文君竊從戶窺之」「琴心」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">门内一人，门外一人，中间一张琴</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　負弩先驅</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M300 232 L354 232" stroke-width="0.24"/>
      <path d="M304 206 Q290 232 304 258" stroke-width="0.24"/>
      <path d="M304 206 L304 258" stroke-width="0.12"/>
      <path d="M326 232 L326 224" stroke-width="0.12"/>
      <path d="M300 232 L292 240" stroke-width="0.14"/>
      <path d="M356 250 L368 250 L368 282 L356 282 Z" stroke-width="0.16"/>
      <path d="M359 250 L359 240 M363 250 L363 241" stroke-width="0.1"/>
      <ellipse cx="408" cy="192" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M408 198 L408 240" stroke-width="0.28"/>
      <path d="M408 240 L400 274 M408 240 L418 274" stroke-width="0.24"/>
      <path d="M408 208 L388 226" stroke-width="0.2"/>
      <path d="M408 210 L426 232" stroke-width="0.2"/>
      <path d="M424 232 L424 250 L436 250 L436 232 Z" stroke-width="0.16"/>
      <path d="M427 232 L427 222 M431 232 L431 223" stroke-width="0.1"/>
      <path d="M386 274 L444 274" stroke-width="0.1"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「縣令負弩矢先驅」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一弩、一箙矢，走在前面</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　封禪遺札</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M552 262 L612 254 L612 268 L552 276 Z" stroke-width="0.2"/>
      <path d="M552 254 L612 246 L612 260 L552 268 Z" stroke-width="0.2"/>
      <path d="M556 250 L614 242" stroke-width="0.1"/>
      <path d="M556 250 L556 254 M614 242 L614 246" stroke-width="0.08"/>
      <ellipse cx="648" cy="196" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M648 202 L648 244" stroke-width="0.28"/>
      <path d="M648 244 L640 274 M648 244 L658 274" stroke-width="0.24"/>
      <path d="M648 214 L626 236" stroke-width="0.2"/>
      <path d="M648 214 L668 234" stroke-width="0.2"/>
      <path d="M618 268 L634 268" stroke-width="0.1"/>
      <path d="M620 250 L634 250 L634 266 L620 266 Z" stroke-width="0.16"/>
      <path d="M624 258 L630 258" stroke-width="0.08"/>
      <path d="M540 264 L552 260 M612 268 L624 264" stroke-width="0.08"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「為一卷書，曰有使者來求書」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">家无书，唯此一卷</text>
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
        {"k": "一　琴", "say": "「酒酣，臨邛令前奏琴曰：竊聞長卿好之，願以自娛。相如辭謝，為鼓一再行。」「而以琴心挑之。」——七弦、无徽，一张琴摆在席上。琴是王吉递的，局是王吉做的；而真正被拨动的是户内那个人。"},
        {"k": "二　犢鼻褌", "say": "「相如身自著犢鼻褌，與保庸雜作，滌器於市。」——犊鼻裈是齐膝的短围裙，市井佣工的衣裳；旁边是酒瓮与涤器。一个能写《上林赋》的人，穿着它洗酒器：赋可以倾一座城，不能买一斗米。"},
        {"k": "三　筆札", "say": "「上許，令尚書給筆札。」——札是木简，笔是刀笔。一篇赋的全部工具，就是这几片木与一支笔；而《上林赋》就是从这里写出来的。"},
    ]
    return page("三物", "列傳五十七　司馬相如列傳　琴　犢鼻褌　筆札", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：琴·犢鼻褌·筆札")


def b():
    d = [
        {"k": "一　琴挑文君", "say": "「文君竊從戶窺之，心悅而好之，恐不得當也。」「文君夜亡奔相如。」——左边一扇门，门内一人，门外一人，中间一张琴。全篇最轻的一笔，也是全篇最重的转折：以文挑人，不以财、不以势。"},
        {"k": "二　負弩先驅", "say": "「至蜀，蜀太守以下郊迎，縣令負弩矢先驅，蜀人以為寵。」——县令背着弓弩在前面开道。十几年前他在临邛市场上洗酒器，如今一个县令替他开道；太史公只用六个字，就写完了这场翻身。"},
        {"k": "三　封禪遺札", "say": "「長卿未死時，為一卷書，曰有使者來求書，奏之。」——地上两片木札，使者站在一旁。写了一辈子的人，家里没有书，只留这一卷；而天子后来真的照着它去封禅——死后五年祭后土，八年封泰山。"},
    ]
    return page("三事", "列傳五十七　司馬相如列傳　琴挑文君　負弩先驅　封禪遺札", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：琴挑文君·負弩先驅·封禪遺札")


FIGS = {
    "sh117-a-sanwu": a,
    "sh117-b-sanshi": b,
}
