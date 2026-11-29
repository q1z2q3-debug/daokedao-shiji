# -*- coding: utf-8 -*-
"""殷本纪 章三、章四 四图。760×540，纸墨五色白描。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD)
from gen_batch_003x import jian_ce

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def tong_shu(x, y, s=1.0):
    """桐树：直干、三瓣之冠、大叶。"""
    b = [p(f"M {x-9*s} {y} L {x-7*s} {y-58*s} L {x+7*s} {y-58*s} L {x+9*s} {y}", 0.36, DARK),
         p(f"M {x} {y-54*s} L {x-24*s} {y-80*s}", 0.22, DARK),
         p(f"M {x} {y-60*s} L {x+26*s} {y-88*s}", 0.22, DARK)]
    # 三瓣之冠（一笔成廓）
    b += [p(f"M {x-46*s} {y-88*s} "
            f"Q {x-46*s} {y-124*s} {x-24*s} {y-126*s} "
            f"Q {x-8*s} {y-140*s} {x} {y-132*s} "
            f"Q {x+10*s} {y-146*s} {x+26*s} {y-126*s} "
            f"Q {x+48*s} {y-122*s} {x+44*s} {y-88*s} "
            f"Q {x+10*s} {y-76*s} {x-46*s} {y-88*s} Z", 0.34, DARK)]
    # 叶脉
    for dx, dy, ang in ((-24, -104, -20), (20, -112, 18), (-2, -118, 0)):
        b += [p(f"M {x+dx*s} {y+dy*s} Q {x+(dx-10)*s} {y+(dy-16)*s} {x+(dx-2)*s} {y+(dy-24)*s}", 0.12, LIGHT)]
    return b


def gong_men(x, y, s=1.0):
    """宫门：双阙夹门，门有阈。"""
    b = []
    for dx in (-58, 58):
        b += [p(f"M {x+(dx-16)*s} {y} L {x+(dx-16)*s} {y-74*s} L {x+(dx+16)*s} {y-74*s} L {x+(dx+16)*s} {y}", 0.34, DARK),
              line(x + (dx - 16) * s, y - 60 * s, x + (dx + 16) * s, y - 60 * s, 0.14, LIGHT),
              line(x + (dx - 16) * s, y - 46 * s, x + (dx + 16) * s, y - 46 * s, 0.10, LIGHT)]
    b += [p(f"M {x-34*s} {y} L {x-34*s} {y-56*s} L {x+34*s} {y-56*s} L {x+34*s} {y}", 0.30, DARK),
          line(x, y - 56 * s, x, y, 0.16, LIGHT),
          line(x - 34 * s, y - 10 * s, x + 34 * s, y - 10 * s, 0.12, LIGHT)]
    return b


def she_tan(x, y, s=1.0):
    """社坛：三级方坛，上有社树与石主。"""
    b = []
    for i, hw in enumerate((64, 50, 36)):
        yt = y - i * 14 * s
        b += [p(f"M {x-hw*s} {yt} L {x-hw*s} {yt-14*s} L {x+hw*s} {yt-14*s} L {x+hw*s} {yt}", 0.30, DARK)]
    ytop = y - 42 * s
    # 石主
    b += [p(f"M {x-10*s} {ytop} L {x-8*s} {ytop-26*s} L {x+8*s} {ytop-26*s} L {x+10*s} {ytop}", 0.26, DARK)]
    # 社树
    b += [p(f"M {x+34*s} {ytop} L {x+34*s} {ytop-40*s} L {x+40*s} {ytop-40*s} L {x+40*s} {ytop}", 0.22, DARK),
          p(f"M {x+37*s} {ytop-40*s} Q {x+18*s} {ytop-56*s} {x+22*s} {ytop-70*s} Q {x+37*s} {ytop-64*s} {x+52*s} {ytop-70*s} Q {x+56*s} {ytop-54*s} {x+37*s} {ytop-40*s}", 0.18, DARK)]
    return b


def chao_tang(x, y, s=1.0):
    """朝堂：台基、四柱、瓦顶、门。"""
    b = []
    # 台基
    b += [p(f"M {x-84*s} {y} L {x-84*s} {y-12*s} L {x+84*s} {y-12*s} L {x+84*s} {y}", 0.30, DARK),
          line(x - 84 * s, y - 12 * s, x + 84 * s, y - 12 * s, 0.16, LIGHT)]
    # 柱
    for dx in (-58, -20, 20, 58):
        b += [line(x + dx * s, y - 12 * s, x + dx * s, y - 62 * s, 0.28, DARK)]
    # 屋顶（反宇）
    b += [p(f"M {x-92*s} {y-62*s} Q {x-70*s} {y-70*s} {x-56*s} {y-70*s} L {x-30*s} {y-84*s} L {x+30*s} {y-84*s} L {x+56*s} {y-70*s} Q {x+70*s} {y-70*s} {x+92*s} {y-62*s}", 0.34, DARK),
          p(f"M {x-88*s} {y-64*s} L {x-56*s} {y-72*s} L {x+56*s} {y-72*s} L {x+88*s} {y-64*s}", 0.14, LIGHT),
          line(x - 30 * s, y - 84 * s, x + 30 * s, y - 84 * s, 0.14, LIGHT)]
    # 门
    b += [p(f"M {x-14*s} {y-12*s} L {x-14*s} {y-50*s} L {x+14*s} {y-50*s} L {x+14*s} {y-12*s}", 0.20, DARK),
          line(x, y - 50 * s, x, y - 12 * s, 0.10, LIGHT)]
    return b


def tai_miao(x, y, s=1.0):
    """太庙：三间、门、额。"""
    b = list(chao_tang(x, y, s * 0.92))
    b += [p(f"M {x-18*s} {y-88*s} L {x+18*s} {y-88*s} L {x+18*s} {y-100*s} L {x-18*s} {y-100*s} Z", 0.20, DARK)]
    for dx in (-92, 92):
        b += [line(x + dx * s, y - 12 * s, x + dx * s, y - 40 * s, 0.18, DARK)]
    return b


def sang_gu(x, y, s=1.0):
    """桑谷共生：一茎之上，左桑叶、右谷穗。"""
    b = []
    b += [p(f"M {x} {y} L {x} {y-96*s}", 0.30, DARK)]
    # 桑叶（左）
    for i in range(3):
        yy = y - 34 * s - i * 22 * s
        b += [p(f"M {x} {yy} L {x-30*s} {yy-8*s}", 0.14, LIGHT),
              p(f"M {x-30*s} {yy-8*s} Q {x-40*s} {yy-24*s} {x-22*s} {yy-28*s} Q {x-14*s} {yy-16*s} {x-30*s} {yy-8*s} Z", 0.16, DARK)]
    # 谷穗（右）
    for i in range(3):
        yy = y - 40 * s - i * 20 * s
        b += [line(x, yy, x + 20 * s, yy - 12 * s, 0.14, LIGHT),
              line(x + 20 * s, yy - 12 * s, x + 30 * s, yy - 4 * s, 0.10, LIGHT)]
        for j in range(3):
            b += [circ(x + 14 * s + j * 5 * s, yy - 8 * s + j * 3 * s, 1.6 * s, 0.08, LIGHT)]
    # 顶叶
    b += [p(f"M {x} {y-96*s} Q {x-14*s} {y-112*s} {x-2*s} {y-118*s} Q {x+12*s} {y-108*s} {x} {y-96*s} Z", 0.18, DARK)]
    # 地
    b += [line(x - 40 * s, y, x + 40 * s, y, 0.16, LIGHT)]
    return b


FIGS = {
    "sh003-03a-tong-gong-yi-xun": ("桐宫与伊训", "太甲　放、训、社",
        [(tong_shu, "桐"), (gong_men, "桐宫之门"), (jian_ce, "伊训简册")],
        "伊尹放之于桐宫，三年摄行政当国", "帝太甲居桐宫三年，悔过自责", "三"),
    "sh003-04a-sang-gu-chao": ("桑谷与朝堂", "太戊　异、政、庙",
        [(sang_gu, "桑谷共生"), (chao_tang, "亳之朝堂"), (tai_miao, "太庙")],
        "亳有祥桑谷共生于朝，一暮大拱", "妖不胜德，帝之政其有阙与", "三"),
}

BFIGS = {
    "sh003-03b-fang-hui-fu": ("太甲", "放·悔·复",
        [("放", "放之于桐宫，而非废之：置于先王陵侧，使近祖训。", "放"),
         ("悔", "「悔过自责，反善」——不是心情，是重新遵守了什么。", "悔"),
         ("复", "三年为期，迎而归政。权力的极限用法，是还回去。", "复")],
        "放而不废，摄而复政", "三"),
    "sh003-04b-yao-de-xing": ("太戊", "妖·德·兴",
        [("妖", "桑谷共生，不作占验，只作诘问：政有阙与？", "妖"),
         ("德", "「妖不胜德」：灾异当问题，不当答案。", "德"),
         ("兴", "相伊陟、巫咸治王家、赞之于庙：用人而后复兴。", "兴")],
        "衰亡的形状，是「诸侯或不至」", "三"),
}

HDR = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="760" height="540" viewBox="0 0 760 540">\n'
FTR = '\n</svg>\n'


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, (title, sub, items, foot_text, quote, zh) in FIGS.items():
        open(os.path.join(OUT, key + ".svg"), "w", encoding="utf-8").write(HDR + mfig(title, sub, items, foot_text, quote, zh) + FTR)
        print("write", key)
    for key, (title, sub, rows, concl, zh) in BFIGS.items():
        open(os.path.join(OUT, key + ".svg"), "w", encoding="utf-8").write(HDR + bfig(title, sub, rows, concl, zh) + FTR)
        print("write", key)


if __name__ == "__main__":
    main()
