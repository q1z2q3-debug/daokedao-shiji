# -*- coding: utf-8 -*-
"""SH072《穰侯列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　相國之印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <rect x="96" y="268" width="92" height="16" stroke-width="1"/>
      <rect x="108" y="210" width="68" height="58" stroke-width="1.2"/>
      <path d="M118 224 L166 224 M118 240 L162 240 M118 256 L166 256" stroke-width="0.45"/>
      <rect x="130" y="190" width="24" height="20" stroke-width="0.9"/>
      <circle cx="142" cy="200" r="4" stroke-width="0.5"/>
      <path d="M176 216 Q196 240 188 268" stroke-width="0.8"/>
      <path d="M172 220 Q190 242 182 264" stroke-width="0.4"/>
    </g>
    <text x="142" y="182" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">相國</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「穰侯為相國，將兵攻魏」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">四次拜相，一枚印</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　封邑之泥</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <rect x="308" y="248" width="120" height="40" stroke-width="1"/>
      <rect x="302" y="238" width="132" height="12" stroke-width="1"/>
      <path d="M310 262 L426 262" stroke-width="0.4"/>
      <ellipse cx="368" cy="232" rx="19" ry="11" stroke-width="1.1"/>
      <path d="M359 227 L377 227 M359 237 L377 237" stroke-width="0.5"/>
      <path d="M366 224 L366 240 M361 228 L372 236" stroke-width="0.4"/>
      <path d="M318 238 Q310 250 314 262" stroke-width="0.5"/>
      <path d="M418 238 Q426 250 422 262" stroke-width="0.5"/>
    </g>
    <text x="368" y="212" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">封泥</text>
    <text x="444" y="272" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">匣</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「封魏冉於穰，復益封陶」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">穰是食邑，陶是私產</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　三足之鼎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M590 240 Q618 230 646 240" stroke-width="1.3"/>
      <path d="M590 240 L598 266 Q618 274 638 266 L646 240" stroke-width="1.3"/>
      <path d="M596 248 Q618 255 640 248" stroke-width="0.4"/>
      <path d="M592 240 L585 231 L589 223 L598 234" stroke-width="0.9"/>
      <path d="M644 240 L651 231 L647 223 L638 234" stroke-width="0.9"/>
      <path d="M601 267 L595 286 M619 273 L619 287 M637 267 L643 286" stroke-width="1"/>
      <path d="M591 286 L599 286 M615 287 L623 287 M639 286 L647 286" stroke-width="0.6"/>
    </g>
    <text x="618" y="208" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">鼎</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「於是穰侯之富，富於王室」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">重器在私家，就是僭</text>
  </g>
</svg>
</div>
<div style="max-width:820px;margin:0 auto">
<div id="note" style="padding:10px 12px;border-top:1px solid #B9B1A3;border-bottom:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　伊闕之兵</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M44 288 L74 228 L104 288" stroke-width="1"/>
      <path d="M178 288 L208 228 L238 288" stroke-width="1"/>
      <rect x="112" y="216" width="10" height="72" stroke-width="0.9"/>
      <rect x="158" y="216" width="10" height="72" stroke-width="0.9"/>
      <rect x="106" y="206" width="68" height="8" stroke-width="1.1"/>
      <path d="M140 288 L140 238" stroke-width="1.1"/>
      <path d="M140 220 L147 238 L133 238 Z" stroke-width="0.9"/>
      <path d="M140 244 L158 244 L163 248 L158 252 L140 252" stroke-width="0.9"/>
    </g>
    <text x="146" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">伊闕</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「魏冉舉白起……敗之伊闕」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一將舉，二十四萬人落地</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　七仞之城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <rect x="308" y="238" width="144" height="50" stroke-width="1.1"/>
      <path d="M308 238 L308 228 L322 228 L322 238 L336 238 L336 228 L350 228 L350 238 L364 238 L364 228 L378 228 L378 238 L392 238 L392 228 L406 228 L406 238 L420 238 L420 228 L434 228 L434 238 L452 238" stroke-width="0.8"/>
      <path d="M308 250 L452 250 M308 260 L452 260 M308 270 L452 270 M308 280 L452 280" stroke-width="0.35"/>
      <path d="M324 238 L324 288 M352 238 L352 288 M380 238 L380 288 M408 238 L408 288 M436 238 L436 288" stroke-width="0.3"/>
    </g>
    <text x="380" y="212" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">七仞</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「三十萬之眾守梁七仞之城」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">城不可拔，說者只提一個地名</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　出關之車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M530 288 L530 222 L578 222 L578 288" stroke-width="1"/>
      <path d="M525 222 L583 222" stroke-width="1.3"/>
      <rect x="542" y="234" width="22" height="54" stroke-width="0.8"/>
      <circle cx="560" cy="262" r="2.6" stroke-width="0.5"/>
      <path d="M542 234 L542 288" stroke-width="0.4"/>
      <circle cx="614" cy="272" r="12" stroke-width="1"/>
      <circle cx="662" cy="272" r="12" stroke-width="1"/>
      <path d="M602 272 L626 272 M614 260 L614 284 M607 264 L621 280 M621 264 L607 280" stroke-width="0.3"/>
      <path d="M650 272 L674 272 M662 260 L662 284 M655 264 L669 280 M669 264 L655 280" stroke-width="0.3"/>
      <rect x="608" y="228" width="60" height="34" stroke-width="1"/>
      <path d="M614 236 L662 236 M614 246 L658 246" stroke-width="0.4"/>
      <path d="M600 262 L700 262" stroke-width="0.7"/>
    </g>
    <text x="554" y="212" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">關</text>
    <text x="638" y="220" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">輜車</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「穰侯出關，輜車千乘有餘」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">出門之時，一車一車地數</text>
  </g>
</svg>
</div>
<div style="max-width:820px;margin:0 auto">
<div id="note" style="padding:10px 12px;border-top:1px solid #B9B1A3;border-bottom:1px solid #B9B1A3;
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
        {"k": "一　相國之印", "say": "「昭王三十二年，穰侯為相國，將兵攻魏，走芒卯，入北宅，遂圍大梁。」……「乃免相國。」"},
        {"k": "二　封邑之泥", "say": "「乃封魏冉於穰，復益封陶，號曰穰侯。」……「秦復收陶為郡。」"},
        {"k": "三　三足之鼎", "say": "「於是穰侯之富，富於王室。」……「穰侯出關，輜車千乘有餘。」"},
    ]
    return page("三物", "列傳十二　穰侯列傳　相國之印　封邑之泥　三足之鼎", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：相國之印·封邑之泥·三足之鼎")


def b():
    d = [
        {"k": "一　伊闕之兵", "say": "「昭王十四年，魏冉舉白起，使代向壽將而攻韓、魏，敗之伊闕，斬首二十四萬，虜魏將公孫喜。」"},
        {"k": "二　七仞之城", "say": "「臣聞魏氏悉其百縣勝甲以上戍大梁，臣以為不下三十萬。以三十萬之眾守梁七仞之城，臣以為湯、武復生，不易攻也。」"},
        {"k": "三　出關之車", "say": "「穰侯出關，輜車千乘有餘。穰侯卒於陶，而因葬焉。秦復收陶為郡。」"},
    ]
    return page("三事", "列傳十二　穰侯列傳　伊闕之兵　七仞之城　出關之車", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：伊闕之兵·七仞之城·出關之車")


FIGS = {
    "sh072-a-sanwu": a,
    "sh072-b-sanshi": b,
}
