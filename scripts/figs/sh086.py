# -*- coding: utf-8 -*-
"""SH086《刺客列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　匕首</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M100 240 L100 256 L192 248 Z"/>
      <path d="M106 248 L182 248" stroke-width="0.35"/>
      <path d="M100 240 L192 248 L100 256" stroke-width="0.9"/>
      <rect x="90" y="230" width="10" height="36" stroke-width="1"/>
      <rect x="62" y="240" width="28" height="16" stroke-width="0.9"/>
      <path d="M70 240 L70 256 M78 240 L78 256 M86 240 L86 256" stroke-width="0.35"/>
      <circle cx="56" cy="248" r="6" stroke-width="0.9"/>
      <circle cx="176" cy="240" r="1.9" stroke-width="0.5"/>
      <circle cx="184" cy="246" r="1.5" stroke-width="0.5"/>
      <circle cx="170" cy="250" r="1.2" stroke-width="0.5"/>
      <path d="M164 236 Q172 232 180 234" stroke-width="0.25"/>
      <path d="M120 266 L124 288 M132 266 L128 288" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「取之百金，使工以藥焌之」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">血濡縷，人無不立死者</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　魚炙</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M296 250 L462 250 L462 258 L296 258 Z" stroke-width="0.8"/>
      <path d="M312 258 L310 284 M330 258 L332 284 M436 258 L438 284 M452 258 L450 284" stroke-width="0.4"/>
      <path d="M318 246 Q340 220 374 222 Q404 224 420 246 Q404 254 374 254 Q340 252 318 246"/>
      <circle cx="332" cy="236" r="2.2" stroke-width="0.5"/>
      <path d="M420 246 L438 232 L434 250 L442 258 L428 250" stroke-width="0.8"/>
      <path d="M344 226 Q360 218 378 224" stroke-width="0.35"/>
      <path d="M352 250 Q366 244 380 250" stroke-width="0.5"/>
      <rect x="358" y="168" width="16" height="20" stroke-width="0.8"/>
      <path d="M358 174 L374 174 M358 181 L374 181" stroke-width="0.3"/>
      <circle cx="366" cy="164" r="4" stroke-width="0.7"/>
      <rect x="350" y="188" width="32" height="6" stroke-width="0.8"/>
      <path d="M354 194 L378 194 L366 244 Z" stroke-width="0.9"/>
      <path d="M366 194 L366 236" stroke-width="0.3"/>
      <path d="M348 218 Q356 214 364 218 M368 224 Q376 220 384 224" stroke-width="0.25"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「置匕首魚炙之腹中而進之」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">殺機藏於日常之味</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　筑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M544 220 L566 236 L698 236 L698 254 L566 254 L544 238 Z" stroke-width="0.9"/>
      <path d="M566 236 L566 254 M690 236 L690 254" stroke-width="0.5"/>
      <path d="M566 236 L696 236 M566 239 L696 239 M566 242 L696 242 M566 245 L696 245 M566 248 L696 248 M566 251 L696 251" stroke-width="0.3"/>
      <path d="M584 254 L580 284 M672 254 L676 284" stroke-width="0.5"/>
      <path d="M580 284 L572 288 M580 284 L588 288 M676 284 L668 288 M676 284 L684 288" stroke-width="0.4"/>
      <path d="M600 196 L668 186" stroke-width="0.9"/>
      <path d="M600 200 L668 190" stroke-width="0.9"/>
      <path d="M600 196 L600 200 M668 186 L668 190" stroke-width="0.7"/>
      <path d="M614 200 Q622 208 616 218" stroke-width="0.25"/>
      <path d="M640 202 L642 220 M650 204 L652 220" stroke-width="0.25"/>
    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「高漸離擊筑，荊軻和而歌」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">樂器與凶器，同一件物</text>
  </g>
</svg>
<div id="note" style="max-width:760px;margin:10px auto 0;padding:10px 12px;border-top:1px solid #D6CDBD;font-size:13px;line-height:1.8;color:#3B3630"></div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　壇上劫盟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M102 224 L190 224 L190 236 L102 236 Z" stroke-width="0.8"/>
      <path d="M84 236 L208 236 L208 250 L84 250 Z" stroke-width="0.7"/>
      <path d="M66 250 L226 250 L226 266 L66 266 Z" stroke-width="0.7"/>
      <path d="M70 266 L68 288 M222 266 L224 288" stroke-width="0.4"/>
      <path d="M112 224 L110 200 L124 200 L124 224" stroke-width="0.9"/>
      <circle cx="117" cy="192" r="7" stroke-width="0.9"/>
      <path d="M124 208 L142 202" stroke-width="0.9"/>
      <path d="M142 202 L156 198" stroke-width="0.6"/>
      <path d="M141 199 L154 195" stroke-width="0.6"/>
      <path d="M140 202 L140 207" stroke-width="0.4"/>
      <path d="M166 224 L164 202 L180 202 L180 224" stroke-width="0.9"/>
      <circle cx="172" cy="194" r="7" stroke-width="0.9"/>
      <path d="M164 190 L164 184 L180 184 L180 190" stroke-width="0.6"/>
      <path d="M158 198 L150 208" stroke-width="0.4"/>
      <path d="M86 266 L86 288 M102 266 L102 288 M198 266 L198 288 M214 266 L214 288" stroke-width="0.25"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「曹沫執匕首劫齊桓公」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一匕之信，還盡侵地</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　易水送別</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M286 276 Q302 270 318 276 Q334 282 350 276 Q366 270 382 276 Q398 282 414 276 Q430 270 446 276 Q458 280 470 276" stroke-width="0.5"/>
      <path d="M296 284 Q312 280 328 284 Q344 288 360 284 Q376 280 392 284 Q408 288 424 284" stroke-width="0.3"/>
      <path d="M298 264 L468 264" stroke-width="0.3"/>
      <path d="M310 264 L306 232 L322 232 L326 264 Z" stroke-width="0.9"/>
      <circle cx="314" cy="224" r="7" stroke-width="0.9"/>
      <path d="M307 218 L307 214 L321 214 L321 218" stroke-width="0.5"/>
      <path d="M306 264 L302 268 M326 264 L330 268" stroke-width="0.4"/>
      <path d="M346 264 L342 228 L360 228 L364 264 Z" stroke-width="0.9"/>
      <circle cx="351" cy="220" r="7" stroke-width="0.9"/>
      <path d="M344 214 L344 210 L358 210 L358 214" stroke-width="0.5"/>
      <path d="M340 264 L336 268 M364 264 L368 268" stroke-width="0.4"/>
      <path d="M386 264 L382 238 L398 238 L402 264 Z" stroke-width="0.9"/>
      <circle cx="391" cy="230" r="7" stroke-width="0.9"/>
      <path d="M384 224 L384 220 L398 220 L398 224" stroke-width="0.5"/>
      <path d="M380 264 L376 268 M402 264 L406 268" stroke-width="0.4"/>
      <path d="M398 246 L450 246 L450 254 L398 254 Z" stroke-width="0.7"/>
      <path d="M402 248 L446 248 M402 251 L446 251 M402 253 L446 253" stroke-width="0.25"/>
      <path d="M386 242 L398 244 M386 256 L398 254" stroke-width="0.4"/>
      <path d="M300 202 Q306 196 312 202 M310 190 Q316 186 322 190" stroke-width="0.3"/>
      <path d="M440 204 Q446 198 452 204 M450 192 Q456 188 462 192" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「風蕭蕭兮易水寒，壯士一去兮不復還」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">白衣冠以送之，送的是喪</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　圖窮匕見</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M504 288 L700 288" stroke-width="0.7"/>
      <path d="M520 232 L604 232 M520 266 L604 266" stroke-width="0.5"/>
      <path d="M516 238 L516 260 M510 244 L510 254" stroke-width="0.3"/>
      <path d="M530 260 Q552 236 574 258 Q590 244 602 256" stroke-width="0.35"/>
      <path d="M540 248 Q556 234 572 246" stroke-width="0.25"/>
      <path d="M604 226 L656 226 L656 270 L604 270" stroke-width="0.8"/>
      <path d="M604 226 Q610 248 604 270" stroke-width="0.5"/>
      <path d="M656 226 Q662 248 656 270" stroke-width="0.5"/>
      <path d="M640 232 L640 264 M644 230 L644 266" stroke-width="0.25"/>
      <path d="M598 234 L604 234 M598 262 L604 262" stroke-width="0.3"/>
      <circle cx="578" cy="246" r="4" stroke-width="0.6"/>
      <path d="M576 242 L576 250 M572 242 L572 250" stroke-width="0.3"/>
      <path d="M570 233 L568 259" stroke-width="0.7"/>
      <path d="M566 240 L526 246 L566 252" stroke-width="0.9"/>
      <path d="M562 246 L532 246" stroke-width="0.3"/>
      <path d="M532 266 L532 288 M596 266 L596 288" stroke-width="0.3"/>

    </g>
    <text x="619" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「圖窮而匕首見」</text>
    <text x="619" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">展到盡頭，才見刀</text>
  </g>
</svg>
<div id="note" style="max-width:760px;margin:10px auto 0;padding:10px 12px;border-top:1px solid #D6CDBD;font-size:13px;line-height:1.8;color:#3B3630"></div>
</div>
"""

