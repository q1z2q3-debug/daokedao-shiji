# -*- coding: utf-8 -*-
"""SH130《太史公自序》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　太史公書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <rect x="98" y="152" width="10" height="102" stroke-width="0.26"/>
      <rect x="112" y="150" width="10" height="103" stroke-width="0.26"/>
      <rect x="126" y="149" width="10" height="104" stroke-width="0.26"/>
      <rect x="140" y="148" width="10" height="105" stroke-width="0.26"/>
      <rect x="154" y="149" width="10" height="104" stroke-width="0.26"/>
      <rect x="168" y="150" width="10" height="103" stroke-width="0.26"/>
      <path d="M94 152 L180 150 M98 254 L178 254" stroke-width="0.14"/>
      <path d="M92 176 L182 174" stroke-width="0.24"/>
      <path d="M96 224 L180 222" stroke-width="0.24"/>
      <path d="M100 162 L104 162 M114 160 L118 160 M128 159 L132 159 M142 158 L146 158 M156 159 L160 159 M170 160 L174 160" stroke-width="0.06"/>
      <path d="M100 234 L104 234 M114 232 L118 232 M128 231 L132 231 M142 230 L146 230 M156 231 L160 231 M170 232 L174 232" stroke-width="0.06"/>
      <path d="M90 178 Q96 172 104 176" stroke-width="0.14"/>
      <path d="M90 226 Q96 220 104 224" stroke-width="0.14"/>
      <path d="M186 152 L186 176 L196 172 L206 176 L206 152 Z" stroke-width="0.2"/>
      <path d="M190 158 L202 158 M190 164 L202 164" stroke-width="0.08"/>
      <path d="M186 166 Q180 168 180 174" stroke-width="0.1"/>
      <path d="M96 258 L176 258 M96 264 L176 264" stroke-width="0.16"/>
      <path d="M136 252 L136 258" stroke-width="0.1"/>
    </g>
    <text x="196" y="146" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">題簽</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「凡百三十篇，五十二萬六千五百字」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">為太史公書</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　石室金匱</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <path d="M300 282 L300 172 L392 172 L392 282" stroke-width="0.5"/>
      <path d="M296 170 L296 180 L396 180 L396 170 Z" stroke-width="0.34"/>
      <path d="M300 156 Q316 152 332 156 M360 156 Q376 152 392 156" stroke-width="0.1"/>
      <path d="M300 190 L392 168 M300 212 L392 190 M300 234 L392 212 M300 256 L392 234 M300 278 L392 256" stroke-width="0.08"/>
      <path d="M318 282 L318 206 L374 206 L374 282" stroke-width="0.34"/>
      <path d="M318 206 L374 190" stroke-width="0.2"/>
      <path d="M330 282 L330 214 L362 214 L362 282" stroke-width="0.1"/>
      <circle cx="372" cy="248" r="2.2" stroke-width="0.14"/>
      <path d="M400 282 L400 226 L440 226 L440 282 Z" stroke-width="0.4"/>
      <path d="M400 226 L420 214 L440 226" stroke-width="0.3"/>
      <path d="M400 250 L440 250" stroke-width="0.14"/>
      <path d="M420 250 L420 262" stroke-width="0.14"/>
      <path d="M416 262 Q420 256 424 262 Q425 268 420 268 Q415 268 416 262 Z" stroke-width="0.14"/>
      <path d="M416 268 L416 274 M424 268 L424 274" stroke-width="0.08"/>
      <path d="M406 232 L406 244 M412 232 L412 244" stroke-width="0.06"/>
    </g>
    <text x="400" y="176" text-anchor="start" font-size="8" fill="#8C2E23" stroke="none">石室</text>
    <text x="436" y="222" text-anchor="end" font-size="8" fill="#8C2E23" stroke="none">金匱</text>
    <text x="362" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「紬史記石室金匱之書」</text>
    <text x="362" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">漢家檔冊所藏</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　名山之藏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M516 284 L560 190 L586 234 L612 168 L648 236 L676 196 L692 284" stroke-width="0.46"/>
      <path d="M566 216 L582 216 M582 216 L574 234" stroke-width="0.1"/>
      <path d="M604 200 L620 200 L612 218" stroke-width="0.1"/>
      <path d="M648 216 L664 216 L656 234" stroke-width="0.1"/>
      <path d="M534 258 L560 258 M556 250 L572 250" stroke-width="0.08"/>
      <path d="M640 262 L664 262" stroke-width="0.08"/>
      <path d="M622 284 L622 256 L654 256 L654 284 Z" stroke-width="0.34"/>
      <path d="M622 256 L638 244 L654 256" stroke-width="0.24"/>
      <path d="M622 268 L654 268" stroke-width="0.12"/>
      <path d="M636 268 L636 276" stroke-width="0.1"/>
      <circle cx="640" cy="276" r="2" stroke-width="0.12"/>
      <path d="M596 246 Q606 238 618 244" stroke-width="0.1"/>
    </g>
    <text x="612" y="240" text-anchor="end" font-size="8" fill="#8C2E23" stroke="none">名山</text>
    <text x="664" y="252" text-anchor="start" font-size="8" fill="#8C2E23" stroke="none">藏</text>
    <text x="606" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「藏之名山，副在京師」</text>
    <text x="606" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">俟後世聖人君子</text>
  </g>
</svg>
</div>
<div id="note"></div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwb" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　五百歲</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M56 220 L216 220" stroke-width="0.3"/>
      <path d="M72 208 L72 232 M144 208 L144 232 M204 208 L204 232" stroke-width="0.34"/>
      <path d="M72 232 L72 240 M144 232 L144 240 M204 232 L204 240" stroke-width="0.1"/>
      <path d="M84 186 L132 186" stroke-width="0.14"/>
      <path d="M84 180 L84 192 M132 180 L132 192" stroke-width="0.1"/>
      <path d="M156 186 L192 186" stroke-width="0.14"/>
      <path d="M156 180 L156 192 M192 180 L192 192" stroke-width="0.1"/>
      <path d="M56 250 L216 250" stroke-width="0.06"/>
    </g>
    <text x="72" y="256" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">周公</text>
    <text x="144" y="256" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">孔子</text>
    <text x="204" y="256" text-anchor="middle" font-size="8" fill="#8C2E23" stroke="none">今</text>
    <text x="108" y="176" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">五百歲</text>
    <text x="174" y="176" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">五百歲</text>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「自周公卒五百歲而有孔子」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">孔子卒後至於今五百歲</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　縲紲與簡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 284 L444 284" stroke-width="0.7"/>
      <rect x="318" y="178" width="11" height="80" stroke-width="0.24"/>
      <rect x="333" y="176" width="11" height="82" stroke-width="0.24"/>
      <rect x="348" y="175" width="11" height="83" stroke-width="0.24"/>
      <rect x="363" y="175" width="11" height="83" stroke-width="0.24"/>
      <rect x="378" y="176" width="11" height="82" stroke-width="0.24"/>
      <path d="M314 178 L394 176 M318 258 L389 258" stroke-width="0.1"/>
      <path d="M316 198 L392 196" stroke-width="0.18"/>
      <path d="M318 234 L392 232" stroke-width="0.18"/>
      <path d="M300 210 Q322 202 356 204 Q386 206 404 214" stroke-width="0.3"/>
      <path d="M300 210 Q296 216 302 222 Q330 232 360 230 Q390 228 406 218 Q412 212 406 204" stroke-width="0.24"/>
      <path d="M300 210 Q294 204 298 198" stroke-width="0.12"/>
      <path d="M404 214 Q410 208 406 202" stroke-width="0.12"/>
      <path d="M298 198 L288 186 M298 198 L286 194" stroke-width="0.12"/>
    <text x="290" y="180" text-anchor="end" font-size="9" fill="#8C2E23" stroke="none">縲紲</text>
    <text x="352" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「幽於縲紲」</text>
    <text x="352" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">七年而遭李陵之禍</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　百三十篇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M506 284 L692 284" stroke-width="0.7"/>
      <path d="M540 268 L684 268 L684 256 L540 256 Z" stroke-width="0.34"/>
      <path d="M546 256 L678 256 L678 244 L546 244 Z" stroke-width="0.3"/>
      <path d="M552 244 L672 244 L672 232 L552 232 Z" stroke-width="0.28"/>
      <path d="M558 232 L666 232 L666 220 L558 220 Z" stroke-width="0.26"/>
      <path d="M564 220 L660 220 L660 208 L564 208 Z" stroke-width="0.24"/>
      <path d="M544 262 L552 262 M560 250 L568 250 M566 238 L574 238 M572 226 L580 226 M578 214 L586 214" stroke-width="0.08"/>
      <path d="M672 262 L680 262 M666 250 L674 250 M660 238 L668 238 M654 226 L662 226 M648 214 L656 214" stroke-width="0.08"/>
      <path d="M604 208 L604 194" stroke-width="0.1"/>
      <path d="M596 194 L614 194 L614 186 L596 186 Z" stroke-width="0.16"/>
      <path d="M600 189 L610 189" stroke-width="0.06"/>
    </g>
    <text x="604" y="180" text-anchor="middle" font-size="9" fill="#8C2E23" stroke="none">百三十</text>
    <text x="612" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「余述歷黃帝以來至太初而訖」</text>
    <text x="612" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">百三十篇</text>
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
    d=[
      {"k":"一　太史公書","say":"竹簡一束，兩道繩編，側掛題簽——這是漢代的書。全書寫完，他只報一個總數：「凡百三十篇，五十二萬六千五百字，為太史公書。」書名不是《史記》，是《太史公書》；「史記」是後來人叫的。"},
      {"k":"二　石室金匱","say":"石室是藏檔的屋子，金匱是封書的櫃。「紬史記石室金匱之書」——太史令的職務，就是讀這些別人讀不到的檔。所以他敢說「靡不畢集太史公」。"},
      {"k":"三　名山之藏","say":"「藏之名山，副在京師，俟後世聖人君子。」——正本藏山，副本留京。等的不是當時的天子，是後世的聖人君子。這一句，是兩千年來一切「寫給未來」的書的祖語。"},
    ]
    return page("三物","列傳七十　太史公自序　書　室匱　山藏",A_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwa"'),
                height=620,tip="三格：太史公書·石室金匱·名山之藏")

def b():
    d=[
      {"k":"一　五百歲","say":"「自周公卒五百歲而有孔子。孔子卒後至於今五百歲。」——一條軸，兩個五百，三個刻度：周公、孔子、今。他把自己的位置，量在這一條軸上。這是自負，也是自警。"},
      {"k":"二　縲紲與簡","say":"「七年而太史公遭李陵之禍，幽於縲紲。」繩索繞著簡冊——這是全篇最疼的一幅：書是在械裏寫成的。所以下一節才列西伯、孔子、屈原、左丘、孫子、不韋、韓非七人，說「此人皆意有所郁結」。"},
      {"k":"三　百三十篇","say":"五疊簡冊壘起來，從本紀到列傳。一百二十九條序目，一條一篇；加上最後一條自序，正好一百三十。末一句二十三字：「余述歷黃帝以來至太初而訖，百三十篇。」"},
    ]
    return page("三事","列傳七十　太史公自序　五百歲　縲紲　百三十篇",B_HTML,
                "const DATA="+json.dumps(d,ensure_ascii=False)+";\n"+JS.replace('"ID"','"dwb"'),
                height=620,tip="三格：五百歲·縲紲與簡·百三十篇")

FIGS={"sh130-a-sanwu":a,"sh130-b-sanshi":b}
