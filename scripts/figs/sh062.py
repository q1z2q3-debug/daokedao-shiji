# -*- coding: utf-8 -*-
"""SH062《管晏列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="gya" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　分財</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M78 262 L78 232 Q78 224 88 224 L132 224 Q142 226 142 236 L142 262" stroke-width="1"/>
      <path d="M78 236 L142 236" stroke-width="0.6"/>
      <path d="M86 224 L86 214 Q110 206 134 214 L134 224" stroke-width="0.7"/>
      <path d="M78 246 Q110 252 142 246" stroke-width="0.3"/>
      <path d="M170 262 L170 240 Q170 232 180 232 L216 232 Q224 234 224 244 L224 262" stroke-width="0.9"/>
      <path d="M170 244 L224 244" stroke-width="0.5"/>
      <path d="M178 232 L178 224 Q198 218 216 224 L216 232" stroke-width="0.6"/>
      <path d="M92 258 L104 258 M104 252 L104 264" stroke-width="0.6"/>
      <path d="M182 256 L192 256 M187 250 L187 262" stroke-width="0.5"/>
    </g>
    <text x="110" y="206" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">多自與</text>
    <text x="197" y="206" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">鮑叔不以我為貪</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">嘗與鮑叔賈，分財利多自與</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">知我貧也</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　檻車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M300 262 L300 210 L440 210 L440 262 L300 262" stroke-width="1.1"/>
      <path d="M300 232 L440 232" stroke-width="0.5"/>
      <path d="M316 210 L316 262 M336 210 L336 262 M356 210 L356 262 M376 210 L376 262 M396 210 L396 262 M416 210 L416 262" stroke-width="0.4"/>
      <circle cx="322" cy="272" r="8"/><circle cx="322" cy="272" r="2"/>
      <circle cx="418" cy="272" r="8"/><circle cx="418" cy="272" r="2"/>
      <path d="M440 236 L460 230 M460 230 L466 234" stroke-width="0.6"/>
      <path d="M338 186 L364 186 L360 172 L338 172 Z" stroke-width="0.7"/>
      <path d="M356 210 L356 186" stroke-width="0.6"/>
    </g>
    <text x="370" y="204" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">囚</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">管仲囚焉，鮑叔遂進管仲</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">以身下之，子孫世祿於齊十餘世</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　反坫</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M556 288 L556 250 L684 250 L684 288" stroke-width="1"/>
      <path d="M556 250 L568 242 L672 242 L684 250" stroke-width="0.7"/>
      <path d="M580 242 L580 224 L660 224 L660 242" stroke-width="0.9"/>
      <path d="M572 224 L668 224 L662 214 L578 214 Z" stroke-width="0.9"/>
      <path d="M580 224 L580 236 M660 224 L660 236" stroke-width="0.4"/>
      <path d="M596 214 L596 204 L644 204 L644 214" stroke-width="0.6"/>
      <path d="M596 204 Q620 196 644 204" stroke-width="0.5"/>
      <path d="M568 262 L672 262" stroke-width="0.4"/>
    </g>
    <text x="620" y="192" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">三歸　反坫</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">管仲富擬於公室，有三歸、反坫</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">齊人不以為侈</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="gyb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　左驂</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M74 254 Q70 242 80 240 L132 240 Q148 244 150 258 L150 274 Q150 282 142 282 L82 282 Q74 278 74 268 Z" stroke-width="1.1"/>
      <path d="M74 260 L58 250 L54 258" stroke-width="0.9"/>
      <path d="M58 250 L50 240 M62 252 L58 242" stroke-width="0.5"/>
      <path d="M80 282 L80 288 M92 284 L92 288 M134 284 L134 288 M146 282 L146 288" stroke-width="0.5"/>
      <path d="M150 244 L162 240" stroke-width="0.4"/>
      <path d="M166 250 L200 250 L204 262 L170 262 Z" stroke-width="0.7"/>
      <path d="M170 262 L170 288 M200 262 L200 288" stroke-width="0.3"/>
      <path d="M180 244 L180 232 M194 244 L194 236" stroke-width="0.4"/>
    </g>
    <text x="112" y="232" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">左驂</text>
    <text x="186" y="228" font-size="7" fill="#7C6D5C" text-anchor="middle" stroke="none">贖</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">越石父賢，在縲紲中</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">解左驂贖之，載歸</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　大蓋</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M330 262 L330 240 L436 240 L436 262 L330 262" stroke-width="1"/>
      <path d="M338 240 L338 226 L428 226 L428 240" stroke-width="0.8"/>
      <path d="M362 226 L362 210" stroke-width="0.7"/>
      <path d="M348 210 Q362 196 376 210" stroke-width="0.9"/>
      <path d="M348 210 L336 216 M376 210 L388 216" stroke-width="0.5"/>
      <circle cx="348" cy="274" r="8"/><circle cx="348" cy="274" r="2"/>
      <circle cx="418" cy="274" r="8"/><circle cx="418" cy="274" r="2"/>
      <path d="M436 246 L456 240 L460 246" stroke-width="0.5"/>
    </g>
    <text x="362" y="190" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">擁大蓋　策駟馬</text>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">其夫為相御，意氣揚揚甚自得</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">其妻請去：「今子長八尺，乃為人僕御」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　伏尸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.2">
      <path d="M520 288 L716 288" stroke-width="0.7"/>
      <path d="M552 288 L704 288 L698 274 L558 274 Z" stroke-width="1"/>
      <path d="M572 288 L572 274 M684 288 L684 274" stroke-width="0.4"/>
      <path d="M664 274 L664 266 L604 266" stroke-width="1"/>
      <circle cx="670" cy="268" r="5"/>
      <path d="M664 272 L650 278" stroke-width="0.5"/>
      <path d="M596 262 L596 250 L632 250 L632 262" stroke-width="0.7"/>
      <path d="M596 250 L590 240 M632 250 L638 240" stroke-width="0.4"/>
      <circle cx="586" cy="246" r="4.5"/>
      <path d="M590 250 Q602 236 620 244" stroke-width="0.9"/>
      <path d="M592 254 L584 266 M600 254 L604 266" stroke-width="0.5"/>
      <path d="M620 246 L650 262" stroke-width="0.6"/>
    </g>
    <text x="690" y="240" font-size="8" fill="#8C2E23" text-anchor="middle" stroke="none">莊公之尸</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">晏子伏莊公尸哭之，成禮然後去</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「進思盡忠，退思補過」</text>
  </g>
</svg>
<div id="note" style="margin-top:8px;padding:10px 14px;border-top:1px solid #B9B1A3;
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
        {"k": "一　分财", "say": "管仲夷吾者，颍上人也。少时常与鲍叔牙游，鲍叔知其贤。管仲贫困，常欺鲍叔，鲍叔终善遇之，不以为言。已而鲍叔事齐公子小白，管仲事公子纠。及小白立为桓公，公子纠死，管仲囚焉。鲍叔遂进管仲。管仲曰：「吾始困时，尝与鲍叔贾，分财利多自与，鲍叔不以我为贪，知我贫也。」"},
        {"k": "二　槛车", "say": "管仲囚焉，鲍叔遂进管仲。鲍叔既进管仲，以身下之。子孙世禄于齐，有封邑者十余世，常为名大夫。天下不多管仲之贤而多鲍叔能知人也。"},
        {"k": "三　反坫", "say": "管仲富拟于公室，有三归、反坫，齐人不以为侈。管仲卒，齐国遵其政，常强于诸侯。后百余年而有晏子焉。"},
    ]
    return page("三物", "列传二　管晏列传　分財　檻車　反坫", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"gya"'),
                height=620, tip="三格：分财·囚·三归反坫")


def b():
    d = [
        {"k": "一　左骖", "say": "越石父贤，在缧绁中。晏子出，遭之涂，解左骖赎之，载归。弗谢，入闺。久之，越石父请绝。晏子戄然，摄衣冠谢曰：「婴虽不仁，免子于厄，何子求绝之速也？」石父曰：「吾闻君子诎于不知己而信于知己者。」"},
        {"k": "二　大盖", "say": "晏子为齐相，出，其御之妻从门闲而窥其夫。其夫为相御，拥大盖，策驷马，意气扬扬甚自得也。既而归，其妻请去。夫问其故。妻曰：「晏子长不满六尺，身相齐国，名显诸侯。今者妾观其出，志念深矣，常有以自下者。今子长八尺，乃为人仆御，然子之意自以为足，妾是以求去也。」"},
        {"k": "三　伏尸", "say": "方晏子伏庄公尸哭之，成礼然后去，岂所谓「见义不为无勇」者邪？至其谏说，犯君之颜，此所谓「进思尽忠，退思补过」者哉！假令晏子而在，余虽为之执鞭，所忻慕焉。"},
    ]
    return page("三事", "列传二　管晏列传　左驂　大蓋　伏尸", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"gyb"'),
                height=620, tip="三格：左骖赎贤·拥盖自得·伏尸成礼")


FIGS = {
    "sh062-a-sanwu": a,
    "sh062-b-sanshi": b,
}
