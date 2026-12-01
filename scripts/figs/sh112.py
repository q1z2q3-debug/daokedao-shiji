# -*- coding: utf-8 -*-
"""SH112《平津侯主父列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　布被</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M54 284 L214 284" stroke-width="0.7"/>
      <path d="M82 202 Q92 194 102 202 Q112 194 122 202 Q132 194 142 202 Q152 194 162 202 Q172 194 182 202 Q192 194 200 202" stroke-width="0.3"/>
      <path d="M82 202 L82 268 L200 268 L200 202" stroke-width="0.34"/>
      <path d="M82 214 L200 214 M82 240 L200 240" stroke-width="0.14"/>
      <path d="M90 214 Q98 220 106 214 M90 240 Q98 246 106 240" stroke-width="0.12"/>
      <path d="M200 202 L214 210 L214 268 L200 268" stroke-width="0.26"/>
      <path d="M196 202 L210 210" stroke-width="0.12"/>
      <path d="M120 254 L176 254" stroke-width="0.12"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「弘為布被，食不重肉」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一床布被，兩千年的是非</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　五鼎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M330 196 L410 196 M330 201 L410 201" stroke-width="0.3"/>
      <path d="M330 196 L330 226 Q330 244 352 250 L388 250 Q410 244 410 226 L410 196" stroke-width="0.32"/>
      <path d="M330 226 L410 226" stroke-width="0.15"/>
      <path d="M330 196 Q318 196 318 208 Q318 218 328 214" stroke-width="0.24"/>
      <path d="M410 196 Q422 196 422 208 Q422 218 412 214" stroke-width="0.24"/>
      <path d="M346 250 L344 268 L352 272" stroke-width="0.26"/>
      <path d="M394 250 L396 268 L388 272" stroke-width="0.26"/>
      <path d="M370 250 L370 272" stroke-width="0.26"/>
      <path d="M356 210 L364 204 L372 212 L380 206 L388 212" stroke-width="0.12"/>
      <path d="M356 220 L364 214 L372 222 L380 216" stroke-width="0.1"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「生不五鼎食，死即五鼎烹」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">同一口鼎，一食一烹</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　推恩之牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M522 284 L714 284" stroke-width="0.7"/>
      <path d="M548 178 L676 178 L676 272 L548 272 Z" stroke-width="0.34"/>
      <path d="M548 196 L676 196 M548 254 L676 254" stroke-width="0.2"/>
      <path d="M580 196 L580 272 M612 196 L612 272 M644 196 L644 272" stroke-width="0.24"/>
      <path d="M556 236 L572 236 M624 236 L640 236 M656 236 L668 236" stroke-width="0.12"/>
      <path d="M562 206 L570 206 M594 206 L602 206 M626 206 L634 206 M658 206 L666 206" stroke-width="0.11"/>
      <path d="M548 182 L542 176 M676 182 L682 176" stroke-width="0.12"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「不削而稍弱矣」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一牘分四格：分其國，人人得所願</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　布被之詰</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M54 284 L214 284" stroke-width="0.7"/>
      <ellipse cx="76" cy="152" rx="5.5" ry="5.5" stroke-width="0.32"/>
      <path d="M76 158 L76 206" stroke-width="0.3"/>
      <path d="M68 206 L84 206" stroke-width="0.24"/>
      <path d="M72 206 L70 244 M80 206 L82 244" stroke-width="0.26"/>
      <path d="M76 168 L108 178" stroke-width="0.26"/>
      <path d="M76 170 L66 196" stroke-width="0.2"/>
      <path d="M108 178 L112 174" stroke-width="0.12"/>
      <ellipse cx="196" cy="162" rx="5.5" ry="5.5" stroke-width="0.32"/>
      <path d="M196 168 L196 214" stroke-width="0.3"/>
      <path d="M188 214 L204 214" stroke-width="0.24"/>
      <path d="M192 214 L190 252 M200 214 L202 252" stroke-width="0.26"/>
      <path d="M196 180 L184 202" stroke-width="0.2"/>
      <path d="M196 180 L208 202" stroke-width="0.2"/>
      <path d="M128 216 Q136 210 144 216 Q152 210 160 216 Q168 210 174 216" stroke-width="0.24"/>
      <path d="M128 216 L128 250 L174 250 L174 216" stroke-width="0.26"/>
      <path d="M128 226 L174 226 M128 240 L174 240" stroke-width="0.12"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「然為布被，此詐也」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">汲黯庭詰，弘曰有之</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　日暮途遠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <ellipse cx="432" cy="292" rx="24" ry="24" stroke-width="0.34"/>
      <path d="M432 262 L432 252 M414 268 L408 260 M450 268 L456 260 M400 282 L392 280 M464 282 L472 280" stroke-width="0.14"/>
      <ellipse cx="356" cy="196" rx="5.5" ry="5.5" stroke-width="0.32"/>
      <path d="M356 202 L356 240" stroke-width="0.3"/>
      <path d="M348 240 L364 240" stroke-width="0.24"/>
      <path d="M352 240 L340 272 M360 240 L374 272" stroke-width="0.26"/>
      <path d="M356 208 L336 218" stroke-width="0.22"/>
      <path d="M356 208 L372 224" stroke-width="0.2"/>
      <path d="M382 214 L396 214 M382 222 L394 222 M384 230 L396 230" stroke-width="0.14"/>
      <path d="M300 258 L300 272 M314 258 L314 272" stroke-width="0.1"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「吾日暮途遠，故倒行暴施之」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">天快黑了，路還很遠</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　孔車收葬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M560 284 Q590 232 620 284" stroke-width="0.34"/>
      <path d="M598 240 L612 240 L612 284 L598 284 Z" stroke-width="0.26"/>
      <path d="M601 248 L609 248 M601 258 L609 258 M601 268 L609 268" stroke-width="0.12"/>
      <ellipse cx="666" cy="204" rx="5.5" ry="5.5" stroke-width="0.32"/>
      <path d="M666 210 L666 246" stroke-width="0.3"/>
      <path d="M658 246 L674 246" stroke-width="0.24"/>
      <path d="M662 246 L658 276 M670 246 L674 276" stroke-width="0.26"/>
      <path d="M666 218 L686 252" stroke-width="0.26"/>
      <path d="M686 252 L698 262" stroke-width="0.22"/>
      <path d="M696 258 L706 258 L706 272 L696 272 Z" stroke-width="0.2"/>
      <ellipse cx="540" cy="240" rx="4" ry="4" stroke-width="0.22"/>
      <path d="M540 245 L540 268" stroke-width="0.2"/>
      <path d="M536 268 L534 280 M544 268 L546 280" stroke-width="0.18"/>
      <ellipse cx="514" cy="250" rx="3.6" ry="3.6" stroke-width="0.2"/>
      <path d="M514 254 L514 272" stroke-width="0.18"/>
      <path d="M511 272 L509 282 M517 272 L519 282" stroke-width="0.16"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「賓客以千數，無一人收者」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">唯獨洨孔車收葬之</text>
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
        {"k": "一　布被", "say": "「弘為布被，食不重肉。」「食一肉脫粟之飯。故人所善賓客，仰衣食，弘奉祿皆以給之，家無所餘。」——一床布被，是他一生的招牌。汲黯說這是「詐」，詔書說這是「減於制度而可施行者」，司馬遷兩句都記下，不裁。看這件東西，要連著看三個人說的三句話。"},
        {"k": "二　五鼎", "say": "「且丈夫生不五鼎食，死即五鼎烹耳。吾日暮途遠，故倒行暴施之。」——五鼎是列鼎而食的排場，大夫之禮；五鼎烹是酷刑。同一口鼎，活着用來吃飯，死了用來煮人。主父偃把這兩件事說成一句話，是他對自己命運最清醒的估價。"},
        {"k": "三　推恩之牘", "say": "「願陛下令諸侯得推恩分子弟，以地侯之。彼人人喜得所願，上以德施，實分其國，不削而稍弱矣。」——一紙詔令，把一個大國分成四格：諸侯的每個兒子都封侯，人人歡喜，而諸侯的國土越分越小。此後漢家郡國之局，全出這一句；而提出它的那個人，兩年後被族誅。"},
    ]
    return page("三物", "列傳五十二　平津侯主父列傳　布被　五鼎　推恩之牘", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：布被·五鼎·推恩之牘")


def b():
    d = [
        {"k": "一　布被之詰", "say": "「汲黯曰：弘位在三公，奉祿甚多。然為布被，此詐也。上問弘。弘謝曰：有之。」——左邊是當廷指人的汲黯，右邊是低頭認罪的公孫弘，中間那一疊就是那床布被。「有之」兩個字，比任何辯解都狠：他先把自己判了，再一步一步把告狀的人變成忠臣。"},
        {"k": "二　日暮途遠", "say": "「臣結發游學四十餘年，身不得遂，親不以為子，昆弟不收，賓客棄我，我阸日久矣。」——一個人在日落時趕路，路還很遠，於是不管方向、只求快。八個字「倒行暴施」，不是豪語，是自供：他知道自己在做什麼，也知道會走到哪裏。"},
        {"k": "三　孔車收葬", "say": "「主父方貴幸時，賓客以千數，及其族死，無一人收者，唯獨洨孔車收葬之。天子后聞之，以為孔車長者也。」——墳頭一碑，遠處兩個背影正在散去；只有一個人拿着鍬站在那裏。司馬遷不評，只記下皇帝後來的一句「長者」。"},
    ]
    return page("三事", "列傳五十二　平津侯主父列傳　布被之詰　日暮途遠　孔車收葬", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：布被之詰·日暮途遠·孔車收葬")


FIGS = {
    "sh112-a-sanwu": a,
    "sh112-b-sanshi": b,
}
