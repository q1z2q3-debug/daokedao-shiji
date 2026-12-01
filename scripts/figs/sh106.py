# -*- coding: utf-8 -*-
"""SH106《吳王濞列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　銅山之錢</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M58 282 L80 218 L92 238 L104 204 L120 246 L132 282" stroke-width="0.6"/>
      <path d="M70 262 L96 262 M86 246 L112 246 M96 230 L116 230" stroke-width="0.25"/>
      <path d="M124 282 L134 282" stroke-width="0.3"/>
      <circle cx="176" cy="242" r="20" stroke-width="0.6"/>
      <path d="M168 234 L184 234 L184 250 L168 250 Z" stroke-width="0.45"/>
      <path d="M162 222 L162 230 M190 222 L190 230 M162 254 L162 262 M190 254 L190 262" stroke-width="0.2"/>
      <path d="M148 262 L158 270" stroke-width="0.25"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「招致天下亡命者盜鑄錢」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">山海之利，即是諸侯之財政</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　博局之枰</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M348 196 L444 212 L412 262 L316 246 Z" stroke-width="0.6"/>
      <path d="M357 204 L430 216 L405 254 L330 238 Z" stroke-width="0.4"/>
      <path d="M348 196 L357 204 M444 212 L430 216 M412 262 L405 254 M316 246 L330 238" stroke-width="0.2"/>
      <circle cx="368" cy="222" r="3.4" stroke-width="0.4"/>
      <circle cx="398" cy="234" r="3.4" stroke-width="0.4"/>
      <path d="M330 276 L352 264 M338 280 L360 268 M346 282 L368 270" stroke-width="0.3"/>
      <path d="M320 272 Q380 280 440 270" stroke-width="0.2"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「引博局提吳太子，殺之」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一場棋，一句「不恭」，一條命</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　漢節之符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M574 282 L574 168" stroke-width="0.65"/>
      <circle cx="574" cy="136" r="3" stroke-width="0.35"/>
      <path d="M562 150 L586 150 L584 176 L564 176 Z" stroke-width="0.5"/>
      <path d="M563 158 L585 158 M563 166 L585 166 M564 172 L584 172" stroke-width="0.3"/>
      <path d="M574 176 L574 182" stroke-width="0.3"/>
      <path d="M568 176 L566 190 M572 176 L571 192 M576 176 L578 192 M581 176 L584 188" stroke-width="0.22"/>
      <path d="M570 282 L552 282" stroke-width="0.2"/>
      <path d="M664 250 L704 250 L704 276 L664 276 Z" stroke-width="0.5"/>
      <path d="M664 258 L704 258" stroke-width="0.25"/>
      <path d="M684 250 L684 258" stroke-width="0.2"/>
      <path d="M670 264 L670 272 M678 264 L678 272 M688 264 L688 272 M696 264 L696 272" stroke-width="0.15"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「願得王一漢節」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一節之符，一夜三萬人</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　几杖不朝</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M66 238 Q96 232 126 238" stroke-width="0.55"/>
      <path d="M72 238 L68 282 M120 238 L124 282" stroke-width="0.45"/>
      <path d="M70 246 Q96 241 122 246" stroke-width="0.25"/>
      <path d="M128 268 L208 262 L212 274 L132 278 Z" stroke-width="0.45"/>
      <path d="M134 271 L210 265" stroke-width="0.2"/>
      <path d="M146 269 L150 276 M162 268 L166 275 M178 267 L182 274 M194 266 L198 273" stroke-width="0.18"/>
      <path d="M150 282 L112 240" stroke-width="0.6"/>
      <circle cx="110" cy="237" r="2.6" stroke-width="0.35"/>
      <path d="M148 280 L154 278" stroke-width="0.2"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「賜吳王几杖，老，不朝」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">席空、几閒、杖倚：天子讓一步</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　衣朝衣斬東市</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <path d="M312 168 L444 168" stroke-width="0.5"/>
      <path d="M312 168 L312 158 L444 158 L444 168" stroke-width="0.3"/>
      <path d="M348 178 L304 236 L318 246 L340 212 L340 264 L416 264 L416 212 L438 246 L452 236 L406 178 Z" stroke-width="0.55"/>
      <path d="M348 178 L377 198 L406 178" stroke-width="0.4"/>
      <path d="M377 198 L377 236" stroke-width="0.2"/>
      <path d="M340 228 L416 228" stroke-width="0.35"/>
      <path d="M362 236 L362 262 M396 236 L396 262" stroke-width="0.18"/>
      <path d="M340 264 L340 274 M416 264 L416 274" stroke-width="0.25"/>
      <path d="M358 210 Q377 220 396 210" stroke-width="0.2"/>
      <path d="M462 280 L462 202" stroke-width="0.55"/>
      <path d="M462 214 L486 202 L492 216 Q490 228 480 232 L462 226 Z" stroke-width="0.45"/>
      <path d="M486 202 Q494 214 492 226" stroke-width="0.22"/>
      <path d="M464 218 L484 208" stroke-width="0.2"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「錯衣朝衣斬東市」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">朝服未脫，斧鉞已候</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鏦殺東越</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M526 266 Q540 260 554 266 Q568 272 582 266 M526 276 Q542 270 558 276" stroke-width="0.25"/>
      <path d="M556 278 L650 216" stroke-width="0.6"/>
      <path d="M648 218 L672 200 L654 230 Z" stroke-width="0.5"/>
      <path d="M648 218 L662 214" stroke-width="0.2"/>
      <path d="M632 228 L640 234 M628 236 L636 242" stroke-width="0.2"/>
      <path d="M690 244 L718 244 L718 264 L690 264 Z" stroke-width="0.45"/>
      <path d="M690 252 L718 252" stroke-width="0.2"/>
      <path d="M694 264 L692 282 M714 264 L716 282" stroke-width="0.25"/>
      <circle cx="704" cy="248" r="2" stroke-width="0.3"/>
      <circle cx="703" cy="248" r="2" stroke-width="0.3"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「東越即紿吳王……鏦殺吳王」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以利始，以利終；盛其頭，馳傳以聞</text>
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
        {"k": "一　銅山之錢", "say": "「吳有豫章郡銅山，濞則招致天下亡命者盜鑄錢，煮海水為鹽，以故無賦，國用富饒。」——左邊一座銅山，右邊一枚圓錢。山是私有的，錢是自己鑄的，所以「以故無賦」。**鑄錢這件事，在漢初就是僭的分寸線**：錢上不刻天子年號，刻的是吳國的手藝。亡命者來投，不是投一個王，是投一份不用納賦的日子。四十年後，這座山與這口海水，養出了二十餘萬兵。"},
        {"k": "二　博局之枰", "say": "「吳太子師傅皆楚人，輕悍，又素驕，博，爭道，不恭，皇太子引博局提吳太子，殺之。」——一張博局，兩枚棋子，六根博箸擱在案邊。殺人的兇器是「博局」本身：一方棋盤舉起來砸下去。史公不寫血，只寫「爭道」二字。**一場爭道的棋，換來二十餘年的「不朝」**；吳王之僭，從這張枰上開始。這也正是篇末「爭技發難，卒亡其本」六個字的本事。"},
        {"k": "三　漢節之符", "say": "「周丘上謁，說王曰：『臣以無能，不得待罪行閒。臣非敢求有所將，願得王一漢節，必有以報王。』王乃予之。周丘得節，夜馳入下邳……一夜得三萬人。」——長節一枝，三重旄垂下；旁邊一隻符匣。節不是兵，是名：拿着漢節的人，說話就是朝廷在說話。吳王給他這一節時，想的是「不與兵」，周丘拿它一夜得三萬。**不肯分兵的人，却分了名**；而名比兵更快。"},
    ]
    return page("三物", "列傳四十六　吳王濞列傳　銅山之錢　博局之枰　漢節之符", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：銅山之錢·博局之枰·漢節之符")


def b():
    d = [
        {"k": "一　几杖不朝", "say": "「於是天子乃赦吳使者歸之，而賜吳王几杖，老，不朝。吳得釋其罪，謀亦益解。」——一張空席，一具矮几，一枝鳩杖倚在几邊。席是給他留的，人不來；几杖是賜他的，等於承認他老。**這一讓，讓出了二十年的太平，也讓出了一個「不朝」的先例**：天子說你不必來，諸侯就真的不必來。漢廷以為是寬厚，吳王記的是一筆賬——日後起兵，賬上寫着「稱病不朝二十餘年」。"},
        {"k": "二　衣朝衣斬東市", "say": "「後十餘日，上使中尉召錯，紿載行東市。錯衣朝衣斬東市。」——衣架上掛着一襲朝衣，廣袖、垂紱，旁邊一柄斧鉞立着。人不畫，畫的是那身衣：他到死都穿着朝服。「紿」是騙，騙上車，騙到市。**為國遠慮的人，死於自己所慮的那件事**；太史公只加「衣朝衣」三字，就把「朝廷殺忠臣」與「諸侯逼朝廷」兩層都寫進去了。"},
        {"k": "三　鏦殺東越", "say": "「漢使人以利啗東越，東越即紿吳王，吳王出勞軍，即使人鏦殺吳王，盛其頭，馳傳以聞。」——江岸三疊水紋，一柄長矛斜下，一隻木匣在旁。矛是「鏦」，匣是「盛其頭」。吳王一生以利使天下亡命，最後被人以利使東越；他一生庇護亡人，最後死於一場「勞軍」的客氣。**以利始，以利終**：這是全篇最乾淨的一個閉環。"},
    ]
    return page("三事", "列傳四十六　吳王濞列傳　几杖不朝　衣朝衣斬東市　鏦殺東越", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：几杖不朝·衣朝衣斬東市·鏦殺東越")


FIGS = {
    "sh106-a-sanwu": a,
    "sh106-b-sanshi": b,
}
