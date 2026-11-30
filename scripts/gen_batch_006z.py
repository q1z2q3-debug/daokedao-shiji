# -*- coding: utf-8 -*-
"""秦始皇本纪 章十七至二十一 十图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain)
from gen_batch_005x import jue
from gen_batch_005z6 import yin_
from gen_batch_006x import gong, huang, jun_bei
from gen_batch_006y import hai_shi, chang_cheng, song, hu_fu, shu_jian
from gen_batch_004y import city3

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def a_fang(x, y, s=1.0):
    """阿房前殿：三重台基，重檐大殿，左右立阙。"""
    b = [rect(x - 76 * s, y - 12 * s, 152 * s, 12 * s, 0.11, DARK),
         rect(x - 64 * s, y - 24 * s, 128 * s, 12 * s, 0.10, DARK),
         rect(x - 52 * s, y - 34 * s, 104 * s, 10 * s, 0.09, DARK),
         # 殿身
         rect(x - 40 * s, y - 74 * s, 80 * s, 40 * s, 0.08, DARK),
         # 下檐
         p(f"M {x-52*s} {y-74*s} L {x-30*s} {y-86*s} L {x+30*s} {y-86*s} L {x+52*s} {y-74*s} Z", 0.10, DARK),
         # 上檐
         p(f"M {x-34*s} {y-86*s} L {x-18*s} {y-104*s} L {x+18*s} {y-104*s} L {x+34*s} {y-86*s} Z", 0.11, DARK),
         # 柱
         line(x - 24 * s, y - 34 * s, x - 24 * s, y - 72 * s, 0.05, LIGHT),
         line(x, y - 34 * s, x, y - 86 * s, 0.05, LIGHT),
         line(x + 24 * s, y - 34 * s, x + 24 * s, y - 72 * s, 0.05, LIGHT),
         # 门
         p(f"M {x-10*s} {y} L {x-10*s} {y-22*s} Q {x} {y-28*s} {x+10*s} {y-22*s} L {x+10*s} {y} Z", 0.05, LIGHT),
         # 阙
         rect(x - 56 * s, y - 46 * s, 8 * s, 34 * s, 0.07, DARK),
         rect(x + 48 * s, y - 46 * s, 8 * s, 34 * s, 0.07, DARK),
         line(x - 86 * s, y, x + 86 * s, y, 0.04, LIGHT)]
    return b


def keng(x, y, s=1.0):
    """坑：地面剖开，坑底横陈，其上覆土。"""
    b = [line(x - 78 * s, y - 42 * s, x - 30 * s, y - 42 * s, 0.09, DARK),
         line(x + 30 * s, y - 42 * s, x + 78 * s, y - 42 * s, 0.09, DARK),
         p(f"M {x-30*s} {y-42*s} L {x-22*s} {y} L {x+22*s} {y} L {x+30*s} {y-42*s}", 0.12, DARK),
         line(x - 22 * s, y, x + 22 * s, y, 0.06, LIGHT)]
    # 坑底之人（横陈）
    for i in range(4):
        cx = x - 14 * s + i * 10 * s
        b.append(p(f"M {cx-6*s} {y-2*s} L {cx-6*s} {y-9*s} L {cx+6*s} {y-9*s} L {cx+6*s} {y-2*s}", 0.05, LIGHT))
        b.append(circ(cx, y - 12 * s, 2 * s, 0.06, LIGHT))
    # 简
    b.append(line(x + 34 * s, y - 36 * s, x + 52 * s, y - 36 * s, 0.05, LIGHT))
    return b


def yun_shi(x, y, s=1.0):
    """陨石：不圆之石，上有刻痕，落地成坑。"""
    b = [p(f"M {x-26*s} {y-8*s} L {x-30*s} {y-40*s} L {x-14*s} {y-62*s} L {x+6*s} {y-54*s} "
           f"L {x+22*s} {y-66*s} L {x+30*s} {y-34*s} L {x+26*s} {y-8*s} Z", 0.13, DARK),
         line(x - 20 * s, y - 34 * s, x + 8 * s, y - 30 * s, 0.06, LIGHT),
         line(x - 18 * s, y - 24 * s, x + 12 * s, y - 20 * s, 0.06, LIGHT),
         # 落痕
         line(x - 4 * s, y - 72 * s, x - 2 * s, y - 92 * s, 0.08, DARK),
         line(x + 2 * s, y - 74 * s, x + 6 * s, y - 90 * s, 0.05, LIGHT),
         # 坑
         p(f"M {x-44*s} {y} Q {x} {y+10*s} {x+44*s} {y}", 0.08, DARK)]
    return b


def yu_bi(x, y, s=1.0):
    """玉璧：大圆环，中孔，面有谷纹。"""
    b = [circ(x, y - 48 * s, 32 * s, 0.10, DARK),
         circ(x, y - 48 * s, 10 * s, 0.08, DARK)]
    for i in range(12):
        import math
        a = i * math.pi / 6
        px = x + math.cos(a) * 22 * s
        py = y - 48 * s + math.sin(a) * 22 * s
        b.append(circ(px, py, 1.8 * s, 0.05, LIGHT))
    b.append(line(x - 40 * s, y, x + 40 * s, y, 0.04, LIGHT))
    return b


def nu(x, y, s=1.0):
    """连弩：横臂在前，立弓张弦，上有望山，下有悬刀。"""
    b = [rect(x - 46 * s, y - 33 * s, 74 * s, 6 * s, 0.09, DARK),      # 弩臂
         p(f"M {x+28*s} {y-64*s} Q {x+44*s} {y-34*s} {x+28*s} {y-2*s}", 0.12, DARK),  # 弓
         line(x + 28 * s, y - 64 * s, x + 2 * s, y - 34 * s, 0.06, LIGHT),  # 弦
         line(x + 28 * s, y - 2 * s, x + 2 * s, y - 34 * s, 0.06, LIGHT),
         line(x + 2 * s, y - 34 * s, x + 2 * s, y - 48 * s, 0.07, DARK),    # 望山
         line(x - 4 * s, y - 33 * s, x - 4 * s, y - 20 * s, 0.06, DARK),    # 悬刀
         p(f"M {x-46*s} {y-30*s} L {x-58*s} {y-26*s}", 0.05, LIGHT),        # 柲尾
         line(x - 62 * s, y, x + 54 * s, y, 0.04, LIGHT)]
    return b


def shi_bei(x, y, s=1.0):
    """诏书刻石：宽碑一面，文五行，下承小座。"""
    b = [rect(x - 20 * s, y - 82 * s, 40 * s, 66 * s, 0.10, DARK),
         p(f"M {x-22*s} {y-82*s} Q {x} {y-92*s} {x+22*s} {y-82*s}", 0.09, DARK),
         rect(x - 26 * s, y - 16 * s, 52 * s, 8 * s, 0.07, DARK)]
    for i in range(5):
        yy = y - 74 * s + i * 11 * s
        b.append(line(x - 15 * s, yy, x + 15 * s, yy, 0.06, DARK))
    b.append(line(x - 50 * s, y, x + 50 * s, y, 0.04, LIGHT))
    return b


def kuai_ji(x, y, s=1.0):
    """会稽刻石：山足之上立碑，碑面有文。"""
    b = [p(f"M {x-56*s} {y} L {x-40*s} {y-22*s} L {x-18*s} {y-10*s} L {x+6*s} {y-26*s} "
           f"L {x+30*s} {y-8*s} L {x+50*s} {y-24*s} L {x+62*s} {y} Z", 0.10, DARK),
         rect(x - 16 * s, y - 76 * s, 32 * s, 56 * s, 0.11, DARK),
         p(f"M {x-18*s} {y-76*s} Q {x} {y-86*s} {x+18*s} {y-76*s}", 0.09, DARK),
         rect(x - 22 * s, y - 22 * s, 44 * s, 6 * s, 0.07, DARK)]
    for i in range(5):
        yy = y - 68 * s + i * 10 * s
        b.append(line(x - 12 * s, yy, x + 12 * s, yy, 0.06, DARK))
    b.append(line(x - 66 * s, y, x + 68 * s, y, 0.04, LIGHT))
    return b


def ju_yu(x, y, s=1.0):
    """巨鱼：长身、背鳍、尾分，目圆。"""
    b = [p(f"M {x-58*s} {y-30*s} Q {x-20*s} {y-56*s} {x+18*s} {y-46*s} Q {x+46*s} {y-40*s} {x+52*s} {y-30*s} "
           f"Q {x+40*s} {y-16*s} {x+10*s} {y-14*s} Q {x-24*s} {y-14*s} {x-58*s} {y-30*s} Z", 0.13, DARK),
         p(f"M {x+52*s} {y-30*s} L {x+68*s} {y-46*s} L {x+64*s} {y-30*s} L {x+68*s} {y-14*s} Z", 0.09, DARK),
         p(f"M {x-6*s} {y-50*s} L {x+4*s} {y-66*s} L {x+16*s} {y-46*s}", 0.09, DARK),
         circ(x - 40 * s, y - 36 * s, 2.4 * s, 0.09, DARK),
         p(f"M {x-60*s} {y-30*s} Q {x-42*s} {y-44*s} {x-24*s} {y-40*s}", 0.05, LIGHT),
         line(x - 60 * s, y, x + 72 * s, y, 0.03, LIGHT)]
    return b


def wen_che(x, y, s=1.0):
    """辒凉车：封闭车箱，卷篷覆之，双轮，辕前出，帷垂。"""
    b = [rect(x - 34 * s, y - 46 * s, 68 * s, 34 * s, 0.08, DARK),
         p(f"M {x-38*s} {y-46*s} Q {x} {y-74*s} {x+38*s} {y-46*s}", 0.12, DARK),
         line(x - 38 * s, y - 46 * s, x + 38 * s, y - 46 * s, 0.07, DARK),
         circ(x - 28 * s, y - 4 * s, 12 * s, 0.08, DARK),
         circ(x + 28 * s, y - 4 * s, 12 * s, 0.08, DARK),
         line(x - 28 * s, y - 4 * s, x - 28 * s, y - 16 * s, 0.04, LIGHT),
         line(x + 28 * s, y - 4 * s, x + 28 * s, y - 16 * s, 0.04, LIGHT),
         p(f"M {x-34*s} {y-14*s} L {x-62*s} {y-6*s}", 0.06, DARK),
         line(x - 78 * s, y, x + 60 * s, y, 0.04, LIGHT)]
    for i in range(5):
        xx = x - 30 * s + i * 15 * s
        b.append(line(xx, y - 46 * s, xx, y - 12 * s, 0.04, LIGHT))
    return b


def miao(x, y, s=1.0):
    """七庙：台基之上，一庙一主，主列如屏。"""
    b = [rect(x - 62 * s, y - 10 * s, 124 * s, 10 * s, 0.10, DARK),
         rect(x - 50 * s, y - 20 * s, 100 * s, 10 * s, 0.08, DARK)]
    # 屋
    b += [p(f"M {x-44*s} {y-20*s} L {x-30*s} {y-40*s} L {x+30*s} {y-40*s} L {x+44*s} {y-20*s} Z", 0.11, DARK),
          rect(x - 30 * s, y - 20 * s, 60 * s, 4 * s, 0.06, LIGHT)]
    # 木主（七）
    for i in range(7):
        cx = x - 27 * s + i * 9 * s
        b.append(rect(cx - 2.5 * s, y - 66 * s, 5 * s, 24 * s, 0.07, DARK))
        b.append(line(cx - 3 * s, y - 42 * s, cx + 3 * s, y - 42 * s, 0.04, LIGHT))
    b.append(line(x - 70 * s, y, x + 70 * s, y, 0.04, LIGHT))
    return b


def xi_shu(x, y, s=1.0):
    """玺书：简册加封，封泥之上有玺印。"""
    b = [rect(x - 26 * s, y - 58 * s, 52 * s, 46 * s, 0.06, DARK)]
    for i in range(6):
        xx = x - 26 * s + (i + 1) * 7.4 * s
        b.append(line(xx, y - 58 * s, xx, y - 12 * s, 0.05, LIGHT))
    b.append(line(x - 26 * s, y - 34 * s, x + 26 * s, y - 34 * s, 0.05, DARK))
    # 封泥
    b += [p(f"M {x-8*s} {y-34*s} L {x-9*s} {y-20*s} L {x+9*s} {y-20*s} L {x+8*s} {y-34*s} Z", 0.09, DARK),
          rect(x - 5 * s, y - 31 * s, 10 * s, 8 * s, 0.0, DARK),
          line(x - 5 * s, y - 27 * s, x + 5 * s, y - 27 * s, 0.04, RED)]
    b.append(line(x - 48 * s, y, x + 48 * s, y, 0.04, LIGHT))
    return b


FIGS = {
    "sh006-17a-a-fang": ("阿房前殿·坑·东海之门", "阿房与坑术士　营宫、真人、四百六十人",
        [(lambda a, b: a_fang(a, b, 0.72), "阿房"), (keng, "坑"), (lambda a, b: jun_bei(a, b - 4, 0.9), "东海之门")],
        "先作前殿阿房，东西五百步，南北五十丈", "於是使御史悉案问诸生……皆阬之咸阳", "六"),

    "sh006-18a-tian-bian": ("荧惑·坠星为石·玉璧", "三十六年天变　三异并见",
        [(lambda a, b: circ(a, b - 56, 9) + circ(a, b - 56, 3), "荧惑守心"),
         (yun_shi, "坠星为石"), (yu_bi, "滈池之璧")],
        "三十六年，荧惑守心。有坠星下东郡，至地为石", "今年祖龙死……乃二十八年行渡江所沈璧也", "六"),

    "sh006-19a-hui-ji": ("会稽刻石·连弩·巨鱼", "三十七年南巡　祭禹、刻石、射鱼",
        [(kuai_ji, "会稽石"),
         (nu, "连弩"), (ju_yu, "巨鱼")],
        "上会稽，祭大禹，望于南海，而立石刻颂秦德", "见巨鱼，射杀一鱼。遂并海西", "六"),

    "sh006-20a-sha-qiu": ("辒凉车·鲍鱼·玺书", "沙丘之变　一车、一鱼、一封书",
        [(wen_che, "辒凉车"), (lambda a, b: ju_yu(a, b, 0.78), "鲍鱼"), (lambda a, b: xi_shu(a, b, 1.15), "玺书")],
        "七月丙寅，始皇崩於沙丘平台", "令车载一石鲍鱼，以乱其臭", "六"),

    "sh006-21a-er-shi": ("七庙·诏书刻石·东海", "二世元年　尊庙、东巡、刻石",
        [(miao, "七庙"), (shi_bei, "诏书刻石"),
         (hai_shi, "并海")],
        "令群臣议尊始皇庙……自襄公已下轶毁，所置凡七庙", "尽刻始皇所立刻石，石旁著大臣从者名", "六"),
}


BFIGS = {
    "sh006-17b-a-fang": ("阿房与坑术士", "极欲·微行·四百六十人",
        [("极欲", "「吾闻周文王都丰，武王都镐」：以帝王之都自居，先造前殿。", "阿房"),
         ("微行", "卢生说「人主时为微行以辟恶鬼」；梁山宫泄语，旁者尽杀。求仙先求隐。", "真人"),
         ("坑", "侯生卢生亡去，御史案问诸生，犯禁者四百六十余人坑之咸阳。", "四百六十")],
        "求不死者，最急于杀人", "六"),

    "sh006-18b-tian-bian": ("三十六年天变", "荧惑·坠星·祖龙",
        [("守心", "荧惑守心，星占之大凶。天象入史，是人事的注脚。", "荧惑"),
         ("刻石", "东郡坠石，有人刻「始皇帝死而地分」。石旁居人尽诛，石亦燔销。", "地分"),
         ("祖龙", "华阴道有人遗璧，曰「今年祖龙死」。璧是二十八年沉江之璧。", "祖龙")],
        "天不足畏，人言可畏", "六"),

    "sh006-19b-hui-ji": ("三十七年南巡", "祭禹·颂德·射鱼",
        [("祭禹", "望祀虞舜于九嶷，上会稽祭大禹。巡狩至东南，礼及古圣。", "会稽"),
         ("刻石", "「皇帝休烈，平一宇内」；后半专论风俗：有子而嫁、寄豭、逃嫁，皆入刑名。", "风俗"),
         ("射鱼", "徐巿诈称大鲛阻路，始皇自以连弩候之，之罘射杀一鱼。求仙至于射鱼。", "连弩")],
        "石上颂德，海上求药，两事同巡", "六"),

    "sh006-20b-sha-qiu": ("沙丘之变", "一车·一书·一鱼",
        [("属书", "病平原津，为玺书赐扶苏「与丧会咸阳而葬」，书封未授。", "玺书"),
         ("沙丘", "七月丙寅崩于沙丘平台。李斯秘之，棺载辒凉车，百官奏事如故。", "沙丘"),
         ("鲍鱼", "暑，车臭，诏载一石鲍鱼以乱其臭。帝崩而无人知，秦亡自此。", "鲍鱼")],
        "一封未授之书，改写一世", "六"),

    "sh006-21b-er-shi": ("二世元年", "尊庙·东巡·刻石",
        [("尊庙", "群臣议尊始皇庙为帝者祖庙，天子独奉酌祠；自襄公以下轶毁，置七庙。", "七庙"),
         ("东巡", "二世与赵高谋：不巡则见弱。春东行郡县，李斯从。", "东行"),
         ("刻石", "尽刻始皇所立刻石，旁著从臣名；别刻诏书明「袭号而辞不称」。", "刻石")],
        "继承者做的第一件事，是把名字刻在别人的石头上", "六"),
}


HDR = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="760" height="540" viewBox="0 0 760 540">\n'
FTR = '\n</svg>\n'


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, (title, sub, items, foot, quote, zh) in FIGS.items():
        open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8").write(HDR + mfig(title, sub, items, foot, quote, zh) + FTR)
        print("write", name)
    for name, (title, sub, rows, concl, zh) in BFIGS.items():
        open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8").write(HDR + bfig(title, sub, rows, concl, zh) + FTR)
        print("write", name)


if __name__ == "__main__":
    main()
