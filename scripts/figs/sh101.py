# -*- coding: utf-8 -*-
"""SH101《袁盎鼂錯列傳》图"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg id="lza" viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g data-i="0" cursor="pointer">
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　法冠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M96 284 L188 284" stroke-width="0.7"/>
      <path d="M100 262 L106 222 L142 212 L178 222 L184 262" stroke-width="0.85"/>
      <path d="M94 262 L190 262" stroke-width="0.45"/>
      <path d="M118 230 L166 230" stroke-width="0.2"/>
      <path d="M142 212 L142 176" stroke-width="0.55"/>
      <path d="M136 176 L148 176 L148 166 L136 166 Z" stroke-width="0.5"/>
      <path d="M106 230 Q86 242 90 266" stroke-width="0.4"/>
      <path d="M178 230 Q198 242 194 266" stroke-width="0.4"/>
      <path d="M85 268 L92 268 M192 268 L199 268" stroke-width="0.25"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「請下廷尉誅」「衣朝衣斬東市」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">御史之冠，戴到最後一刻</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　削牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 284 L470 284" stroke-width="0.7"/>
      <path d="M296 208 L380 208 L380 272 L296 272 Z" stroke-width="0.8"/>
      <path d="M310 208 L310 272 M330 208 L330 272 M350 208 L350 272" stroke-width="0.25"/>
      <path d="M296 226 L380 226 M296 254 L380 254" stroke-width="0.3"/>
      <path d="M392 258 L442 242 L446 250 L396 266 Z" stroke-width="0.6"/>
      <path d="M442 244 L456 240" stroke-width="0.4"/>
      <circle cx="462" cy="238" r="3.6" stroke-width="0.4"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「請諸侯之罪過，削其地，收其枝郡」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一刀削牘，削的是別人的國</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　朝衣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M590 284 L676 284" stroke-width="0.7"/>
      <path d="M596 152 L676 152" stroke-width="0.7"/>
      <path d="M604 152 L604 168 M662 152 L662 168" stroke-width="0.3"/>
      <path d="M614 168 L636 190 L658 168 L666 254 L606 254 Z" stroke-width="1.0"/>
      <path d="M614 168 Q594 200 590 222 L600 230 Q612 200 622 182" stroke-width="0.55"/>
      <path d="M658 168 Q678 200 682 222 L672 230 Q660 200 650 182" stroke-width="0.55"/>
      <path d="M622 178 L636 190 L650 178" stroke-width="0.35"/>
      <path d="M606 214 L666 214" stroke-width="0.3"/>
      <path d="M636 214 L636 226" stroke-width="0.2"/>
      <path d="M606 246 L666 246" stroke-width="0.15"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「上令鼂錯衣朝衣斬東市」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">這件衣服是他一生的名分，也是憑據</text>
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
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　引卻之席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 232 L204 232 L214 268 L50 268 Z" stroke-width="0.7"/>
      <path d="M50 238 L200 238" stroke-width="0.2"/>
      <path d="M124 232 L126 268" stroke-width="0.3"/>
      <path d="M66 244 L94 244 L94 258 L66 258 Z" stroke-width="0.4"/>
      <path d="M152 252 L186 258" stroke-width="0.3"/>
      <path d="M180 253 L186 258 L180 263" stroke-width="0.3"/>
      <path d="M140 246 L148 246" stroke-width="0.25"/>
    </g>
    <text x="142" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「袁盎引卻慎夫人坐」</text>
    <text x="142" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">一寸之後，就是人彘與安穩之間</text>
  </g>
  <g data-i="1" cursor="pointer">
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　決張之夜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 280 L470 280" stroke-width="0.7"/>
      <path d="M296 210 Q380 176 464 210" stroke-width="0.7"/>
      <path d="M296 210 L296 280 M464 210 L464 280" stroke-width="0.6"/>
      <path d="M330 202 L330 272 M430 202 L430 272" stroke-width="0.2"/>
      <path d="M366 194 L374 240" stroke-width="0.5"/>
      <path d="M394 194 L384 240" stroke-width="0.5"/>
      <circle cx="380" cy="212" r="5.5" stroke-width="0.6"/>
      <path d="M380 218 L380 250" stroke-width="0.55"/>
      <path d="M374 248 L386 248" stroke-width="0.4"/>
      <path d="M376 250 L374 278 M384 250 L386 278" stroke-width="0.45"/>
      <path d="M370 278 L378 278 M386 278 L394 278" stroke-width="0.35"/>
      <path d="M380 230 L404 226" stroke-width="0.4"/>
      <path d="M404 226 L410 278" stroke-width="0.45"/>
      <path d="M405 278 L415 278" stroke-width="0.3"/>
    </g>
    <text x="380" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「乃以刀決張，道從醉卒隧出」</text>
    <text x="380" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">十年前一次不追究，換回今夜一張割開的帳</text>
  </g>
  <g data-i="2" cursor="pointer">
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　郭門之刺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M510 284 L716 284" stroke-width="0.7"/>
      <path d="M528 284 L528 206 L600 206 L600 284" stroke-width="0.8"/>
      <path d="M534 214 L594 214 L594 278 L534 278 Z" stroke-width="0.4"/>
      <path d="M564 214 L564 278" stroke-width="0.2"/>
      <circle cx="580" cy="242" r="3" stroke-width="0.35"/>
      <circle cx="644" cy="212" r="5.5" stroke-width="0.6"/>
      <path d="M644 218 L644 250" stroke-width="0.55"/>
      <path d="M638 248 L650 248" stroke-width="0.4"/>
      <path d="M640 250 L638 278 M648 250 L650 278" stroke-width="0.45"/>
      <path d="M634 278 L642 278 M648 278 L656 278" stroke-width="0.35"/>
      <path d="M644 230 L654 244" stroke-width="0.4"/>
      <path d="M654 244 L660 262" stroke-width="0.4"/>
      <path d="M606 278 L638 272" stroke-width="0.45"/>
      <path d="M632 268 L638 272 L632 275" stroke-width="0.25"/>
    </g>
    <text x="618" y="312" text-anchor="middle" font-size="10" fill="#8C2E23" stroke="none">「梁刺客後曹輩果遮刺殺盎安陵郭門外」</text>
    <text x="618" y="332" text-anchor="middle" font-size="9" fill="#7C6D5C" stroke="none">名擋得住第一刀，擋不住第十刀</text>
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
        {"k": "一　法冠", "say": "「請下廷尉誅」——丞相要用一頂法冠下的法，殺一個鑿牆的內史；「上令鼂錯衣朝衣斬東市」——最後一頂法冠戴著上朝，也戴著去死。漢代的御史冠叫法冠，又名獬豸冠，取一角獸能觸不直之義。這篇裏的「法」有兩次落到鼂錯身上：一次是丞相請誅而他脫了，一次是皇帝下令而他沒脫。同一頂冠，隔了幾個月，判若兩人。"},
        {"k": "二　削牘", "say": "「遷為御史大夫，請諸侯之罪過，削其地，收其枝郡。」——木牘上寫諸侯之罪，旁邊一把削刀。削，是削字，也是削地：漢初的刀筆吏，用刀刮去錯字，也用刀刮去別人的郡縣。三十章新令，改的是天下的字；十餘日後七國反，旗上寫的卻是他的名字。「削」這個字占在最要緊的位置上，一邊是文書，一邊是兵。"},
        {"k": "三　朝衣", "say": "「上令鼂錯衣朝衣斬東市。」——不脫冠、不解帶、不換衣，穿著上朝的衣服去東市。史公只加了「衣朝衣」三字，殘酷全出：這件衣服是他一生的名分（太子家令、內史、御史大夫，都是朝衣），也是他被殺的憑據（以朝臣之身受朝堂之斬）。名分之為物，可以穿，可以脫，可以拿來殺人。"},
    ]
    return page("三物", "列傳四十一　袁盎鼂錯列傳　法冠　削牘　朝衣", A_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lza"'),
                height=620, tip="三格：法冠·削牘·朝衣")


def b():
    d = [
        {"k": "一　引卻之席", "say": "「及坐，郎署長布席，袁盎引卻慎夫人坐。」——不是挪人，是挪席；一席之退，退的是「妾主同坐」這條界。接著那句「陛下所以為慎夫人，適所以禍之。陛下獨不見『人彘』乎」把界線說成了保命：寵到與皇后同席，就是把她放到呂后那樣的處境裏去。一段諫辭，換來座位歸位、皇帝息怒、寵妃五十斤金。"},
        {"k": "二　決張之夜", "say": "「及袁盎使吳見守，從史適為守盎校尉司馬……司馬夜引袁盎起」——割開帳幕，從醉卒的隊列裏直穿出去。這個司馬，就是當年盜他侍兒、被他「弗泄，遇之如故」又「以侍者賜之」的從史。十年後一帳之報：他傾出全部行裝買二石醇醪，把守卒灌醉。袁盎還要替他養親，「吾不足以累公」。全篇最暖的一段，寫在一個最冷的圍守裏。"},
        {"k": "三　郭門之刺", "say": "「刺者至關中，問袁盎，諸君譽之皆不容口。乃見袁盎曰：臣受梁王金來刺君，君長者，不忍刺君。然後刺君者十餘曹，備之！」——第一批刺客把刀放下了，還替他報信；後批卻在安陵郭門外遮住了他。太史公把「名」的兩面寫在一處：名能使人不忍，也能使諸侯必殺。他死在自己家鄉的城門外，太史公四個字收屍：竟以名敗。"},
    ]
    return page("三事", "列傳四十一　袁盎鼂錯列傳　引卻之席　決張之夜　郭門之刺", B_HTML,
                "const DATA=" + json.dumps(d, ensure_ascii=False) + ";\n" + JS.replace('"ID"', '"lzb"'),
                height=620, tip="三格：引卻之席·決張之夜·郭門之刺")


FIGS = {
    "sh101-a-sanwu": a,
    "sh101-b-sanshi": b,
}