JS = r"""
const svg=document.getElementById("ID"),note=document.getElementById("note");
function show(i){const d=DATA[i];note.innerHTML="<b>"+d.k+"</b><br><span style='color:#3B3630'>"+d.say+"</span>";}
svg.addEventListener("click",e=>{const g=e.target.closest?e.target.closest("g[data-i]"):null;if(g)show(+g.getAttribute("data-i"));});
show(0);
"""

def a():
    d = [
        {"k": "一　匕首", "say": "「得趙人徐夫人匕首，取之百金，使工以藥焌之，以試人，血濡縷，人無不立死者。」——史公不惜筆墨寫這把匕，正為後文那一擲不中作反襯：器極利，而人不濟。"},
        {"k": "二　魚炙", "say": "「使專諸置匕首魚炙之腹中而進之。既至王前，專諸擘魚，因以匕首刺王僚，王僚立死。」——殺機必須藏進最平常的動作裡；日後『圖窮匕見』，是同一法的第二次運用。"},
        {"k": "三　筑", "say": "「高漸離擊筑，荊軻和而歌，為變徵之聲。」又「高漸離乃以鉛置筑中……舉筑樸秦皇帝，不中。」——同一件樂器，先在市上伴歌伴哭，後在殿上藏鉛擊帝。"},
    ]
    return page("三物", "列傳二十六　刺客列傳　匕首　魚炙　筑", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：匕首·魚炙·筑")


def b():
    d = [
        {"k": "一　壇上劫盟", "say": "「曹沫執匕首劫齊桓公，桓公左右莫敢動……既已言，曹沫投其匕首，下壇，北面就群臣之位，顏色不變，辭令如故。」——不居功、不作態、不待賞，這是全篇第一個『有度』。"},
        {"k": "二　易水送別", "say": "「太子及賓客知其事者，皆白衣冠以送之……高漸離擊筑，荊軻和而歌……『風蕭蕭兮易水寒，壯士一去兮不復還！』」——人未死，而送者已服喪。"},
        {"k": "三　圖窮匕見", "say": "「軻既取圖奏之，秦王發圖，圖窮而匕首見。因左手把秦王之袖，而右手持匕首揕之。未至身，秦王驚，自引而起，袖絕。」——一卷地圖展到最後，露出的是刀。"},
    ]
    return page("三事", "列傳二十六　刺客列傳　壇上劫盟　易水送別　圖窮匕見", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：壇上劫盟·易水送別·圖窮匕見")


FIGS = {
    "sh086-a-sanwu": a,
    "sh086-b-sanshi": b,
}
