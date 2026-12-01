# -*- coding: utf-8 -*-
"""SH097《酈生陸賈列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　監門之籍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L240 284" stroke-width="0.7"/>
      <path d="M58 178 L104 156 L150 178" stroke-width="0.5"/>
      <path d="M62 178 L146 178" stroke-width="0.9"/>
      <path d="M72 284 L72 178" stroke-width="0.85"/>
      <path d="M136 284 L136 178" stroke-width="0.85"/>
      <path d="M76 182 L132 182 L132 280 L76 280 Z" stroke-width="0.5"/>
      <path d="M104 182 L104 280" stroke-width="0.3"/>
      <path d="M84 216 L96 216 L96 242 L84 242 Z" stroke-width="0.35"/>
      <path d="M112 216 L124 216 L124 242 L112 242 Z" stroke-width="0.35"/>
      <path d="M82 278 L130 278" stroke-width="0.25"/>
      <path d="M158 196 L228 196 L228 256 L158 256 Z" stroke-width="0.85"/>
      <path d="M164 208 L222 208 M164 220 L222 220 M164 232 L222 232 M164 244 L222 244" stroke-width="0.35"/>
      <path d="M190 196 L190 256" stroke-width="0.3"/>
      <path d="M186 208 L194 208 M186 220 L194 220 M186 232 L194 232 M186 244 L194 244" stroke-width="0.2"/>
      <path d="M162 256 L162 284 M224 256 L224 284" stroke-width="0.45"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「為里監門吏」「縣中賢豪不敢役」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">看門的人，管著一里之籍</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　南越之印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L478 284" stroke-width="0.7"/>
      <path d="M326 252 L394 252 L394 284 L326 284 Z" stroke-width="0.95"/>
      <path d="M334 258 L386 258 L386 278 L334 278 Z" stroke-width="0.4"/>
      <path d="M360 258 L360 278 M334 268 L386 268" stroke-width="0.25"/>
      <path d="M350 252 L370 252 L366 236 L354 236 Z" stroke-width="0.6"/>
      <path d="M384 258 Q392 268 390 284" stroke-width="0.4"/>
      <path d="M390 260 Q398 270 396 283" stroke-width="0.25"/>
      <path d="M366 236 Q366 246 360 250" stroke-width="0.25"/>
      <path d="M412 268 L462 268 L462 284 L412 284 Z" stroke-width="0.6"/>
      <path d="M420 272 L436 272 L436 280 L420 280 Z" stroke-width="0.3"/>
      <path d="M442 274 L454 274 M442 278 L454 278" stroke-width="0.2"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「高祖使陸賈賜尉他印為南越王」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">印在使者手裡，不在天子手裡</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　長竿之首</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L728 284" stroke-width="0.7"/>
      <path d="M644 244 L728 244" stroke-width="0.65"/>
      <path d="M644 244 L644 284 M728 244 L728 284" stroke-width="0.5"/>
      <path d="M646 236 L656 236 L656 244 L646 244" stroke-width="0.4"/>
      <path d="M662 236 L672 236 L672 244 L662 244" stroke-width="0.4"/>
      <path d="M678 236 L688 236 L688 244 L678 244" stroke-width="0.4"/>
      <path d="M694 236 L704 236 L704 244 L694 244" stroke-width="0.4"/>
      <path d="M710 236 L720 236 L720 244 L710 244" stroke-width="0.4"/>
      <path d="M644 260 L728 260 M644 272 L728 272" stroke-width="0.2"/>
      <circle cx="700" cy="226" r="4" stroke-width="0.6"/>
      <path d="M700 230 L700 244" stroke-width="0.5"/>
      <path d="M700 233 L693 240" stroke-width="0.35"/>
      <path d="M568 280 L584 280 L584 284 L568 284 Z" stroke-width="0.5"/>
      <path d="M576 284 L576 198" stroke-width="1.0"/>
      <path d="M576 202 L606 202" stroke-width="0.5"/>
      <path d="M606 202 L606 212" stroke-width="0.35"/>
      <circle cx="606" cy="224" r="11" stroke-width="0.9"/>
      <circle cx="617" cy="214" r="4.5" stroke-width="0.6"/>
      <path d="M614 218 Q617 220 620 218" stroke-width="0.2"/>
      <path d="M601 221 L601 224 M610 221 L610 224" stroke-width="0.3"/>
      <path d="M601 231 L610 231" stroke-width="0.25"/>
      <path d="M598 236 L598 241 M613 236 L613 241" stroke-width="0.2"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「縣令首於長竿以示城上人」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">攻城不如攻心，攻心不如示人以頭</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　倨床長揖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L240 284" stroke-width="0.7"/>
      <path d="M56 252 L132 252" stroke-width="0.9"/>
      <path d="M56 260 L132 260" stroke-width="0.5"/>
      <path d="M64 260 L64 284 M124 260 L124 284" stroke-width="0.55"/>
      <path d="M56 252 L56 260 L132 260 L132 252" stroke-width="0.3"/>
      <circle cx="96" cy="212" r="5.5" stroke-width="0.85"/>
      <path d="M96 218 L96 250" stroke-width="0.5"/>
      <path d="M96 250 L118 236" stroke-width="0.45"/>
      <path d="M118 236 L122 250" stroke-width="0.4"/>
      <path d="M96 250 L112 244 M112 244 L116 254" stroke-width="0.3"/>
      <path d="M96 226 L112 238 M96 226 L86 240" stroke-width="0.35"/>
      <path d="M92 212 L88 206 M100 212 L104 206" stroke-width="0.25"/>
      <path d="M146 272 L174 272 L170 284 L150 284 Z" stroke-width="0.5"/>
      <path d="M150 275 L170 275" stroke-width="0.25"/>
      <circle cx="196" cy="196" r="5.5" stroke-width="0.85"/>
      <path d="M196 202 Q190 220 186 240" stroke-width="0.5"/>
      <path d="M186 240 L194 242" stroke-width="0.3"/>
      <path d="M187 242 L184 280 M194 242 L196 280" stroke-width="0.45"/>
      <path d="M184 280 L180 280 M196 280 L200 280" stroke-width="0.3"/>
      <path d="M187 214 L176 226" stroke-width="0.35"/>
      <path d="M190 216 L180 228" stroke-width="0.3"/>
      <path d="M174 226 L180 229" stroke-width="0.4"/>
      <path d="M192 198 L188 192 M200 198 L204 192" stroke-width="0.25"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「方倨床使兩女子洗足」「長揖不拜」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不拜而揖，先自降一等</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　伏軾下齊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L478 284" stroke-width="0.7"/>
      <path d="M304 226 L426 226" stroke-width="1.0"/>
      <path d="M304 226 L304 232 M426 226 L426 232" stroke-width="0.35"/>
      <path d="M312 232 L312 262 M418 232 L418 262" stroke-width="0.55"/>
      <path d="M312 262 L418 262" stroke-width="0.7"/>
      <path d="M336 262 L336 266 M394 262 L394 266" stroke-width="0.3"/>
      <circle cx="334" cy="268" r="16" stroke-width="0.7"/>
      <circle cx="394" cy="268" r="16" stroke-width="0.7"/>
      <path d="M334 268 L334 252 M334 268 L334 284 M334 268 L318 268 M334 268 L350 268" stroke-width="0.25"/>
      <path d="M394 268 L394 252 M394 268 L394 284 M394 268 L378 268 M394 268 L410 268" stroke-width="0.25"/>
      <path d="M334 268 L394 268" stroke-width="0.25"/>
      <path d="M418 258 Q448 252 472 248" stroke-width="0.55"/>
      <circle cx="364" cy="194" r="5" stroke-width="0.8"/>
      <path d="M364 199 L364 232" stroke-width="0.5"/>
      <path d="M364 208 L348 224 M364 208 L380 224" stroke-width="0.35"/>
      <path d="M364 232 L360 262 M364 232 L368 262" stroke-width="0.4"/>
      <path d="M360 262 L357 262 M368 262 L371 262" stroke-width="0.25"/>
      <path d="M361 194 L358 189 M367 194 L370 189" stroke-width="0.25"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「酈生伏軾下齊七十餘城」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一個憑橫木，一個趁夜走</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　獄急不見</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L728 284" stroke-width="0.7"/>
      <path d="M540 226 L556 216 L636 216 L652 226" stroke-width="0.4"/>
      <path d="M548 226 L644 226" stroke-width="0.9"/>
      <path d="M556 284 L556 226" stroke-width="0.85"/>
      <path d="M636 284 L636 226" stroke-width="0.85"/>
      <path d="M560 230 L632 230 L632 282 L560 282 Z" stroke-width="0.45"/>
      <path d="M596 230 L596 282" stroke-width="0.3"/>
      <circle cx="578" cy="254" r="3" stroke-width="0.55"/>
      <circle cx="614" cy="254" r="3" stroke-width="0.55"/>
      <path d="M562 268 L630 268" stroke-width="0.5"/>
      <circle cx="682" cy="220" r="5.5" stroke-width="0.85"/>
      <path d="M682 226 L682 246" stroke-width="0.5"/>
      <path d="M682 246 L700 252" stroke-width="0.45"/>
      <path d="M700 252 L696 268" stroke-width="0.4"/>
      <path d="M696 268 L703 268" stroke-width="0.3"/>
      <path d="M682 232 L664 244" stroke-width="0.35"/>
      <path d="M678 220 L674 214 M686 220 L690 214" stroke-width="0.25"/>
      <path d="M646 276 L662 276 L662 283 L646 283 Z" stroke-width="0.45"/>
      <path d="M650 279 L658 279" stroke-width="0.2"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「獄急，不敢見君」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不見，才有可救之路</text>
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
        {"k": "一　監門之籍", "say": "「酈生食其者，陳留高陽人也。好讀書，家貧落魄，無以為衣食業，為里監門吏。」——里門之側掛著一里的名籍，看門的人守著它。有書而無飯，只能守一扇門；而「縣中賢豪不敢役」六字，說的正是這扇門後面的那副骨頭。"},
        {"k": "二　南越之印", "say": "「高祖使陸賈賜尉他印為南越王。」——印在使者手裡，不在天子手裡。能不能給出去，要看這張嘴。後來文帝再使，同一張嘴又把「黃屋稱制」四字收了回去：先給人王號，再替人削制，是漢家最柔的一刀。"},
        {"k": "三　長竿之首", "say": "「沛公引兵攻城，縣令首於長竿以示城上人，曰：『趣下，而令頭已斷矣！』」——一顆頭掛在竿上，一城之人便下來了。攻城不如攻心，攻心不如示人以頭；「今後下者必先斬之」一句，把投降變成了競賽。"},
    ]
    return page("三物", "列傳三十七　酈生陸賈列傳　監門之籍　南越之印　長竿之首", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：監門之籍·南越之印·長竿之首")


def b():
    d = [
        {"k": "一　倨床長揖", "say": "「沛公方倨床使兩女子洗足，而見酈生。酈生入，則長揖不拜。」——床上踞著，腳下洗著，這是故意擺出的輕慢。而他不跪，只深深一揖，然後問「足下欲助秦攻諸侯乎」。不拜而揖，先自降一等，把禮數留給自己，把難題丟給對方。"},
        {"k": "二　伏軾下齊", "say": "「淮陰侯聞酈生伏軾下齊七十餘城，乃夜度兵平原襲齊。」——伏軾，是憑著車前那根橫木安坐而行。一介之使，憑一根橫木取了七十餘城；一軍之將，趁一個夜裡把這功勞奪走。一個在白天說，一個在夜裡走，全篇最冷的一組對照。"},
        {"k": "三　獄急不見", "say": "「辟陽侯急，因使人欲見平原君。平原君辭曰：『獄急，不敢見君。』」——門關著，人在門外跪著，名帖掉在地上。這六個字既是拒絕，也是計：不見，才有可救之路；一見，就一齊陷進去。同一篇裡兩次「不見」，一次是骨氣，一次是算計。"},
    ]
    return page("三事", "列傳三十七　酈生陸賈列傳　倨床長揖　伏軾下齊　獄急不見", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：倨床長揖·伏軾下齊·獄急不見")


FIGS = {
    "sh097-a-sanwu": a,
    "sh097-b-sanshi": b,
}
