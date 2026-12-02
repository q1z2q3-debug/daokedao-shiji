# -*- coding: utf-8 -*-
"""SH124《游俠列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　劍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <circle cx="140" cy="118" r="5" stroke-width="0.16"/>
      <path d="M137 124 L137 158 M143 124 L143 158" stroke-width="0.16"/>
      <path d="M126 158 L154 158 L154 166 L126 166 Z" stroke-width="0.2"/>
      <path d="M132 166 L132 248 L140 272 L148 248 L148 166" stroke-width="0.22"/>
      <path d="M140 172 L140 258" stroke-width="0.08"/>
      <path d="M137 128 L137 154 M143 128 L143 154" stroke-width="0.06"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「楚田仲以俠聞，喜劍」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一柄劍，是俠身上唯一帶鐵的東西</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <circle cx="334" cy="250" r="30" stroke-width="0.24"/>
      <circle cx="334" cy="250" r="6" stroke-width="0.16"/>
      <path d="M334 220 L334 280 M304 250 L364 250 M312 228 L356 272 M356 228 L312 272" stroke-width="0.1"/>
      <path d="M334 250 L392 250" stroke-width="0.14"/>
      <path d="M366 206 L414 206 L414 234 L366 234 Z" stroke-width="0.22"/>
      <path d="M372 210 L372 230 M382 210 L382 230 M392 210 L392 230 M402 210 L402 230 M410 210 L410 230" stroke-width="0.07"/>
      <path d="M414 228 L462 228" stroke-width="0.18"/>
      <path d="M458 216 L458 242" stroke-width="0.16"/>
      <path d="M370 234 L370 250 M410 234 L410 250" stroke-width="0.12"/>
    </g>
    <text x="366" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「劇孟母死，自遠方送喪蓋千乘」</text>
    <text x="366" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">送喪的車與門外的車，都是名的度量</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　錢</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <circle cx="586" cy="220" r="23" stroke-width="0.26"/>
      <path d="M581 215 L591 215 L591 225 L581 225 Z" stroke-width="0.16"/>
      <path d="M574 210 L574 230 M598 210 L598 230" stroke-width="0.08"/>
      <circle cx="642" cy="220" r="23" stroke-width="0.26"/>
      <path d="M637 215 L647 215 L647 225 L637 225 Z" stroke-width="0.16"/>
      <path d="M630 210 L630 230 M654 210 L654 230" stroke-width="0.08"/>
      <circle cx="614" cy="268" r="23" stroke-width="0.26"/>
      <path d="M609 263 L619 263 L619 273 L609 273 Z" stroke-width="0.16"/>
      <path d="M602 258 L602 278 M626 258 L626 278" stroke-width="0.08"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「及劇孟死，家無餘十金之財」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">生前千乘，死後三枚錢</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　褐衣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M76 186 L206 186" stroke-width="0.18"/>
      <path d="M92 186 L92 284 M192 186 L192 284" stroke-width="0.14"/>
      <path d="M100 196 Q140 188 180 196" stroke-width="0.2"/>
      <path d="M100 196 L140 224 L180 196" stroke-width="0.18"/>
      <path d="M132 206 L140 224 L148 206" stroke-width="0.1"/>
      <path d="M100 196 L96 262 M180 196 L184 262" stroke-width="0.16"/>
      <path d="M100 200 L82 250 L98 254 M180 200 L198 250 L182 254" stroke-width="0.16"/>
      <path d="M96 262 L184 262" stroke-width="0.14"/>
      <path d="M140 224 L140 262" stroke-width="0.1"/>
      <path d="M112 206 L112 258 M124 210 L124 258 M156 210 L156 258 M168 206 L168 258" stroke-width="0.06"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「褐衣疏食不厭」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">守義與為俠，穿的都是一件粗布</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　順風而呼</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M296 210 Q330 200 364 210 Q398 220 432 210 Q448 206 458 210" stroke-width="0.22"/>
      <path d="M296 226 Q330 216 364 226 Q398 236 432 226 Q448 222 458 226" stroke-width="0.14"/>
      <path d="M300 242 Q334 232 368 242 Q402 252 436 242 Q450 238 458 242" stroke-width="0.1"/>
      <path d="M300 194 Q334 184 368 194 Q402 204 436 194 Q450 190 458 194" stroke-width="0.08"/>
      <path d="M446 200 L458 210 L446 220" stroke-width="0.16"/>
      <path d="M446 216 L458 226 L446 236" stroke-width="0.12"/>
      <path d="M304 198 Q318 214 304 230" stroke-width="0.16"/>
      <path d="M296 202 Q308 214 296 226" stroke-width="0.12"/>
      <path d="M312 202 Q324 214 312 226" stroke-width="0.12"/>
    </g>
    <text x="366" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「聲非加疾，其埶激也」</text>
    <text x="366" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">聲音沒變大，是風替他喊的</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鉤與璽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M590 246 L590 272" stroke-width="0.2"/>
      <path d="M590 246 Q586 228 598 221 Q612 214 617 228 Q619 241 606 247" stroke-width="0.24"/>
      <path d="M596 238 Q605 231 609 240" stroke-width="0.1"/>
      <path d="M584 272 L598 272" stroke-width="0.14"/>
      <path d="M636 222 L678 222 L678 258 L636 258 Z" stroke-width="0.26"/>
      <path d="M642 228 L672 228 L672 252 L642 252 Z" stroke-width="0.1"/>
      <path d="M646 234 L654 234 M650 234 L650 246 M644 242 L656 242" stroke-width="0.1"/>
      <path d="M658 234 L668 234 M663 234 L663 246 M658 242 L666 246" stroke-width="0.1"/>
      <path d="M650 222 L664 222 L661 210 L653 210 Z" stroke-width="0.18"/>
      <path d="M634 262 L680 262" stroke-width="0.12"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「竊鉤者誅，竊國者侯」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none"">小鉤誅、大璽侯：量的不是罪，是力</text>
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
        {"k":"一　劍","say":"「楚田仲以俠聞，喜劍，父事朱家，自以為行弗及。」——俠的身上只有一樣帶鐵的東西，就是劍。本篇寫俠，寫的是「言必信、行必果、已諾必誠」，劍始終沒有出鞘；這才是史公的分寸。"},
        {"k":"二　車","say":"「劇孟母死，自遠方送喪蓋千乘。」又「邑中少年及旁近縣賢豪，夜半過門常十餘車」——車的數目，就是名的度量。一個布衣的門口排出十幾輛車，這已經不是交情，是「權」了。"},
        {"k":"三　錢","say":"「及劇孟死，家無餘十金之財。」而朱家「家無餘財，衣不完采，食不重味，乘不過軥牛」。與這句相對的是「諸公送者出千餘萬」——錢在俠的身邊流過，不在俠的手裏留下。"},
    ]
    return page("三物", "列傳六十三　游俠列傳　劍　車　錢", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"dwa"'),
                height=620, tip="三格：劍·車·錢")


def b():
    d = [
        {"k":"一　褐衣","say":"「故季次、原憲終身空室蓬戶，褐衣疏食不厭。」而朱家亦「衣不完采」。太史公把「守義的儒」與「為俠的布衣」放在同一件粗布上：一個守著不出，一個出去救人，衣服是一樣的。"},
        {"k":"二　順風而呼","say":"「比如順風而呼，聲非加疾，其埶激也」——四公子因王者親屬、卿相富厚，招賢得名，是順著風喊；「至如閭巷之俠，修行砥名，聲施於天下」，「是為難耳」——逆著風還能讓人聽見，才叫難。全篇的分量都在這個比喻裏。"},
        {"k":"三　鉤與璽","say":"「竊鉤者誅，竊國者侯，侯之門仁義存。」鉤是腰間一枚小帶鉤，璽是一方國器；偷鉤的被殺，偷國的封侯。分別不在罪的大小，在力的大小。太史公加一句「非虛言也」——市井的話，比朝廷的法更真。"},
    ]
    return page("三事", "列傳六十三　游俠列傳　褐衣　順風而呼　鉤與璽", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"dwb"'),
                height=620, tip="三格：褐衣·順風而呼·鉤與璽")


FIGS = {
    "sh124-a-sanwu": a,
    "sh124-b-sanshi": b,
}
