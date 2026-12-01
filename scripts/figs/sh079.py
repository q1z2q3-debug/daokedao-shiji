# -*- coding: utf-8 -*-
"""SH079《范雎蔡泽列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　簀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M60 254 L188 254"/>
      <path d="M60 282 L188 282"/>
      <path d="M60 254 L60 282"/>
      <path d="M64 262 L184 262" stroke-width="0.5"/>
      <path d="M64 274 L184 274" stroke-width="0.5"/>
      <path d="M84 252 L84 284" stroke-width="0.9"/>
      <path d="M150 252 L150 284" stroke-width="0.9"/>
      <path d="M84 252 L92 248 M84 284 L92 288" stroke-width="0.5"/>
      <path d="M150 252 L158 248 M150 284 L158 288" stroke-width="0.5"/>
      <path d="M188 250 Q206 250 206 266 Q206 282 188 282"/>
      <path d="M188 258 Q198 258 198 266 Q198 274 188 274" stroke-width="0.9"/>
      <path d="M92 262 L92 274 M104 262 L104 274 M116 262 L116 274 M128 262 L128 274 M140 262 L140 274" stroke-width="0.25"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「卷以簀，置廁中」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一个人被卷成一件东西</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　綈袍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 288 L478 288" stroke-width="0.7"/>
      <path d="M352 222 L352 288 L408 288 L408 222"/>
      <path d="M352 222 L380 244 L408 222"/>
      <path d="M360 226 L380 242" stroke-width="0.8"/>
      <path d="M352 222 L320 238 L314 282 L342 282 L346 244"/>
      <path d="M408 222 L440 238 L446 282 L418 282 L414 244"/>
      <path d="M316 282 L316 276 M324 282 L324 276 M332 282 L332 276 M338 282 L338 276" stroke-width="0.5"/>
      <path d="M422 282 L422 276 M430 282 L430 276 M438 282 L438 276 M444 282 L444 276" stroke-width="0.5"/>
      <path d="M354 262 L406 262" stroke-width="0.9"/>
      <path d="M352 288 L352 281 M360 288 L360 281 M368 288 L368 281 M376 288 L376 281 M384 288 L384 281 M392 288 L392 281 M400 288 L400 281 M408 288 L408 281" stroke-width="0.5"/>
      <path d="M336 254 L340 270 M424 254 L420 270" stroke-width="0.35"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「取其一綈袍以賜之」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一件旧袍，买了一颗人头</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　相印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L732 288" stroke-width="0.7"/>
      <path d="M588 240 L648 240 L648 274 L588 274"/>
      <path d="M588 240 L622 240 L622 248" stroke-width="0.5"/>
      <path d="M602 240 L606 222 L630 222 L634 240"/>
      <path d="M606 222 L630 222" stroke-width="1.2"/>
      <path d="M602 234 L634 234" stroke-width="0.4"/>
      <path d="M592 254 L644 254" stroke-width="0.35"/>
    </g>
    <text x="618" y="270" text-anchor="middle" font-size="16" fill="#1B1A17" stroke="none">相</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「應侯因謝病請歸相印」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">两方印，一进一出</text>
  </g>
</svg>
<div id="note" style="padding:10px 12px;border-top:1px solid #B9B1A3;border-bottom:1px solid #B9B1A3;
 font-size:13px;line-height:1.9;min-height:96px;color:#3B3630"></div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lzb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　湖上匿車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 288 L240 288" stroke-width="0.7"/>
      <path d="M64 248 L126 248 L126 276 L64 276"/>
      <path d="M64 258 L126 258" stroke-width="0.4"/>
      <circle cx="78" cy="280" r="9"/>
      <circle cx="112" cy="280" r="9"/>
      <circle cx="78" cy="280" r="1.6" stroke-width="0.6"/>
      <circle cx="112" cy="280" r="1.6" stroke-width="0.6"/>
      <path d="M126 262 L146 268" stroke-width="0.9"/>
      <circle cx="100" cy="240" r="4.5"/>
      <path d="M100 245 L100 256 M92 256 L108 256" stroke-width="0.9"/>
      <path d="M152 254 L186 254"/>
      <path d="M186 254 L192 240 L200 242" stroke-width="1"/>
      <path d="M156 254 L154 278 M166 254 L165 278 M178 254 L177 278 M186 254 L187 278" stroke-width="0.9"/>
      <path d="M152 254 L146 248" stroke-width="0.8"/>
      <circle cx="172" cy="234" r="4"/>
      <path d="M172 238 L172 250" stroke-width="0.8"/>
      <path d="M206 258 L238 258"/>
      <path d="M238 258 L244 244 L252 246" stroke-width="1"/>
      <path d="M210 258 L208 280 M220 258 L219 280 M232 258 L231 280 M238 258 L239 280" stroke-width="0.9"/>
      <path d="M206 258 L200 252" stroke-width="0.8"/>
      <circle cx="226" cy="238" r="4"/>
      <path d="M226 242 L226 254" stroke-width="0.8"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「至湖，望見車騎從西來」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">「我寧且匿車中」</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　堂下馬食</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M296 288 L464 288" stroke-width="0.7"/>
      <path d="M300 222 L460 222"/>
      <path d="M306 222 L306 246 M454 222 L454 246" stroke-width="0.9"/>
      <path d="M318 208 L334 208 L332 216 L320 216"/>
      <path d="M327 216 L327 222"/>
      <path d="M322 222 L332 222" stroke-width="0.9"/>
      <path d="M352 208 L368 208 L366 216 L354 216"/>
      <path d="M361 216 L361 222"/>
      <path d="M356 222 L366 222" stroke-width="0.9"/>
      <path d="M386 208 L402 208 L400 216 L388 216"/>
      <path d="M395 216 L395 222"/>
      <path d="M390 222 L400 222" stroke-width="0.9"/>
      <path d="M420 208 L436 208 L434 216 L422 216"/>
      <path d="M429 216 L429 222"/>
      <path d="M424 222 L434 222" stroke-width="0.9"/>
      <path d="M348 266 L412 266 L412 284 L348 284"/>
      <circle cx="358" cy="274" r="1.6" stroke-width="0.5"/>
      <circle cx="366" cy="278" r="1.6" stroke-width="0.5"/>
      <circle cx="374" cy="272" r="1.6" stroke-width="0.5"/>
      <circle cx="384" cy="278" r="1.6" stroke-width="0.5"/>
      <circle cx="394" cy="273" r="1.6" stroke-width="0.5"/>
      <circle cx="402" cy="279" r="1.6" stroke-width="0.5"/>
      <circle cx="380" cy="244" r="5"/>
      <path d="M380 249 L380 262 M368 256 L380 258 L392 256" stroke-width="0.9"/>
      <path d="M380 262 L372 284 M380 262 L388 284" stroke-width="0.9"/>
      <circle cx="340" cy="234" r="5"/>
      <path d="M340 239 L338 266 M334 268 L342 268 M338 266 L332 282 M338 266 L344 282"/>
      <path d="M340 248 L360 256" stroke-width="0.9"/>
      <circle cx="420" cy="234" r="5"/>
      <path d="M420 239 L422 266 M418 268 L426 268 M422 266 L416 282 M422 266 L428 282"/>
      <path d="M420 248 L400 256" stroke-width="0.9"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「坐須賈於堂下，置莝豆其前」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">两黥徒夹而马食之</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　歸印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 288 L732 288" stroke-width="0.7"/>
      <path d="M566 252 L648 252"/>
      <path d="M570 252 L570 276 M644 252 L644 276" stroke-width="0.9"/>
      <path d="M590 234 L622 234 L622 252 L590 252"/>
      <path d="M596 234 L600 222 L616 222 L620 234"/>
      <path d="M600 222 L616 222" stroke-width="1"/>
      <path d="M590 244 L622 244" stroke-width="0.35"/>
      <path d="M664 232 L664 288 M716 232 L716 288" stroke-width="1.2"/>
      <path d="M664 232 L716 232" stroke-width="1.2"/>
      <path d="M664 232 L688 246 L688 288" stroke-width="0.9"/>
      <path d="M596 280 Q618 274 640 280" stroke-width="0.4"/>
    </g>
    <text x="606" y="248" text-anchor="middle" font-size="10" fill="#1B1A17" stroke="none">印</text>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「謝病請歸相印」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">他放下印，才活到老</text>
  </g>
</svg>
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
        {"k": "一　簀", "say": "「睢詳死，即卷以簀，置廁中。賓客飲者醉，更溺睢，故僇辱以懲後，令無妄言者。」——一张竹席，卷的不是尸，是一个还活着的人。"},
        {"k": "二　綈袍", "say": "「須賈意哀之，留與坐飲食，曰：『范叔一寒如此哉！』乃取其一綈袍以賜之。」——这件旧袍，后来抵了三条罪。"},
        {"k": "三　相印", "say": "「收穰侯之印，使歸陶。」「應侯因謝病請歸相印。」——一方是从别人手里收来的，一方是自己交出去的。"},
    ]
    return page("三物", "列傳十九　范睢蔡澤列傳　簀　綈袍　相印", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：簀·綈袍·相印")


def b():
    d = [
        {"k": "一　湖上匿車", "say": "「王稽辭魏去，過載范睢入秦。至湖，望見車騎從西來……范睢曰：『吾聞穰侯專秦權，惡內諸侯客，此恐辱我，我寧且匿車中。』」"},
        {"k": "二　堂下馬食", "say": "「而坐須賈於堂下，置莝豆其前，令兩黥徒夾而馬食之。數曰：『為我告魏王，急持魏齊頭來！』」"},
        {"k": "三　歸印", "say": "「應侯因謝病請歸相印。昭王彊起應侯，應侯遂稱病篤。范睢免相。」——「成功之下，不可久處」。"},
    ]
    return page("三事", "列傳十九　范睢蔡澤列傳　湖上匿車　堂下馬食　歸印", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：湖上匿車·堂下馬食·歸印")


FIGS = {
    "sh079-a-sanwu": a,
    "sh079-b-sanshi": b,
}
