# -*- coding: utf-8 -*-
"""SH066《伍子胥列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　昭關</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M60 288 L60 246 L120 246 L120 288" stroke-width="0.9"/>
      <path d="M60 258 L120 258 M60 270 L120 270" stroke-width="0.3"/>
      <path d="M64 246 L64 288 M78 246 L78 288 M92 246 L92 288 M106 246 L106 288" stroke-width="0.3"/>
      <path d="M144 288 L144 236 M184 288 L184 236" stroke-width="1"/>
      <path d="M136 236 L192 236 L192 226 L136 226 Z" stroke-width="1"/>
      <path d="M152 236 L152 288 M168 236 L168 288 M180 236 L180 288" stroke-width="0.3"/>
      <path d="M196 288 L232 288" stroke-width="0.4" stroke-dasharray="6 6"/>
      <path d="M200 282 L212 282 M206 276 L218 276 M212 270 L224 270" stroke-width="0.3"/>
    </g>
    <text x="164" y="220" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">昭　關</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「到昭關，昭關欲執之」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「伍胥遂與勝獨身步走，幾不得脫」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　漁父之劍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 276 L478 276" stroke-width="0.4"/>
      <path d="M302 258 Q302 268 314 270 Q334 274 352 270 Q364 268 364 258" stroke-width="0.9"/>
      <path d="M300 256 L306 262 M366 256 L360 262" stroke-width="0.5"/>
      <path d="M324 258 L316 246" stroke-width="0.5"/>
      <path d="M338 232 L402 233 L410 236 L402 239 L338 240 Z" stroke-width="1"/>
      <path d="M338 232 L338 240" stroke-width="0.7"/>
      <path d="M330 228 L330 244" stroke-width="0.9"/>
      <path d="M318 232 L330 232 M318 240 L330 240" stroke-width="0.5"/>
      <path d="M314 228 L318 232 M314 244 L318 240" stroke-width="0.3"/>
      <circle cx="310" cy="236" r="3" stroke-width="0.6"/>
      <path d="M372 248 L440 248 L436 264 L376 264 Z" stroke-width="0.5"/>
      <path d="M380 256 L436 256" stroke-width="0.3"/>
    </g>
    <text x="360" y="222" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">百金之劍</text>
    <text x="330" y="284" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">漁父舟</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「此劍直百金，以與父」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「楚國之法，得伍胥者賜粟五萬石……豈徒百金劍邪」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　屬鏤</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M566 288 L566 262 L684 262 L684 288" stroke-width="0.9"/>
      <path d="M566 262 L566 254 L684 254 L684 262" stroke-width="0.6"/>
      <path d="M566 276 L684 276" stroke-width="0.3"/>
      <path d="M592 268 L660 269 L668 272 L660 275 L592 276 Z" stroke-width="1"/>
      <path d="M592 268 L592 276" stroke-width="0.7"/>
      <path d="M584 264 L584 280" stroke-width="0.9"/>
      <path d="M574 268 L584 268 M574 276 L584 276" stroke-width="0.5"/>
      <circle cx="570" cy="272" r="3" stroke-width="0.6"/>
      <path d="M604 280 L640 280 L638 288 L606 288 Z" stroke-width="0.4"/>
      <path d="M690 288 L690 264 L708 264 L708 288" stroke-width="0.5"/>
      <path d="M690 270 L708 270 M690 278 L708 278" stroke-width="0.3"/>
    </g>
    <text x="620" y="246" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">屬鏤之劍</text>
    <text x="630" y="310" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃使使賜伍子胥屬鏤之劍，曰：子以此死」</text>
    <text x="630" y="330" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">乃自剄死</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鞭尸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M52 288 Q80 240 122 236 Q164 240 192 288" stroke-width="0.9"/>
      <path d="M86 250 Q122 244 158 250" stroke-width="0.4"/>
      <path d="M108 288 L108 246 L132 246 L132 288" stroke-width="0.7"/>
      <path d="M114 262 L126 262 M114 274 L126 274" stroke-width="0.3"/>
      <path d="M164 280 L216 280" stroke-width="0.5" stroke-dasharray="5 5"/>
      <path d="M170 262 Q170 254 180 254 L206 254 Q212 254 212 262 L212 270 L170 270 Z" stroke-width="0.8"/>
      <path d="M182 254 L182 248 Q192 244 202 248" stroke-width="0.5"/>
      <path d="M206 256 L216 242" stroke-width="1"/>
      <path d="M216 242 Q232 224 234 204" stroke-width="0.5"/>
      <path d="M213 244 Q226 232 226 214" stroke-width="0.3"/>
      <circle cx="182" cy="250" r="5" stroke-width="0.7"/>
      <path d="M187 252 L210 254" stroke-width="0.4"/>
    </g>
    <text x="120" y="230" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">平王墓</text>
    <text x="196" y="244" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">尸</text>
    <text x="238" y="212" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">鞭</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「掘楚平王墓，出其尸，鞭之三百，然後已」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「吾日莫途遠，吾故倒行而逆施之」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　抉眼</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M310 288 L310 210 M396 288 L396 210" stroke-width="1"/>
      <path d="M300 210 L406 210 L406 198 L300 198 Z" stroke-width="1"/>
      <path d="M310 226 L396 226 M310 244 L396 244" stroke-width="0.3"/>
      <path d="M330 288 L330 210 M352 288 L352 210 M374 288 L374 210" stroke-width="0.3"/>
      <path d="M352 210 L352 244" stroke-width="0.5"/>
      <path d="M336 250 Q352 240 368 250 Q352 262 336 250 Z" stroke-width="0.9"/>
      <circle cx="352" cy="250" r="3"/>
      <path d="M352 240 L352 232" stroke-width="0.4"/>
      <path d="M412 288 L462 288" stroke-width="0.4" stroke-dasharray="6 6"/>
    </g>
    <text x="352" y="192" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">吳　東　門</text>
    <text x="384" y="272" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">眼</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「抉吾眼縣吳東門之上，以觀越寇之入滅吳也」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">乃自剄死</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鴟夷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 274 L716 274" stroke-width="0.4"/>
      <path d="M526 250 L560 214 L594 250 Z" stroke-width="0.8"/>
      <path d="M566 238 L576 238" stroke-width="0.3"/>
      <path d="M632 274 Q628 250 646 244 L646 230 Q654 226 662 230 L662 244 Q688 250 688 274" stroke-width="1"/>
      <path d="M640 242 L668 242 M640 248 L668 248" stroke-width="0.5"/>
      <path d="M646 230 L646 222 M662 230 L662 222" stroke-width="0.4"/>
      <path d="M640 258 L664 258" stroke-width="0.3"/>
      <path d="M632 282 L700 282" stroke-width="0.3" stroke-dasharray="7 6"/>
      <path d="M644 290 L712 290" stroke-width="0.3" stroke-dasharray="6 7"/>
    </g>
    <text x="560" y="204" font-size="7" fill="#8C2E23" text-anchor="middle" stroke="none">胥山</text>
    <text x="660" y="214" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">鴟夷</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「取子胥尸盛以鴟夷革，浮之江中」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「吳人憐之，為立祠於江上，因命曰胥山」</text>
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
        {"k": "一　昭关", "say": "伍胥惧，乃与胜俱奔吴。到昭关，昭关欲执之。伍胥遂与胜独身步走，几不得脱。追者在后。至江，江上有一渔父乘船，知伍胥之急，乃渡伍胥。"},
        {"k": "二　渔父之剑", "say": "伍胥既渡，解其剑曰：「此剑直百金，以与父。」父曰：「楚国之法，得伍胥者赐粟五万石，爵执珪，岂徒百金剑邪！」不受。"},
        {"k": "三　属镂", "say": "吴王曰：「微子之言，吾亦疑之。」乃使使赐伍子胥属镂之剑，曰：「子以此死。」……乃自刭死。"},
    ]
    return page("三物", "列传六　伍子胥列傳　昭關　漁父之劍　屬鏤", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：昭关·渔父之剑·属镂")


def b():
    d = [
        {"k": "一　鞭尸", "say": "及吴兵入郢，伍子胥求昭王。既不得，乃掘楚平王墓，出其尸，鞭之三百，然后已。申包胥使人谓子胥曰：「子之报雠，其以甚乎！」伍子胥曰：「为我谢申包胥曰，吾日莫途远，吾故倒行而逆施之。」"},
        {"k": "二　抉眼", "say": "乃告其舍人曰：「必树吾墓上以梓，令可以为器；而抉吾眼县吴东门之上，以观越寇之入灭吴也。」乃自刭死。"},
        {"k": "三　鸱夷", "say": "吴王闻之大怒，乃取子胥尸盛以鸱夷革，浮之江中。吴人怜之，为立祠于江上，因命曰胥山。"},
    ]
    return page("三事", "列传六　伍子胥列傳　鞭尸　抉眼　鴟夷", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：鞭尸·抉眼·鸱夷")


FIGS = {
    "sh066-a-sanwu": a,
    "sh066-b-sanshi": b,
}
