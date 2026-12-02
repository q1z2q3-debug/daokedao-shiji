# -*- coding: utf-8 -*-
"""SH114《東越列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　漢節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M142 166 L142 268" stroke-width="0.32"/>
      <path d="M142 268 L134 276" stroke-width="0.14"/>
      <path d="M120 176 Q142 160 164 176" stroke-width="0.24"/>
      <path d="M120 176 L120 186 M164 176 L164 186" stroke-width="0.16"/>
      <path d="M122 186 L162 186" stroke-width="0.14"/>
      <path d="M126 186 L124 214 M136 186 L135 218 M148 186 L149 218 M158 186 L160 214" stroke-width="0.1"/>
      <path d="M120 196 Q142 184 164 196" stroke-width="0.18"/>
      <path d="M124 200 L122 228 M136 200 L135 232 M148 200 L149 232 M160 200 L162 228" stroke-width="0.1"/>
      <path d="M120 206 Q142 196 164 206" stroke-width="0.16"/>
      <path d="M142 208 L142 232" stroke-width="0.1"/>
      <path d="M132 240 L152 240" stroke-width="0.14"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃遣莊助以節發兵會稽」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">斬一司馬，兵就發了</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　樓船</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M300 262 Q340 282 386 256" stroke-width="0.34"/>
      <path d="M300 262 L386 256" stroke-width="0.16"/>
      <path d="M320 250 L372 246" stroke-width="0.2"/>
      <path d="M330 250 L330 214 L362 214 L362 246" stroke-width="0.3"/>
      <path d="M336 222 L356 222 M336 234 L356 234" stroke-width="0.12"/>
      <path d="M338 214 L338 188 L356 188 L356 214" stroke-width="0.24"/>
      <path d="M342 196 L352 196" stroke-width="0.1"/>
      <path d="M338 188 L338 176" stroke-width="0.16"/>
      <path d="M330 240 L312 258" stroke-width="0.18"/>
      <path d="M316 248 L300 262" stroke-width="0.16"/>
      <path d="M386 256 L396 262 M396 262 L392 276" stroke-width="0.2"/>
      <path d="M304 276 L316 270 M312 278 L324 272" stroke-width="0.14"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「樓船將軍楊仆出武林」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">四路一海三陸，先封水口</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　「武帝」璽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M522 284 L714 284" stroke-width="0.7"/>
      <path d="M566 212 L670 212 L670 268 L566 268 Z" stroke-width="0.34"/>
      <path d="M566 226 L670 226" stroke-width="0.12"/>
      <path d="M584 182 L652 182 L652 212 L584 212 Z" stroke-width="0.26"/>
      <path d="M584 190 L652 190" stroke-width="0.1"/>
      <path d="M596 182 Q618 164 640 182" stroke-width="0.24"/>
      <path d="M606 172 L630 172" stroke-width="0.12"/>
      <path d="M580 236 L604 236 M612 236 L636 236 M644 236 L660 236" stroke-width="0.12"/>
      <path d="M580 250 L604 250 M612 250 L636 250 M644 250 L660 250" stroke-width="0.12"/>
      <path d="M566 268 L566 276 M670 268 L670 276" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「餘善刻武帝璽自立」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不是稱帝，是模仿</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　田蚡之對</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M54 284 L214 284" stroke-width="0.7"/>
      <ellipse cx="86" cy="174" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M86 180 L86 226" stroke-width="0.3"/>
      <path d="M78 226 L94 226" stroke-width="0.24"/>
      <path d="M82 226 L80 264 M90 226 L92 264" stroke-width="0.26"/>
      <path d="M86 190 L64 204" stroke-width="0.24"/>
      <path d="M64 204 L56 200" stroke-width="0.1"/>
      <path d="M86 190 L104 212" stroke-width="0.2"/>
      <ellipse cx="196" cy="168" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M196 174 L196 222" stroke-width="0.3"/>
      <path d="M188 222 L204 222" stroke-width="0.24"/>
      <path d="M192 222 L190 264 M200 222 L202 264" stroke-width="0.26"/>
      <path d="M196 184 L172 194" stroke-width="0.24"/>
      <path d="M172 194 L160 194" stroke-width="0.1"/>
      <path d="M196 184 L214 196" stroke-width="0.18"/>
      <path d="M140 248 L172 248 L172 262 L140 262 Z" stroke-width="0.2"/>
      <path d="M144 254 L168 254" stroke-width="0.1"/>
      <path d="M140 244 L146 238 M172 244 L166 238" stroke-width="0.1"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「又何以子萬國乎」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">田蚡主棄，莊助詰之</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鏦殺郢</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M400 176 L344 236" stroke-width="0.3"/>
      <path d="M344 236 L336 226 L348 214 L352 232" stroke-width="0.24"/>
      <path d="M372 196 L364 206" stroke-width="0.1"/>
      <path d="M310 250 L356 250 L356 274 L310 274 Z" stroke-width="0.26"/>
      <path d="M310 258 L356 258" stroke-width="0.12"/>
      <path d="M316 250 L350 274 M350 250 L316 274" stroke-width="0.18"/>
      <ellipse cx="292" cy="212" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M292 218 L292 246" stroke-width="0.28"/>
      <path d="M292 246 L312 256 L340 262" stroke-width="0.22"/>
      <path d="M292 232 L310 238" stroke-width="0.2"/>
      <path d="M296 246 L282 268 M306 258 L298 274" stroke-width="0.2"/>
      <path d="M366 280 L392 280" stroke-width="0.12"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「即鏦殺王，使使奉其頭致大行」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不戰而耘，利莫大焉</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　地遂虛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M534 218 L596 218 L596 284 L534 284" stroke-width="0.3"/>
      <path d="M534 218 L534 206 L546 206 L546 218 M558 218 L558 206 L570 206 L570 218 M582 218 L582 206 L594 206 L594 218" stroke-width="0.2"/>
      <path d="M556 284 L556 258 Q570 246 584 258 L584 284" stroke-width="0.24"/>
      <path d="M544 240 L588 240" stroke-width="0.1"/>
      <path d="M540 276 L546 276 M552 276 L558 276" stroke-width="0.1"/>
      <ellipse cx="622" cy="200" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M622 206 L618 244" stroke-width="0.28"/>
      <path d="M618 244 L610 274 M618 244 L628 272" stroke-width="0.24"/>
      <path d="M622 216 L604 232" stroke-width="0.18"/>
      <path d="M622 216 L638 230" stroke-width="0.18"/>
      <ellipse cx="656" cy="206" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M656 212 L652 248" stroke-width="0.28"/>
      <path d="M652 248 L644 276 M652 248 L662 274" stroke-width="0.24"/>
      <path d="M656 222 L640 236" stroke-width="0.16"/>
      <ellipse cx="690" cy="212" rx="4.6" ry="4.6" stroke-width="0.24"/>
      <path d="M690 217 L686 248" stroke-width="0.22"/>
      <path d="M686 248 L678 272 M686 248 L694 270" stroke-width="0.2"/>
      <path d="M604 262 L620 258 M640 266 L654 262" stroke-width="0.1"/>
      <path d="M668 282 L694 282" stroke-width="0.12"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「東越地遂虛」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不是殺光，是搬空</text>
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
        {"k": "一　漢節", "say": "「乃遣莊助以節發兵會稽。會稽太守欲距不為發兵，助乃斬一司馬，諭意指，遂發兵浮海救東甌。」——節是竹柄、上懸三重犛牛尾的使節，漢家授權的憑證。太守有印，使者有節；印管一郡，節管天下。莊助斬了一個司馬，兵就發了：漢家的節，比太守的印硬。"},
        {"k": "二　樓船", "say": "「樓船將軍楊仆出武林」「橫海將軍韓說出句章，浮海從東方往」——樓船是帶有樓櫓的大船，可載兵、可居高射箭。元封元年四路入東越，一路浮海、三路出嶺，先封住它的水口，再往山裏推。打一個山國，漢家用的卻是水師。"},
        {"k": "三　「武帝」璽", "say": "「餘善刻『武帝』璽自立，詐其民，為妄言。」——璽是天子之器，四寸見方、螭虎為鈕。一個越王刻漢天子的璽，不是稱帝，是模仿；不是野心，是心虛：他要的不是天下，是讓國人相信他也有一個「武帝」。"},
    ]
    return page("三物", "列傳五十四　東越列傳　漢節　樓船　武帝璽", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：漢節·樓船·武帝璽")


def b():
    d = [
        {"k": "一　田蚡之對", "say": "「蚡對曰：越人相攻擊，固其常，又數反覆，不足以煩中國往救也。自秦時棄弗屬。」「莊助詰蚡曰……今小國以窮困來告急天子，天子弗振，彼當安所告愬？又何以子萬國乎？」——左邊是主張丟掉的人，右邊是主張救的人，中間一張輿圖。兩句話，是漢家邊疆觀的正反兩面。"},
        {"k": "二　鏦殺郢", "say": "「即鏦殺王，使使奉其頭致大行。大行曰：所為來者誅王。今王頭至，謝罪，不戰而耘，利莫大焉。」——鏦是短矛。一矛、一函、一人跪奉；漢將要的是王頭，不是戰場。戰爭的目的，有時候只是一件東西。"},
        {"k": "三　地遂虛", "say": "「於是天子曰東越狹多阻，閩越悍，數反覆，詔軍吏皆將其民徙處江淮閒。東越地遂虛。」——左邊是一座空城，城門洞開、無人守；右邊是一隊人往西走。一個國不是被殺光，是被搬空；五個字，九十年的國就没有了。"},
    ]
    return page("三事", "列傳五十四　東越列傳　田蚡之對　鏦殺郢　地遂虛", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：田蚡之對·鏦殺郢·地遂虛")


FIGS = {
    "sh114-a-sanwu": a,
    "sh114-b-sanshi": b,
}
