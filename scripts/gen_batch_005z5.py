# -*- coding: utf-8 -*-
"""秦本纪 章十七至章二十 八图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain)
from gen_batch_001x import ding
from gen_batch_004y import city3

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def kong_guo(x, y, s=1.0):
    """止从死：椁室已成，棺中空无一殉，生者立于椁外。"""
    b = [rect(x - 52 * s, y - 74 * s, 104 * s, 74 * s, 0.16, DARK),
         line(x - 52 * s, y - 62 * s, x + 52 * s, y - 62 * s, 0.05, LIGHT),
         rect(x - 28 * s, y - 48 * s, 56 * s, 34 * s, 0.10, LIGHT),
         p(f"M {x-30*s} {y-48*s} L {x+30*s} {y-48*s} L {x+36*s} {y-62*s} L {x-18*s} {y-66*s} Z", 0.08, LIGHT),
         line(x - 30 * s, y - 48 * s, x + 30 * s, y - 48 * s, 0.10, DARK),
         circ(x - 12 * s, y - 30 * s, 2.2 * s, 0.04, LIGHT),
         circ(x, y - 30 * s, 2.2 * s, 0.04, LIGHT),
         circ(x + 12 * s, y - 30 * s, 2.2 * s, 0.04, LIGHT),
         line(x - 70 * s, y, x + 70 * s, y, 0.05, LIGHT)]
    for sx in (-1, 1):
        xx = x + sx * 64 * s
        b += [circ(xx, y - 52 * s, 5 * s, 0.12, DARK),
              line(xx, y - 46 * s, xx, y - 18 * s, 0.12, DARK),
              line(xx - 9 * s, y - 34 * s, xx + 9 * s, y - 34 * s, 0.06, LIGHT),
              line(xx - 6 * s, y, xx, y - 18 * s, 0.08, LIGHT),
              line(xx + 6 * s, y, xx, y - 18 * s, 0.08, LIGHT)]
    return b


def fu_fu(x, y, s=1.0):
    """黼黻：礼服之纹。黼为斧刃黑白相次之横带，黻为两弓相背之亚形。"""
    b = [p(f"M {x-46*s} {y-6*s} L {x-46*s} {y-86*s} L {x-14*s} {y-96*s} L {x+14*s} {y-96*s} L {x+46*s} {y-86*s} L {x+46*s} {y-6*s} Z", 0.14, DARK),
         p(f"M {x-14*s} {y-96*s} L {x} {y-76*s} L {x+14*s} {y-96*s}", 0.10, DARK)]
    # 黼带：一横带，斧刃黑白相次
    band = y - 66 * s
    b += [line(x - 42 * s, band, x + 42 * s, band, 0.08, LIGHT),
          line(x - 42 * s, band + 18 * s, x + 42 * s, band + 18 * s, 0.08, LIGHT)]
    for j in range(6):
        xx = x - 36 * s + j * 13 * s
        tri = f"M {xx-6*s} {band+15*s} L {xx} {band+3*s} L {xx+6*s} {band+15*s} Z"
        b += [p(tri, 0.30, DARK) if j % 2 == 0 else p(tri, 0.04, LIGHT)]
    # 黻：两弓相背（亚形），下方
    b += [p(f"M {x-24*s} {y-40*s} Q {x-24*s} {y-12*s} {x-2*s} {y-12*s} Q {x-2*s} {y-40*s} {x-24*s} {y-40*s} Z", 0.18, DARK),
          p(f"M {x+2*s} {y-40*s} Q {x+2*s} {y-12*s} {x+24*s} {y-12*s} Q {x+24*s} {y-40*s} {x+2*s} {y-40*s} Z", 0.18, DARK),
          line(x - 26 * s, y - 26 * s, x + 26 * s, y - 26 * s, 0.04, LIGHT),
          line(x - 70 * s, y, x + 70 * s, y, 0.04, LIGHT)]
    return b


def ling_shu(x, y, s=1.0):
    """求贤令：木牍一版，编绳两道，字行为令。"""
    b = [p(f"M {x-44*s} {y-8*s} L {x-46*s} {y-86*s} L {x+46*s} {y-92*s} L {x+44*s} {y-12*s} Z", 0.16, DARK),
         rect(x - 40 * s, y - 84 * s, 82 * s, 72 * s, 0.05, LIGHT)]
    # 编绳
    for yy in (y - 70 * s, y - 32 * s):
        b += [line(x - 46 * s, yy, x + 46 * s, yy, 0.07, LIGHT)]
    # 字行
    for i in range(5):
        yy = y - 78 * s + i * 12 * s
        l = 58 * s if i % 2 == 0 else 44 * s
        b += [line(x - 30 * s, yy, x - 30 * s + l, yy, 0.05, LIGHT)]
    b += [line(x - 62 * s, y, x + 62 * s, y, 0.04, LIGHT)]
    return b


def fang_sheng(x, y, s=1.0):
    """商鞅方升：长方量器，一侧有柄，腹外刻铭。"""
    b = [# 腹（正面）
         p(f"M {x-40*s} {y-10*s} L {x-40*s} {y-54*s} L {x+34*s} {y-54*s} L {x+34*s} {y-10*s} Z", 0.14, DARK),
         # 口沿（斜视）
         p(f"M {x-40*s} {y-54*s} L {x-26*s} {y-64*s} L {x+44*s} {y-64*s} L {x+34*s} {y-54*s} Z", 0.10, LIGHT),
         line(x - 26 * s, y - 64 * s, x - 26 * s, y - 20 * s, 0.05, LIGHT),
         # 柄
         p(f"M {x+34*s} {y-44*s} L {x+52*s} {y-40*s} L {x+52*s} {y-30*s} L {x+34*s} {y-34*s} Z", 0.10, DARK),
         # 铭（三行小字）
         line(x - 30 * s, y - 46 * s, x + 24 * s, y - 46 * s, 0.04, LIGHT),
         line(x - 30 * s, y - 38 * s, x + 18 * s, y - 38 * s, 0.04, LIGHT),
         line(x - 30 * s, y - 30 * s, x + 22 * s, y - 30 * s, 0.04, LIGHT),
         line(x - 30 * s, y - 22 * s, x + 10 * s, y - 22 * s, 0.04, LIGHT),
         line(x - 62 * s, y, x + 62 * s, y, 0.05, LIGHT)]
    return b


def xian_yang(x, y, s=1.0):
    """咸阳冀阙：二阙夹道，阙上有楼，左右连以低垣。"""
    b = []
    for sx in (-1, 1):
        x0 = x + sx * 66 * s
        x1 = x + sx * 36 * s
        lo, hi = min(x0, x1), max(x0, x1)
        b += [p(f"M {lo} {y} L {lo} {y-38*s} L {lo+6*s} {y-38*s} L {lo+6*s} {y-46*s} L {lo+14*s} {y-46*s} L {lo+14*s} {y-38*s} "
                f"L {hi-8*s} {y-38*s} L {hi-8*s} {y-46*s} L {hi} {y-46*s} L {hi} {y} Z", 0.05, LIGHT)]
    for sx in (-1, 1):
        cx = x + sx * 16 * s
        w2 = 9 * s
        b += [rect(cx - w2, y - 92 * s, w2 * 2, 92 * s, 0.16, DARK),
              p(f"M {cx-w2-10*s} {y-92*s} L {cx-w2-2*s} {y-104*s} L {cx+w2+2*s} {y-104*s} L {cx+w2+10*s} {y-92*s} Z", 0.16, DARK),
              line(cx - w2 - 8 * s, y - 98 * s, cx + w2 + 8 * s, y - 98 * s, 0.06, LIGHT)]
    b += [line(x - 44 * s, y - 70 * s, x + 44 * s, y - 70 * s, 0.12, DARK),
          line(x - 70 * s, y, x + 70 * s, y, 0.05, LIGHT)]
    return b


def yin(x, y, s=1.0):
    """相邦之印：方印鼻钮，印面四字界格。"""
    b = [# 印身
         p(f"M {x-42*s} {y-10*s} L {x-42*s} {y-68*s} L {x+42*s} {y-68*s} L {x+42*s} {y-10*s} Z", 0.14, DARK),
         # 台
         p(f"M {x-30*s} {y-68*s} L {x-30*s} {y-76*s} L {x+30*s} {y-76*s} L {x+30*s} {y-68*s} Z", 0.10, LIGHT),
         # 鼻钮
         p(f"M {x-12*s} {y-76*s} Q {x-12*s} {y-90*s} {x} {y-90*s} Q {x+12*s} {y-90*s} {x+12*s} {y-76*s}", 0.10, DARK),
         # 界格
         line(x - 42 * s, y - 39 * s, x + 42 * s, y - 39 * s, 0.07, LIGHT),
         line(x, y - 68 * s, x, y - 10 * s, 0.07, LIGHT)]
    # 四字（以简笔方块示意，不写字）
    for i in range(2):
        for j in range(2):
            cx = x - 21 * s + j * 42 * s
            cy = y - 53 * s + i * 28 * s
            b += [circ(cx, cy, 5 * s, 0.05, LIGHT)]
    b += [line(x - 62 * s, y, x + 62 * s, y, 0.04, LIGHT)]
    return b


def han_zhong(x, y, s=1.0):
    """汉中置郡：汉水横流，岸上立郡垣。"""
    b = [p(f"M {x-66*s} {y-6*s} Q {x-30*s} {y-14*s} {x} {y-8*s} Q {x+34*s} {y-2*s} {x+66*s} {y-10*s}", 0.10, DARK),
         p(f"M {x-66*s} {y} Q {x-30*s} {y-8*s} {x} {y-2*s} Q {x+34*s} {y+4*s} {x+66*s} {y-4*s}", 0.06, LIGHT)]
    for i in range(2):
        yy = y - 24 * s + i * 7 * s
        b += [line(x - 40 * s, yy, x + 40 * s, yy, 0.04, LIGHT)]
    b += [p(f"M {x-25*s} {y-34*s} L {x-25*s} {y-80*s} L {x-17*s} {y-80*s} L {x-17*s} {y-88*s} L {x-7*s} {y-88*s} L {x-7*s} {y-80*s} "
            f"L {x+9*s} {y-80*s} L {x+9*s} {y-88*s} L {x+19*s} {y-88*s} L {x+19*s} {y-80*s} L {x+25*s} {y-80*s} L {x+25*s} {y-34*s} Z", 0.07, LIGHT),
          p(f"M {x-6*s} {y-34*s} L {x-6*s} {y-54*s} L {x+6*s} {y-54*s} L {x+6*s} {y-34*s} Z", 0.10, DARK),
          line(x - 70 * s, y, x + 70 * s, y, 0.04, LIGHT)]
    return b


def zhan_dao(x, y, s=1.0):
    """蜀道栈阁：绝壁之上，木栈横架，下有支柱。"""
    b = [# 绝壁（右）
         p(f"M {x+70*s} {y} L {x+70*s} {y-108*s} L {x+30*s} {y-96*s} L {x+22*s} {y-60*s} L {x+26*s} {y} Z", 0.14, DARK),
         line(x + 56 * s, y - 80 * s, x + 40 * s, y - 70 * s, 0.04, LIGHT),
         line(x + 58 * s, y - 50 * s, x + 38 * s, y - 44 * s, 0.04, LIGHT),
         # 栈道板
         p(f"M {x-70*s} {y-40*s} L {x+24*s} {y-52*s} L {x+28*s} {y-44*s} L {x-66*s} {y-32*s} Z", 0.12, DARK)]
    # 支柱
    for i in range(4):
        xx = x - 56 * s + i * 24 * s
        b += [line(xx, y - 34 * s - i * 4 * s, xx, y, 0.08, LIGHT)]
    b += [line(x - 70 * s, y, x + 70 * s, y, 0.04, LIGHT)]
    return b


FIGS = {
    "sh005-17a-li-yang-kong-guo": ("栎阳之城·空椁·黼黻", "献公　止从死、徙治、受贺",
        [(city3, "城栎阳"), (kong_guo, "止从死"), (fu_fu, "天子贺以黼黻")],
        "元年，止从死；二年，城栎阳", "二十一年，与晋战于石门，斩首六万，天子贺以黼黻", "五"),

    "sh005-18a-qiu-xian-fang-sheng": ("求贤之令·商君方升·咸阳冀阙", "孝公　下令、变法、徙都",
        [(ling_shu, "求贤令"), (fang_sheng, "商鞅方升"), (xian_yang, "咸阳冀阙")],
        "宾客群臣有能出奇计强秦者，吾且尊官，与之分土", "作为咸阳，筑冀阙，秦徙都之", "五"),

    "sh005-19a-xiang-yin-shu-dao": ("相邦之印·蜀道栈阁·汉中置郡", "惠文君　称王、连横、取蜀",
        [(yin, "张仪相印"), (zhan_dao, "蜀道"), (han_zhong, "汉中郡")],
        "十年，张仪相秦", "庶长章击楚于丹阳……取地六百里，置汉中郡", "五"),

    "sh005-20a-yi-yang-ju-ding": ("宜阳之城·丞相之印·举鼎绝膑", "武王　置相、拔宜阳、举鼎",
        [(city3, "宜阳"), (lambda a, b: yin(a-32, b, 0.62) + yin(a+32, b, 0.62), "左右二相"), (lambda a, b: ding(a, b, 0.80), "举鼎")],
        "四年，拔宜阳，斩首六万", "王与孟说举鼎，绝膑。八月，武王死", "五"),
}


BFIGS = {
    "sh005-17b-xian-gong-san-zheng": ("献公", "止从死·城栎阳·石门之胜",
        [("止从死", "元年即止从死：穆公以百七十七人殉，献公一令而绝之。政之善，先于政之强。", "止殉"),
         ("城栎阳", "二年城栎阳，徙治于东：从西垂的守，转为关中的图。都邑一动，攻守之势全变。", "徙治"),
         ("石门", "二十一年战石门，斩首六万，天子贺以黼黻：周室已微，而贺者犹在，名分尚可用。", "受贺")],
        "先止其暴，后图其强", "五"),

    "sh005-18b-xiao-gong-bian-fa": ("孝公", "求贤令·徙木立信·车裂商君",
        [("求贤令", "「与之分土」四字，是秦史上第一次以土地换人才。令下而卫鞅西入。", "分土"),
         ("变法", "内务耕稼，外劝战死；并乡聚为县，开阡陌，初为赋。法行自上，故先黥太子之傅。", "耕战"),
         ("车裂", "孝公卒，太子立，商鞅车裂以徇：变法之身可杀，变法之制不可回。", "车裂")],
        "人亡而法存，秦所以强", "五"),

    "sh005-19b-hui-wen-lian-heng": ("惠文君", "称王·连横·取蜀",
        [("称王", "十三年魏韩称王，秦亦王；名号既齐，秦与山东列国同列而争天下。", "称王"),
         ("连横", "张仪相秦，魏纳上郡，韩魏太子来朝；以言得地，胜于以兵得地。", "连横"),
         ("取蜀", "司马错灭蜀，取地置郡；又败楚丹阳、取汉中六百里。得蜀则得楚之上游。", "取蜀")],
        "得地者强，得势者王", "五"),

    "sh005-20b-wu-wang-ju-ding": ("武王", "置丞相·拔宜阳·绝膑",
        [("置丞相", "二年初置丞相，樗里疾、甘茂为左右：秦之相权，自此有专官。", "二相"),
         ("宜阳", "「欲容车通三川，窥周室」；四年拔宜阳，斩首六万，秦兵始得通于周。", "三川"),
         ("绝膑", "与孟说举鼎，绝膑而死，族孟说：以力为戏者，以力自毙。", "举鼎")],
        "通三川者得天下之势，举九鼎者失一身之命", "五"),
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
