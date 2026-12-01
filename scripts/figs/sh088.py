# -*- coding: utf-8 -*-
"""SH088《蒙恬列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　長城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M56 232 L78 204 L98 216 L122 186 L146 210 L172 194 L200 218 L228 232" stroke-width="0.4"/>
      <path d="M62 236 L216 236 L216 286 L62 286 Z" stroke-width="0.9"/>
      <path d="M62 246 L216 246 M62 256 L216 256 M62 266 L216 266 M62 276 L216 276" stroke-width="0.25"/>
      <path d="M86 236 L86 246 M108 246 L108 256 M128 236 L128 246 M150 246 L150 256 M170 236 L170 246 M192 246 L192 256" stroke-width="0.2"/>
      <path d="M66 236 L66 226 L78 226 L78 236 M86 236 L86 226 L98 226 L98 236 M106 236 L106 226 L118 226 L118 236 M126 236 L126 226 L138 226 L138 236 M146 236 L146 226 L158 226 L158 236 M166 236 L166 226 L178 226 L178 236 M186 236 L186 226 L198 226 L198 236 M206 236 L206 226 L212 226 L212 236" stroke-width="0.6"/>
      <path d="M62 286 L52 286" stroke-width="0.4"/>
      <path d="M216 286 L228 286" stroke-width="0.4"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「起臨洮，至遼東，延袤萬餘里」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">因地形，用制險塞</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　直道</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M332 208 L408 208" stroke-width="0.7"/>
      <path d="M332 208 L292 286 M408 208 L448 286" stroke-width="0.9"/>
      <path d="M356 208 L326 286 M386 208 L410 286" stroke-width="0.35"/>
      <path d="M292 286 L292 244 L278 226 L278 210 L310 196 L332 208" stroke-width="0.5"/>
      <path d="M448 286 L448 244 L462 226 L462 210 L430 196 L408 208" stroke-width="0.5"/>
      <path d="M292 262 L280 250 M292 244 L282 236 M298 230 L290 224 M306 218 L300 212" stroke-width="0.3"/>
      <path d="M448 262 L460 250 M448 244 L458 236 M442 230 L450 224 M434 218 L440 212" stroke-width="0.3"/>
      <path d="M344 226 L398 226 M352 244 L390 244 M358 262 L384 262" stroke-width="0.2"/>
      <path d="M316 272 L336 272 M392 272 L412 272" stroke-width="0.25"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「塹山堙谷，千八百里」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">道未就</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　筆</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M596 190 L606 190 L606 258 L596 258 Z" stroke-width="0.9"/>
      <path d="M596 206 L606 206 M596 224 L606 224 M596 242 L606 242" stroke-width="0.3"/>
      <path d="M592 258 L610 258 L609 266 L593 266 Z" stroke-width="0.8"/>
      <path d="M592 266 Q598 280 601 288 Q604 280 610 266 Z" stroke-width="0.9"/>
      <path d="M601 272 L601 286 M597 274 L597 284 M605 274 L605 284" stroke-width="0.25"/>
      <path d="M601 190 Q601 180 611 180" stroke-width="0.5"/>
      <path d="M650 204 L668 204 L668 276 L650 276 Z" stroke-width="0.5"/>
      <path d="M654 214 L664 214 M654 226 L664 226 M654 238 L664 238 M654 250 L664 250 M654 262 L664 262" stroke-width="0.3"/>
      <circle cx="682" cy="264" r="7" stroke-width="0.6"/>
      <path d="M676 274 Q682 280 690 274" stroke-width="0.3"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「恬嘗書獄典文學」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">文吏出身，死於一紙文書</text>
  </g>
</svg>
</div>
<div id="note" style="max-width:820px;margin:10px auto 0;font-size:13px;line-height:1.9;color:#3B3630"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　陽周受詔</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M186 286 L186 216 M186 216 L204 216 L204 286" stroke-width="0.7"/>
      <path d="M186 216 L195 206 L204 216" stroke-width="0.5"/>
      <path d="M190 228 L190 252 M200 228 L200 252" stroke-width="0.3"/>
      <circle cx="140" cy="204" r="7" stroke-width="0.9"/>
      <path d="M132 198 L148 198 L146 190 L134 190 Z" stroke-width="0.6"/>
      <path d="M140 211 L140 248" stroke-width="0.8"/>
      <path d="M140 222 L156 230 M140 226 L122 234" stroke-width="0.6"/>
      <path d="M110 226 L126 226 L126 242 L110 242 Z" stroke-width="0.7"/>
      <path d="M118 226 L118 242" stroke-width="0.3"/>
      <path d="M140 248 L130 282 M140 248 L150 282" stroke-width="0.7"/>
      <circle cx="88" cy="228" r="6.5" stroke-width="0.9"/>
      <path d="M72 234 L104 234 L104 246 L72 246 Z" stroke-width="1"/>
      <path d="M80 246 L80 256 M96 246 L96 256" stroke-width="0.3"/>
      <path d="M88 246 L88 268" stroke-width="0.8"/>
      <path d="M88 268 L80 286 M88 268 L96 286" stroke-width="0.7"/>
      <path d="M122 234 L104 238" stroke-width="0.45"/>
    </g>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「使者以蒙恬屬吏」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不敢以將軍言聞於上也</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　周公沈書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M290 254 L290 200 M290 222 L290 200" stroke-width="0.4"/>
      <path d="M286 200 L330 200 M286 226 L330 226 M286 252 L330 252" stroke-width="0.5"/>
      <path d="M292 206 L300 206 L300 218 L292 218 Z M308 206 L316 206 L316 218 L308 218 Z M320 206 L328 206 L328 218 L320 218 Z" stroke-width="0.35"/>
      <path d="M292 232 L300 232 L300 244 L292 244 Z M308 232 L316 232 L316 244 L308 244 Z" stroke-width="0.35"/>
      <path d="M368 226 L412 226 L412 254 L368 254 Z" stroke-width="0.8"/>
      <path d="M368 236 L412 236" stroke-width="0.4"/>
      <path d="M380 226 L380 198 M400 226 L400 198" stroke-width="0.6"/>
      <path d="M380 198 L390 190 L400 198" stroke-width="0.6"/>
      <circle cx="380" cy="214" r="2.2" stroke-width="0.3"/>
      <circle cx="400" cy="214" r="2.2" stroke-width="0.3"/>
      <path d="M340 282 Q356 274 372 282 Q388 290 404 282 Q420 274 436 282" stroke-width="0.55"/>
      <path d="M330 274 Q348 266 366 274 Q384 282 402 274 Q420 266 438 274" stroke-width="0.35"/>
      <path d="M348 258 Q356 252 364 258" stroke-width="0.25"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃書而藏之記府，可謂信矣」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">成王觀記府，得周公旦沈書</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　絕地脈</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M520 286 L552 218 L574 244 L598 204 L628 246 L656 286" stroke-width="0.8"/>
      <path d="M598 204 L594 222 L602 236 L594 250 L602 264 L596 280 L598 288" stroke-width="0.9"/>
      <path d="M604 206 L600 224 L608 238 L600 252 L608 266 L602 282" stroke-width="0.3"/>
      <path d="M552 240 L566 240 M556 258 L570 258 M578 232 L588 232 M610 256 L622 256 M616 274 L628 274 M566 272 L578 272" stroke-width="0.25"/>
      <path d="M660 262 Q674 256 688 262 L688 282 Q674 288 660 282 Z" stroke-width="0.85"/>
      <circle cx="668" cy="272" r="1.6" stroke-width="0.3"/>
      <circle cx="675" cy="278" r="1.4" stroke-width="0.3"/>
      <circle cx="681" cy="270" r="1.5" stroke-width="0.3"/>
      <path d="M674 256 L674 246" stroke-width="0.5"/>
      <path d="M669 258 L679 258" stroke-width="0.4"/>
      <path d="M664 272 L684 272" stroke-width="0.3"/>
      <path d="M640 288 L644 280 L652 280" stroke-width="0.3"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「此乃恬之罪也」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">恬罪固當死矣</text>
  </g>
</svg>
</div>
<div id="note" style="max-width:820px;margin:10px auto 0;font-size:13px;line-height:1.9;color:#3B3630"></div>
"""

