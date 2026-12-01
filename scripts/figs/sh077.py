# -*- coding: utf-8 -*-
"""SH077《魏公子列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　虎符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M54 246 L50 232 L64 226 Q74 224 76 234 L76 246" stroke-width="1.1"/>
      <path d="M60 224 L57 214 L69 221" stroke-width="0.8"/>
      <circle cx="66" cy="234" r="1.4" stroke-width="0.5"/>
      <path d="M60 229 L72 229 M60 233 L72 233 M60 237 L72 237 M66 227 L66 239" stroke-width="0.35"/>
      <path d="M76 246 Q104 238 134 240 L134 266 Q104 270 78 262" stroke-width="1.2"/>
      <path d="M78 262 L74 280 L82 280 L84 264" stroke-width="0.9"/>
      <path d="M126 266 L124 278 L132 278 L132 266" stroke-width="0.9"/>
      <path d="M86 250 L94 250 M104 248 L112 248 M116 250 L124 250" stroke-width="0.35"/>
      <path d="M134 240 L141 246 L134 252 L141 258 L134 264" stroke-width="1.1"/>
      <path d="M141 240 Q160 238 170 244 L170 266 Q154 270 141 264" stroke-width="1.2"/>
      <path d="M158 266 L156 276 L164 276 L164 266" stroke-width="0.9"/>
      <path d="M148 250 L156 250 M160 252 L168 252" stroke-width="0.35"/>
      <path d="M170 244 Q186 240 192 228 Q194 222 198 226 Q198 234 190 242 Q182 248 172 250" stroke-width="1"/>
    </g>
    <text x="196" y="212" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">卷尾</text>
    <text x="132" y="204" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">齒縫</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「得虎符奪晉鄙軍」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一符，换十万人</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　四十斤鐵椎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M336 234 L388 234 L388 278 L336 278 Z" stroke-width="1.2"/>
      <path d="M336 234 Q362 224 388 234" stroke-width="0.9"/>
      <path d="M342 236 Q362 229 382 236" stroke-width="0.4"/>
      <path d="M336 244 L388 244 M336 268 L388 268" stroke-width="0.4"/>
      <path d="M352 244 L352 268 M372 244 L372 268" stroke-width="0.3"/>
      <path d="M388 250 L432 250 L432 262 L388 262" stroke-width="1.1"/>
      <path d="M394 250 L394 262 M402 250 L402 262 M410 250 L410 262 M418 250 L418 262" stroke-width="0.35"/>
    </g>
    <text x="360" y="216" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">椎　四十斤</text>
    <text x="410" y="244" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">柄</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「朱亥袖四十斤鐵椎，椎殺晉鄙」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">礼与杀，只隔一层袖</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　六博之局</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M566 176 L680 176 L680 288 L566 288 Z" stroke-width="1.2"/>
      <path d="M576 186 L670 186 L670 278 L576 278 Z" stroke-width="0.7"/>
      <path d="M576 186 L594 186 L594 204 M670 186 L652 186 L652 204" stroke-width="0.45"/>
      <path d="M576 278 L594 278 L594 260 M670 278 L652 278 L652 260" stroke-width="0.45"/>
      <path d="M612 216 L640 216 L640 246 L612 246 Z" stroke-width="0.6"/>
      <path d="M623 186 L623 204 M614 186 L632 186" stroke-width="0.5"/>
      <path d="M623 278 L623 260 M614 278 L632 278" stroke-width="0.5"/>
      <path d="M576 231 L594 231 M576 222 L576 240" stroke-width="0.5"/>
      <path d="M670 231 L652 231 M670 222 L670 240" stroke-width="0.5"/>
      <path d="M596 206 L610 206 M642 206 L656 206" stroke-width="0.35"/>
      <circle cx="594" cy="204" r="5.5" stroke-width="0.9"/>
      <circle cx="594" cy="204" r="1.7" stroke-width="0.4"/>
      <circle cx="662" cy="264" r="5.5" stroke-width="0.9"/>
      <circle cx="662" cy="264" r="1.7" stroke-width="0.4"/>
      <circle cx="656" cy="200" r="5.5" stroke-width="0.9"/>
      <circle cx="596" cy="262" r="5.5" stroke-width="0.9"/>
      
      
      
      
    </g>
    <text x="623" y="166" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">博局</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「公子與魏王博，而北境傳舉烽」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一局棋，试出君臣的距离</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　夷門執轡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M40 288 L40 210 L100 210 L100 288" stroke-width="1.1"/>
      <path d="M36 210 L104 210" stroke-width="1.3"/>
      <path d="M44 288 L44 220 L66 226 L66 288" stroke-width="0.8"/>
      <path d="M96 288 L96 220 L74 226 L74 288" stroke-width="0.8"/>
      <path d="M48 284 L48 234 M92 284 L92 234" stroke-width="0.3"/>
      <circle cx="116" cy="222" r="5.5" stroke-width="0.9"/>
      <path d="M110 217 Q116 211 122 217" stroke-width="0.45"/>
      <path d="M108 234 Q116 228 124 234 L128 286 L104 286 Z" stroke-width="0.9"/>
      <path d="M116 236 L116 284" stroke-width="0.3"/>
      <path d="M124 240 L134 246" stroke-width="0.8"/>
      <path d="M98 286 L98 224" stroke-width="0.9"/>
      <path d="M104 242 L98 238" stroke-width="0.6"/>
      <circle cx="186" cy="264" r="16" stroke-width="1.2"/>
      <circle cx="186" cy="264" r="2.4" stroke-width="0.5"/>
      <path d="M164 234 L208 234 L205 254 L167 254 Z" stroke-width="1"/>
      <path d="M164 234 L164 254 M208 234 L208 254" stroke-width="0.8"/>
      <path d="M186 234 L186 206" stroke-width="0.9"/>
      <path d="M168 208 Q186 196 204 208" stroke-width="1"/>
      <path d="M168 208 L166 214 M204 208 L206 214" stroke-width="0.4"/>
      <path d="M170 208 L202 208" stroke-width="0.3"/>
      <path d="M168 260 L206 260" stroke-width="0.5"/>
      <path d="M142 256 Q132 250 134 246" stroke-width="0.45"/>
    </g>
    <text x="70" y="202" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">夷門</text>
    <text x="212" y="248" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">車</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「虛左，自迎夷門侯生，執轡愈恭」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一个公子，把最尊的左边空着</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　北鄉自剄</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M306 264 L374 264 M306 280 L374 280" stroke-width="1.1"/>
      <path d="M306 264 L290 272 L306 280" stroke-width="0.9"/>
      <path d="M292 272 L372 272" stroke-width="0.3"/>
      <path d="M374 256 L374 288" stroke-width="1.6"/>
      <path d="M376 266 L406 266 M376 278 L406 278" stroke-width="0.9"/>
      <path d="M380 266 L382 278 M386 266 L388 278 M392 266 L394 278 M398 266 L400 278" stroke-width="0.35"/>
      <circle cx="411" cy="272" r="5.5" stroke-width="0.9"/>
      <circle cx="411" cy="272" r="2.2" stroke-width="0.35"/>
      <path d="M316 250 L316 238 L330 230 L354 234 L352 250 Z" stroke-width="0.9"/>
      <path d="M316 238 L330 230" stroke-width="0.4"/>
      <path d="M322 244 L346 248" stroke-width="0.4"/>
      <path d="M330 230 L332 244" stroke-width="0.3"/>
      <path d="M354 236 Q366 240 370 250" stroke-width="0.45"/>
    </g>
    <text x="430" y="228" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">北</text>
    <text x="334" y="220" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">冠</text>
    <text x="332" y="262" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">劍</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「北鄉自剄，以送公子」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">算着你的行程，割自己的颈</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　醇酒長夜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M524 182 L604 182" stroke-width="1.2"/>
      <path d="M528 182 L528 236 Q538 244 548 236" stroke-width="0.9"/>
      <path d="M534 182 L534 222 M540 182 L540 218 M546 182 L546 220" stroke-width="0.3"/>
      <path d="M600 182 L600 226 Q592 232 584 226" stroke-width="0.8"/>
      <path d="M590 182 L590 212" stroke-width="0.3"/>
      <path d="M612 272 L674 272" stroke-width="1.3"/>
      <path d="M620 272 L618 288 M666 272 L668 288" stroke-width="0.9"/>
      <path d="M620 224 L620 258 Q620 268 638 268 Q656 268 656 258 L656 224" stroke-width="1.2"/>
      <path d="M614 224 L662 224" stroke-width="1.3"/>
      <path d="M620 234 L656 234" stroke-width="0.4"/>
      <path d="M656 236 Q666 248 656 260" stroke-width="0.8"/>
      <path d="M664 236 L664 260" stroke-width="0.5"/>
      <path d="M688 288 L688 264 M692 288 L692 264" stroke-width="1"/>
      <path d="M680 264 L700 264" stroke-width="1.1"/>
      <path d="M690 264 L690 238" stroke-width="1.1"/>
      <path d="M690 238 Q685 228 689 218 Q693 228 692 238 Z" stroke-width="0.9"/>
    </g>
    <text x="556" y="176" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">垂帷</text>
    <text x="636" y="216" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">酒卮</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「長夜飲，醇酒，四歲竟病酒而卒」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">用四年，把自己喝死</text>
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
        {"k": "一　虎符", "say": "「嬴闻晋鄙之兵符常在王卧内，而如姬最幸，出入王卧内，力能窃之。」「公子诚一开口请如姬，如姬必许诺，则得虎符夺晋鄙军。」"},
        {"k": "二　四十斤铁椎", "say": "「朱亥袖四十斤铁椎，椎杀晋鄙，公子遂将晋鄙军。」「晋鄙嚄唶宿将，往恐不听，必当杀之，是以泣耳。」"},
        {"k": "三　六博之局", "say": "「公子与魏王博，而北境传举烽……公子止王曰：『赵王田猎耳，非为寇也。』复博如故。」「是后魏王畏公子之贤能，不敢任公子以国政。」"},
    ]
    return page("三物", "列傳十七　魏公子列傳　虎符　四十斤鐵椎　六博之局", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：虎符·四十斤鐵椎·六博之局")


def b():
    d = [
        {"k": "一　夷门执辔", "say": "「公子于是乃置酒大会宾客。坐定，公子从车骑，虚左，自迎夷门侯生。侯生摄敝衣冠，直上载公子上坐，不让……公子执辔愈恭。」"},
        {"k": "二　北乡自刭", "say": "「请数公子行日，以至晋鄙军之日，北乡自刭，以送公子。」「公子与侯生决，至军，侯生果北乡自刭。」"},
        {"k": "三　醇酒长夜", "say": "「公子自知再以毁废，乃谢病不朝，与宾客为长夜饮，饮醇酒，多近妇女。日夜为乐饮者四岁，竟病酒而卒。」"},
    ]
    return page("三事", "列傳十七　魏公子列傳　夷門執轡　北鄉自剄　醇酒長夜", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：夷門執轡·北鄉自剄·醇酒長夜")


FIGS = {
    "sh077-a-sanwu": a,
    "sh077-b-sanshi": b,
}
