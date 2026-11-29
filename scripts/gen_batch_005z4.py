# -*- coding: utf-8 -*-
"""秦本纪 章十三至章十六 八图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain)
from gen_batch_001x import che, ding
from gen_batch_005x import ge
from gen_batch_005z import yi_cheng, xian_yi
from gen_batch_004y import city3

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def he_shui(x, y, s=1.0):
    """河曲：两崖夹水，水回曲而流。"""
    up = f"M {x-66*s} {y-54*s} Q {x-40*s} {y-64*s} {x-14*s} {y-52*s} Q {x+10*s} {y-40*s} {x+32*s} {y-46*s} Q {x+52*s} {y-52*s} {x+66*s} {y-48*s}"
    dn = f"M {x-66*s} {y-14*s} Q {x-40*s} {y-24*s} {x-14*s} {y-12*s} Q {x+10*s} {y} {x+32*s} {y-6*s} Q {x+52*s} {y-12*s} {x+66*s} {y-8*s}"
    b = [p(up, 0.12, DARK), p(dn, 0.10, DARK),
         # 水：两崖之间薄填
         p(up + " L " + f"{x+66*s} {y-8*s} L {x+32*s} {y-6*s} L {x+10*s} {y} L {x-14*s} {y-12*s} L {x-40*s} {y-24*s} L {x-66*s} {y-14*s}" + " Z", 0.05, LIGHT)]
    for i in range(3):
        yy = y - 34 * s + i * 9 * s
        b += [p(f"M {x-54*s} {yy} Q {x-30*s} {yy-5*s} {x-6*s} {yy} Q {x+18*s} {yy+5*s} {x+40*s} {yy} Q {x+52*s} {yy-2*s} {x+56*s} {yy}", 0.06, LIGHT)]
    b += [line(x - 68 * s, y, x + 68 * s, y, 0.04, LIGHT)]
    return b


def ku_ting(x, y, s=1.0):
    """秦庭之哭：庭中二柱一梁，阶前一人跪伏而泣。"""
    b = [line(x - 48 * s, y, x - 48 * s, y - 98 * s, 0.14, DARK),
         line(x + 48 * s, y, x + 48 * s, y - 98 * s, 0.14, DARK),
         line(x - 56 * s, y - 98 * s, x + 56 * s, y - 98 * s, 0.10, DARK),
         p(f"M {x-54*s} {y} L {x-42*s} {y} L {x-44*s} {y-8*s} L {x-52*s} {y-8*s} Z", 0.08, DARK),
         p(f"M {x+42*s} {y} L {x+54*s} {y} L {x+52*s} {y-8*s} L {x+44*s} {y-8*s} Z", 0.08, DARK),
         line(x - 26 * s, y - 12 * s, x + 26 * s, y - 12 * s, 0.08, LIGHT)]
    # 跪伏之人：首低、背弓、手伏地
    b += [circ(x - 20 * s, y - 50 * s, 9 * s, 0.12, DARK),
          p(f"M {x-16*s} {y-42*s} Q {x+2*s} {y-44*s} {x+12*s} {y-22*s} L {x+12*s} {y-4*s} L {x-14*s} {y-4*s} Q {x-20*s} {y-24*s} {x-16*s} {y-42*s} Z", 0.16, DARK),
          line(x - 6 * s, y - 10 * s, x - 26 * s, y - 4 * s, 0.10, DARK),
          line(x + 6 * s, y - 8 * s, x + 22 * s, y - 4 * s, 0.08, LIGHT),
          # 泪
          line(x - 25 * s, y - 40 * s, x - 25 * s, y - 32 * s, 0.06, LIGHT),
          line(x - 15 * s, y - 39 * s, x - 15 * s, y - 31 * s, 0.06, LIGHT),
          line(x - 58 * s, y, x + 58 * s, y, 0.06, LIGHT)]
    return b


def qian_he(x, y, s=1.0):
    """堑河：沟堑一道横于前，河浪在后。"""
    b = [# 河在后
         p(f"M {x-60*s} {y-58*s} Q {x-32*s} {y-66*s} {x} {y-58*s} Q {x+30*s} {y-50*s} {x+60*s} {y-58*s}", 0.12, DARK)]
    for i in range(2):
        yy = y - 50 * s + i * 6 * s
        b += [p(f"M {x-54*s} {yy} Q {x-28*s} {yy-4*s} {x-2*s} {yy} Q {x+24*s} {yy+4*s} {x+52*s} {yy}", 0.05, LIGHT)]
    # 堑：上口宽，下底窄
    b += [p(f"M {x-62*s} {y-24*s} L {x-46*s} {y-4*s} L {x+46*s} {y-4*s} L {x+62*s} {y-24*s}", 0.16, DARK),
          line(x - 62 * s, y - 24 * s, x + 62 * s, y - 24 * s, 0.12, DARK),
          line(x - 46 * s, y - 4 * s, x + 46 * s, y - 4 * s, 0.08, LIGHT),
          line(x - 66 * s, y, x + 66 * s, y, 0.06, LIGHT)]
    return b


def san_jin(x, y, s=1.0):
    """三晋之鼎：三鼎并列，大小略等，各具双耳三足。"""
    b = []
    for i, dx in enumerate((-44, 0, 44)):
        px = x + dx * s
        b += [p(f"M {px-16*s} {y-56*s} Q {px-16*s} {y-40*s} {px} {y-38*s} Q {px+16*s} {y-40*s} {px+16*s} {y-56*s} Z", 0.18, DARK),
              line(px - 18 * s, y - 56 * s, px + 18 * s, y - 56 * s, 0.10, DARK),
              p(f"M {px-16*s} {y-66*s} Q {px-22*s} {y-66*s} {px-20*s} {y-58*s}", 0.08, DARK),
              p(f"M {px+16*s} {y-66*s} Q {px+22*s} {y-66*s} {px+20*s} {y-58*s}", 0.08, DARK),
              line(px - 10 * s, y - 38 * s, px - 12 * s, y - 12 * s, 0.10, DARK),
              line(px + 10 * s, y - 38 * s, px + 12 * s, y - 12 * s, 0.10, DARK),
              line(px, y - 38 * s, px, y - 12 * s, 0.08, DARK),
              line(px - 14 * s, y - 12 * s, px + 14 * s, y - 12 * s, 0.04, LIGHT)]
    b += [line(x - 62 * s, y, x + 62 * s, y, 0.06, LIGHT)]
    return b


def wei_gong(x, y, s=1.0):
    """庶长围公：小城之垣，外列三戈，围其宫。"""
    b = [# 垣
         p(f"M {x-40*s} {y} L {x-40*s} {y-58*s} L {x-32*s} {y-58*s} L {x-32*s} {y-66*s} L {x-22*s} {y-66*s} "
           f"L {x-22*s} {y-58*s} L {x+22*s} {y-58*s} L {x+22*s} {y-66*s} L {x+32*s} {y-66*s} L {x+32*s} {y-58*s} "
           f"L {x+40*s} {y-58*s} L {x+40*s} {y}", 0.18, DARK),
         line(x - 40 * s, y, x + 40 * s, y, 0.12, DARK),
         p(f"M {x-8*s} {y} L {x-8*s} {y-36*s} L {x+8*s} {y-36*s} L {x+8*s} {y} Z", 0.10, DARK)]
    # 外列五戈（围兵）
    for dx in (-58, -48, 46, 56):
        b += [line(x + dx * s, y, x + dx * s, y - 46 * s, 0.12, DARK),
              p(f"M {x+dx*s} {y-46*s} L {x+(dx+14)*s} {y-42*s} L {x+dx*s} {y-38*s} Z", 0.10, DARK)]
    b += [line(x + 34 * s, y, x + 34 * s, y - 40 * s, 0.10, DARK),
          p(f"M {x+34*s} {y-40*s} L {x+48*s} {y-36*s} L {x+34*s} {y-32*s} Z", 0.08, DARK)]
    b += [line(x - 62 * s, y, x + 62 * s, y, 0.06, LIGHT)]
    return b


def yuan(x, y, s=1.0):
    """沈渊：断崖直下，深水一泓，水纹盘旋，旁有沉者之痕。"""
    b = [# 断崖（左，竖壁有层理）
         p(f"M {x-64*s} {y} L {x-64*s} {y-84*s} L {x-26*s} {y-84*s} L {x-22*s} {y-40*s} L {x-18*s} {y} Z", 0.14, DARK),
         line(x - 56 * s, y - 70 * s, x - 30 * s, y - 74 * s, 0.05, LIGHT),
         line(x - 54 * s, y - 52 * s, x - 28 * s, y - 56 * s, 0.05, LIGHT),
         line(x - 52 * s, y - 34 * s, x - 26 * s, y - 36 * s, 0.05, LIGHT),
         # 水面
         p(f"M {x-18*s} {y-40*s} Q {x+16*s} {y-46*s} {x+50*s} {y-36*s} Q {x+60*s} {y-30*s} {x+66*s} {y-22*s} "
           f"L {x+66*s} {y-8*s} L {x-18*s} {y-8*s} Z", 0.10, LIGHT)]
    for i in range(3):
        yy = y - 34 * s + i * 8 * s
        b += [p(f"M {x-8*s} {yy} Q {x+16*s} {yy-4*s} {x+40*s} {yy} Q {x+54*s} {yy+3*s} {x+62*s} {yy}", 0.05, LIGHT)]
    # 渊心（深）
    b += [circ(x + 28 * s, y - 20 * s, 8 * s, 0.05, LIGHT),
          circ(x + 28 * s, y - 20 * s, 3 * s, 0.08, DARK),
          line(x - 68 * s, y, x + 68 * s, y, 0.04, LIGHT)]
    return b


FIGS = {
    "sh005-13a-ling-hu-he-qu": ("令狐之车·河曲之水·武城", "康共桓　送君、报役、争胜",
        [(che, "令狐之送"), (he_shui, "河曲"), (yi_cheng, "武城")],
        "秦以兵送至令狐，晋立襄公子而反击秦师", "战于河曲，大败晋军", "五"),

    "sh005-14a-hou-zi-qian-cheng": ("后子千乘·秦庭之哭·五百乘", "景哀惠　奔晋、乞师、救楚",
        [(che, "车重千乘"), (ku_ting, "申包胥哭庭"), (ge, "五百乘")],
        "乃奔晋，车重千乘", "七日不食，日夜哭泣；于是秦乃发五百乘救楚", "五"),

    "sh005-15a-qian-he-xian-pin-yang": ("堑河之沟·频阳之县·三晋之鼎", "悼厉共　画界、置县、分晋",
        [(qian_he, "堑河旁"), (xian_yi, "初县频阳"), (san_jin, "三晋")],
        "十六年，堑河旁", "二十一年，初县频阳……分其国与赵、韩、魏", "五"),

    "sh005-16a-shu-chang-wei-gong": ("庶长围公·南郑之城·沈渊", "躁至出子　围君、反邑、弑君",
        [(wei_gong, "围怀公"), (city3, "南郑"), (yuan, "沈之渊旁")],
        "庶长晁与大臣围怀公，怀公自杀", "杀出子及其母，沈之渊旁", "五"),
}


BFIGS = {
    "sh005-13b-ling-hu-jia-he": ("康共桓", "令狐之欺·河曲之胜·夹河倍盟",
        [("令狐", "秦以兵送雍至令狐，晋立襄公子而反击，秦师败：扶立他人之君，最易落空。", "送雍"),
         ("河曲", "取武城、羁马，战于河曲而大败晋军：报役可胜，报役之政不能立。", "报役"),
         ("倍盟", "夹河而盟，归而倍之，与翟谋晋；晋率诸侯伐秦，追至泾而还。盟一坏，此后只剩兵。", "夹河")],
        "欺人者亦被人欺", "五"),

    "sh005-14b-ku-qin-ting": ("景哀惠", "后子奔晋·秦女嫁楚·哭庭救楚",
        [("后子", "车重千乘，一谗即走；对晋平公曰「待其后世乃归」：大臣之富，是君权之病。", "千乘"),
         ("秦女", "楚平王为太子建求秦女，女至而自娶之；建亡、伍子胥奔吴，吴遂入郢。", "自娶"),
         ("哭庭", "申包胥七日不食、日夜哭泣，秦发五百乘救楚，败吴师：救邻即是自固。", "七日")],
        "一桩婚事改写两国", "五"),

    "sh005-15b-san-jin-fen-jin": ("悼厉共", "堑河画界·初县频阳·三家分晋",
        [("堑河", "十六年堑河旁：不能进，则先画界；画界之后，才能对内而治。", "画界"),
         ("频阳", "二十一年初县频阳：县制由新取之戎地，入于关中腹地。", "初县"),
         ("分晋", "二十四年杀智伯，分晋与赵韩魏；秦未预其谋，而得其利。", "三家")],
        "不参与，也是一种位置", "五"),

    "sh005-16b-shu-yi-qi-jun": ("躁至出子", "数易君·立孙立叔·河西之失",
        [("数易君", "大臣围怀公而公自杀；立孙不立子；立叔祖不立子：继统之序，由庶长定。", "六君"),
         ("弑出子", "庶长改迎献公于河西，杀出子及其母，沈之渊旁：废立已成惯例。", "沈渊"),
         ("河西之失", "「君臣乖乱，故晋复强，夺秦河西地」：内乱之账，由国土来付。", "河西")],
        "君位如弈，国土为注", "五"),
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
