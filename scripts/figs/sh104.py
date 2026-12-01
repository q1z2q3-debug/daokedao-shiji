# -*- coding: utf-8 -*-
"""SH104《田叔列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　赭衣之褐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M96 196 L112 190 L136 190 L152 196 L160 216 L152 226 L146 218 L148 262 L100 262 L102 218 L96 226 L88 216 Z" stroke-width="0.6"/>
      <path d="M112 190 L114 206 M136 190 L134 206" stroke-width="0.3"/>
      <path d="M104 232 Q126 238 146 232 M104 244 Q126 250 146 244" stroke-width="0.25"/>
      <circle cx="182" cy="238" r="14" stroke-width="0.8"/>
      <circle cx="182" cy="238" r="9" stroke-width="0.4"/>
      <path d="M170 228 L164 220 M194 228 L200 220" stroke-width="0.35"/>
      <path d="M164 220 L160 224 M200 220 L204 224" stroke-width="0.25"/>
      <path d="M178 251 L186 251 L186 258 L178 258 Z" stroke-width="0.4"/>
      <circle cx="182" cy="254" r="1.6" stroke-width="0.2"/>
      <path d="M88 266 L164 266" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「赭衣自髡鉗，稱王家奴」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">自己給自己上刑，才跟着王走</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　案梁之牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 284 L470 284" stroke-width="0.7"/>
      <path d="M302 246 L452 246 L452 252 L302 252 Z" stroke-width="0.7"/>
      <path d="M312 252 L310 278 M442 252 L444 278" stroke-width="0.5"/>
      <path d="M330 186 L388 186 L388 244 L330 244 Z" stroke-width="0.7"/>
      <path d="M330 192 L388 192" stroke-width="0.3"/>
      <path d="M336 194 L336 240 M344 194 L344 240 M352 194 L352 240 M360 194 L360 240 M368 194 L368 240 M376 194 L376 240 M384 194 L384 240" stroke-width="0.15"/>
      <path d="M330 206 L388 206 M330 226 L388 226" stroke-width="0.35"/>
      <path d="M400 224 L424 224 L424 244 L400 244 Z" stroke-width="0.6"/>
      <path d="M404 224 L404 216 L420 216 L420 224" stroke-width="0.5"/>
      <path d="M408 216 L408 212 L416 212 L416 216" stroke-width="0.4"/>
      <path d="M406 232 L418 232 M406 238 L414 238" stroke-width="0.2"/>
      <path d="M330 244 L388 244" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「死罪！有之」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">先認罪，再說真話</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　百金之祠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M530 284 L710 284" stroke-width="0.7"/>
      <circle cx="552" cy="258" r="8" stroke-width="0.5"/>
      <circle cx="552" cy="258" r="3" stroke-width="0.25"/>
      <circle cx="568" cy="262" r="8" stroke-width="0.5"/>
      <circle cx="568" cy="262" r="3" stroke-width="0.25"/>
      <circle cx="584" cy="257" r="8" stroke-width="0.5"/>
      <circle cx="584" cy="257" r="3" stroke-width="0.25"/>
      <path d="M544 268 L590 268" stroke-width="0.2"/>
      <path d="M604 210 L634 192 L664 210" stroke-width="0.7"/>
      <path d="M606 210 L662 210 L662 274 L606 274 Z" stroke-width="0.6"/>
      <path d="M610 210 L610 274 M658 210 L658 274" stroke-width="0.3"/>
      <path d="M624 236 L644 236 L644 274 L624 274 Z" stroke-width="0.5"/>
      <path d="M600 274 L668 274" stroke-width="0.3"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「不以百金傷先人名」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">魯人祠他，兒子不肯收這筆錢</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　暴坐苑外</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M136 200 L212 200 L212 276 L136 276 Z" stroke-width="0.6"/>
      <path d="M130 194 L218 194 L218 200 L130 200 Z" stroke-width="0.5"/>
      <path d="M158 214 L158 276 M188 214 L188 276" stroke-width="0.5"/>
      <path d="M158 214 L188 214" stroke-width="0.3"/>
      <path d="M158 248 L188 248" stroke-width="0.3"/>
      <path d="M136 214 L212 214" stroke-width="0.15"/>
      <path d="M136 276 L212 276" stroke-width="0.35"/>
      <circle cx="206" cy="156" r="8" stroke-width="0.5"/>
      <path d="M206 144 L206 138 M206 168 L206 174 M194 156 L188 156 M218 156 L224 156" stroke-width="0.25"/>
      <path d="M68 266 L112 266 L112 272 L68 272 Z" stroke-width="0.3"/>
      <circle cx="90" cy="216" r="5.5" stroke-width="0.6"/>
      <path d="M84 213 Q90 208 96 213" stroke-width="0.2"/>
      <path d="M90 222 L90 244" stroke-width="0.5"/>
      <path d="M80 226 L100 226" stroke-width="0.45"/>
      <path d="M90 244 L74 252" stroke-width="0.4"/>
      <path d="M90 244 L106 252" stroke-width="0.4"/>
      <path d="M74 252 L88 258 M106 252 L92 258" stroke-width="0.4"/>
      <path d="M72 258 L82 258 M98 258 L108 258" stroke-width="0.25"/>
      <path d="M82 230 L74 244 M74 244 L78 247" stroke-width="0.3"/>
      <path d="M98 230 L106 244 M106 244 L102 247" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「常暴坐待王苑外」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不諫一句，坐在露天地裏等</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　斷席別坐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 284 L470 284" stroke-width="0.7"/>
      <path d="M298 258 L354 258 L354 270 L298 270 Z" stroke-width="0.4"/>
      <path d="M306 258 L306 270 M316 258 L316 270 M326 258 L326 270 M336 258 L336 270 M346 258 L346 270" stroke-width="0.15"/>
      <path d="M384 258 L440 258 L440 270 L384 270 Z" stroke-width="0.4"/>
      <path d="M392 258 L392 270 M402 258 L402 270 M412 258 L412 270 M422 258 L422 270 M432 258 L432 270" stroke-width="0.15"/>
      <path d="M362 214 L369 214 L369 254 L362 254 Z" stroke-width="0.45"/>
      <path d="M364 214 L367 236 L366 254 L365 254 L364 236 Z" stroke-width="0.2"/>
      <path d="M361 208 L370 208 L370 214 L361 214 Z" stroke-width="0.4"/>
      <path d="M363 208 L368 208" stroke-width="0.15"/>
      <path d="M361 208 L361 204 M370 208 L370 204" stroke-width="0.2"/>
      <circle cx="326" cy="216" r="5.5" stroke-width="0.6"/>
      <path d="M326 222 L326 242" stroke-width="0.5"/>
      <path d="M316 226 L336 226" stroke-width="0.45"/>
      <path d="M326 242 L310 250 M310 250 L322 256" stroke-width="0.4"/>
      <path d="M326 242 L342 250 M342 250 L330 256" stroke-width="0.4"/>
      <path d="M308 256 L322 256 M330 256 L344 256" stroke-width="0.2"/>
      <path d="M318 230 L308 242 M308 242 L312 245" stroke-width="0.3"/>
      <path d="M334 230 L342 242 M342 242 L338 245" stroke-width="0.3"/>
      <circle cx="408" cy="216" r="5.5" stroke-width="0.6"/>
      <path d="M408 222 L408 242" stroke-width="0.5"/>
      <path d="M398 226 L418 226" stroke-width="0.45"/>
      <path d="M408 242 L392 250 M392 250 L404 256" stroke-width="0.4"/>
      <path d="M408 242 L424 250 M424 250 L412 256" stroke-width="0.4"/>
      <path d="M390 256 L404 256 M412 256 L426 256" stroke-width="0.2"/>
      <path d="M400 230 L390 242 M390 242 L394 245" stroke-width="0.3"/>
      <path d="M416 230 L424 242 M424 242 L420 245" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「拔刀列斷席別坐」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">割的不是席，是位置</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　閉門受節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M530 284 L710 284" stroke-width="0.7"/>
      <path d="M566 196 L566 276 M670 196 L670 276" stroke-width="0.7"/>
      <path d="M560 196 L676 196 L676 202 L560 202 Z" stroke-width="0.5"/>
      <path d="M574 206 L574 274 L612 274 L612 206 Z" stroke-width="0.6"/>
      <path d="M622 206 L622 274 L662 274 L662 206 Z" stroke-width="0.6"/>
      <path d="M590 210 L590 270 M600 210 L600 270" stroke-width="0.15"/>
      <path d="M634 210 L634 270 M644 210 L644 270" stroke-width="0.15"/>
      <path d="M568 242 L666 242" stroke-width="0.55"/>
      <path d="M568 242 L560 246 M666 242 L674 246" stroke-width="0.2"/>
      <circle cx="594" cy="230" r="3.2" stroke-width="0.4"/>
      <circle cx="642" cy="230" r="3.2" stroke-width="0.4"/>
      <path d="M566 276 L674 276" stroke-width="0.35"/>
      <path d="M690 212 L690 264" stroke-width="0.6"/>
      <path d="M690 212 L690 200" stroke-width="0.4"/>
      <path d="M690 212 L684 200 M690 212 L696 200 M690 212 L690 196" stroke-width="0.25"/>
      <path d="M685 212 L695 212" stroke-width="0.3"/>
      <path d="M684 264 L696 264" stroke-width="0.25"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「安拜受節，入，閉門不出」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">節收下了，兵沒發——這就成了罪</text>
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
        {"k": "一　赭衣之褐", "say": "「唯孟舒、田叔等十餘人赭衣自髡鉗，稱王家奴，隨趙王敖至長安。」——赭衣是囚徒穿的赤褐色衣，鉗是頸上的鐵圈。詔書說「趙有敢隨王者罪三族」，他們却自己剃髮、自己戴上鐵圈，自稱是王的家奴，跟着去了長安。這不是被罰，是自己罰自己。全篇寫「直」，第一筆就寫在衣服上：真話還沒出口，身體先站到了要站的地方。"},
        {"k": "二　案梁之牘", "say": "「景帝曰：『梁有之乎？』叔對曰：『死罪！有之。』」——牘是案卷，案上還有一方印。他先去把事查全（「具得其事」，五個字），回來才敢答這三個字。先認「死罪」，是知道自己說真話的代價；再說「有之」，是不肯替梁王遮。真話出口之後，他還有第二句：「上毋以梁事為也」——把兩難擺給皇帝，就住口了。真話說到底，決斷留給該決斷的人，這是本篇最難學的一手。"},
        {"k": "三　百金之祠", "say": "「數年，叔以官卒，魯以百金祠。少子仁不受也，曰：『不以百金傷先人名。』」——金餅三枚，祠屋一座。魯人用百金替他立祠，是敬；兒子不肯收，是守。父親一生「刻廉自喜」，死後若由別人用錢替他買名，那名就不是他的了。這一節只有兩句，却把「廉」從生前的行為，接到了死後的名聲。"},
    ]
    return page("三物", "列傳四十四　田叔列傳　赭衣之褐　案梁之牘　百金之祠", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：赭衣之褐·案梁之牘·百金之祠")


def b():
    d = [
        {"k": "一　暴坐苑外", "say": "「魯王好獵，相常從入苑中，王輒休相就館舍，相出，常暴坐待王苑外。王數使人請相休，終不休，曰：『我王暴露苑中，我獨何為就舍！』魯王以故不大出游。」——苑牆一道，門開在牆裏，太陽照着。王讓他進館舍休息，他偏坐到牆外的空地上等，坐到脚邊那張席上。一句諫也沒有，只用身體說話：你在外面曝着，我也不進屋。王請了幾次，他都不動；此後王就不大出遊了。這是最省力的一種諫——不講道理，只陪着。"},
        {"k": "二　斷席別坐", "say": "「衛將軍從此兩人過平陽主，主家令兩人與騎奴同席而食，此二子拔刀列斷席別坐。主家皆怪而惡之，莫敢呵。」——兩張席，中間一刀立着，席割成兩半，各坐一邊。他們不是不肯吃飯，是不肯坐在別人給規定的位置上。割席這兩個字，後世用來斷交；在《史記》裏，它是用來斷位置——位置斷了，人才站得住。"},
        {"k": "三　閉門受節", "say": "「太子立車北軍南門外，召任安，與節令發兵。安拜受節，入，閉門不出。」——雙門上閂，門環還在；那支節橫躺門前的階上。節是調兵的憑信，收了節就是接了令；他却把門關上。兩邊都不幫，是他給自己選的路。武帝的判詞三個字：「有兩心」。不表態，被算成兩面。門關得住，嫌疑關不住——這是任安之死，也是全篇最冷的一課。"},
    ]
    return page("三事", "列傳四十四　田叔列傳　暴坐苑外　斷席別坐　閉門受節", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：暴坐苑外·斷席別坐·閉門受節")


FIGS = {
    "sh104-a-sanwu": a,
    "sh104-b-sanshi": b,
}