JS = r"""
const svg=document.getElementById("ID"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

def a():
    d = [
        {"k": "一　長城", "say": "「筑長城，因地形，用制險塞，起臨洮，至遼東，延袤萬餘里。」——六字「因地形，用制險塞」，是秦築城的技術總結；而太史公拿它反問：既知因地勢，何以不知因人心？"},
        {"k": "二　直道", "say": "「塹山堙谷，千八百里。道未就。」——長城是借地勢，直道是削地勢；三個字「道未就」，寫盡秦的工程與秦的命。"},
        {"k": "三　筆", "say": "「恬嘗書獄典文學。」——全篇唯一寫他出身文事的一句，後世「蒙恬造筆」之說即從此出。一個文吏出身的將軍，最後死於一份偽詔。"},
    ]
    return page("三物", "列傳二十八　蒙恬列傳　長城　直道　筆", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：長城·直道·筆")


def b():
    d = [
        {"k": "一　陽周受詔", "say": "「使者以蒙恬屬吏，更置。」「使者曰：臣受詔行法於將軍，不敢以將軍言聞於上也。」——三十萬軍的統帥換人，只用了「更置」兩個字；而所有的話，都停在使者這一句上。"},
        {"k": "二　周公沈書", "say": "「公旦自揃其爪以沈於河……乃書而藏之記府，可謂信矣。」——蒙恬引周公，引的不是「忠」，是「信」：一件可查的憑證。他要的正是這樣一件憑證，可檔案在趙高手裡。"},
        {"k": "三　絕地脈", "say": "「良久，徐曰：恬罪固當死矣……此其中不能無絕地脈哉？此乃恬之罪也。」——他先問天，天不答；良久，自己給出答案。這不是迷信，是一個忠臣最後的自我說服。"},
    ]
    return page("三事", "列傳二十八　蒙恬列傳　陽周受詔　周公沈書　絕地脈", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：陽周受詔·周公沈書·絕地脈")


FIGS = {
    "sh088-a-sanwu": a,
    "sh088-b-sanshi": b,
}
