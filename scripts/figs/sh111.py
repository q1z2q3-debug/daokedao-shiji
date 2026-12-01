# -*- coding: utf-8 -*-
"""SH111《衛將軍驃騎列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　大將軍印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M104 196 L186 196 L186 268 L104 268 Z" stroke-width="0.4"/>
      <path d="M112 204 L178 204 M112 212 L178 212" stroke-width="0.15"/>
      <path d="M120 196 L120 178 L170 178 L170 196" stroke-width="0.3"/>
      <path d="M128 178 Q145 164 162 178" stroke-width="0.28"/>
      <path d="M132 182 L158 182" stroke-width="0.16"/>
      <path d="M104 240 Q92 250 90 272" stroke-width="0.2"/>
      <path d="M186 244 Q200 254 202 276" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「即軍中拜車騎將軍青為大將軍」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">印送到塞上，不在朝堂給</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　武剛車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <ellipse cx="318" cy="236" rx="32" ry="32" stroke-width="0.35"/>
      <path d="M318 208 L318 264 M292 224 L344 248 M292 248 L344 224" stroke-width="0.15"/>
      <ellipse cx="318" cy="236" rx="6" ry="6" stroke-width="0.2"/>
      <path d="M330 212 L434 212 L434 254 L330 254 Z" stroke-width="0.32"/>
      <path d="M338 218 L426 218 M338 246 L426 246" stroke-width="0.15"/>
      <path d="M434 244 L468 254" stroke-width="0.25"/>
      <path d="M440 214 L440 254" stroke-width="0.2"/>
      <path d="M362 212 L362 176 M362 176 L392 186" stroke-width="0.18"/>
      <path d="M382 296 L406 296" stroke-width="0.18"/>
    </g>
    <text x="371" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「令武剛車自環為營」</text>
    <text x="371" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以車為城，以靜制動</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鞠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <ellipse cx="618" cy="232" rx="38" ry="38" stroke-width="0.38"/>
      <path d="M618 194 Q618 232 618 270" stroke-width="0.18"/>
      <path d="M580 232 Q618 214 656 232" stroke-width="0.18"/>
      <path d="M580 232 Q618 250 656 232" stroke-width="0.18"/>
      <path d="M600 197 Q618 232 600 267" stroke-width="0.15"/>
      <path d="M636 197 Q618 232 636 267" stroke-width="0.15"/>
      <path d="M672 276 L690 270 M670 268 L688 262" stroke-width="0.16"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「卒乏糧，或不能自振，而驃騎尚穿域蹋鞠」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">士兵站不起來，他在踢球</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　鉗徒之相</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M84 232 Q116 196 148 232" stroke-width="0.4"/>
      <path d="M84 232 L84 244 M148 232 L148 244" stroke-width="0.3"/>
      <path d="M84 244 L148 244" stroke-width="0.22"/>
      <path d="M84 232 L64 226 M148 232 L168 238" stroke-width="0.28"/>
      <path d="M116 196 L116 186" stroke-width="0.2"/>
      <path d="M96 258 Q116 250 136 258" stroke-width="0.18"/>
      <path d="M172 268 L188 264 M170 260 L186 256" stroke-width="0.16"/>
      <path d="M186 278 L196 270" stroke-width="0.14"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「人奴之生，得毋笞罵即足矣」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">鉗徒相之曰貴人，青笑而不信</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　治第之對</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M310 284 L310 236 M390 284 L390 236" stroke-width="0.3"/>
      <path d="M302 236 L398 236" stroke-width="0.25"/>
      <path d="M306 244 L394 244" stroke-width="0.15"/>
      <path d="M306 236 L354 198 L398 236" stroke-width="0.3"/>
      <path d="M354 198 L354 236" stroke-width="0.15"/>
      <path d="M322 216 L386 216" stroke-width="0.15"/>
      <path d="M330 226 L378 226" stroke-width="0.12"/>
      <path d="M410 284 L410 250 L444 250 L444 284" stroke-width="0.2"/>
      <path d="M404 250 L450 250" stroke-width="0.16"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「匈奴未滅，無以家為也」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">為治第而令視之，對曰無以家為</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　五侯盡奪</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M596 200 L636 200 L636 226 L596 226 Z" stroke-width="0.3"/>
      <path d="M604 200 L604 192 L628 192 L628 200" stroke-width="0.2"/>
      <path d="M596 214 L636 214" stroke-width="0.12"/>
      <path d="M540 258 L574 258 L574 282 L540 282 Z" stroke-width="0.22"/>
      <path d="M540 258 L574 282" stroke-width="0.35"/>
      <path d="M580 258 L614 258 L614 282 L580 282 Z" stroke-width="0.22"/>
      <path d="M580 258 L614 282" stroke-width="0.35"/>
      <path d="M620 258 L654 258 L654 282 L620 282 Z" stroke-width="0.22"/>
      <path d="M620 258 L654 282" stroke-width="0.35"/>
      <path d="M660 258 L694 258 L694 282 L660 282 Z" stroke-width="0.22"/>
      <path d="M660 258 L694 282" stroke-width="0.35"/>
      <path d="M566 246 L566 254" stroke-width="0.12"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「凡二十四歲而五侯盡奪」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">衛氏無為侯者</text>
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
        {"k": "一　大將軍印", "say": "「至塞，天子使使者持大將軍印，即軍中拜車騎將軍青為大將軍，諸將皆以兵屬大將軍，大將軍立號而歸。」——印是送到塞上、在軍中拜的，不是召進朝堂給的。功在軍中，拜也在軍中；這一寸分寸，寫盡漢家對邊將的客氣與防範。此後還有一次「大將軍、驃騎將軍皆為大司馬」。"},
        {"k": "二　武剛車", "say": "「大將軍令武剛車自環為營，而縱五千騎往當匈奴。」——武剛車是帶有屏障的重車，環起來就是一座移動的城。騎兵的優勢在馳突，車營的作用是把野戰變成攻城。漠北那一仗，大將軍先立一個不會被沖散的陣，再放五千騎去誘敵；等到「大風起，沙礫擊面，兩軍不相見」，車營與左右翼就一齊合攏。"},
        {"k": "三　鞠", "say": "「少而侍中，貴，不省士。其從軍，天子為遣太官齎數十乘，既還，重車餘棄粱肉，而士有饑者。其在塞外，卒乏糧，或不能自振，而驃騎尚穿域蹋鞠。」——鞠是皮革縫的實心球，「穿域」是挖地作場。士兵站不起來，主將在踢球：史公只把兩件事寫在一行裏，不評一字，而評在讀者心裏。"},
    ]
    return page("三物", "列傳五十一　衛將軍驃騎列傳　大將軍印　武剛車　鞠", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：大將軍印·武剛車·鞠")


def b():
    d = [
        {"k": "一　鉗徒之相", "say": "「青嘗從入至甘泉居室，有一鉗徒相青曰：『貴人也，官至封侯。』青笑曰：『人奴之生，得毋笞罵即足矣，安得封侯事乎！』」——鉗是套在頸上的鐵具，鉗徒是受過刑、戴着鉗的徒役。一個刑徒替一個家奴看相，說他會封侯；他笑着不信。這一節是全篇的起點：不是「日後果然封侯」，而是「當時不敢想」。"},
        {"k": "二　治第之對", "say": "「天子為治第，令驃騎視之，對曰：『匈奴未滅，無以家為也。』由此上益重愛之。」——皇帝替他造好宅第，叫他去看，他一句擋回去。九個字此後兩千年被引用最多。而《史記》在同一篇裏又記下他「重車餘棄粱肉，而士有饑者」——同一個人的兩面，史公都不刪。"},
        {"k": "三　五侯盡奪", "say": "「自衛氏興，大將軍青首封，其後枝屬為五侯。凡二十四歲而五侯盡奪，衛氏無為侯者。」——一句收盡一個家族的興衰。五枚印，一枚還在，四枚劃了斜線；「奪」不是殺，是依法收回。賞是借的，法來討債；二十四年，正好一輪。"},
    ]
    return page("三事", "列傳五十一　衛將軍驃騎列傳　鉗徒之相　治第之對　五侯盡奪", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：鉗徒之相·治第之對·五侯盡奪")


FIGS = {
    "sh111-a-sanwu": a,
    "sh111-b-sanshi": b,
}
