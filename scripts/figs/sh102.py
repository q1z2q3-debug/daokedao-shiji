# -*- coding: utf-8 -*-
"""SH102《張釋之馮唐列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　廷尉之秤</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M142 284 L142 214" stroke-width="0.7"/>
      <path d="M124 284 L160 284" stroke-width="0.4"/>
      <path d="M96 214 L188 214" stroke-width="0.9"/>
      <circle cx="142" cy="214" r="3" stroke-width="0.45"/>
      <path d="M96 214 L96 220 M96 220 L86 232 M96 220 L106 232" stroke-width="0.35"/>
      <path d="M74 234 Q96 250 118 234" stroke-width="0.5"/>
      <path d="M86 222 L106 222 L106 236 L86 236 Z" stroke-width="0.5"/>
      <path d="M88 226 L104 226 M88 230 L104 230" stroke-width="0.15"/>
      <path d="M188 214 L188 220 M188 220 L178 232 M188 220 L198 232" stroke-width="0.35"/>
      <path d="M166 234 Q188 250 210 234" stroke-width="0.5"/>
      <path d="M180 224 L196 224 L193 238 L183 238 Z" stroke-width="0.5"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「廷尉，天下之平也」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">秤桿不傾，天下才有一個準</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　蹕道之牌</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 284 L470 284" stroke-width="0.7"/>
      <path d="M380 284 L380 202" stroke-width="0.6"/>
      <path d="M360 284 L400 284" stroke-width="0.4"/>
      <path d="M344 146 L416 146 L416 202 L344 202 Z" stroke-width="0.8"/>
      <path d="M356 162 L404 162 M356 186 L404 186" stroke-width="0.3"/>
      <circle cx="380" cy="152" r="2.5" stroke-width="0.35"/>
      <path d="M344 202 L330 216 M416 202 L430 216" stroke-width="0.2"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「聞蹕，匿橋下」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一塊牌子，一句「當罰金」</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　玉環之匣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M530 284 L710 284" stroke-width="0.7"/>
      <path d="M560 232 L676 232 L676 278 L560 278 Z" stroke-width="0.8"/>
      <path d="M560 232 L556 196 L668 190 L676 232" stroke-width="0.55"/>
      <path d="M566 200 L662 195" stroke-width="0.15"/>
      <circle cx="618" cy="226" r="14" stroke-width="0.6"/>
      <circle cx="618" cy="226" r="7" stroke-width="0.35"/>
      <path d="M560 256 L676 256" stroke-width="0.15"/>
      <path d="M604 226 L632 226" stroke-width="0.15"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「盜高廟坐前玉環」「法如是足也」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一環之罪，法到頂就不再往上去</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　結韤之跪</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <circle cx="186" cy="206" r="5.5" stroke-width="0.6"/>
      <path d="M186 212 L186 244" stroke-width="0.55"/>
      <path d="M180 242 L192 242" stroke-width="0.4"/>
      <path d="M182 244 L180 262 M190 244 L192 262" stroke-width="0.45"/>
      <path d="M176 262 L184 262 M192 262 L200 262" stroke-width="0.35"/>
      <path d="M186 222 L178 240" stroke-width="0.4"/>
      <circle cx="130" cy="238" r="5" stroke-width="0.55"/>
      <path d="M130 244 L130 262" stroke-width="0.45"/>
      <path d="M130 262 L142 268" stroke-width="0.4"/>
      <path d="M130 252 L150 262" stroke-width="0.4"/>
      <path d="M150 262 L156 258" stroke-width="0.3"/>
      <path d="M136 268 L134 278" stroke-width="0.3"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「吾韤解」「為我結韤」「釋之跪而結之」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">當廷一跪，是替名臣加重量</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　推轂之遣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 284 L470 284" stroke-width="0.7"/>
      <circle cx="410" cy="254" r="22" stroke-width="0.7"/>
      <path d="M410 232 L410 276 M388 254 L432 254 M395 238 L425 270 M425 238 L395 270" stroke-width="0.25"/>
      <path d="M350 254 L410 254" stroke-width="0.5"/>
      <circle cx="346" cy="254" r="5" stroke-width="0.5"/>
      <path d="M414 258 L452 244" stroke-width="0.55"/>
      <circle cx="316" cy="236" r="5.5" stroke-width="0.6"/>
      <path d="M316 242 L316 258" stroke-width="0.5"/>
      <path d="M316 258 L328 264" stroke-width="0.4"/>
      <path d="M316 250 L338 254" stroke-width="0.4"/>
      <path d="M322 264 L320 274" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「跪而推轂」「閫以外者，將軍制之」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">不是放權，是把權送到車輪上</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　橋下之人</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M530 284 L710 284" stroke-width="0.7"/>
      <path d="M536 214 Q618 176 700 214" stroke-width="0.7"/>
      <path d="M536 208 L700 208" stroke-width="0.25"/>
      <path d="M536 214 L536 228 M700 214 L700 228" stroke-width="0.35"/>
      <circle cx="618" cy="244" r="5" stroke-width="0.55"/>
      <path d="M618 250 Q628 260 622 270" stroke-width="0.45"/>
      <path d="M622 270 L608 276" stroke-width="0.35"/>
      <path d="M618 254 L606 262" stroke-width="0.35"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「縣人來，聞蹕，匿橋下」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一個躲清道的人，量出了法的分量</text>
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
        {"k": "一　廷尉之秤", "say": "「廷尉，天下之平也，一傾而天下用法皆為輕重，民安所措其手足？」——秤桿是平的，左盤一簡（法），右盤一權（人主之意）。張釋之三次斷案，做的都是同一件事：把權放回盤裏，不讓它壓在簡上。虎圈一案他止了超遷，渭橋一案他只判罰金，玉環一案他奏當棄市——三次都是把皇帝的手從秤桿上拿開。"},
        {"k": "二　蹕道之牌", "say": "「縣人來，聞蹕，匿橋下。」——蹕是清道，一塊牌子立起來，路上就沒人。那個人躲在橋下，等久了以為車駕已過，出來正撞上，跑。廷尉判：犯蹕，罰金。漢律只值這個數。文帝要的是「親驚吾馬」的怒，張釋之給的是「法如此」的數——牌子上寫的是禁令，判詞裏寫的是分寸。"},
        {"k": "三　玉環之匣", "say": "「其後有人盜高廟坐前玉環……釋之案律盜宗廟服御物者為奏，奏當棄市。」——一隻環從匣裏被取走，文帝要族其家，他只奏棄市。理由是「法如是足也」：盜宗廟器已是死罪之極，再加一等，若有人取長陵一抔土，還有什麼法可加？匣子只開一次，法也只到一次頂——這是全篇最硬的一次拒絕。"},
    ]
    return page("三物", "列傳四十二　張釋之馮唐列傳　廷尉之秤　蹕道之牌　玉環之匣", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：廷尉之秤·蹕道之牌·玉環之匣")


def b():
    d = [
        {"k": "一　結韤之跪", "say": "「王生老人，曰『吾韤解』，顧謂張廷尉：『為我結韤！』釋之跪而結之。」——三公九卿都站著，一個老處士說自己的襪帶鬆了，叫天下名臣跪下來替他繫。後來有人責問王生，他答：我老且賤，無益於他；他是名臣，我故意當廷辱他，讓他跪一次，是要替他加重量。以辱為重——這是漢人的見識：肯受辱的人，比不受辱的人更重。"},
        {"k": "二　推轂之遣", "say": "「臣聞上古王者之遣將也，跪而推轂，曰閫以內者，寡人制之；閫以外者，將軍制之。」——君王跪在車旁，把車轂往前一推，送出城門。這不是放權，是把權送到車輪上：門內的事我管，門外的事你管。馮唐用這十六個字告訴文帝，魏尚之所以守得住雲中，是因為朝廷不從中擾；而今天文吏一句對不上就繩之以法，賞不行、法必用——所以「陛下雖得廉頗、李牧，弗能用也」。"},
        {"k": "三　橋下之人", "say": "「有一人從橋下走出，乘輿馬驚。」——橋下一人，驚了皇帝的馬。文帝說：幸虧我的馬柔和，換一匹豈不傷了我？廷尉卻只判罰金。張釋之答：當時若陛下一聲令下殺了他，也就殺了；既然交給廷尉，廷尉是天下之平，一偏，天下用法的輕重都跟著偏。橋下這一個人，量出的不是他的罪，是法的分量。"},
    ]
    return page("三事", "列傳四十二　張釋之馮唐列傳　結韤之跪　推轂之遣　橋下之人", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：結韤之跪·推轂之遣·橋下之人")


FIGS = {
    "sh102-a-sanwu": a,
    "sh102-b-sanshi": b,
}
