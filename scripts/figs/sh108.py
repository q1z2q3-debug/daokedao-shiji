# -*- coding: utf-8 -*-
"""SH108《韓長孺列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　死灰之爐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M76 282 L84 222 L188 222 L196 282" stroke-width="0.55"/>
      <path d="M84 222 L188 222" stroke-width="0.3"/>
      <path d="M96 282 L100 246 L172 246 L176 282" stroke-width="0.35"/>
      <path d="M100 250 L172 250" stroke-width="0.2"/>
      <path d="M104 262 L168 262 M106 272 L166 272" stroke-width="0.2"/>
      <path d="M118 276 Q130 268 142 276 Q152 272 160 276" stroke-width="0.25"/>
      <path d="M128 246 Q116 234 130 220 Q144 208 132 194 Q126 186 130 178" stroke-width="0.28"/>
      <path d="M142 246 Q150 236 144 226 Q138 216 144 206" stroke-width="0.2"/>
      <path d="M92 240 L100 236 M176 240 L168 236" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「死灰獨不復然乎？」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">灰裏那一點火，是自己的</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　魯縞之矢</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M316 196 L316 282" stroke-width="0.35"/>
      <path d="M420 196 L420 282" stroke-width="0.35"/>
      <path d="M310 192 L426 192 L426 200 L310 200 Z" stroke-width="0.35"/>
      <path d="M318 200 L318 276 M336 198 L334 278 M354 200 L354 274 M372 198 L372 276 M390 200 L388 274 M408 198 L408 276" stroke-width="0.18"/>
      <path d="M316 276 Q340 282 364 276 Q388 282 410 276" stroke-width="0.25"/>
      <path d="M436 250 L488 250" stroke-width="0.35"/>
      <path d="M436 250 L448 250" stroke-width="0.3"/>
      <path d="M436 242 Q424 250 436 258" stroke-width="0.3"/>
      <path d="M436 242 L436 258" stroke-width="0.2"/>
      <path d="M440 246 L440 254" stroke-width="0.15"/>
      <path d="M474 246 L488 250 M474 254 L488 250" stroke-width="0.25"/>
      <path d="M462 244 L462 256" stroke-width="0.2"/>
    </g>
    <text x="371" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「彊弩之極，矢不能穿魯縞」</text>
    <text x="371" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不是不勁，是到了末</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　馬邑之烽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M560 282 L566 190 L628 190 L634 282" stroke-width="0.55"/>
      <path d="M566 214 L628 214 M566 244 L630 244" stroke-width="0.22"/>
      <path d="M556 186 L638 186 L638 178 L556 178 Z" stroke-width="0.35"/>
      <path d="M568 178 L576 164 M588 178 L594 162 M606 178 L612 164 M624 178 L616 164" stroke-width="0.3"/>
      <path d="M566 176 L626 176" stroke-width="0.25"/>
      <path d="M590 174 L586 160 L594 168 L598 156 L600 172" stroke-width="0.28"/>
      <path d="M600 172 Q606 164 602 156" stroke-width="0.2"/>
      <path d="M646 282 L646 262 L694 262 L694 282" stroke-width="0.35"/>
      <path d="M646 262 L646 254 L654 254 L654 262 M660 262 L660 254 L668 254 L668 262 M674 262 L674 254 L682 254 L682 262 M688 262 L688 254 L694 254 L694 262" stroke-width="0.25"/>
      <path d="M662 282 L662 270 L674 270 L674 282" stroke-width="0.2"/>
      <path d="M650 276 L656 276" stroke-width="0.15"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「徒見畜牧於野，不見一人」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">三十萬人的伏，敗於空</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　堂下之泣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M60 190 L96 190 L96 264 L60 264 Z" stroke-width="0.3"/>
      <path d="M64 196 L92 196 M64 210 L92 210 M64 224 L92 224 M64 238 L92 238" stroke-width="0.15"/>
      <path d="M60 264 Q72 268 84 264 Q90 262 96 264" stroke-width="0.2"/>
      <path d="M142 266 L196 266 L196 274 L142 274 Z" stroke-width="0.3"/>
      <circle cx="176" cy="222" r="5.5" stroke-width="0.4"/>
      <path d="M176 227 L176 252" stroke-width="0.4"/>
      <path d="M164 252 L188 252" stroke-width="0.35"/>
      <path d="M168 252 L164 266 M184 252 L188 266" stroke-width="0.3"/>
      <path d="M170 236 L160 246 M182 236 L192 246" stroke-width="0.3"/>
      <circle cx="112" cy="250" r="5.5" stroke-width="0.4"/>
      <path d="M112 255 L114 272" stroke-width="0.4"/>
      <path d="M104 272 L124 272" stroke-width="0.35"/>
      <path d="M106 272 L100 280 M120 272 L126 280" stroke-width="0.3"/>
      <path d="M112 260 L100 258" stroke-width="0.25"/>
      <path d="M100 258 L104 248 M100 258 L106 264" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「見大長公主而泣曰」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不辯事，先替王哭</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　谷中之伏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M282 284 L306 210 L322 226 L338 190 L352 284" stroke-width="0.5"/>
      <path d="M398 284 L414 200 L430 222 L446 196 L470 284" stroke-width="0.5"/>
      <path d="M306 210 L322 226 M414 200 L430 222 M446 196 L430 222" stroke-width="0.2"/>
      <path d="M352 284 L398 284" stroke-width="0.25"/>
      <path d="M362 272 L362 240 M362 240 L354 240 M362 240 L370 240 L366 236" stroke-width="0.28"/>
      <path d="M376 276 L376 244 M376 244 L368 244 M376 244 L384 244 L380 240" stroke-width="0.28"/>
      <path d="M390 270 L390 238 M390 238 L382 238 M390 238 L398 238 L394 234" stroke-width="0.28"/>
      <path d="M356 282 L368 282 L368 286 L356 286 Z" stroke-width="0.2"/>
      <path d="M384 282 L396 282 L396 286 L384 286 Z" stroke-width="0.2"/>
      <path d="M340 276 L340 244" stroke-width="0.3"/>
      <path d="M340 244 L356 248 L340 254" stroke-width="0.3"/>
      <path d="M338 280 L342 280" stroke-width="0.15"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「匿馬邑旁谷中」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">二十餘萬人，藏在山縫裏</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　壁中之七百</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M524 282 L528 230 L604 230 L608 282" stroke-width="0.55"/>
      <path d="M528 230 L536 222 L600 222 L604 230" stroke-width="0.3"/>
      <path d="M528 244 L608 244 M528 258 L609 258 M528 272 L610 272" stroke-width="0.18"/>
      <path d="M556 282 L556 258 L572 258 L572 282" stroke-width="0.3"/>
      <circle cx="640" cy="240" r="5.5" stroke-width="0.4"/>
      <path d="M640 245 L638 268" stroke-width="0.4"/>
      <path d="M630 268 L648 268" stroke-width="0.35"/>
      <path d="M634 268 L630 282 M646 268 L650 282" stroke-width="0.3"/>
      <path d="M636 250 L620 240 L610 212" stroke-width="0.35"/>
      <path d="M610 212 L602 216 M610 212 L614 220" stroke-width="0.2"/>
      <path d="M664 282 L674 252 M670 282 L680 252 M676 282 L686 252" stroke-width="0.3"/>
      <path d="M666 270 L688 270" stroke-width="0.2"/>
      <path d="M660 282 L696 282" stroke-width="0.2"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「安國壁乃有七百餘人」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">守了三十年，守剩七百</text>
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
        {"k": "一　死灰之爐", "say": "「其後安國坐法抵罪，蒙獄吏田甲辱安國。安國曰：『死灰獨不復然乎？』田甲曰：『然即溺之。』」——爐裏一堆灰，灰上兩縷未熄的煙。此話說在最低處，却不是狠話，是留門：**現在的你辱我，不等於永遠的你辱我**。居無何，漢使拜他為梁內史，「起徒中為二千石」，田甲亡走。灰還在那裏，火已復燃——而他做的第一件事，是笑一句「可溺矣」，然後「卒善遇之」。度量與狠話，從來可以同時在一個人身上。"},
        {"k": "二　魯縞之矢", "say": "「且彊弩之極，矢不能穿魯縞；沖風之末，力不能漂鴻毛。非初不勁，末力衰也。擊之不便，不如和親。」——一架素帛垂着，一支矢停在它前面。魯縞是魯地最薄的絹，強弩之末却穿不過它。這不是怯，是算術：算千里轉輸之費，算「虜以全制其敝」之勢，算弩末風末那口氣。**漢家第一次對匈奴的國策，就定在這兩句話上**——群臣多附安國，上許和親。"},
        {"k": "三　馬邑之烽", "say": "「未至馬邑百餘里，行掠鹵，徒見畜牧於野，不見一人。單于怪之，攻烽燧，得武州尉史。」——土築的烽臺，臺上一蓬火，臺下幾堆柴。二十餘萬人匿在谷裏，野上却空得只剩牲畜；單于一見「不見一人」，疑心就起，攻下烽燧抓到尉史，一問而知「漢兵數十萬伏馬邑下」，曰「幾為漢所賣」，引兵還。**一場三十萬人的伏，敗於一個「没人」。**"},
    ]
    return page("三物", "列傳四十八　韓長孺列傳　死灰之爐　魯縞之矢　馬邑之烽", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：死灰之爐·魯縞之矢·馬邑之烽")


def b():
    d = [
        {"k": "一　堂下之泣", "say": "「韓安國為梁使，見大長公主而泣曰：『何梁王為人子之孝，為人臣之忠，太后曾弗省也？』」——左邊一扇帷，右邊一張席，兩人對坐，一人以袖掩面。他不先辯事，先哭：哭是給人臺階，讓太后有地方下。哭完再說功（七國反時「惟梁最親為難」）、說情（「一言泣數行下，跪送臣等六人」）、說怕（「太后宮車即晏駕，大王尚誰攀乎」）。**三樣說完，太后喜、帝免冠、梁使厚賜**。"},
        {"k": "二　谷中之伏", "say": "「當是時，漢伏兵車騎材官二十餘萬，匿馬邑旁谷中。……御史大夫韓安國為護軍將軍，諸將皆屬護軍。」——兩山夾一谷，谷中幾支戈尖露在草上，底下是藏着的人。這一格畫的是「匿」：看不見兵，只看見戈。護軍者不專一路而統諸路，正是他一生的位置——**秤擺在那裏，等一個肯等秤的人**。"},
        {"k": "三　壁中之七百", "say": "「安國壁乃有七百餘人，出與戰，不勝，復入壁。匈奴虜略千餘人及畜產而去。」——土築的壁，壁上一道門，門外一卒持戈，壁後一堆柴。他上書說「匈奴遠去，方田作時，請且罷軍屯」，罷了一個多月，匈奴大入，營裏只剩七百人，出去打了一場，敗回牆裏。**二十餘萬没打成，七百人打了一場**——數字的對照，就是命運的對照。"},
    ]
    return page("三事", "列傳四十八　韓長孺列傳　堂下之泣　谷中之伏　壁中之七百", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：堂下之泣·谷中之伏·壁中之七百")


FIGS = {
    "sh108-a-sanwu": a,
    "sh108-b-sanshi": b,
}
