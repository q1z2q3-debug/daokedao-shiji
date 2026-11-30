# -*- coding: utf-8 -*-
"""SH061《伯夷列传》图：一二图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="bya" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　讓國</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M80 246 L200 246 L200 252 L80 252 Z" stroke-width="1"/>
      <path d="M92 252 L92 288 M188 252 L188 288" stroke-width="0.6"/>
      <path d="M92 268 L188 268" stroke-width="0.3"/>
      <path d="M112 246 L112 206 L130 190 L148 206 L148 246" stroke-width="1.1"/>
      
      <path d="M118 214 L142 214" stroke-width="0.5"/>
      <path d="M120 228 L140 228" stroke-width="0.5"/>
      <path d="M160 236 L160 208 L188 208 L188 236" stroke-width="0.7" stroke-dasharray="4 4"/>
      <path d="M170 220 L178 220" stroke-width="0.4"/>
    </g>
    <text x="140" y="178" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">圭</text>
    <text x="174" y="200" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">虚位</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">叔齊讓伯夷，伯夷曰「父命也」，遂逃去</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">叔齊亦不肯立而逃之</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　采薇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M300 288 L344 232 L372 262 L396 226 L444 288" stroke-width="1"/>
      <path d="M344 232 L348 288 M396 226 L392 288" stroke-width="0.3" stroke-dasharray="6 6"/>
      <path d="M340 288 L384 288 L380 274 L344 274 Z" stroke-width="1"/>
      <path d="M344 274 L348 262 M352 274 L356 262 M360 274 L364 262 M368 274 L372 264" stroke-width="0.7"/>
      <path d="M348 262 L344 254 M348 262 L352 256" stroke-width="0.4"/>
      <path d="M356 262 L354 252 M356 262 L360 254" stroke-width="0.4"/>
      <path d="M364 262 L368 252 M364 262 L362 254" stroke-width="0.4"/>
      <path d="M402 240 L438 240 L432 260 L408 260 Z" stroke-width="0.9"/>
      <path d="M408 240 Q420 224 432 240" stroke-width="0.5"/>
    </g>
    <text x="362" y="246" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">薇</text>
    <text x="420" y="230" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">筐</text>
    <text x="374" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">隱於首陽山，采薇而食之</text>
    <text x="374" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">及餓且死，作歌</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　餓死</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M566 250 Q566 286 600 288 Q636 286 636 250" stroke-width="1.1"/>
      <path d="M566 250 L636 250" stroke-width="0.8"/>
      <path d="M572 262 Q600 268 630 262" stroke-width="0.3"/>
      <path d="M648 252 L672 252 L670 288" stroke-width="0.7"/>
      <path d="M652 252 L668 252" stroke-width="0.6"/>
      <path d="M652 278 L700 278 L700 288 L652 288 Z" stroke-width="0.9"/>
      <path d="M658 274 L696 268 M660 280 L698 275" stroke-width="0.7"/>
      <path d="M586 240 Q596 232 606 240" stroke-width="0.4" stroke-dasharray="4 4"/>
      
    </g>
    <text x="600" y="238" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">空碗　無粟</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">積仁絜行如此而餓死</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke-anchor="none">「怨邪非邪？」</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="byb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　空席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M56 272 L228 272 L228 288 L56 288 Z" stroke-width="0.9"/>
      <path d="M56 272 L48 264 L236 264 L228 272" stroke-width="0.7"/>
      <path d="M64 288 L64 262 M220 288 L220 262" stroke-width="0.5"/>
      <path d="M76 278 L76 288 M100 278 L100 288 M124 278 L124 288 M148 278 L148 288 M172 278 L172 288 M196 278 L196 288" stroke-width="0.3"/>
      <path d="M118 258 Q140 234 162 258" stroke-width="0.5" stroke-dasharray="5 5"/>
    </g>
    <text x="140" y="226" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">二人不坐</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「求仁得仁，又何怨乎？」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">余悲伯夷之意，睹軼詩可異焉</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　空秤</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M374 288 L374 216" stroke-width="1"/>
      <path d="M356 288 L392 288" stroke-width="0.8"/>
      <path d="M322 216 L426 216" stroke-width="1"/>
      <path d="M374 216 L374 200 L318 210" stroke-width="0.6"/>
      <path d="M322 216 L322 236" stroke-width="0.5"/>
      <path d="M426 216 L426 236" stroke-width="0.5"/>
      <path d="M306 236 Q322 252 338 236" stroke-width="0.8"/>
      <path d="M410 236 Q426 252 442 236" stroke-width="0.8"/>
      <path d="M306 240 L338 240 M410 240 L442 240" stroke-width="0.3"/>
    </g>
    <text x="374" y="196" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">天　平</text>
    <text x="374" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「天道無親，常與善人」</text>
    <text x="374" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">若伯夷、叔齊可謂善人者非邪</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　空碑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M566 288 L568 244 Q590 222 618 222 Q646 222 668 244 L670 288" stroke-width="1"/>
      <path d="M576 288 L578 248 Q596 232 618 232 Q640 232 658 248 L660 288" stroke-width="0.5"/>
      <path d="M556 288 L680 288" stroke-width="0.7"/>
      <path d="M596 268 L638 268" stroke-width="0.3" stroke-dasharray="4 4"/>
      <path d="M596 282 L638 282" stroke-width="0.3" stroke-dasharray="4 4"/>
    </g>
    <text x="618" y="212" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">碑　無字</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「君子疾沒世而名不稱焉」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">夷齊雖賢，得夫子而名益彰</text>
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
        {"k": "一　让国", "say": "伯夷、叔齐，孤竹君之二子也。父欲立叔齐，及父卒，叔齐让伯夷。伯夷曰：「父命也。」遂逃去。叔齐亦不肯立而逃之。国人立其中子。"},
        {"k": "二　采薇", "say": "于是伯夷、叔齐闻西伯昌善养老，往归焉。及至，西伯卒，武王东伐纣，伯夷、叔齐叩马而谏。武王已平殷乱，天下宗周，而伯夷、叔齐耻之，义不食周粟，隐于首阳山，采薇而食之。"},
        {"k": "三　饿死", "say": "及饿且死，作歌。其辞曰：「登彼西山兮，采其薇矣。以暴易暴兮，不知其非矣。」遂饿死于首阳山。由此观之，怨邪非邪？"},
    ]
    return page("三物", "列传一　伯夷列传　讓國　采薇　餓死", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"bya"'),
                height=620, tip="三格：圭·薇·空碗")


def b():
    d = [
        {"k": "一　空席", "say": "孔子曰：「伯夷、叔齐，不念旧恶，怨是用希。」「求仁得仁，又何怨乎？」余悲伯夷之意，睹轶诗可异焉。"},
        {"k": "二　空秤", "say": "或曰：「天道无亲，常与善人。」若伯夷、叔齐，可谓善人者非邪？积仁絜行如此而饿死！盗跖日杀不辜，肝人之肉，暴戾恣睢，聚党数千人横行天下，竟以寿终。是遵何德哉？"},
        {"k": "三　空碑", "say": "「君子疾没世而名不称焉。」伯夷、叔齐虽贤，得夫子而名益彰；颜渊虽笃学，附骥尾而行益显。岩穴之士，趋舍有时若此，类名堙灭而不称，悲夫！"},
    ]
    return page("三问", "列传一　伯夷列传　怨邪非邪　天道無親　名不稱焉", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"byb"'),
                height=620, tip="三格：空席·空秤·空碑")


FIGS = {
    "sh061-a-sanwu": a,
    "sh061-b-sanwen": b,
}
