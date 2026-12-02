# -*- coding: utf-8 -*-
"""SH121《儒林列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="jza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　簡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M98 176 L98 268" stroke-width="0.2"/>
      <path d="M110 172 L110 268" stroke-width="0.2"/>
      <path d="M122 174 L122 268" stroke-width="0.2"/>
      <path d="M134 170 L134 268" stroke-width="0.2"/>
      <path d="M146 173 L146 268" stroke-width="0.2"/>
      <path d="M158 171 L158 268" stroke-width="0.2"/>
      <path d="M170 175 L170 268" stroke-width="0.2"/>
      <path d="M182 177 L182 268" stroke-width="0.2"/>
      <path d="M94 200 L186 200 M94 246 L186 246" stroke-width="0.14"/>
      <path d="M104 190 L104 208 M116 190 L116 208 M128 190 L128 208 M140 190 L140 208 M152 190 L152 208 M164 190 L164 208 M176 190 L176 208" stroke-width="0.08"/>
      <path d="M104 236 L104 254 M116 236 L116 254 M128 236 L128 254 M140 236 L140 254 M152 236 L152 254 M164 236 L164 254 M176 236 L176 254" stroke-width="0.08"/>
      <path d="M94 200 L90 196 M186 200 L190 196" stroke-width="0.1"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「伏生壁藏之……獨得二十九篇」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一部经藏在墙里，只剩二十九篇</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　帛璧</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M316 236 L420 236 L420 272 L316 272 Z" stroke-width="0.24"/>
      <path d="M336 236 L336 272 M356 236 L356 272 M376 236 L376 272 M396 236 L396 272" stroke-width="0.1"/>
      <path d="M312 244 L312 264 M424 244 L424 264" stroke-width="0.12"/>
      <path d="M316 236 Q330 232 344 236" stroke-width="0.1"/>
      <circle cx="368" cy="216" r="27" stroke-width="0.26"/>
      <circle cx="368" cy="216" r="9" stroke-width="0.2"/>

    </g>
    <text x="368" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「束帛加璧安車駟馬迎申公」</text>
    <text x="368" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">请得动一个老师，就靠这一束一璧</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　功令</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M580 176 L656 176 L656 272 L580 272 Z" stroke-width="0.26"/>
      <path d="M592 196 L644 196 M592 210 L644 210 M592 224 L644 224 M592 238 L644 238 M592 252 L644 252" stroke-width="0.1"/>
      <path d="M580 186 L656 186 M580 262 L656 262" stroke-width="0.12"/>
      <path d="M608 186 L608 176 M628 186 L628 176" stroke-width="0.1"/>
      <path d="M610 196 L610 186 M626 196 L626 186" stroke-width="0.08"/>
      <path d="M598 152 L638 152 L638 176 L598 176 Z" stroke-width="0.2"/>
      <path d="M610 158 L626 158 L626 172 L610 172 Z" stroke-width="0.14"/>
      <path d="M614 162 L622 162 L622 168 L614 168 Z" stroke-width="0.1"/>
      <path d="M598 152 L594 148 M638 152 L642 148" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「為博士官置弟子五十人……請著功令」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一纸章程，把学做成了一条路</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="jzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　圜中刺豕</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M58 200 L212 200" stroke-width="0.14"/>
      <path d="M62 200 L62 220 M76 200 L76 222 M90 200 L90 220 M104 200 L104 222 M118 200 L118 220 M132 200 L132 222 M146 200 L146 220 M160 200 L160 222 M174 200 L174 220 M188 200 L188 222 M206 200 L206 220" stroke-width="0.13"/>
      <path d="M58 200 L58 268 M212 200 L212 268" stroke-width="0.14"/>
      <path d="M60 268 L210 268" stroke-width="0.1"/>
      <path d="M102 238 Q98 226 110 224 L168 224 Q180 226 182 238 L182 250 Q180 258 168 258 L112 258 Q102 258 102 248 Z" stroke-width="0.2"/>
      <path d="M180 234 L198 230 Q206 234 204 241 L182 248" stroke-width="0.18"/>
      <path d="M184 232 L184 222 L194 227" stroke-width="0.14"/>
      <path d="M204 236 L211 238 L211 244 L204 243" stroke-width="0.14"/>
      <path d="M197 235 L199 235" stroke-width="0.07"/>
      <path d="M112 258 L110 268 M128 258 L128 268 M164 258 L164 268 M176 258 L176 268" stroke-width="0.14"/>
      <path d="M102 236 Q90 232 88 222 Q87 216 92 216" stroke-width="0.12"/>
      <path d="M170 172 L150 230" stroke-width="0.16"/>
      <path d="M166 170 L176 176 L172 181" stroke-width="0.14"/>
      <path d="M178 178 L186 182" stroke-width="0.1"/>
      <path d="M156 196 L164 200" stroke-width="0.07"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃使固入圈刺豕……正中其心」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">九十岁的儒生，一刺而中</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　下帷講誦</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M304 158 L436 158" stroke-width="0.24"/>
      <path d="M310 158 L310 168 M326 158 L326 168 M342 158 L342 168 M358 158 L358 168 M374 158 L374 168 M390 158 L390 168 M406 158 L406 168 M422 158 L422 168" stroke-width="0.08"/>
      <path d="M310 168 Q306 200 312 232 M326 168 Q322 202 328 236 M342 168 Q340 200 344 230 M358 168 Q358 204 358 234 M374 168 Q376 200 372 230 M390 168 Q392 202 388 236 M406 168 Q410 200 404 232 M422 168 Q426 200 420 228" stroke-width="0.13"/>
      <path d="M310 168 L310 232 M422 168 L422 228" stroke-width="0.1"/>
      <path d="M332 262 L408 262 L408 268 L332 268 Z" stroke-width="0.18"/>
      <path d="M338 268 L338 276 M402 268 L402 276" stroke-width="0.12"/>
      <path d="M344 246 L366 256 L366 262 L344 252 Z" stroke-width="0.16"/>
      <path d="M394 246 L374 256 L374 262 L394 252 Z" stroke-width="0.16"/>
      <path d="M366 256 L374 256" stroke-width="0.12"/>
      <path d="M350 240 L350 252 M358 240 L358 254 M388 240 L388 252" stroke-width="0.08"/>
    </g>
    <text x="368" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「下帷講誦……或莫見其面」</text>
    <text x="368" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一道帷隔了三年，学反而传得更远</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　白衣三公</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M556 164 L664 164" stroke-width="0.24"/>
      <path d="M560 164 L560 268 M660 164 L660 268" stroke-width="0.16"/>
      <path d="M560 200 L660 200" stroke-width="0.1"/>
      <path d="M580 172 L640 172" stroke-width="0.2"/>
      <path d="M580 172 Q556 198 550 230 L560 238 Q578 208 596 194" stroke-width="0.18"/>
      <path d="M640 172 Q664 198 670 230 L660 238 Q642 208 624 194" stroke-width="0.18"/>
      <path d="M596 194 L624 194 Q632 226 630 256 L592 256 Q588 226 596 194 Z" stroke-width="0.2"/>
      <path d="M596 172 L604 194 M624 172 L616 194" stroke-width="0.14"/>
      <path d="M594 220 L628 220" stroke-width="0.1"/>
      <path d="M604 194 L606 220 M616 194 L614 220" stroke-width="0.08"/>
      <path d="M680 226 L712 226 L712 258 L680 258 Z" stroke-width="0.22"/>
      <path d="M688 226 L688 214 Q696 206 704 214 L704 226" stroke-width="0.16"/>
      <path d="M686 238 L706 238 M686 248 L706 248 M692 230 L692 256 M700 230 L700 256" stroke-width="0.08"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「公孫弘以春秋白衣為天子三公」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一件布衣，一枚相印，学的门就开了</text>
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
        {"k": "一　簡", "say": "「秦時焚書，伏生壁藏之。其後兵大起，流亡，漢定，伏生求其書，亡數十篇，獨得二十九篇。」——一部經藏在牆裏，丟了幾十篇，剩二十九篇。這是「六藝從此缺焉」的具體數目，也是「師」之所以為師的起點：先有一部殘書，才有一個講書的人。"},
        {"k": "二　帛璧", "say": "「天子使使束帛加璧安車駟馬迎申公，弟子二人乘軺傳從。」——請得動一個八十餘歲的老師，靠的就是這一束帛、一枚璧、四匹馬。「為治者不在多言，顧力行何如耳」，八個字把好文詞的天子堵成「默然」。"},
        {"k": "三　功令", "say": "「為博士官置弟子五十人，復其身……一歲皆輒試，能通一藝以上，補文學掌故缺……請著功令。」——一張入學、考試、補官、罰罷的章程。「制曰：可」三字之後，「公卿大夫士吏斌斌多文學之士矣」；太史公那一聲嘆，嘆的就是這張紙。"},
    ]
    return page("三物", "列傳六十　儒林列傳　簡　帛璧　功令", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"jza"'),
                height=620, tip="三格：簡·帛璧·功令")


def b():
    d = [
        {"k": "一　圜中刺豕", "say": "「固曰：『此是家人言耳。』太后怒曰：『安得司空城旦書乎？』乃使固入圈刺豕。」景帝知道太后發怒而轅固直言無罪，「乃假固利兵」；下圈刺豕，「正中其心，一刺，豕應手而倒」。一個九十餘歲的儒生，被罰去刺豬，而他一刺就中——這是《史記》裏最古怪的一次講學。"},
        {"k": "二　下帷講誦", "say": "「下帷講誦，弟子傳以久次相受業，或莫見其面，蓋三年董仲舒不觀於舍園，其精如此。」——一道帷隔出一個學的空間；老師不見學生，學生照樣一層層往下傳。師法之為師法，就在這道帷上。"},
        {"k": "三　白衣三公", "say": "「公孫弘以春秋白衣為天子三公，封以平津侯。天下之學士靡然鄉風矣。」——一件布衣，一枚相印：門一開，所有人的姿勢都變了。轅固九十餘歲被徵，見他「側目而視」，只送一句：「公孫子，務正學以言，無曲學以阿世！」"},
    ]
    return page("三事", "列傳六十　儒林列傳　圜中刺豕　下帷講誦　白衣三公", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"jzb"'),
                height=620, tip="三格：圜中刺豕·下帷講誦·白衣三公")


FIGS = {
    "sh121-a-sanwu": a,
    "sh121-b-sanshi": b,
}
