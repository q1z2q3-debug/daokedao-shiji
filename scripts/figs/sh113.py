# -*- coding: utf-8 -*-
"""SH113《南越列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　黃屋左纛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <ellipse cx="128" cy="248" rx="26" ry="26" stroke-width="0.32"/>
      <path d="M128 226 L128 270 M108 234 L148 262 M108 262 L148 234" stroke-width="0.14"/>
      <ellipse cx="128" cy="248" rx="5" ry="5" stroke-width="0.18"/>
      <path d="M150 216 L200 216 L200 248 L150 248 Z" stroke-width="0.3"/>
      <path d="M156 222 L194 222 M156 242 L194 242" stroke-width="0.12"/>
      <path d="M200 242 L216 252" stroke-width="0.24"/>
      <path d="M100 194 Q128 174 156 194" stroke-width="0.34"/>
      <path d="M100 194 L100 214 M156 194 L156 214" stroke-width="0.2"/>
      <path d="M128 180 L128 214" stroke-width="0.16"/>
      <path d="M100 198 Q128 182 156 198" stroke-width="0.12"/>
      <path d="M76 152 L76 268" stroke-width="0.26"/>
      <path d="M76 158 L54 168 L54 186 L76 178" stroke-width="0.24"/>
      <path d="M54 174 Q44 180 40 190" stroke-width="0.16"/>
      <path d="M60 178 Q52 184 48 194" stroke-width="0.14"/>
      <path d="M76 262 L84 268" stroke-width="0.12"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃乘黃屋左纛，稱制」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">天子的車蓋與旗，他都有了</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　關市鐵器</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M300 218 L362 218" stroke-width="0.28"/>
      <path d="M300 218 Q300 258 331 258 Q362 258 362 218" stroke-width="0.3"/>
      <path d="M300 218 Q292 218 292 208 Q292 202 300 204" stroke-width="0.2"/>
      <path d="M362 218 Q370 218 370 208 Q370 202 362 204" stroke-width="0.2"/>
      <path d="M331 258 Q331 264 326 266" stroke-width="0.12"/>
      <path d="M312 230 L350 230" stroke-width="0.12"/>
      <path d="M392 190 L412 190 L412 234 L402 248 L392 234 Z" stroke-width="0.24"/>
      <path d="M396 196 L408 196" stroke-width="0.1"/>
      <path d="M398 190 L398 178 L406 178 L406 190" stroke-width="0.16"/>
      <ellipse cx="402" cy="174" rx="4" ry="4" stroke-width="0.14"/>
      <path d="M384 262 L404 262 L394 278 Z" stroke-width="0.22"/>
      <path d="M394 272 L378 254" stroke-width="0.18"/>
      <path d="M378 254 L372 250" stroke-width="0.1"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「有司請禁南越關市鐵器」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">禁一項鐵，逼出一個皇帝</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　剖符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M522 284 L714 284" stroke-width="0.7"/>
      <path d="M560 168 L600 168 L600 272 L560 272 Z" stroke-width="0.3"/>
      <path d="M604 168 L644 168 L644 272 L604 272 Z" stroke-width="0.3"/>
      <path d="M600 186 L610 192 L600 200 L610 206 L600 214 L610 220 L600 228" stroke-width="0.2"/>
      <path d="M560 190 L588 190 M560 212 L588 212 M560 240 L588 240" stroke-width="0.12"/>
      <path d="M612 190 L640 190 M612 212 L640 212 M612 240 L640 240" stroke-width="0.12"/>
      <path d="M566 178 Q580 176 594 178" stroke-width="0.1"/>
      <path d="M612 178 Q626 176 640 178" stroke-width="0.1"/>
      <path d="M568 258 L582 258 M618 258 L632 258" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「與剖符通使」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一符分二，各執其半</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　任囂託國</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M54 284 L214 284" stroke-width="0.7"/>
      <path d="M74 210 L156 210 L156 258 L74 258" stroke-width="0.3"/>
      <path d="M74 258 L74 272 M156 258 L156 272" stroke-width="0.22"/>
      <path d="M74 218 L156 218" stroke-width="0.1"/>
      <path d="M80 210 Q88 202 98 210" stroke-width="0.18"/>
      <ellipse cx="88" cy="204" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M94 208 L146 208" stroke-width="0.26"/>
      <path d="M96 222 L146 222" stroke-width="0.2"/>
      <path d="M94 226 Q120 216 146 226" stroke-width="0.12"/>
      <ellipse cx="186" cy="176" rx="5.5" ry="5.5" stroke-width="0.3"/>
      <path d="M186 182 L186 226" stroke-width="0.3"/>
      <path d="M178 226 L194 226" stroke-width="0.24"/>
      <path d="M182 226 L180 264 M190 226 L192 264" stroke-width="0.26"/>
      <path d="M186 190 L164 202" stroke-width="0.24"/>
      <path d="M164 202 L156 200" stroke-width="0.1"/>
      <path d="M186 190 L200 210" stroke-width="0.2"/>
      <path d="M158 194 L176 194 L176 208 L158 208 Z" stroke-width="0.16"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「此亦一州之主也，可以立國」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">病且死，召龍川令授郡</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　置酒謀誅</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M304 204 L416 204 L416 258 L304 258 Z" stroke-width="0.26"/>
      <path d="M304 210 L416 210 M304 252 L416 252" stroke-width="0.1"/>
      <ellipse cx="428" cy="222" rx="4.6" ry="4.6" stroke-width="0.24"/>
      <path d="M428 227 L428 244" stroke-width="0.2"/>
      <path d="M424 244 L422 258 M432 244 L434 258" stroke-width="0.18"/>
      <ellipse cx="440" cy="232" rx="4.6" ry="4.6" stroke-width="0.24"/>
      <path d="M440 237 L440 252" stroke-width="0.18"/>
      <path d="M436 252 L434 264 M444 252 L446 264" stroke-width="0.16"/>
      <ellipse cx="360" cy="268" rx="4.6" ry="4.6" stroke-width="0.24"/>
      <path d="M360 273 L360 286" stroke-width="0.18"/>
      <ellipse cx="360" cy="194" rx="4.6" ry="4.6" stroke-width="0.24"/>
      <path d="M360 199 L360 214" stroke-width="0.18"/>
      <ellipse cx="292" cy="228" rx="4.6" ry="4.6" stroke-width="0.24"/>
      <path d="M292 233 L292 250" stroke-width="0.2"/>
      <path d="M288 250 L286 266 M296 250 L298 266" stroke-width="0.18"/>
      <ellipse cx="282" cy="236" rx="4.6" ry="4.6" stroke-width="0.24"/>
      <path d="M282 241 L282 256" stroke-width="0.18"/>
      <path d="M320 248 L320 216 L314 208 L326 208 L320 216" stroke-width="0.22"/>
      <path d="M336 238 L352 238" stroke-width="0.12"/>
      <path d="M336 246 L350 246" stroke-width="0.1"/>
    </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「欲鏦嘉以矛，王止太後」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">使者東鄉　太后南鄉　王北鄉　相西鄉</text>
  </g>
    <text x="370" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「欲鏦嘉以矛，王止太後」</text>
    <text x="370" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">使者東鄉　太后南鄉　王北鄉　相西鄉</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　夜亡入海</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M530 212 L602 212 L602 284 L530 284" stroke-width="0.28"/>
      <path d="M530 212 L530 200 L542 200 L542 212 M554 212 L554 200 L566 200 L566 212 M578 212 L578 200 L590 200 L590 212" stroke-width="0.2"/>
      <path d="M536 232 L596 232" stroke-width="0.1"/>
      <path d="M556 212 L548 194 L562 204 L556 186 L566 204 L560 194 L574 200" stroke-width="0.2"/>
      <path d="M566 212 L560 200 M576 212 L580 200" stroke-width="0.12"/>
      <path d="M616 270 Q640 282 674 262" stroke-width="0.3"/>
      <path d="M616 270 L674 262" stroke-width="0.14"/>
      <path d="M646 268 L646 210" stroke-width="0.22"/>
      <path d="M646 212 L670 220 L646 230" stroke-width="0.18"/>
      <ellipse cx="634" cy="262" rx="4" ry="4" stroke-width="0.22"/>
      <ellipse cx="652" cy="260" rx="4" ry="4" stroke-width="0.22"/>
      <ellipse cx="668" cy="258" rx="3.6" ry="3.6" stroke-width="0.2"/>
      <path d="M690 200 L700 200 M690 210 L702 208" stroke-width="0.12"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「呂嘉、建德夜與其屬數百人亡入海」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以船西去，五世九十三歲而國亡</text>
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
        {"k": "一　黃屋左纛", "say": "「佗因此以兵威邊，財物賂遺閩越、西甌、駱，役屬焉，東西萬餘里。乃乘黃屋左纛，稱制，與中國侔。」——黃屋是天子車上的黃繒車蓋，左纛是插在車衡左邊的犛牛尾大旗。這兩件東西一上身，「與中國侔」四個字就成立了。而文帝一封信到，他又「去帝制黃屋左纛」——一頂車蓋，裝上去是皇帝，取下來是藩臣。"},
        {"k": "二　關市鐵器", "say": "「高后時，有司請禁南越關市鐵器。」——只是不賣鐵。而趙佗的反應是自尊為南越武帝、發兵攻長沙邊邑。鐵釜、鐵刀、鐵犁，是南方的農具與炊具；斷了鐵，等於斷了南越的生活。一項貿易禁令，換一個皇帝稱號：這筆帳，漢家後來用文帝的三件軟事才算平。"},
        {"k": "三　剖符", "say": "「漢十一年，遣陸賈因立佗為南越王，與剖符通使，和集百越，毋為南邊患害，與長沙接境。」——符是竹木做的信物，一分為二，漢與南越各執一半，合起來才算數。一個剛打完仗的帝國，用一劈兩半的竹片承認了一個割據的國；而這半片符，傳了五世九十三歲。"},
    ]
    return page("三物", "列傳五十三　南越列傳　黃屋左纛　關市鐵器　剖符", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：黃屋左纛·關市鐵器·剖符")


def b():
    d = [
        {"k": "一　任囂託國", "say": "「至二世時，南海尉任囂病且死，召龍川令趙佗語曰……且番禺負山險，阻南海，東西數千里，頗有中國人相輔，此亦一州之主也，可以立國。郡中長吏無足與言者，故召公告之。」——床上一人，床邊一人，中間一紙書。南越九十三年的國，就從這一張病榻上遞了出去。"},
        {"k": "二　置酒謀誅", "say": "「使者皆東鄉，太后南鄉，王北鄉，相嘉、大臣皆西鄉，侍坐飲。嘉弟為將，將卒居宮外。」——一張方席，四邊四種人；太后當眾問「相君苦不便者，何也」，是想借漢使的刀。使者「狐疑相杖」，没人敢動；太后抓起矛，王按住。南越的國運，就在這一按。"},
        {"k": "三　夜亡入海", "say": "「會暮，樓船攻敗越人，縱火燒城。」「呂嘉、建德已夜與其屬數百人亡入海，以船西去。」——城上起火，數百人上船向西。三個頭，一條船，一堵燒着的城牆；此後「五世九十三歲而國亡焉」，九個郡名代替了一個國。"},
    ]
    return page("三事", "列傳五十三　南越列傳　任囂託國　置酒謀誅　夜亡入海", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：任囂託國·置酒謀誅·夜亡入海")


FIGS = {
    "sh113-a-sanwu": a,
    "sh113-b-sanshi": b,
}
