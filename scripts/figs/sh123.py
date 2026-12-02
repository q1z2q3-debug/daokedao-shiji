# -*- coding: utf-8 -*-
"""SH123《大宛列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　漢節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M137 288 L137 146 M143 288 L143 146" stroke-width="0.2"/>
      <circle cx="140" cy="138" r="5" stroke-width="0.14"/>
      <path d="M131 146 L149 146" stroke-width="0.14"/>
      <path d="M134 152 L147 152 M134 159 L147 159" stroke-width="0.1"/>
      <path d="M135 152 Q118 172 120 206 M134 158 Q116 180 118 212 M136 166 Q124 186 126 214" stroke-width="0.09"/>
      <path d="M146 152 Q163 172 161 206 M147 158 Q165 180 163 212 M145 166 Q157 186 155 214" stroke-width="0.09"/>
      <path d="M137 154 Q132 176 134 208 M145 154 Q150 176 148 208" stroke-width="0.06"/>
      <path d="M135 202 L146 202 M135 232 L146 232 M135 260 L146 260" stroke-width="0.1"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「留騫十餘歲……然騫持漢節不失」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">十三年，一百餘人，漢節還在他手上</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　蒲陶與苜蓿</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M336 244 Q330 222 336 204" stroke-width="0.14"/>
      <path d="M336 204 Q350 194 364 204 Q350 214 336 204" stroke-width="0.16"/>
      <path d="M338 212 Q352 212 360 222 Q348 226 338 220" stroke-width="0.14"/>
      <path d="M334 208 Q324 200 330 190" stroke-width="0.08"/>
      <circle cx="326" cy="252" r="6" stroke-width="0.18"/>
      <circle cx="340" cy="250" r="6" stroke-width="0.18"/>
      <circle cx="354" cy="252" r="6" stroke-width="0.18"/>
      <circle cx="333" cy="264" r="6" stroke-width="0.18"/>
      <circle cx="347" cy="264" r="6" stroke-width="0.18"/>
      <circle cx="340" cy="276" r="6" stroke-width="0.18"/>
      <path d="M392 284 L392 246" stroke-width="0.14"/>
      <path d="M392 246 Q374 240 376 228 Q388 230 392 246" stroke-width="0.16"/>
      <path d="M392 246 Q410 240 408 228 Q396 230 392 246" stroke-width="0.16"/>
      <path d="M392 246 Q384 230 392 216 Q400 230 392 246" stroke-width="0.16"/>
      <path d="M384 234 Q392 236 400 234" stroke-width="0.08"/>
    </g>
    <text x="366" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「宛左右以蒲陶為酒……馬嗜苜蓿」</text>
    <text x="366" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">兩樣草，跟著使者進了中原</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　貳師之印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M584 208 L652 208 L652 284 L584 284 Z" stroke-width="0.26"/>
      <path d="M592 216 L644 216 L644 276 L592 276 Z" stroke-width="0.12"/>
      <path d="M598 224 L614 224 M606 224 L606 242 M600 234 L612 234" stroke-width="0.12"/>
      <path d="M622 224 L640 224 M631 224 L631 242 M624 232 L638 232" stroke-width="0.12"/>
      <path d="M598 250 L614 250 M606 250 L606 268 M600 260 L612 260 M606 260 L612 256" stroke-width="0.12"/>
      <path d="M624 250 L640 250 M632 250 L632 268 M624 258 L638 266" stroke-width="0.12"/>
      <path d="M596 208 L596 194 Q618 180 640 194 L640 208" stroke-width="0.22"/>
      <path d="M602 208 L602 198 M634 208 L634 198" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「期至貳師城取善馬，故號貳師將軍」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一個官號，就是一句軍令</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鑿空</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M88 200 L188 200 L188 276 L88 276 Z" stroke-width="0.24"/>
      <path d="M188 200 L198 190 L198 266 L188 276 M88 276 L98 266 L198 266" stroke-width="0.14"/>
      <path d="M92 206 L96 206 M92 220 L96 220 M92 234 L96 234 M92 248 L96 248" stroke-width="0.07"/>
      <circle cx="140" cy="238" r="16" stroke-width="0.24"/>
      <circle cx="140" cy="238" r="8" stroke-width="0.14"/>
      <path d="M124 234 L130 228 M150 248 L156 242 M132 252 L126 258 M148 224 L154 218" stroke-width="0.08"/>
      <path d="M56 196 L70 196 L70 250 L64 262 L56 250 Z" stroke-width="0.2"/>
      <path d="M62 250 L70 250" stroke-width="0.1"/>
      <path d="M56 210 L70 210" stroke-width="0.08"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「然張騫鑿空，其後使往者皆稱博望侯」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一鑿穿石，石後就是西域</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　決水源</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M292 208 Q312 198 334 208 Q356 218 378 208 Q400 198 422 208 Q438 214 452 210" stroke-width="0.22"/>
      <path d="M292 220 Q312 210 334 220 Q356 230 378 220 Q400 210 422 220 Q438 226 452 222" stroke-width="0.1"/>
      <path d="M338 200 L386 200 L386 240 L338 240 Z" stroke-width="0.22"/>
      <path d="M338 208 L386 208 M338 216 L386 216 M338 224 L386 224 M338 232 L386 232" stroke-width="0.08"/>
      <path d="M356 240 L356 252 L410 272 M372 240 L372 250 L418 268" stroke-width="0.14"/>
      <path d="M366 258 L376 258 M378 266 L388 266 M392 272 L400 272" stroke-width="0.07"/>
      <path d="M330 228 Q340 234 330 240" stroke-width="0.08"/>
      <path d="M400 232 Q410 238 400 244" stroke-width="0.08"/>
    </g>
    <text x="366" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「決其水源，移之，則宛固已憂困」</text>
    <text x="366" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none"">一道渠，比雲梯有用</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　玉門之遮</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M556 158 L680 158 L680 176 L556 176 Z" stroke-width="0.24"/>
      <text x="618" y="171" text-anchor="middle" font-size="9" fill="#3B3630" stroke="none">玉門</text>
      <path d="M564 176 L564 284 M672 176 L672 284" stroke-width="0.14"/>
      <path d="M576 180 L660 180 L660 284 L576 284 Z" stroke-width="0.2"/>
      <path d="M590 188 L590 276 M604 188 L604 276 M618 188 L618 276 M632 188 L632 276 M646 188 L646 276" stroke-width="0.08"/>
      <path d="M518 240 L518 284 M560 240 L560 284" stroke-width="0.2"/>
      <path d="M510 248 L568 248 M510 260 L568 260 M510 272 L568 272" stroke-width="0.14"/>
      <path d="M510 248 L510 272 M568 248 L568 272" stroke-width="0.1"/>
      <path d="M524 260 L536 248 M544 272 L556 260" stroke-width="0.06"/>
      <path d="M526 280 L542 280" stroke-width="0.12"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「使使遮玉門，曰軍有敢入者輒斬之」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">關門閉著，門前橫一道木柵</text>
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
        {"k":"一　漢節","say":"「留騫十餘歲，與妻，有子，然騫持漢節不失。」——節是使者所持的信物，一根杖、三重旄。十三年、一百餘人出去，回來只剩他和堂邑父兩個人，而節還在他手上。這一格是全篇的骨：通西域這件事，先要有不肯放手的人。"},
        {"k":"二　蒲陶與苜蓿","say":"「宛左右以蒲陶為酒，富人藏酒至萬餘石，久者數十歲不敗。俗嗜酒，馬嗜苜蓿。漢使取其實來，於是天子始種苜蓿、蒲陶肥饒地。」——葡萄與苜蓿是跟著使者進中原的；到「離宮別觀旁盡種蒲萄、苜蓿極望」，一條路就長成了風景。"},
        {"k":"三　貳師之印","say":"「期至貳師城取善馬，故號『貳師將軍』。」——官號不是因地，是因一匹馬的所在。印是死的，號是活的；漢家把一場戰爭寫進了一個印裏。"},
    ]
    return page("三物", "列傳六十三　大宛列傳　漢節　蒲陶苜蓿　貳師之印", A_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwa"'),
                height=620, tip="三格：漢節·蒲陶苜蓿·貳師之印")


def b():
    d = [
        {"k":"一　鑿空","say":"「然張騫鑿空，其後使往者皆稱博望侯，以為質於外國，外國由此信之。」——鑿是鑿子，空是穿孔；石上開一孔，後面就是西域。這個詞是史公造的：路不是走出來的，是鑿出來的。"},
        {"k":"二　決水源","say":"「宛王城中無井，皆汲城外流水……貳師兵欲行攻郁成，恐留行而令宛益生詐，乃先至宛，決其水源，移之，則宛固已憂困。」——宛人靠城外一條水活，漢軍把水改道；四十六個字裡最要緊的不是雲梯，是渠。"},
        {"k":"三　玉門之遮","say":"「天子聞之，大怒，而使使遮玉門，曰軍有敢入者輒斬之！」——一伐宛敗歸，天子在玉門關攔住自己的兵：敢進關的就斬。門閉著，門前橫一道木柵；攔人的不是兵，是一道令。敗軍因此留在敦煌。"},
    ]
    return page("三事", "列傳六十三　大宛列傳　鑿空　決水源　玉門之遮", B_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwb"'),
                height=620, tip="三格：鑿空·決水源·玉門之遮")


FIGS = {
    "sh123-a-sanwu": a,
    "sh123-b-sanshi": b,
}
