# -*- coding: utf-8 -*-
"""SH076《平原君虞卿列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　錐與囊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M120 288 C108 272 106 250 116 242 C124 236 128 230 130 220" stroke-width="1.1"/>
      <path d="M154 220 C156 230 160 236 168 242 C178 250 176 272 164 288" stroke-width="1.1"/>
      <path d="M120 288 Q125 292 131 289 Q139 293 147 289 Q156 293 164 288" stroke-width="0.9"/>
      <path d="M130 220 L130 214 M154 220 L154 214" stroke-width="0.8"/>
      <path d="M126 214 Q142 208 158 214" stroke-width="1.1"/>
      <path d="M126 214 L114 208 M158 214 L170 210" stroke-width="0.7"/>
      <path d="M114 208 Q112 203 116 202 Q119 205 116 209" stroke-width="0.5"/>
      <path d="M131 228 L125 252 L129 274" stroke-width="0.4"/>
      <path d="M153 228 L160 254 L156 276" stroke-width="0.4"/>
      <path d="M136 222 L142 194 L148 222" stroke-width="1.2"/>
      <path d="M142 220 L142 189" stroke-width="0.5"/>
      <path d="M142 194 L142 190" stroke-width="1"/>
      <path d="M139 212 L146 212" stroke-width="0.4"/>
    </g>
    <text x="196" y="246" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">囊</text>
    <text x="176" y="186" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">錐</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「譬若錐之處囊中，其末立見」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不是没有尖，是不曾装进袋</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　歃血之槃</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M306 236 Q380 226 454 236" stroke-width="1.2"/>
      <path d="M310 238 Q314 262 380 268 Q446 262 450 238" stroke-width="1.1"/>
      <path d="M306 236 L298 230 M454 236 L462 230" stroke-width="0.9"/>
      <path d="M352 268 L350 284 M408 268 L410 284" stroke-width="1"/>
      <path d="M340 284 L420 284" stroke-width="1.1"/>
      <path d="M322 240 L330 240 M336 242 L344 242 M354 243 L362 243 M372 243 L380 243 M390 243 L398 243 M408 242 L416 242 M424 241 L432 241" stroke-width="0.45"/>
      <path d="M320 248 Q380 262 440 248" stroke-width="0.35"/>
      <path d="M466 286 L450 246" stroke-width="1"/>
      <path d="M440 246 Q444 232 456 234 Q464 242 456 250 Q448 252 440 246 Z" stroke-width="0.9"/>
    </g>
    <text x="380" y="222" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">槃</text>
    <text x="462" y="224" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">匕</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「取雞狗馬之血來，奉銅槃而跪進之」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一个舍人，排定王、君、遂</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　白璧一雙</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <circle cx="586" cy="244" r="30" stroke-width="1.3"/>
      <circle cx="586" cy="244" r="26" stroke-width="0.4"/>
      <circle cx="586" cy="244" r="9" stroke-width="1"/>
      <path d="M586 268 L586 275 M562 252 L556 255 M610 252 L616 255 M566 222 L561 217 M606 222 L611 217" stroke-width="0.45"/>
      <circle cx="654" cy="252" r="26" stroke-width="1.2"/>
      <circle cx="654" cy="252" r="22" stroke-width="0.4"/>
      <circle cx="654" cy="252" r="8" stroke-width="0.9"/>
      <path d="M654 272 L654 278 M633 259 L628 262 M675 259 L680 262 M636 235 L632 231 M672 235 L676 231" stroke-width="0.45"/>
      <path d="M594 240 Q620 226 636 248" stroke-width="0.8"/>
      <path d="M594 249 Q620 234 636 255" stroke-width="0.5"/>
    </g>
    <text x="586" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">璧</text>
    <text x="674" y="212" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">璧</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「一見，賜黃金百鎰，白璧一雙」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">两次见面，一次赐金，一次拜卿</text>
  </g>
</svg>
</div>
<div style="max-width:820px;margin:0 auto">
<div id="note" style="padding:10px 12px;border-top:1px solid #B9B1A3;border-bottom:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　樓頭一笑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M146 288 L146 186 M232 288 L232 186" stroke-width="1.3"/>
      <path d="M140 186 L238 186" stroke-width="1.2"/>
      <path d="M140 186 L148 176 L230 176 L238 186" stroke-width="0.9"/>
      <path d="M146 288 L146 266 L232 266 L232 288" stroke-width="0.5"/>
      <path d="M156 186 L156 240 L180 240 L180 186" stroke-width="0.9"/>
      <circle cx="166" cy="202" r="5" stroke-width="0.8"/>
      <path d="M160 198 Q164 192 166 196 Q168 192 172 198" stroke-width="0.4"/>
      <path d="M160 213 Q166 207 172 213" stroke-width="0.7"/>
      <path d="M166 208 L166 214" stroke-width="0.5"/>
      <path d="M174 210 Q182 204 180 214" stroke-width="0.5"/>
      <path d="M196 186 L196 240 L218 240 L218 186" stroke-width="0.9"/>
      <path d="M200 240 L200 192 M206 240 L206 192 M212 240 L212 192" stroke-width="0.25"/>
      <path d="M52 288 L52 262 M88 288 L88 262" stroke-width="1"/>
      <path d="M46 262 L94 262" stroke-width="1.2"/>
      <path d="M52 262 L52 238 M86 262 L86 238" stroke-width="0.8"/>
      <path d="M48 238 L90 238" stroke-width="1.1"/>
      <circle cx="69" cy="240" r="5" stroke-width="0.8"/>
      <path d="M69 245 L69 256" stroke-width="0.6"/>
      <path d="M65 256 L73 256 L72 264 L66 264 Z" stroke-width="0.7"/>
      <circle cx="110" cy="222" r="6" stroke-width="0.9"/>
      <path d="M103 220 Q107 214 110 218 Q113 214 117 220" stroke-width="0.4"/>
      <path d="M110 228 L108 256" stroke-width="1"/>
      <path d="M108 256 L100 288 M108 256 L118 276 L124 288" stroke-width="0.9"/>
      <path d="M110 236 L120 246 M110 246 L120 254" stroke-width="0.8"/>
      <path d="M115 256 Q120 249 126 256 Q126 266 120 268 Q114 266 115 256 Z" stroke-width="0.7"/>
      <path d="M120 249 L120 245" stroke-width="0.6"/>
      <path d="M110 240 L96 288" stroke-width="0.7"/>
    </g>
    <text x="186" y="170" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">樓</text>
    <text x="70" y="232" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">井</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「美人居樓上，臨見，大笑之」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一声笑，值一颗头</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　邯鄲之炊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M330 240 Q368 234 406 240" stroke-width="1.2"/>
      <path d="M332 242 C334 252 348 258 368 258 C388 258 402 252 404 242" stroke-width="1.1"/>
      <path d="M344 258 Q368 262 392 258" stroke-width="0.45"/>
      <path d="M326 240 Q318 230 326 222" stroke-width="0.8"/>
      <path d="M410 240 Q418 230 410 222" stroke-width="0.8"/>
      <path d="M350 234 C350 226 358 224 362 228 C366 224 374 226 374 234" stroke-width="0.9"/>
      <ellipse cx="348" cy="234" rx="4.5" ry="5.5" stroke-width="0.9"/>
      <ellipse cx="376" cy="234" rx="4.5" ry="5.5" stroke-width="0.9"/>
      <path d="M353 231 L371 231" stroke-width="0.55"/>
      <path d="M328 256 L410 256" stroke-width="1.2"/>
      <path d="M336 256 L336 288 M402 256 L402 288" stroke-width="0.9"/>
      <path d="M352 288 L352 270 Q368 260 384 270 L384 288" stroke-width="0.7"/>
      <path d="M356 288 Q351 280 355 268 Q357 275 359 269 Q361 279 359 288 Z" stroke-width="0.75"/>
      <path d="M366 288 Q362 281 365 267 Q367 274 369 268 Q371 280 369 288 Z" stroke-width="0.7"/>
      <path d="M376 288 Q371 281 375 268 Q377 275 379 269 Q381 279 379 288 Z" stroke-width="0.75"/>
      <path d="M432 288 L432 262 L462 262 L462 288" stroke-width="0.9"/>
      <path d="M428 262 L466 262" stroke-width="1"/>
      <path d="M436 262 L436 268 M444 262 L444 268" stroke-width="0.35"/>
    </g>
    <text x="368" y="218" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">釜</text>
    <text x="447" y="256" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">甑</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「邯鄲之民，炊骨易子而食」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">城里烧骨头，楼上还有粱肉</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　萬戶之印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M536 288 L536 198 L600 198 L600 288" stroke-width="0.9"/>
      <path d="M540 288 L540 204 L564 210 L564 288" stroke-width="0.9"/>
      <path d="M596 288 L596 204 L576 210 L576 288" stroke-width="0.9"/>
      <path d="M550 288 L550 216 M560 288 L560 218" stroke-width="0.3"/>
      <path d="M580 288 L580 218 M590 288 L590 216" stroke-width="0.3"/>
      <circle cx="568" cy="248" r="2.6" stroke-width="0.6"/>
      <path d="M612 264 L696 264" stroke-width="1.2"/>
      <path d="M622 264 L622 288 M686 264 L686 288" stroke-width="0.9"/>
      <path d="M636 226 L676 226 L676 252 L636 252 Z" stroke-width="1.1"/>
      <path d="M640 232 L672 232" stroke-width="0.3"/>
      <path d="M646 226 L646 212 L666 212 L666 226" stroke-width="1"/>
      <path d="M646 212 L666 212" stroke-width="0.7"/>
    </g>
    <text x="568" y="190" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">門</text>
    <text x="657" y="204" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">印</text>
    <text x="656" y="246" font-size="11" fill="#8C2E23" text-anchor="middle" stroke="none">印</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「不重萬戶侯卿相之印，卒去趙」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">印留在案上，人已出城</text>
  </g>
</svg>
</div>
<div style="max-width:820px;margin:0 auto">
<div id="note" style="padding:10px 12px;border-top:1px solid #B9B1A3;border-bottom:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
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
        {"k": "一　锥与囊", "say": "「夫贤士之处世也，譬若锥之处囊中，其末立见。今先生处胜之门下三年于此矣，左右未有所称诵，胜未有所闻，是先生无所有也。」——「臣乃今日请处囊中耳。使遂蚤得处囊中，乃颖脱而出。」"},
        {"k": "二　歃血之槃", "say": "「毛遂谓楚王之左右曰：『取鸡狗马之血来。』毛遂奉铜槃而跪进之楚王曰：『王当歃血而定从，次者吾君，次者遂。』遂定从于殿上。」"},
        {"k": "三　白璧一双", "say": "「虞卿者，游说之士也。躡蹻檐簦说赵孝成王。一见，赐黄金百镒，白璧一双；再见，为赵上卿，故号为虞卿。」"},
    ]
    return page("三物", "列傳十六　平原君虞卿列傳　錐與囊　歃血之槃　白璧一雙", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：錐與囊·歃血之槃·白璧一雙")


def b():
    d = [
        {"k": "一　楼头一笑", "say": "「平原君家楼临民家。民家有躄者，槃散行汲。平原君美人居楼上，临见，大笑之。」明日，躄者请曰：「臣愿得笑臣者头。」"},
        {"k": "二　邯郸之炊", "say": "「邯郸之民，炊骨易子而食，可谓急矣，而君之后宫以百数，婢妾被绮縠，余粱肉，而民褐衣不完，糟糠不厌。」"},
        {"k": "三　万户之印", "say": "「虞卿既以魏齐之故，不重万户侯卿相之印，与魏齐闲行，卒去赵，困于梁。魏齐已死，不得意，乃著书……世传之曰虞氏春秋。」"},
    ]
    return page("三事", "列傳十六　平原君虞卿列傳　樓頭一笑　邯鄲之炊　萬戶之印", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：樓頭一笑·邯鄲之炊·萬戶之印")


FIGS = {
    "sh076-a-sanwu": a,
    "sh076-b-sanshi": b,
}
