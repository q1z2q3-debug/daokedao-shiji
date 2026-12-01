# -*- coding: utf-8 -*-
"""SH073《白起王翦列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　武安君之印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <rect x="98" y="270" width="88" height="14" stroke-width="1"/>
      <rect x="110" y="216" width="64" height="54" stroke-width="1.2"/>
      <path d="M120 228 L164 228 M120 243 L160 243 M120 256 L164 256" stroke-width="0.45"/>
      <rect x="132" y="198" width="20" height="18" stroke-width="0.9"/>
      <circle cx="142" cy="207" r="3.6" stroke-width="0.5"/>
    </g>
    <text x="142" y="190" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">武安君</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「秦以郢為南郡，白起遷為武安君」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">封君之印，戰場上換來的</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　六十萬之符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <rect x="330" y="222" width="100" height="46" stroke-width="1.2"/>
      <path d="M380 222 L374 232 L386 242 L376 252 L386 262 L380 268" stroke-width="0.8"/>
      <path d="M340 234 L364 234 M340 246 L364 246 M340 258 L356 258" stroke-width="0.4"/>
      <path d="M396 234 L420 234 M396 246 L420 246 M396 258 L414 258" stroke-width="0.4"/>
      <path d="M330 222 L330 268 M430 222 L430 268" stroke-width="0.5"/>
      <path d="M352 210 L352 222 M408 210 L408 222" stroke-width="0.4"/>
    </g>
    <text x="380" y="204" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">虎符</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「王翦曰：非六十萬人不可」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">符在君手一半，在將手一半</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　田宅之券</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <rect x="562" y="212" width="112" height="76" stroke-width="1.2"/>
      <path d="M562 212 L570 204 L578 212 L586 204 L594 212 L602 204 L610 212 L618 204 L626 212 L634 204 L642 212 L650 204 L658 212 L666 204 L674 212" stroke-width="0.7"/>
      <path d="M578 226 L658 226 M578 240 L652 240 M578 254 L658 254 M578 268 L640 268" stroke-width="0.45"/>
      <path d="M618 226 L618 288" stroke-width="0.35"/>
    </g>
    <text x="618" y="196" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">券</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「請園池為子孫業耳」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">券不是貪，是把柄</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　長平之壁</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <rect x="96" y="240" width="92" height="48" stroke-width="1.1"/>
      <path d="M96 240 L96 232 L108 232 L108 240 L120 240 L120 232 L132 232 L132 240 L144 240 L144 232 L156 232 L156 240 L168 240 L168 232 L180 232 L180 240" stroke-width="0.8"/>
      <path d="M96 252 L188 252 M96 264 L188 264 M96 276 L188 276" stroke-width="0.35"/>
      <path d="M52 212 Q76 226 90 240" stroke-width="0.9"/>
      <path d="M90 240 L80 236 M90 240 L86 230" stroke-width="0.7"/>
      <path d="M232 212 Q208 226 194 240" stroke-width="0.9"/>
      <path d="M194 240 L204 236 M194 240 L198 230" stroke-width="0.7"/>
    </g>
    <text x="142" y="186" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">絕道</text>
    <text x="140" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「二萬五千人絕趙軍後，五千騎絕趙壁間」</text>
    <text x="140" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不戰其鋒，先斷其脈</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　邯鄲之城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <rect x="330" y="236" width="100" height="52" stroke-width="1.1"/>
      <path d="M330 236 L330 228 L342 228 L342 236 L354 236 L354 228 L366 228 L366 236 L378 236 L378 228 L390 228 L390 236 L402 236 L402 228 L414 228 L414 236 L430 236" stroke-width="0.8"/>
      <path d="M330 248 L430 248 M330 260 L430 260 M330 272 L430 272" stroke-width="0.35"/>
      <path d="M330 262 L322 262 M430 262 L438 262" stroke-width="0.4"/>
      <path d="M292 240 L322 240 M288 240 L296 236 L296 244 Z" stroke-width="0.7"/>
      <path d="M468 240 L438 240 M472 240 L464 236 L464 244 Z" stroke-width="0.7"/>
      <path d="M300 214 L312 232 M460 214 L448 232" stroke-width="0.5"/>
    </g>
    <text x="380" y="204" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">邯鄲</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" text-anchor="middle" stroke="none">「邯鄲實未易攻也，且諸侯救日至」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" text-anchor="middle" stroke="none">看見不能打，就不打</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　杜郵之亭</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M538 288 L538 248 M598 288 L598 248" stroke-width="1"/>
      <path d="M530 248 L606 248" stroke-width="1.1"/>
      <path d="M532 242 L568 214 L604 242" stroke-width="0.9"/>
      <path d="M544 288 L592 288" stroke-width="0.4"/>
      <path d="M642 202 L642 256 M652 202 L652 256" stroke-width="1"/>
      <path d="M642 202 L647 190 L652 202" stroke-width="1"/>
      <path d="M636 256 L658 256" stroke-width="1.1"/>
      <path d="M647 256 L647 282" stroke-width="1.1"/>
      <circle cx="647" cy="284" r="4" stroke-width="0.7"/>
    </g>
    <text x="576" y="208" font-size="9" fill="#8C2E23" text-anchor="middle" stroke="none">杜郵</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「秦王乃使使者賜之劍，自裁」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">十里的路，走完四十年</text>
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
        {"k": "一　武安君之印", "say": "「秦以郢为南郡。白起迁为武安君。」……「白起所为秦战胜攻取者七十余城。」"},
        {"k": "二　六十万之符", "say": "「王翦曰：『非六十万人不可。』……于是王翦将兵六十万人，始皇自送至灞上。」"},
        {"k": "三　田宅之券", "say": "「王翦曰：『为大王将，有功终不得封侯，故及大王之向臣，臣亦及时以请园池为子孙业耳。』」"},
    ]
    return page("三物", "列傳十三　白起王翦列傳　武安君之印　六十萬之符　田宅之券", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：武安君之印·六十萬之符·田宅之券")


def b():
    d = [
        {"k": "一　長平之壁", "say": "「而秦奇兵二万五千人绝赵军后，又一军五千骑绝赵壁间，赵军分而为二，粮道绝。」"},
        {"k": "二　邯鄲之城", "say": "「武安君言曰：『邯郸实未易攻也。且诸侯救日至……今秦虽破长平军，而秦卒死者过半，国内空。』」"},
        {"k": "三　杜郵之亭", "say": "「武安君既行，出咸阳西门十里，至杜邮……秦王乃使使者赐之剑，自裁。」"},
    ]
    return page("三事", "列傳十三　白起王翦列傳　長平之壁　邯鄲之城　杜郵之亭", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：長平之壁·邯鄲之城·杜郵之亭")


FIGS = {
    "sh073-a-sanwu": a,
    "sh073-b-sanshi": b,
}
