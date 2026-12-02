# -*- coding: utf-8 -*-
"""SH125《佞幸列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="dwa" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　冠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M112 252 L112 202 Q113 182 142 178 Q171 182 172 202 L172 252" stroke-width="0.24"/>
      <path d="M112 252 L172 252" stroke-width="0.16"/>
      <path d="M124 250 Q124 212 131 188" stroke-width="0.09"/>
      <path d="M142 250 Q142 208 142 182" stroke-width="0.09"/>
      <path d="M160 250 Q160 212 153 188" stroke-width="0.09"/>
      <path d="M112 252 Q107 264 110 274" stroke-width="0.14"/>
      <path d="M172 252 Q177 264 174 274" stroke-width="0.14"/>
      <path d="M168 196 Q178 170 186 148" stroke-width="0.16"/>
      <path d="M168 196 Q172 172 186 148" stroke-width="0.12"/>
      <path d="M174 182 L166 176 M178 172 L170 164 M182 162 L175 154" stroke-width="0.07"/>
      <path d="M172 200 Q184 176 200 156" stroke-width="0.14"/>
      <path d="M172 200 Q178 178 200 156" stroke-width="0.1"/>
      <path d="M182 180 L174 174 M187 170 L180 163 M192 162 L186 155" stroke-width="0.06"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「故孝惠時郎侍中皆冠鵕鸃，貝帶，傅脂粉」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">戴同一種冠，就成一朝的人</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　銅山</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M296 282 L462 282" stroke-width="0.7"/>
      <path d="M316 282 L344 240 L368 282" stroke-width="0.2"/>
      <path d="M340 282 L380 200 L420 282" stroke-width="0.24"/>
      <path d="M398 282 L426 238 L452 282" stroke-width="0.18"/>
      <path d="M380 208 L374 236 L382 250 L376 268 L382 280" stroke-width="0.1"/>
      <path d="M388 220 L384 244 L390 262 L386 276" stroke-width="0.08"/>
      <path d="M352 262 L366 254 M398 262 L412 254" stroke-width="0.08"/>
      <circle cx="304" cy="266" r="12" stroke-width="0.22"/>
      <path d="M300 262 L308 262 L308 270 L300 270 Z" stroke-width="0.14"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「賜鄧通蜀嚴道銅山，得自鑄錢」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一座山，鑄出一種錢；錢上寫他的姓</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　簪</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M576 256 L662 258" stroke-width="0.14"/>
      <path d="M576 262 L662 260" stroke-width="0.14"/>
      <circle cx="570" cy="259" r="7" stroke-width="0.18"/>
      <circle cx="560" cy="250" r="4.5" stroke-width="0.12"/>
      <circle cx="558" cy="264" r="4.5" stroke-width="0.12"/>
      <circle cx="566" cy="272" r="4" stroke-width="0.1"/>
      <path d="M664 257 Q670 258.5 662 261" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「吏輒隨沒入之，一簪不得著身」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">到最後，連一支簪也插不上</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　衣後穿</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M52 284 L216 284" stroke-width="0.7"/>
      <path d="M118 210 Q142 200 166 210" stroke-width="0.2"/>
      <path d="M118 210 Q98 240 102 264" stroke-width="0.18"/>
      <path d="M166 210 Q186 240 182 264" stroke-width="0.18"/>
      <path d="M124 214 L120 268" stroke-width="0.14"/>
      <path d="M160 214 L164 268" stroke-width="0.14"/>
      <path d="M120 268 L164 268" stroke-width="0.16"/>
      <path d="M142 214 L142 268" stroke-width="0.08"/>
      <path d="M147 232 Q153 227 159 233 Q156 242 147 239 Q145 236 147 232" stroke-width="0.16"/>
      <path d="M159 233 L167 237" stroke-width="0.1"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「顧見其衣裻帶後穿」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">夢裏認人的，是背上那個洞</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　副車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M282 284 L470 284" stroke-width="0.7"/>
      <circle cx="292" cy="250" r="15" stroke-width="0.2"/>
      <circle cx="292" cy="250" r="3.2" stroke-width="0.1"/>
      <path d="M292 235 L292 265 M277 250 L307 250 M282 240 L302 260 M302 240 L282 260" stroke-width="0.06"/>
      <path d="M292 250 L310 250" stroke-width="0.12"/>
      <path d="M310 230 L346 230 L346 245 L310 245 Z" stroke-width="0.2"/>
      <path d="M314 232 L314 243 M324 232 L324 243 M334 232 L334 243 M343 232 L343 243" stroke-width="0.06"/>
      <path d="M310 245 L310 250 M338 245 L338 250" stroke-width="0.1"/>
      <path d="M346 241 L366 241" stroke-width="0.14"/>
      <path d="M364 233 L364 249" stroke-width="0.14"/>
      <circle cx="408" cy="250" r="15" stroke-width="0.2"/>
      <circle cx="408" cy="250" r="3.2" stroke-width="0.1"/>
      <path d="M408 235 L408 265 M393 250 L423 250 M398 240 L418 260 M418 240 L398 260" stroke-width="0.06"/>
      <path d="M408 250 L426 250" stroke-width="0.12"/>
      <path d="M426 230 L462 230 L462 245 L426 245 Z" stroke-width="0.2"/>
      <path d="M430 232 L430 243 M440 232 L440 243 M450 232 L450 243 M459 232 L459 243" stroke-width="0.06"/>
      <path d="M426 245 L426 250 M454 245 L454 250" stroke-width="0.1"/>
      <path d="M462 241 L482 241" stroke-width="0.14"/>
      <path d="M480 233 L480 249" stroke-width="0.14"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「蹕道未行，而先使嫣乘副車」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">正車未動，副車先行：一同制，就先了一步</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　分桃</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L714 284" stroke-width="0.7"/>
      <path d="M572 264 Q618 282 664 264" stroke-width="0.18"/>
      <path d="M572 264 Q618 250 664 264" stroke-width="0.14"/>
      <path d="M596 275 L596 281 M640 275 L640 281" stroke-width="0.1"/>
      <path d="M612 214 Q590 218 588 238 Q590 256 612 260 Q634 256 636 238 Q634 218 612 214" stroke-width="0.22"/>
      <path d="M612 214 Q610 232 612 258" stroke-width="0.1"/>
      <path d="M620 216 L626 206" stroke-width="0.1"/>
      <path d="M626 206 Q642 200 638 214 Q632 212 626 206" stroke-width="0.12"/>
      <path d="M650 256 L676 232" stroke-width="0.13"/>
      <path d="M655 261 L681 237" stroke-width="0.13"/>
      <path d="M676 232 L682 226" stroke-width="0.1"/>
      <path d="M681 237 L687 231" stroke-width="0.1"/>
      <path d="M682 226 L687 231" stroke-width="0.1"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「彌子瑕之行，足以觀後人佞幸矣」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">同一個桃，愛時是忠，憎時是罪</text>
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
        {"k":"一　冠","say":"「故孝惠時郎侍中皆冠鵕鸃，貝帶，傅脂粉，化閎、籍之屬也。」——鵕鸃是赤雉，取其羽為冠飾。一頂冠、一條貝帶、一層粉，是「化」的三樣憑據：上面一個人偏好什麼，下面一朝的郎官就穿戴什麼。"},
        {"k":"二　銅山","say":"「於是賜鄧通蜀嚴道銅山，得自鑄錢，「鄧氏錢」布天下。」——富的來源是「賜」，不是「能」。錢上寫著他的姓，山卻在天子的手裏；所以這一座山，既是他的財，也是他的罪證。"},
        {"k":"三　簪","say":"「長公主賜鄧通，吏輒隨沒入之，一簪不得著身。於是長公主乃令假衣食。」——賜一次，沒一次；到最後連一支簪也插不上。姐姐要借衣食給一個侯，這就是「竟不得名一錢」的實景。"},
    ]
    return page("三物", "列傳六十四　佞幸列傳　冠　銅山　簪", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"dwa"'),
                height=620, tip="三格：冠·銅山·簪")


def b():
    d = [
        {"k":"一　衣後穿","say":"「覺而之漸臺，以夢中陰目求推者郎，即見鄧通，其衣後穿，夢中所見也。」——夢裏認人的不是臉，是衣裳背縫上那個洞。太史公把「遇」寫成一場核對：對上了，一生就定了。"},
        {"k":"二　副車","say":"「天子車駕蹕道未行，而先使嫣乘副車，從數十百騎，騖馳視獸。」——副車與正車同制，只是位置在後。正車未動而副車先行，江都王便「以為天子」，伏謁道傍；這一拜，拜出的是死罪。"},
        {"k":"三　分桃","say":"「彌子瑕之行，足以觀後人佞幸矣。」——弥子瑕食桃而甘，以其半奉君，愛時稱「愛我」；後來失寵，同一事便成了「啖我以餘桃」。同一個桃，愛時是忠，憎時是罪：所以「雖百世可知」。"},
    ]
    return page("三事", "列傳六十四　佞幸列傳　衣後穿　副車　分桃", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"dwb"'),
                height=620, tip="三格：衣後穿·副車·分桃")


FIGS = {
    "sh125-a-sanwu": a,
    "sh125-b-sanshi": b,
}
