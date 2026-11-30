# -*- coding: utf-8 -*-
"""SH063《老子韩非列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　藏室</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M74 288 L74 226 L206 226 L206 288" stroke-width="1"/>
      <path d="M68 226 L212 226" stroke-width="1.1"/>
      <path d="M86 226 L86 288 M110 226 L110 288 M134 226 L134 288 M158 226 L158 288 M182 226 L182 288" stroke-width="0.3"/>
      <path d="M92 276 L92 240 M104 276 L104 240 M116 276 L116 240" stroke-width="0.7"/>
      <path d="M96 254 L112 254 M96 264 L112 264" stroke-width="0.4"/>
      <path d="M126 276 L126 240 M138 276 L138 240 M150 276 L150 240" stroke-width="0.7"/>
      <path d="M130 252 L146 252 M130 262 L146 262" stroke-width="0.4"/>
      <path d="M170 268 L192 268 L190 250 L172 250 Z" stroke-width="0.6"/>
    </g>
    <text x="140" y="216" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">守藏室之史　柱下史</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">姓李氏，名耳，字耼，周守藏室之史也</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">其學以自隱無名為務</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　關</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M296 288 L296 248 L384 248 L384 288" stroke-width="1"/>
      <path d="M296 260 L384 260 M296 274 L384 274" stroke-width="0.3"/>
      <path d="M310 248 L310 288 M332 248 L332 288 M354 248 L354 288 M376 248 L376 288" stroke-width="0.3"/>
      <path d="M314 288 L314 232 M362 288 L362 232" stroke-width="1.1"/>
      <path d="M306 232 L370 232 L370 222 L306 222 Z" stroke-width="1"/>
      <path d="M320 232 L320 288 M334 232 L334 288 M348 232 L348 288" stroke-width="0.3"/>
      <path d="M400 288 L400 258" stroke-width="0.9"/>
      <circle cx="400" cy="252" r="5"/>
      <path d="M400 258 L392 270 M400 258 L408 270" stroke-width="0.6"/>
      <path d="M396 266 L396 288 M404 266 L404 288" stroke-width="0.5"/>
    </g>
    <text x="338" y="210" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">關門</text>
    <text x="400" y="240" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">尹喜</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">至關，關令尹喜曰「子將隱矣，彊為我著書」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">於是老子乃著書上下篇，言道德之意五千餘言而去</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　漆園</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M576 288 L576 236 L578 216" stroke-width="1.2"/>
      <path d="M578 232 L560 216 M578 222 L600 202 M578 244 L558 238 M578 250 L598 234" stroke-width="0.7"/>
      <path d="M562 292 L562 226 L564 208" stroke-width="0.5"/>
      <path d="M564 222 L550 212 M564 214 L580 200" stroke-width="0.4"/>
      <path d="M634 288 L634 244 L636 228" stroke-width="1"/>
      <path d="M636 240 L622 228 M636 232 L652 216" stroke-width="0.6"/>
      <path d="M688 288 L688 258 L690 246" stroke-width="0.7"/>
      <path d="M690 256 L680 248 M690 250 L700 240" stroke-width="0.5"/>
      <path d="M540 288 L712 288" stroke-width="0.4" stroke-dasharray="6 6"/>
      <path d="M600 288 L600 276 L640 276 L640 288" stroke-width="0.7"/>
    </g>
    <text x="620" y="196" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">漆　園</text>
    <text x="620" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" text-anchor="middle" stroke="none">周嘗為蒙漆園吏</text>
    <text x="620" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">其學無所不闚，然其要本歸於老子之言</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　犧牛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M84 262 Q80 250 90 248 L134 248 Q150 252 152 264 L152 276 Q152 284 144 284 L92 284 Q84 280 84 270 Z" stroke-width="1.1"/>
      <path d="M84 268 L68 258 L64 266" stroke-width="0.9"/>
      <path d="M68 258 L60 248 M72 260 L68 250" stroke-width="0.5"/>
      <path d="M92 284 L92 288 M104 284 L104 288 M134 284 L134 288 M146 284 L146 288" stroke-width="0.5"/>
      <path d="M152 252 L164 248" stroke-width="0.4"/>
      <path d="M88 254 Q110 244 138 252" stroke-width="0.5" stroke-dasharray="4 4"/>
      <path d="M96 262 L100 254 M108 262 L112 254 M120 262 L124 254 M132 262 L136 254" stroke-width="0.4"/>
      <path d="M170 268 L214 268 L212 250 L172 250 Z" stroke-width="0.7"/>
      <path d="M180 250 L180 240 M204 250 L204 242" stroke-width="0.4"/>
    </g>
    <text x="112" y="238" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">衣以文繡</text>
    <text x="192" y="244" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">太廟</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">犧牛：衣以文繡，以入太廟</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">當是之時，雖欲為孤豚，豈可得乎</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　餘桃</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M326 246 Q326 274 352 278 Q380 274 380 246 Z" stroke-width="1.1"/>
      <path d="M326 246 L380 246" stroke-width="0.8"/>
      <path d="M344 246 Q352 236 360 246" stroke-width="0.6"/>
      <path d="M352 236 L356 226 M354 238 L364 230" stroke-width="0.4"/>
      <path d="M340 258 Q352 264 364 258" stroke-width="0.4"/>
      <path d="M394 262 L440 262 L438 246 L396 246 Z" stroke-width="0.9"/>
      <path d="M404 246 L404 236 M430 246 L430 238" stroke-width="0.4"/>
      <path d="M396 254 L438 254" stroke-width="0.3"/>
      <circle cx="352" cy="252" r="3"/>
      <path d="M352 246 L352 236" stroke-width="0.4"/>
    </g>
    <text x="352" y="224" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">桃</text>
    <text x="416" y="236" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">案</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">彌子瑕食桃而甘，不盡而奉君</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「爱我哉，忘其口味以啖寡人」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　壞牆</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M560 288 L560 224 L700 224 L700 288" stroke-width="0.9"/>
      <path d="M560 236 L700 236 M560 250 L700 250 M560 264 L700 264 M560 278 L700 278" stroke-width="0.3"/>
      <path d="M576 224 L576 288 M600 224 L600 288 M624 224 L624 288 M648 224 L648 288 M672 224 L672 288" stroke-width="0.3"/>
      <path d="M624 224 L648 224 L648 262 L624 262 Z" stroke-width="1"/>
      <path d="M626 226 L646 260 M646 226 L626 260" stroke-width="0.4"/>
      <path d="M636 214 L640 200 M630 216 L626 204 M642 216 L648 202" stroke-width="0.4"/>
      <path d="M556 288 L704 288" stroke-width="0.5" stroke-dasharray="5 5"/>
      <path d="M676 288 L676 274 L692 274" stroke-width="0.5"/>
    </g>
    <text x="636" y="192" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">天雨，牆壞</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">其子曰「不築且有盜」，其鄰人之父亦云</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「非知之難也，處知則難也」</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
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
        {"k": "一　藏室", "say": "老子者，楚苦县厉乡曲仁里人也，姓李氏，名耳，字耼，周守藏室之史也。老子修道德，其学以自隐无名为务。居周久之，见周之衰，乃遂去。"},
        {"k": "二　关", "say": "至关，关令尹喜曰：「子将隐矣，强为我著书。」于是老子乃著书上下篇，言道德之意五千余言而去，莫知其所终。"},
        {"k": "三　漆园", "say": "庄子者，蒙人也，名周。周尝为蒙漆园吏，与梁惠王、齐宣王同时。其学无所不窥，然其要本归于老子之言。"},
    ]
    return page("三物", "列传三　老子韩非列传　藏室　關　漆園", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：守藏室·关·漆园")


def b():
    d = [
        {"k": "一　牺牛", "say": "楚威王闻庄周贤，使使厚币迎之，许以为相。庄周笑谓楚使者曰：「千金，重利；卿相，尊位也。子独不见郊祭之牺牛乎？养食之数岁，衣以文绣，以入太庙。当是之时，虽欲为孤豚，岂可得乎？子亟去，无污我。」"},
        {"k": "二　余桃", "say": "昔者弥子瑕见爱于卫君。弥子食桃而甘，不尽而奉君。君曰：「爱我哉，忘其口味以啖寡人。」及弥子色衰而爱弛，得罪于君。君曰：「是固尝矫驾吾车，又尝啖我以余桃。」故弥子之行未变于初也，而前之所以见贤而后获罪者，爱憎之变也。"},
        {"k": "三　坏墙", "say": "宋有富人，天雨墙坏。其子曰「不筑且有盗」，其邻人之父亦云。暮而果大亡其财，其家甚知其子而疑邻人之父。故曰：非知之难也，处知则难也。"},
    ]
    return page("三喻", "列传三　老子韩非列传　犧牛　餘桃　壞牆", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：牺牛·余桃·坏墙")


FIGS = {
    "sh063-a-sanwu": a,
    "sh063-b-sanyu": b,
}
