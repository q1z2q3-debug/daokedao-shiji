# -*- coding: utf-8 -*-
"""SH092《淮阴侯列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　袴下之劍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M56 234 L48 240 L56 246" stroke-width="0.9"/>
      <path d="M56 234 L162 230 L162 248 L56 246 Z" stroke-width="0.95"/>
      <path d="M60 240 L158 237" stroke-width="0.3"/>
      <path d="M162 222 L172 222 L172 256 L162 256 Z" stroke-width="0.9"/>
      <path d="M160 220 L176 220" stroke-width="0.5"/>
      <path d="M172 234 L198 234 L198 244 L172 244 Z" stroke-width="0.8"/>
      <path d="M178 234 L180 244 M186 234 L188 244 M194 234 L196 244" stroke-width="0.35"/>
      <path d="M198 236 L206 236 L206 242 L198 242 Z" stroke-width="0.6"/>
      <circle cx="213" cy="239" r="6" stroke-width="0.85"/>
      <path d="M74 266 L152 266" stroke-width="0.35"/>
      <path d="M86 284 L94 268 M216 284 L208 270" stroke-width="0.3"/>
      <path d="M70 284 L78 266 M226 284 L214 270" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「好帶刀劍」·「出我袴下」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">孰視之，俛出袴下，蒲伏</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　沙囊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M290 262 L384 262 L384 288 L290 288 Z" stroke-width="0.85"/>
      <path d="M298 262 L298 286 M310 262 L310 286 M322 262 L322 286 M334 262 L334 286 M346 262 L346 286 M358 262 L358 286 M370 262 L370 286" stroke-width="0.25"/>
      <path d="M300 268 L308 262 M322 268 L330 262 M344 268 L352 262 M364 268 L372 262" stroke-width="0.3"/>
      <path d="M296 262 L296 254 Q296 248 304 248 L340 248 Q348 248 348 254 L348 262 Z" stroke-width="0.9"/>
      <path d="M304 248 L304 242 M338 248 L338 242" stroke-width="0.35"/>
      <path d="M322 250 L322 260" stroke-width="0.4"/>
      <path d="M350 262 L350 252 Q350 246 358 246 L386 246 Q392 246 392 252 L392 264 Z" stroke-width="0.9"/>
      <path d="M358 246 L358 240 M384 246 L384 240" stroke-width="0.35"/>
      <path d="M370 248 L370 260" stroke-width="0.4"/>
      <path d="M312 246 L312 236 Q312 230 320 230 L354 230 Q362 230 362 236 L362 246 Z" stroke-width="0.9"/>
      <path d="M320 230 L320 224 M354 230 L354 224" stroke-width="0.35"/>
      <path d="M336 232 L336 244" stroke-width="0.4"/>
      <path d="M306 228 L306 218 Q306 212 314 212 L342 212 Q350 212 350 218 L350 228 Z" stroke-width="0.85"/>
      <path d="M314 212 L314 207 M342 212 L342 207" stroke-width="0.3"/>
      <path d="M326 214 L326 226" stroke-width="0.35"/>
      <path d="M272 240 Q280 234 292 240 M272 252 Q280 246 292 252" stroke-width="0.4"/>
      <path d="M272 228 L292 228" stroke-width="0.3"/>
      <path d="M398 268 Q410 261 424 268 Q438 275 452 268 Q466 261 478 268" stroke-width="0.6"/>
      <path d="M398 278 Q410 272 424 278 Q438 284 452 278 Q466 272 476 278" stroke-width="0.4"/>
      <path d="M404 254 L418 262 M420 250 L434 258" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「為萬餘囊，滿盛沙，壅水上流」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">引軍半渡／使人決壅囊</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鐘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L700 288" stroke-width="0.7"/>
      <path d="M534 152 L704 152" stroke-width="0.95"/>
      <path d="M542 152 L542 162 L548 162 L548 152" stroke-width="0.5"/>
      <path d="M690 152 L690 162 L696 162 L696 152" stroke-width="0.5"/>
      <path d="M600 152 L600 160" stroke-width="0.6"/>
      <path d="M596 160 L612 160 L612 166 L596 166 Z" stroke-width="0.5"/>
      <path d="M596 166 L612 166 Q636 210 630 254 Q604 268 578 254 Q590 210 596 166 Z" stroke-width="1"/>
      <path d="M588 202 L622 202 M584 232 L623 232" stroke-width="0.35"/>
      <circle cx="596" cy="186" r="2.4" stroke-width="0.7"/>
      <circle cx="608" cy="186" r="2.4" stroke-width="0.7"/>
      <circle cx="586" cy="216" r="2.4" stroke-width="0.7"/>
      <circle cx="616" cy="216" r="2.4" stroke-width="0.7"/>
      <circle cx="584" cy="242" r="2.4" stroke-width="0.7"/>
      <circle cx="622" cy="242" r="2.4" stroke-width="0.7"/>
      <path d="M580 254 Q604 262 628 254" stroke-width="0.5"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「斬之長樂鐘室」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以兵法名者，死於樂器之室</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　登壇之對</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M50 288 L230 288 L222 264 L58 264 Z" stroke-width="0.85"/>
      <path d="M58 264 L222 264 L212 236 L68 236 Z" stroke-width="0.8"/>
      <path d="M68 236 L212 236 L204 214 L76 214 Z" stroke-width="0.75"/>
      <path d="M76 214 L204 214" stroke-width="0.6"/>
      <path d="M96 264 L96 288 M130 264 L130 288 M164 264 L164 288 M198 264 L198 288" stroke-width="0.3"/>
      <path d="M74 288 L64 282 M88 288 L78 266 M206 288 L216 282" stroke-width="0.35"/>
      <circle cx="112" cy="192" r="7" stroke-width="0.9"/>
      <path d="M104 186 L112 179 L120 186" stroke-width="0.4"/>
      <path d="M106 199 L118 199 L120 214 L104 214 Z" stroke-width="0.7"/>
      <path d="M104 214 Q112 220 120 214" stroke-width="0.4"/>
      <path d="M106 202 L94 210 M118 202 L130 210" stroke-width="0.4"/>
      <circle cx="172" cy="186" r="7" stroke-width="0.9"/>
      <path d="M166 179 L172 173 L178 179" stroke-width="0.4"/>
      <path d="M165 193 L179 193 L180 214 L164 214 Z" stroke-width="0.7"/>
      <path d="M172 197 L156 208 M172 197 L188 208" stroke-width="0.45"/>
      <path d="M164 214 L156 214 M180 214 L188 214" stroke-width="0.4"/>
      <path d="M200 214 L200 176" stroke-width="0.7"/>
      <path d="M200 176 L230 184 L230 198 L200 202 Z" stroke-width="0.55"/>
      <path d="M206 184 L224 189" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「擇良日，齋戒，設壇場，具禮」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">至拜大將，乃韓信也，一軍皆驚</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　背水之陳</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M284 264 Q304 256 324 264 Q344 272 364 264 Q384 256 404 264 Q424 272 444 264 L476 260" stroke-width="0.7"/>
      <path d="M284 274 Q304 267 324 274 Q344 281 364 274 Q384 267 404 274 Q424 281 444 274 L476 270" stroke-width="0.4"/>
      <circle cx="300" cy="212" r="6" stroke-width="0.85"/>
      <path d="M300 218 L300 246" stroke-width="0.7"/>
      <path d="M300 246 L294 260 M300 246 L306 260" stroke-width="0.55"/>
      <path d="M300 224 L288 234 M300 224 L312 234" stroke-width="0.4"/>
      <path d="M286 194 L286 248" stroke-width="0.55"/>
      <path d="M282 194 L286 178 L290 194 Z" stroke-width="0.6"/>
      <circle cx="338" cy="212" r="6" stroke-width="0.85"/>
      <path d="M338 218 L338 246" stroke-width="0.7"/>
      <path d="M338 246 L332 260 M338 246 L344 260" stroke-width="0.55"/>
      <path d="M338 224 L326 234 M338 224 L350 234" stroke-width="0.4"/>
      <path d="M324 190 L324 248" stroke-width="0.55"/>
      <path d="M320 190 L324 174 L328 190 Z" stroke-width="0.6"/>
      <circle cx="378" cy="214" r="6" stroke-width="0.85"/>
      <path d="M378 220 L378 248" stroke-width="0.7"/>
      <path d="M378 248 L372 262 M378 248 L384 262" stroke-width="0.55"/>
      <path d="M378 226 L366 236 M378 226 L390 236" stroke-width="0.4"/>
      <path d="M364 196 L364 250" stroke-width="0.55"/>
      <path d="M360 196 L364 180 L368 196 Z" stroke-width="0.6"/>
      <path d="M424 246 L424 174" stroke-width="0.75"/>
      <path d="M418 246 L430 246" stroke-width="0.5"/>
      <path d="M448 252 Q456 246 464 252" stroke-width="0.3"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.05">
      <path d="M426 176 L460 186 L426 196 Z"/>
      <path d="M436 182 L450 186 L436 190" stroke-width="0.35"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「出，背水陳」·「立漢赤幟」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">趙軍望見而大笑／壁皆漢赤幟</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鐘室之斬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L700 288" stroke-width="0.7"/>
      <path d="M540 288 L556 288 L556 176 L540 176 Z" stroke-width="0.9"/>
      <path d="M676 288 L692 288 L692 176 L676 176 Z" stroke-width="0.9"/>
      <path d="M538 168 L694 168" stroke-width="0.95"/>
      <path d="M542 176 L542 168 M552 176 L552 168 M680 176 L680 168 M690 176 L690 168" stroke-width="0.35"/>
      <path d="M566 168 L566 204 M586 168 L586 200 M606 168 L606 204 M626 168 L626 200 M646 168 L646 204 M666 168 L666 200" stroke-width="0.35"/>
      <path d="M566 204 Q576 210 586 200 M606 204 Q616 210 626 200 M646 204 Q656 210 666 200" stroke-width="0.3"/>
      <circle cx="596" cy="236" r="7" stroke-width="0.9"/>
      <path d="M590 230 L596 224 L602 230" stroke-width="0.4"/>
      <path d="M596 243 L593 250 L586 264" stroke-width="0.7"/>
      <path d="M586 264 L610 266" stroke-width="0.7"/>
      <path d="M610 266 L612 280" stroke-width="0.55"/>
      <path d="M612 280 L624 280" stroke-width="0.5"/>
      <path d="M582 254 L588 258 M582 258 L588 262" stroke-width="0.4"/>
      <path d="M578 260 L584 264" stroke-width="0.3"/>
      <path d="M640 288 L640 214" stroke-width="0.65"/>
      <circle cx="640" cy="210" r="7" stroke-width="0.9"/>
      <path d="M634 204 L646 204" stroke-width="0.35"/>
      <path d="M634 218 L646 218 L648 250 L632 250 Z" stroke-width="0.7"/>
      <path d="M648 214 L658 200" stroke-width="0.55"/>
      <path d="M654 204 L662 190 L666 194 L658 208 Z" stroke-width="0.75"/>
      <path d="M632 250 L628 288 M648 250 L652 288" stroke-width="0.55"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「呂后使武士縛信，斬之長樂鐘室」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">相國紿信：「雖疾，彊入賀。」</text>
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
        {"k": "一　袴下之劍", "say": "「若雖長大，好帶刀劍，中情怯耳。」——少年先奪他的劍，再奪他的臉。帶劍是士的體面，「出我袴下」是把這體面一層層剝掉。而信「孰視之」良久才俯身：他不是不敢拔劍，是在算拔劍的代價。"},
        {"k": "二　沙囊", "say": "「韓信乃夜令人為萬餘囊，滿盛沙，壅水上流，引軍半渡，擊龍且，詳不勝，還走……信使人決壅囊，水大至。」——一萬個沙袋，換一員楚之大將。史公寫兵法從不寫玄妙，只寫囊、沙、水三樣東西。"},
        {"k": "三　鐘", "say": "「信入，呂后使武士縛信，斬之長樂鐘室。」——鐘室是長樂宮中懸樂器之室。一個以兵法名天下、以鼓旗號令三軍的人，最後死在一個掛鐘的屋子裡。此中意味，史公一字不評。"},
    ]
    return page("三物", "列傳三十二　淮陰侯列傳　袴下之劍　沙囊　鐘", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：袴下之劍·沙囊·鐘")


def b():
    d = [
        {"k": "一　登壇之對", "say": "「王必欲拜之，擇良日，齋戒，設壇場，具禮，乃可耳。」——蕭何替他爭的不是官階，是儀式。一個受過胯下之辱的人，要的是一場全軍都看得見的禮。壇一成，他此後說話的份量就不同了；而這份量，也正是漢王日後最怕的東西。"},
        {"k": "二　背水之陳", "say": "「信乃使萬人先行，出，背水陳。趙軍望見而大笑。」「趙軍已不勝……壁皆漢赤幟，而大驚。」——背水是把自己人的退路斷了，赤幟是把敵人的心斷了。一戰之中，他先斷己，再斷人。此後再無人敢笑他怯。"},
        {"k": "三　鐘室之斬", "say": "「相國紿信曰：雖疾，彊入賀。信入，呂后使武士縛信，斬之長樂鐘室。」——騙他進宮的，是當年追他兩天兩夜的蕭何。一個人一生最大的恩人與最後的兇手是同一個，這不是巧合，是權力的算法。"},
    ]
    return page("三事", "列傳三十二　淮陰侯列傳　登壇之對　背水之陳　鐘室之斬", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：登壇之對·背水之陳·鐘室之斬")


FIGS = {
    "sh092-a-sanwu": a,
    "sh092-b-sanshi": b,
}
