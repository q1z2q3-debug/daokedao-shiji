# -*- coding: utf-8 -*-
"""SH116《西南夷列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　枸醬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M104 210 L104 240 Q104 268 142 268 Q180 268 180 240 L180 210" stroke-width="0.32"/>
      <path d="M100 210 L184 210" stroke-width="0.26"/>
      <path d="M108 200 L108 210 M176 200 L176 210" stroke-width="0.2"/>
      <path d="M108 200 Q142 190 176 200" stroke-width="0.24"/>
      <path d="M112 216 L112 252 M124 216 L124 258 M136 216 L136 260 M148 216 L148 260 M160 216 L160 258 M172 216 L172 252" stroke-width="0.1"/>
      <path d="M132 178 L132 196" stroke-width="0.16"/>
      <path d="M124 178 L140 178" stroke-width="0.12"/>
      <path d="M188 218 L206 250" stroke-width="0.2"/>
      <ellipse cx="208" cy="254" rx="6" ry="4" stroke-width="0.14"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「南越食蒙蜀枸醬」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一瓶醬指向一條江</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　邛竹杖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M306 276 L360 176" stroke-width="0.28"/>
      <path d="M318 254 L332 256 M330 234 L342 236 M342 214 L354 216 M354 194 L364 196" stroke-width="0.16"/>
      <path d="M360 176 L368 170" stroke-width="0.14"/>
      <path d="M394 278 L446 178" stroke-width="0.26"/>
      <path d="M404 258 L416 260 M414 236 L426 238 M424 214 L436 216 M434 192 L446 194" stroke-width="0.14"/>
      <path d="M444 176 L452 170" stroke-width="0.12"/>
      <path d="M340 284 L344 268 M392 284 L396 268" stroke-width="0.1"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「見蜀布、邛竹、杖」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">漢家閉關，蜀貨已到中亞</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　五尺道</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M534 284 L534 190 L546 182 L558 190 L558 284" stroke-width="0.3"/>
      <path d="M690 284 L690 178 L702 170 L714 178 L714 284" stroke-width="0.3"/>
      <path d="M558 236 L690 226" stroke-width="0.26"/>
      <path d="M566 246 L568 240 M582 245 L584 239 M598 244 L600 238 M614 243 L616 237 M630 242 L632 236 M646 241 L648 235 M662 240 L664 234" stroke-width="0.14"/>
      <path d="M558 224 L576 222 M622 218 L640 216 M666 214 L686 212" stroke-width="0.1"/>
      <path d="M556 250 L566 246 M682 232 L690 228" stroke-width="0.12"/>
      <path d="M600 200 L600 226 M604 198 L604 226" stroke-width="0.12"/>
      <path d="M584 254 L588 262 M660 246 L656 254" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「常頞略通五尺道」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">窄得只容一車</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　莊蹻變服</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <ellipse cx="150" cy="180" rx="5.5" ry="5.5" stroke-width="0.32"/>
      <ellipse cx="150" cy="170" rx="3.2" ry="3.2" stroke-width="0.24"/>
      <path d="M150 176 L150 180" stroke-width="0.1"/>
      <path d="M150 186 L152 240" stroke-width="0.3"/>
      <path d="M152 240 L142 284 M152 240 L162 284" stroke-width="0.26"/>
      <path d="M151 200 L130 218 M151 200 L172 216" stroke-width="0.2"/>
      <path d="M96 262 L128 254 L128 266 L96 274 Z" stroke-width="0.24"/>
      <path d="M126 258 L136 256 L136 266 L126 266" stroke-width="0.16"/>
      <path d="M104 274 L102 284 M112 273 L110 283" stroke-width="0.1"/>
      <path d="M186 236 L200 250" stroke-width="0.14"/>
      <path d="M84 268 L96 264 M74 272 L86 268" stroke-width="0.1"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「變服，從其俗，以長之」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">楚冠置地，椎髻為王</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　漢孰與我大</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M296 196 L296 268" stroke-width="0.3"/>
      <path d="M284 204 Q296 192 308 204" stroke-width="0.2"/>
      <path d="M286 210 Q296 200 306 210" stroke-width="0.16"/>
      <path d="M300 212 L298 232 M306 212 L306 234" stroke-width="0.1"/>
      <ellipse cx="404" cy="196" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M404 202 L404 244" stroke-width="0.28"/>
      <path d="M396 244 L412 244" stroke-width="0.2"/>
      <path d="M400 244 L392 274 M408 244 L416 274" stroke-width="0.24"/>
      <path d="M404 216 L376 230" stroke-width="0.22"/>
      <path d="M404 216 L424 232" stroke-width="0.16"/>
      <path d="M348 250 L372 250 L372 268 L348 268 Z" stroke-width="0.2"/>
      <path d="M352 256 L368 256" stroke-width="0.1"/>
      <path d="M348 244 L354 238 M372 244 L366 238" stroke-width="0.1"/>
      <path d="M322 278 L338 278" stroke-width="0.1"/>
      <path d="M436 270 L456 270" stroke-width="0.1"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「滇王……曰：漢孰與我大」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以道不通，自以為一州主</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　賜滇王印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M566 214 L670 214 L670 268 L566 268 Z" stroke-width="0.34"/>
      <path d="M566 228 L670 228" stroke-width="0.12"/>
      <path d="M584 184 L652 184 L652 214 L584 214 Z" stroke-width="0.26"/>
      <path d="M584 192 L652 192" stroke-width="0.1"/>
      <path d="M596 184 Q618 166 640 184" stroke-width="0.24"/>
      <path d="M580 238 L604 238 M612 238 L636 238 M644 238 L660 238" stroke-width="0.12"/>
      <path d="M580 252 L604 252 M612 252 L636 252 M644 252 L660 252" stroke-width="0.12"/>
      <path d="M670 224 Q690 232 694 254 Q696 268 682 274" stroke-width="0.28"/>
      <path d="M682 274 L676 282" stroke-width="0.14"/>
      <path d="M566 276 L560 282 M670 276 L676 282" stroke-width="0.1"/>
      <path d="M552 250 L566 246" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「賜滇王王印，復長其民」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">百數君長，獨夜郎滇受印</text>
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
        {"k": "一　枸醬", "say": "「南越食蒙蜀枸醬，蒙問所從來，曰『道西北牂柯，牂柯江廣數里，出番禺城下』。」——枸酱是蜀地的蒟酱，装在瓮里、封着口。一瓶酱的产地指向一条江，江的上游指向一个国；太史公写开边，从商品写起。"},
        {"k": "二　邛竹杖", "say": "「言居大夏時見蜀布、邛竹、杖，使問所從來，曰『從東南身毒國，可數千里，得蜀賈人市』。」——邛竹杖是邛崃山的方节竹所制，蜀布是蜀地的细麻布。汉家闭着关，这两样东西已经到了大夏的市面上：商品比使者走得更远。"},
        {"k": "三　五尺道", "say": "「秦時常頞略通五尺道，諸此國頗置吏焉」——五尺道是凿在山壁上的栈道，窄得只容一车。横梁插进崖里，路面铺在梁上。路通一点，吏置一点；秦亡，路也亡。"},
    ]
    return page("三物", "列傳五十六　西南夷列傳　枸醬　邛竹杖　五尺道", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：枸醬·邛竹杖·五尺道")


def b():
    d = [
        {"k": "一　莊蹻變服", "say": "「欲歸報，會秦擊奪楚巴、黔中郡，道塞不通，因還，以其眾王滇，變服，從其俗，以長之。」——地上放着一顶楚冠，人已梳起椎髻。变服才能王滇：不是征服，是加入。这是后来「以其故俗治」的先声。"},
        {"k": "二　漢孰與我大", "say": "「滇王與漢使者言曰：漢孰與我大？及夜郎侯亦然。以道不通故，各自以為一州主，不知漢廣大。」——左边使者持节而立，右边滇王据案而坐，中间一方小邑。两个王问同一句话，不是狂妄，是没走过那条路。"},
        {"k": "三　賜滇王印", "say": "「滇王離難西南夷，舉國降，請置吏入朝。於是以為益州郡，賜滇王王印，復長其民。」——方印、台钮、印面，旁系印绶。一百多个君长，只有夜郎和滇拿到印；滇最小，最受宠。"},
    ]
    return page("三事", "列傳五十六　西南夷列傳　莊蹻變服　漢孰與我大　賜滇王印", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：莊蹻變服·漢孰與我大·賜滇王印")


FIGS = {
    "sh116-a-sanwu": a,
    "sh116-b-sanshi": b,
}
