# -*- coding: utf-8 -*-
"""SH103《萬石張叔列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　朝服之笥</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M66 202 L206 202 L206 276 L66 276 Z" stroke-width="0.8"/>
      <path d="M62 190 L210 186 L210 202 L62 206 Z" stroke-width="0.7"/>
      <path d="M100 206 L100 276 M172 206 L172 276" stroke-width="0.3"/>
      <path d="M92 232 L108 232 L108 246 L92 246 Z" stroke-width="0.5"/>
      <circle cx="100" cy="239" r="2" stroke-width="0.25"/>
      <path d="M100 226 L100 232" stroke-width="0.25"/>
      <path d="M136 190 L136 178" stroke-width="0.4"/>
      <path d="M122 178 L150 178 L150 168 L122 168 Z" stroke-width="0.6"/>
      <path d="M126 168 Q136 158 146 168" stroke-width="0.5"/>
      <path d="M130 168 L130 162 M136 168 L136 160 M142 168 L142 162" stroke-width="0.25"/>
      <path d="M118 178 L154 178" stroke-width="0.3"/>
      <path d="M124 178 L120 194 M148 178 L152 194" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「必朝服見之，不名」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">子孫回家，他先換上朝服</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　六劍之盛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 284 L470 284" stroke-width="0.7"/>
      <path d="M306 224 L454 224 L450 278 L310 278 Z" stroke-width="0.8"/>
      <path d="M306 238 L454 238" stroke-width="0.3"/>
      <path d="M330 196 L330 208 M326 208 L336 208 M330 212 L330 268 M330 244 L326 244 M330 258 L326 258" stroke-width="0.9"/>
      <circle cx="330" cy="193" r="1.8" stroke-width="0.3"/>
      <path d="M354 190 L354 203 M350 203 L360 203 M354 207 L354 268 M354 240 L350 240 M354 256 L350 256" stroke-width="0.9"/>
      <circle cx="354" cy="187" r="1.8" stroke-width="0.3"/>
      <path d="M378 186 L378 199 M374 199 L384 199 M378 203 L378 268 M378 236 L374 236 M378 254 L374 254" stroke-width="0.9"/>
      <circle cx="378" cy="183" r="1.8" stroke-width="0.3"/>
      <path d="M402 186 L402 199 M398 199 L408 199 M402 203 L402 268 M402 236 L398 236 M402 254 L398 254" stroke-width="0.9"/>
      <circle cx="402" cy="183" r="1.8" stroke-width="0.3"/>
      <path d="M426 190 L426 203 M422 203 L432 203 M426 207 L426 268 M426 240 L422 240 M426 256 L422 256" stroke-width="0.9"/>
      <circle cx="426" cy="187" r="1.8" stroke-width="0.3"/>
      <path d="M448 196 L448 208 M444 208 L454 208 M448 212 L448 268 M448 244 L444 244 M448 258 L444 258" stroke-width="0.9"/>
      <circle cx="448" cy="193" r="1.8" stroke-width="0.3"/>
      <path d="M310 262 L450 262" stroke-width="0.15"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「劍尚盛，未嘗服也」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">六次賞賜，一次沒用過</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　封獄之牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M530 284 L710 284" stroke-width="0.7"/>
      <path d="M544 262 L678 262 L678 270 L544 270 Z" stroke-width="0.4"/>
      <path d="M562 200 L660 200 L660 254 L562 254 Z" stroke-width="0.8"/>
      <path d="M578 204 L578 250 M594 204 L594 250 M610 204 L610 250 M626 204 L626 250 M642 204 L642 250" stroke-width="0.25"/>
      <path d="M554 216 L668 216 M554 238 L668 238" stroke-width="0.45"/>
      <path d="M554 216 Q548 222 552 228 M668 216 Q674 222 670 228" stroke-width="0.25"/>
      <path d="M554 238 Q548 244 552 250 M668 238 Q674 244 670 250" stroke-width="0.25"/>
      <path d="M611 194 L611 226 M611 226 L611 258" stroke-width="0.35"/>
      <circle cx="611" cy="226" r="8" stroke-width="0.6"/>
      <circle cx="611" cy="226" r="2.5" stroke-width="0.3"/>
      <path d="M606 219 L602 213 M616 219 L620 213 M606 233 L602 239 M616 233 L620 239" stroke-width="0.25"/>
      <path d="M548 276 L682 276" stroke-width="0.15"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「有可卻，卻之；不可者，涕泣而封之」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">封泥壓下去之前，先哭一場</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　對案不食</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M58 226 L140 226 L140 233 L58 233 Z" stroke-width="0.55"/>
      <path d="M66 233 L66 276 M132 233 L132 276" stroke-width="0.45"/>
      <path d="M74 226 Q80 217 86 226" stroke-width="0.4"/>
      <path d="M78 222 L82 222" stroke-width="0.15"/>
      <path d="M100 226 Q106 217 112 226" stroke-width="0.4"/>
      <path d="M104 222 L108 222" stroke-width="0.15"/>
      <path d="M150 258 L218 258 L218 268 L150 268 Z" stroke-width="0.4"/>
      <path d="M158 258 L158 268 M170 258 L170 268 M182 258 L182 268 M194 258 L194 268 M206 258 L206 268" stroke-width="0.15"/>
      <circle cx="176" cy="196" r="5.5" stroke-width="0.6"/>
      <path d="M170 193 Q176 188 182 193" stroke-width="0.2"/>
      <path d="M176 202 L176 208" stroke-width="0.4"/>
      <path d="M164 212 L188 212" stroke-width="0.5"/>
      <path d="M176 208 L176 236" stroke-width="0.5"/>
      <path d="M166 214 L146 230 M146 230 L148 234" stroke-width="0.4"/>
      <path d="M186 214 L196 232 M196 232 L192 235" stroke-width="0.4"/>
      <path d="M176 236 L158 246 M158 246 L170 260" stroke-width="0.45"/>
      <path d="M158 246 L156 252" stroke-width="0.3"/>
      <path d="M178 236 L192 246 M192 246 L180 260" stroke-width="0.4"/>
      <path d="M177 260 L185 260" stroke-width="0.25"/>
      <path d="M148 246 L152 246" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「為便坐，對案不食」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不動聲色的那頓飯，比罵重</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　身自浣滌</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 284 L470 284" stroke-width="0.7"/>
      <path d="M374 246 Q408 237 442 246 Q408 255 374 246" stroke-width="0.6"/>
      <path d="M374 246 Q377 274 408 277 Q439 274 442 246" stroke-width="0.6"/>
      <path d="M382 250 Q408 258 434 250" stroke-width="0.25"/>
      <path d="M392 256 L390 250 M404 258 L404 250 M418 256 L420 250" stroke-width="0.15"/>
      <circle cx="336" cy="198" r="5.5" stroke-width="0.6"/>
      <path d="M330 195 Q336 190 342 195" stroke-width="0.2"/>
      <path d="M336 204 L336 210" stroke-width="0.4"/>
      <path d="M326 214 L346 214" stroke-width="0.5"/>
      <path d="M336 210 L336 234" stroke-width="0.5"/>
      <path d="M330 216 L366 240 M366 240 L362 244" stroke-width="0.4"/>
      <path d="M344 218 L372 243 M372 243 L368 247" stroke-width="0.35"/>
      <path d="M336 234 L352 248 M352 248 L344 264" stroke-width="0.45"/>
      <path d="M340 264 L350 264" stroke-width="0.3"/>
      <path d="M332 236 L348 250 M348 250 L348 264" stroke-width="0.35"/>
      <path d="M343 264 L353 264" stroke-width="0.25"/>
      <path d="M464 192 L464 276" stroke-width="0.5"/>
      <path d="M446 192 L482 188" stroke-width="0.4"/>
      <path d="M446 194 L480 192 L474 232 L464 240 L448 232 Z" stroke-width="0.5"/>
      <path d="M456 196 L456 236 M470 196 L470 232" stroke-width="0.2"/>
      <path d="M456 276 L470 276" stroke-width="0.2"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「取親中帬廁牏，身自浣滌」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">洗的是貼身之布，不讓父親知道</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　涕泣封獄</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M530 284 L710 284" stroke-width="0.7"/>
      <path d="M596 266 L678 266 L678 274 L596 274 Z" stroke-width="0.4"/>
      <path d="M612 240 L662 240 L662 266 L612 266 Z" stroke-width="0.7"/>
      <path d="M612 250 L662 250" stroke-width="0.5"/>
      <path d="M620 254 L620 264 M630 254 L630 264 M642 254 L642 264 M652 254 L652 264" stroke-width="0.2"/>
      <circle cx="637" cy="257" r="3.6" stroke-width="0.4"/>
      <path d="M634 254 L630 250 M640 254 L644 250 M634 260 L630 264 M640 260 L644 264" stroke-width="0.25"/>
      <path d="M556 276 L556 252" stroke-width="0.5"/>
      <circle cx="556" cy="241" r="5.5" stroke-width="0.6"/>
      <path d="M550 238 Q556 233 562 238" stroke-width="0.2"/>
      <path d="M552 246 L550 251 M560 246 L562 251" stroke-width="0.2"/>
      <path d="M556 247 L556 264" stroke-width="0.45"/>
      <path d="M548 268 L564 268" stroke-width="0.45"/>
      <path d="M546 276 L552 276 M560 276 L566 276" stroke-width="0.25"/>
      <path d="M562 256 L578 250 M562 260 L578 258" stroke-width="0.35"/>
      <path d="M580 248 L592 246 L594 262 L582 264 Z" stroke-width="0.4"/>
      <path d="M584 250 L590 250 M584 256 L590 256" stroke-width="0.15"/>
      <path d="M594 262 L606 258" stroke-width="0.3"/>
      <path d="M600 274 L604 282" stroke-width="0.15"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「不得已，為涕泣面對而封之」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一個治刑名的人，封判決前先哭</text>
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
        {"k": "一　朝服之笥", "say": "「子孫為小吏，來歸謁，萬石君必朝服見之，不名。」——笥是盛衣之箱。孫子做了小吏，回家見他，他先去箱裏取出朝服穿上，再出來見，而且不叫名字。家是最不必講禮的地方，他把禮做在家裏：不是給朝廷看，是給自己看。全篇寫萬石君，用的多是這種「無人處照樣做」的事——賜食到家必稽首俯伏，燕居必冠，過宮門必下車趨。"},
        {"k": "二　六劍之盛", "say": "「先帝賜臣劍凡六，劍不敢奉詔。」上曰：「劍，人之所施易，獨至今乎？」綰曰：「具在。」上使取六劍，劍尚盛，未嘗服也。」——六把劍，六次賞賜，都還在鞘裏。劍是拿來用的東西，人人換來換去，他一次沒用。這不是吝，是把恩寵原封收着：受賜而不消費，是訥的另一種寫法。同一個人，郎官有罪他代受，有功他讓給別的將領——分謗讓功，與藏劍是同一副心。"},
        {"k": "三　封獄之牘", "say": "「上具獄事，有可卻，卻之；不可者，不得已，為涕泣面對而封之。其愛人如此。」——牘是文書，封泥壓下去，判決就定了一個人的生死。張歐治的是刑名之學，本該最冷；他卻把能退的都退回去，退不掉的，哭着當面封上。太史公只補四個字：「其愛人如此。」——把「不得已」三個字寫成一個動作，比任何仁政之論都重。"},
    ]
    return page("三物", "列傳四十三　萬石張叔列傳　朝服之笥　六劍之盛　封獄之牘", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：朝服之笥·六劍之盛·封獄之牘")


def b():
    d = [
        {"k": "一　對案不食", "say": "「子孫有過失，不譙讓，為便坐，對案不食。然後諸子相責，因長老肉袒固謝罪，改之，乃許。」——案上擺着飯，人坐在旁邊，不動筷。不罵一句，不責一聲，全家的空氣就變了。這一家的刑罰是「不食」：石慶醉歸不下車，父親不吃飯，結果舉族肉袒。以沉默施教，比以聲色施教更難，因為它要求施教的人先管住自己。"},
        {"k": "二　身自浣滌", "say": "「每五日洗沐歸謁親，入子舍，竊問侍者，取親中帬廁牏，身自浣滌，復與侍者，不敢令萬石君知，以為常。」——洗的是父親的貼身衣物與便器之布。這種事有僕人可以代勞，他不代；而且不讓父親知道。孝到了「不敢令知」，才不是表演。全篇最細的一筆，也是全篇最重的一筆：他的孝，是背着他父親做的。"},
        {"k": "三　涕泣封獄", "say": "「自歐為吏，未嘗言案人，專以誠長者處官。官屬以為長者，亦不敢大欺。」——一個御史大夫，職權就是糾察，他卻從不說要辦誰。屬下知道他是長者，小處許欺，大處不敢。這是他與「酷吏」的分界：不是不能辦，是不肯輕易辦。判決書封上之前那一場哭，就是他一生「不肅而成，不嚴而治」的注腳。"},
    ]
    return page("三事", "列傳四十三　萬石張叔列傳　對案不食　身自浣滌　涕泣封獄", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：對案不食·身自浣滌·涕泣封獄")


FIGS = {
    "sh103-a-sanwu": a,
    "sh103-b-sanshi": b,
}
