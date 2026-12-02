# -*- coding: utf-8 -*-
"""SH126《滑稽列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　冠纓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M104 222 L104 186 Q105 166 142 161 Q179 166 180 186 L180 222" stroke-width="0.26"/>
      <path d="M104 222 Q142 226 180 222" stroke-width="0.12"/>
      <path d="M104 229 Q142 233 180 229" stroke-width="0.12"/>
      <path d="M124 229 Q122 190 131 164" stroke-width="0.09"/>
      <path d="M142 229 Q142 186 142 162" stroke-width="0.09"/>
      <path d="M160 229 Q162 190 153 164" stroke-width="0.09"/>
      <path d="M110 229 Q102 250 100 278" stroke-width="0.2"/>
      <path d="M174 229 Q181 244 183 255" stroke-width="0.2"/>
      <path d="M183 255 L177 258 M183 255 L187 259 M183 255 L179 262" stroke-width="0.07"/>
      <path d="M146 279 L174 279" stroke-width="0.12"/>
      <path d="M150 277 L150 281 M154 277 L154 281 M170 277 L170 281" stroke-width="0.06"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「淳于髡仰天大笑，冠纓索絕」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">笑得冠帶都斷了：這是他諫人的起手式</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　斗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M340 240 L400 240 Q398 278 370 278 Q342 278 340 240" stroke-width="0.26"/>
      <path d="M340 240 L400 240" stroke-width="0.12"/>
      <path d="M400 244 L438 226" stroke-width="0.16"/>
      <circle cx="441" cy="224" r="4" stroke-width="0.12"/>
      <path d="M352 252 L388 252" stroke-width="0.08"/>
      <path d="M348 264 L392 264" stroke-width="0.06"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「臣飲一斗亦醉，一石亦醉」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">量酒的器，也是量人的尺</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　楯</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M566 236 L594 246 L594 282 L566 282 Z" stroke-width="0.1"/>
      <path d="M566 236 L650 236 L676 246 L594 246" stroke-width="0.22"/>
      <path d="M594 246 L594 282 L676 282 L676 246" stroke-width="0.2"/>
      <path d="M600 258 L670 258" stroke-width="0.07"/>
      <path d="M617 180 Q635 172 653 180 L653 238 Q635 248 617 238 Z" stroke-width="0.26"/>
      <circle cx="635" cy="200" r="8" stroke-width="0.12"/>
      <path d="M625 186 L625 228 M645 186 L645 228" stroke-width="0.06"/>
      <path d="M596 160 L590 150 M614 156 L609 146 M634 156 L639 146 M652 162 L658 152" stroke-width="0.08"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「置酒而天雨，陛楯者皆沾寒」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一場雨，把守台階的人澆成了話題</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　題湊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M70 190 L212 190 L212 276 L70 276 Z" stroke-width="0.22"/>
      <path d="M76 196 L206 196 L206 270 L76 270 Z" stroke-width="0.1"/>
      <path d="M80 200 L98 200 L98 216 L80 216 Z M100 200 L118 200 L118 216 L100 216 Z M120 200 L138 200 L138 216 L120 216 Z M140 200 L158 200 L158 216 L140 216 Z M160 200 L178 200 L178 216 L160 216 Z M180 200 L198 200 L198 216 L180 216 Z" stroke-width="0.14"/>
      <path d="M80 220 L98 220 L98 236 L80 236 Z M100 220 L118 220 L118 236 L100 236 Z M120 220 L138 220 L138 236 L120 236 Z M140 220 L158 220 L158 236 L140 236 Z M160 220 L178 220 L178 236 L160 236 Z M180 220 L198 220 L198 236 L180 236 Z" stroke-width="0.14"/>
      <path d="M80 240 L98 240 L98 256 L80 256 Z M100 240 L118 240 L118 256 L100 256 Z M160 240 L178 240 L178 256 L160 256 Z M180 240 L198 240 L198 256 L180 256 Z" stroke-width="0.14"/>
      <path d="M122 240 L156 240 L156 264 L122 264 Z" stroke-width="0.2"/>
      <path d="M130 246 L148 246 M130 254 L148 254" stroke-width="0.08"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「楩楓豫章為題湊」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">把馬葬成人君，才讓王自己看見荒唐</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　壟灶</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M342 283 L342 250 Q380 242 418 250 L418 283" stroke-width="0.26"/>
      <path d="M342 283 L418 283" stroke-width="0.12"/>
      <path d="M356 283 Q380 258 404 283" stroke-width="0.2"/>
      <path d="M352 283 Q380 254 408 283" stroke-width="0.08"/>
      <path d="M364 283 Q380 266 396 283" stroke-width="0.08"/>
      <path d="M372 282 L378 271 L372 263" stroke-width="0.12"/>
      <path d="M386 282 L392 271 L386 263" stroke-width="0.12"/>
      <path d="M354 210 Q380 201 406 210" stroke-width="0.14"/>
      <path d="M354 210 Q354 244 380 245 Q406 244 406 210" stroke-width="0.24"/>
      <path d="M352 210 L408 210" stroke-width="0.1"/>
      <path d="M360 216 L360 240 M400 216 L400 240" stroke-width="0.06"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「以壟灶為槨，銅歷為棺」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">最後，馬葬在人的肚子裏</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　漆城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M578 282 L578 222 L590 222 L590 210 L604 210 L604 222 L620 222 L620 210 L634 210 L634 222 L648 222 L648 210 L662 210 L662 222 L672 222 L672 282" stroke-width="0.22"/>
      <path d="M578 282 L672 282" stroke-width="0.12"/>
      <path d="M582 246 L668 246 M582 264 L668 264" stroke-width="0.08"/>
      <path d="M528 262 L532 234 L556 234 L560 262 Z" stroke-width="0.2"/>
      <path d="M530 234 L558 234" stroke-width="0.1"/>
      <path d="M532 234 Q544 222 556 234" stroke-width="0.14"/>
      
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「漆城蕩蕩，寇來不能上」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">順著說，說到他自己也笑</text>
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
        {"k":"一　冠纓","say":"「淳于髡仰天大笑，冠纓索絕。」——奉王命去趙請救兵，帶的禮薄；他不說王吝嗇，只笑得冠帶都斷了。一根纓斷了，話也就說成了。"},
        {"k":"二　斗","say":"「臣飲一斗亦醉，一石亦醉。」——斗與石是量酒的器，也是量人的尺。同一個人的酒量，在一斗與一石之間變了十倍；他量的不是酒，是場合、是關係、是「極」。"},
        {"k":"三　楯","say":"「置酒而天雨，陛楯者皆沾寒。」——楯是守殿階的衛士手裏那面盾。一場雨，一群人在階下淋著，天子在上頭喝酒；優旃的一句自嘲，就是從這面楯旁邊冒出來的。"},
    ]
    return page("三物", "列傳六十五　滑稽列傳　冠纓　斗　楯", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"dwa"'),
                height=620, tip="三格：冠纓·斗·楯")


def b():
    d = [
        {"k":"一　題湊","say":"「楩楓豫章為題湊」——題湊是槨外壘木，木頭都朝內，是天子之制。優孟把葬馬的規格一層層推到人君，就是要讓莊王自己看見：一匹馬的葬禮，怎能用木頭堆成一座山。"},
        {"k":"二　壟灶","say":"「以壟灶為槨，銅歷為棺……葬之於人腹腸。」——前一段是人君之禮，這一段是灶與釜。同一個「葬」字，前頭莊嚴，後頭一句笑話；「葬於腹腸」六字，把厚葬全解了。"},
        {"k":"三　漆城","say":"「漆城蕩蕩，寇來不能上。即欲就之，易為漆耳，顧難為蔭室。」——先替他想好處，再輕輕一句「難為蔭室」：漆要陰乾，哪有那麼大的陰房。二世一笑，事就停了；這是順說的效力。"},
    ]
    return page("三事", "列傳六十五　滑稽列傳　題湊　壟灶　漆城", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"dwb"'),
                height=620, tip="三格：題湊·壟灶·漆城")


FIGS = {
    "sh126-a-sanwu": a,
    "sh126-b-sanshi": b,
}
