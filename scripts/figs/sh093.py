# -*- coding: utf-8 -*-
"""SH093《韩王信卢绾列传》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　馬邑之城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L240 284" stroke-width="0.7"/>
      <path d="M62 212 L182 212 L182 284 L62 284 Z" stroke-width="0.95"/>
      <path d="M64 196 L73 196 L73 212 L64 212 Z" stroke-width="0.6"/>
      <path d="M80 196 L89 196 L89 212 L80 212 Z" stroke-width="0.6"/>
      <path d="M96 196 L105 196 L105 212 L96 212 Z" stroke-width="0.6"/>
      <path d="M112 196 L121 196 L121 212 L112 212 Z" stroke-width="0.6"/>
      <path d="M128 196 L137 196 L137 212 L128 212 Z" stroke-width="0.6"/>
      <path d="M144 196 L153 196 L153 212 L144 212 Z" stroke-width="0.6"/>
      <path d="M160 196 L169 196 L169 212 L160 212 Z" stroke-width="0.6"/>
      <path d="M176 196 L182 196 L182 212 L176 212 Z" stroke-width="0.6"/>
      <path d="M62 232 L182 232 M62 258 L182 258" stroke-width="0.3"/>
      <path d="M74 232 L74 258 M96 232 L96 258 M118 232 L118 258 M140 232 L140 258 M162 232 L162 258" stroke-width="0.3"/>
      <path d="M86 258 L86 284 M108 258 L108 284 M130 258 L130 284 M152 258 L152 284 M174 258 L174 284" stroke-width="0.3"/>
      <path d="M106 284 L106 250 Q120 236 134 250 L134 284" stroke-width="0.85"/>
      <path d="M120 250 L120 284" stroke-width="0.35"/>
      <circle cx="112" cy="264" r="1.4" stroke-width="0.5"/>
      <circle cx="128" cy="264" r="1.4" stroke-width="0.5"/>
      <circle cx="112" cy="276" r="1.4" stroke-width="0.5"/>
      <circle cx="128" cy="276" r="1.4" stroke-width="0.5"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「晉陽去塞遠，請治馬邑」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">冒頓大圍信／疑信數閒使</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　三罪之書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L478 284" stroke-width="0.7"/>
      <path d="M310 194 L310 268 M330 194 L330 268 M350 194 L350 268 M370 194 L370 268 M390 194 L390 268 M410 194 L410 268" stroke-width="0.75"/>
      <path d="M306 194 L414 194 M306 268 L414 268" stroke-width="0.5"/>
      <path d="M306 268 L302 274 M414 268 L418 274" stroke-width="0.35"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="0.9">
      <path d="M306 210 L414 210 M306 250 L414 250"/>
      <path d="M326 222 L342 222 M326 232 L342 232 M326 242 L342 242" stroke-width="1.1"/>
      <path d="M306 210 Q312 204 318 210 M306 250 Q312 244 318 250 M402 210 Q408 204 414 210 M402 250 Q408 244 414 250" stroke-width="0.5"/>
    </g>
    <g fill="none" stroke="#1B1A17" stroke-width="0.9">
      <path d="M436 246 L460 246 L460 268 L436 268 Z" stroke-width="0.8"/>
      <path d="M440 252 L456 252 M440 260 L456 260 M448 252 L448 260" stroke-width="0.4"/>
      <path d="M446 226 L446 240" stroke-width="0.35"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「此一罪也」「此二罪也」「此三罪也」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">滎陽不能死／馬邑以城降／為寇將兵</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　東胡之廬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L700 284" stroke-width="0.7"/>
      <path d="M564 284 L564 252 Q564 198 620 188 Q676 198 676 252 L676 284" stroke-width="1"/>
      <path d="M610 180 L630 180 L630 190 L610 190 Z" stroke-width="0.5"/>
      <path d="M620 176 L620 180" stroke-width="0.4"/>
      <path d="M600 284 L600 262 Q620 250 640 262 L640 284" stroke-width="0.7"/>
      <path d="M606 266 L606 284 M614 264 L614 284 M626 264 L626 284 M634 266 L634 284" stroke-width="0.3"/>
      <path d="M564 246 Q620 236 676 246" stroke-width="0.35"/>
      <path d="M564 262 Q620 254 676 262" stroke-width="0.3"/>
      <path d="M580 210 Q592 224 586 244 M600 202 Q600 220 600 236 M640 202 Q640 220 640 236 M660 210 Q648 224 654 244" stroke-width="0.3"/>
      <path d="M564 256 L548 284 M676 256 L692 284" stroke-width="0.4"/>
      <path d="M556 264 L560 268 M684 264 L688 268" stroke-width="0.3"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「匈奴以為東胡盧王」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">為蠻夷所侵奪，常思復歸</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　馬邑之疑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L240 284" stroke-width="0.7"/>
      <path d="M50 218 L134 218 L134 284 L50 284 Z" stroke-width="0.9"/>
      <path d="M52 202 L60 202 L60 218 L52 218 Z" stroke-width="0.55"/>
      <path d="M66 202 L74 202 L74 218 L66 218 Z" stroke-width="0.55"/>
      <path d="M80 202 L88 202 L88 218 L80 218 Z" stroke-width="0.55"/>
      <path d="M94 202 L102 202 L102 218 L94 218 Z" stroke-width="0.55"/>
      <path d="M108 202 L116 202 L116 218 L108 218 Z" stroke-width="0.55"/>
      <path d="M122 202 L130 202 L130 218 L122 218 Z" stroke-width="0.55"/>
      <path d="M50 238 L134 238 M50 260 L134 260" stroke-width="0.3"/>
      <path d="M64 238 L64 260 M84 238 L84 260 M104 238 L104 260 M124 238 L124 260" stroke-width="0.3"/>
      <path d="M76 260 L76 284 M96 260 L96 284 M116 260 L116 284" stroke-width="0.3"/>
      <path d="M96 284 L96 258 Q108 246 120 258 L120 284" stroke-width="0.8"/>
      <path d="M108 258 L108 284" stroke-width="0.3"/>
      <path d="M150 284 L150 254 Q150 214 172 208 Q194 214 194 254 L194 284" stroke-width="0.95"/>
      <path d="M168 202 L176 202 L176 208 L168 208 Z" stroke-width="0.4"/>
      <path d="M162 284 L162 268 Q172 262 182 268 L182 284" stroke-width="0.6"/>
      <path d="M166 270 L166 284 M172 268 L172 284 M178 270 L178 284" stroke-width="0.25"/>
      <path d="M150 258 Q172 252 194 258" stroke-width="0.3"/>
      <path d="M150 270 Q172 264 194 270" stroke-width="0.25"/>
      <path d="M150 262 L142 284 M194 262 L202 284" stroke-width="0.35"/>
      <path d="M206 284 L206 262 Q206 236 218 231 Q230 236 230 262 L230 284" stroke-width="0.8"/>
      <path d="M218 226 L224 226" stroke-width="0.3"/>
      <path d="M206 266 L200 284 M230 266 L234 284" stroke-width="0.3"/>
      <path d="M196 230 Q200 226 204 230" stroke-width="0.3"/>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「疑信數閒使，有二心，使人責讓信」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">信恐誅，因與匈奴約共攻漢</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　長城下之候</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L478 284" stroke-width="0.7"/>
      <path d="M282 188 L382 188 L382 284 L282 284 Z" stroke-width="0.9"/>
      <path d="M284 174 L292 174 L292 188 L284 188 Z" stroke-width="0.5"/>
      <path d="M300 174 L308 174 L308 188 L300 188 Z" stroke-width="0.5"/>
      <path d="M316 174 L324 174 L324 188 L316 188 Z" stroke-width="0.5"/>
      <path d="M332 174 L340 174 L340 188 L332 188 Z" stroke-width="0.5"/>
      <path d="M348 174 L356 174 L356 188 L348 188 Z" stroke-width="0.5"/>
      <path d="M364 174 L372 174 L372 188 L364 188 Z" stroke-width="0.5"/>
      <path d="M282 206 L382 206 M282 228 L382 228 M282 250 L382 250" stroke-width="0.3"/>
      <path d="M298 188 L298 206 M318 188 L318 206 M338 188 L338 206 M358 188 L358 206 M378 188 L378 206" stroke-width="0.3"/>
      <path d="M298 206 L298 228 M318 206 L318 228 M338 206 L338 228 M358 206 L358 228 M378 206 L378 228" stroke-width="0.3"/>
      <path d="M298 228 L298 250 M318 228 L318 250 M338 228 L338 250 M358 228 L358 250" stroke-width="0.3"/>
      <path d="M298 250 L298 284 M318 250 L318 284 M338 250 L338 284 M358 250 L358 284" stroke-width="0.3"/>
      <circle cx="404" cy="200" r="7" stroke-width="0.9"/>
      <path d="M404 207 L404 240" stroke-width="0.7"/>
      <path d="M404 240 L398 262 M404 240 L410 262" stroke-width="0.55"/>
      <path d="M404 214 L392 226 M404 214 L416 226" stroke-width="0.4"/>
      <circle cx="428" cy="210" r="6" stroke-width="0.85"/>
      <path d="M428 216 L428 240" stroke-width="0.6"/>
      <path d="M428 240 L424 260 M428 240 L432 260" stroke-width="0.5"/>
      <path d="M428 222 L420 232 M428 222 L436 232" stroke-width="0.35"/>
      <circle cx="452" cy="236" r="5" stroke-width="0.8"/>
      <path d="M452 241 L452 258" stroke-width="0.55"/>
      <path d="M452 258 L449 274 M452 258 L455 274" stroke-width="0.45"/>
      <path d="M452 245 L446 252 M452 245 L458 252" stroke-width="0.3"/>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「將其宮人家屬騎數千居長城下，侯伺」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">幸上病愈，自入謝／四月，高祖崩</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　邯鄲之封</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L700 284" stroke-width="0.7"/>
      <path d="M528 284 L588 284 L588 262 L536 262 L536 276 L528 276" stroke-width="0.75"/>
      <path d="M540 262 L540 284 M554 262 L554 284 M568 262 L568 284 M582 262 L582 284" stroke-width="0.25"/>
      <circle cx="552" cy="232" r="7" stroke-width="0.9"/>
      <path d="M544 226 L552 218 L560 226" stroke-width="0.45"/>
      <path d="M545 239 L559 239 L561 260 L543 260 Z" stroke-width="0.7"/>
      <path d="M543 260 Q552 266 561 260" stroke-width="0.4"/>
      <path d="M545 242 L532 252 M559 242 L572 252" stroke-width="0.4"/>
      <circle cx="606" cy="218" r="6" stroke-width="0.85"/>
      <path d="M606 224 L606 256" stroke-width="0.6"/>
      <path d="M606 256 L602 278 M606 256 L610 278" stroke-width="0.5"/>
      <path d="M606 232 L598 242 M606 232 L614 242" stroke-width="0.35"/>
      <circle cx="632" cy="218" r="6" stroke-width="0.85"/>
      <path d="M632 224 L632 256" stroke-width="0.6"/>
      <path d="M632 256 L628 278 M632 256 L636 278" stroke-width="0.5"/>
      <path d="M632 232 L624 242 M632 232 L640 242" stroke-width="0.35"/>
      <circle cx="658" cy="220" r="6" stroke-width="0.85"/>
      <path d="M658 226 L658 256" stroke-width="0.6"/>
      <path d="M658 256 L654 278 M658 256 L662 278" stroke-width="0.5"/>
      <path d="M658 234 L650 242 M658 234 L666 242" stroke-width="0.35"/>
      <circle cx="684" cy="222" r="6" stroke-width="0.85"/>
      <path d="M684 228 L684 256" stroke-width="0.6"/>
      <path d="M684 256 L680 278 M684 256 L688 278" stroke-width="0.5"/>
      <path d="M684 236 L676 244 M684 236 L692 244" stroke-width="0.35"/>
      <path d="M596 246 L600 248 M624 246 L628 248 M650 248 L654 250 M676 250 L680 252" stroke-width="0.3"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「上封之各千戶，以為將」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">吾胡愛四千戶，不以慰趙子弟</text>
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
        {"k": "一　馬邑之城", "say": "「晉陽去塞遠，請治馬邑。」——他自己請求往前再挪一程，挪到匈奴的刀口上。此城是他立功的地方，也是他造反的地方：秋，冒頓大圍信，漢「疑信數閒使」，一紙責讓，城就變成了敵壘。"},
        {"k": "二　三罪之書", "say": "「滎陽之事，仆不能死，囚於項籍，此一罪也。及寇攻馬邑，仆不能堅守，以城降之，此二罪也。今反為寇將兵，與將軍爭一旦之命，此三罪也。」——他把自己的罪一條一條數清楚，數得比御史還準。這封信不是求赦，是自己給自己寫判決書。"},
        {"k": "三　東胡之廬", "say": "「盧綰遂將其眾亡入匈奴，匈奴以為東胡盧王。綰為蠻夷所侵奪，常思復歸。居歲餘，死胡中。」——一個與高祖同日生、同里、同學書的人，最後的家是一頂氈帳。全篇最親的人，住得最遠。"},
    ]
    return page("三物", "列傳三十三　韓王信盧綰列傳　馬邑之城　三罪之書　東胡之廬", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：馬邑之城·三罪之書·東胡之廬")


def b():
    d = [
        {"k": "一　馬邑之疑", "say": "「信數使使胡求和解。漢發兵救之，疑信數閒使，有二心，使人責讓信。信恐誅，因與匈奴約共攻漢。」——使者來回本是求和，看在朝廷眼裡就是通敵。他反，是因「恐誅」，不是因想反。全篇的轉折只是一個「疑」字。"},
        {"k": "二　長城下之候", "say": "「燕王綰悉將其宮人家屬騎數千居長城下，侯伺，幸上病愈，自入謝。四月，高祖崩，盧綰遂將其眾亡入匈奴。」——他帶着一家老小住在長城腳下等着，等高祖病好，再進去謝罪。等來的是一場喪。漢初異姓王裡，這是最軟的一段。"},
        {"k": "三　邯鄲之封", "say": "「四人謁，上謾罵曰：豎子能為將乎？四人慚伏。上封之各千戶，以為將。」又曰「吾胡愛四千戶封四人，不以慰趙子弟！」——先罵後封，罵是給他們一個受寵若驚的記憶。四千戶買的不是四個將，是趙地的人心。"},
    ]
    return page("三事", "列傳三十三　韓王信盧綰列傳　馬邑之疑　長城下之候　邯鄲之封", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：馬邑之疑·長城下之候·邯鄲之封")


FIGS = {
    "sh093-a-sanwu": a,
    "sh093-b-sanshi": b,
}
