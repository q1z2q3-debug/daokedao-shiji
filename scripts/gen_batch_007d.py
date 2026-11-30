# -*- coding: utf-8 -*-
"""项羽本纪 章十六至二十 十图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, DARK, LIGHT, RED, GOLD, INK)
from gen_batch_007a import qi
from gen_batch_007b import cheng, ge_b, chuan
from gen_batch_007c import che, xi, chang_jian

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"

import math
_c = lambda a: math.cos(math.radians(a))
_s = lambda a: math.sin(math.radians(a))


def feng(x, y, s=1.0):
    """大风：三束风纹自左上斜下，末梢卷起，间以沙点。"""
    b = []
    for k, dy in enumerate((-70, -34, 4)):
        b.append(p(f"M {x-70*s} {y+dy*s} Q {x-10*s} {y+(dy-14)*s} {x+34*s} {y+dy*s} "
                   f"Q {x+56*s} {y+(dy-4)*s} {x+48*s} {y+(dy+14)*s} Q {x+40*s} {y+(dy+6)*s} {x+44*s} {y+dy*s}", 0.42, INK))
    for i in range(4):
        b.append(circ(x + (10 + i * 16) * s, y - (58 - i * 12) * s, 2 * s, 0.22, INK))
    b.append(line(x - 82 * s, y, x + 64 * s, y, 0.16, LIGHT))
    return b


def shui(x, y, s=1.0):
    """睢水：三重水波，中有一舟半没。"""
    b = [p(f"M {x-76*s} {y-70*s} Q {x-50*s} {y-84*s} {x-26*s} {y-70*s} Q {x-2*s} {y-56*s} {x+22*s} {y-70*s} "
           f"Q {x+46*s} {y-84*s} {x+70*s} {y-70*s}", 0.36, INK),
         p(f"M {x-70*s} {y-38*s} Q {x-42*s} {y-50*s} {x-14*s} {y-38*s} Q {x+14*s} {y-26*s} {x+42*s} {y-38*s} "
           f"Q {x+60*s} {y-46*s} {x+70*s} {y-38*s}", 0.42, INK),
         p(f"M {x-78*s} {y-6*s} Q {x-46*s} {y-18*s} {x-14*s} {y-6*s} Q {x+14*s} {y+6*s} {x+46*s} {y-6*s} "
           f"Q {x+64*s} {y-14*s} {x+74*s} {y-6*s}", 0.36, INK),
         p(f"M {x-24*s} {y-42*s} L {x+26*s} {y-46*s} Q {x+16*s} {y-30*s} {x-16*s} {y-30*s} Z", 0.44, INK),
         line(x - 86 * s, y, x + 82 * s, y, 0.16, LIGHT)]
    return b


def wei(x, y, s=1.0):
    """三匝之围：三重断续之垒，四内向之矢。"""
    b = []
    for r, w in ((70, 0.52), (48, 0.44), (26, 0.36)):
        for k in range(8):
            if k % 2:
                continue
            a0 = k * 45
            b.append(p(f"M {x+r*s*_c(a0)} {y-40*s+r*s*_s(a0)} "
                       f"Q {x+r*s*_c(a0+22)} {y-40*s+r*s*_s(a0+22)} {x+r*s*_c(a0+45)} {y-40*s+r*s*_s(a0+45)}", w, INK))
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        cx, cy = x + dx * 82 * s, y - 40 * s + dy * 82 * s
        b.append(line(cx, cy, cx - dx * 26 * s, cy - dy * 26 * s, 0.34, INK))
        b.append(p(f"M {cx-dx*26*s} {cy-dy*26*s} L {cx-dx*16*s-dy*6*s} {cy-dy*16*s+dx*6*s} "
                   f"M {cx-dx*26*s} {cy-dy*26*s} L {cx-dx*16*s+dy*6*s} {cy-dy*16*s-dx*6*s}", 0.30, INK))
    b.append(line(x - 96 * s, y, x + 96 * s, y, 0.16, LIGHT))
    return b


def zu(x, y, s=1.0):
    """高俎：有足之木案，上置一鼎。"""
    b = [p(f"M {x-64*s} {y-56*s} L {x+64*s} {y-56*s} L {x+64*s} {y-40*s} L {x-64*s} {y-40*s} Z", 0.58, INK),
         line(x - 64 * s, y - 48 * s, x + 64 * s, y - 48 * s, 0.22, LIGHT),
         line(x - 46 * s, y - 40 * s, x - 50 * s, y, 0.46, INK),
         line(x + 46 * s, y - 40 * s, x + 50 * s, y, 0.46, INK),
         line(x, y - 40 * s, x, y, 0.38, INK),
         p(f"M {x-22*s} {y-104*s} L {x+22*s} {y-104*s} Q {x+24*s} {y-76*s} {x+16*s} {y-62*s} "
           f"L {x-16*s} {y-62*s} Q {x-24*s} {y-76*s} {x-22*s} {y-104*s} Z", 0.52, INK),
         line(x - 26 * s, y - 104 * s, x + 26 * s, y - 104 * s, 0.40, INK),
         line(x - 14 * s, y - 92 * s, x + 14 * s, y - 92 * s, 0.18, LIGHT),
         line(x - 76 * s, y, x + 76 * s, y, 0.16, LIGHT)]
    return b

def tai_lao(x, y, s=1.0):
    """太牢之具：中一鼎，左右二豆，鼎豆皆承于案。"""
    b = [p(f"M {x-64*s} {y-40*s} L {x+64*s} {y-40*s} L {x+64*s} {y-26*s} L {x-64*s} {y-26*s} Z", 0.50, INK),
         line(x - 46 * s, y - 26 * s, x - 50 * s, y, 0.42, INK),
         line(x + 46 * s, y - 26 * s, x + 50 * s, y, 0.42, INK),
         p(f"M {x-20*s} {y-96*s} L {x+20*s} {y-96*s} Q {x+24*s} {y-64*s} {x+14*s} {y-44*s} "
           f"L {x-14*s} {y-44*s} Q {x-24*s} {y-64*s} {x-20*s} {y-96*s} Z", 0.54, INK),
         line(x - 24 * s, y - 96 * s, x + 24 * s, y - 96 * s, 0.40, INK),
         p(f"M {x-20*s} {y-90*s} L {x-24*s} {y-104*s} L {x-14*s} {y-104*s} L {x-12*s} {y-90*s}", 0.34, INK),
         p(f"M {x+12*s} {y-90*s} L {x+14*s} {y-104*s} L {x+24*s} {y-104*s} L {x+20*s} {y-90*s}", 0.34, INK),
         line(x - 10 * s, y - 76 * s, x + 10 * s, y - 76 * s, 0.18, LIGHT),
         p(f"M {x-52*s} {y-58*s} L {x-32*s} {y-58*s} L {x-34*s} {y-40*s} L {x-50*s} {y-40*s} Z", 0.44, INK),
         line(x - 52 * s, y - 58 * s, x - 32 * s, y - 58 * s, 0.32, INK),
         p(f"M {x+32*s} {y-58*s} L {x+52*s} {y-58*s} L {x+50*s} {y-40*s} L {x+34*s} {y-40*s} Z", 0.44, INK),
         line(x + 32 * s, y - 58 * s, x + 52 * s, y - 58 * s, 0.32, INK),
         line(x - 76 * s, y, x + 76 * s, y, 0.16, LIGHT)]
    return b


def yong(x, y, s=1.0):
    """甬道：两侧垣墙夹一条运粮之路，中有辎车。"""
    b = [p(f"M {x-72*s} {y-30*s} L {x-58*s} {y-30*s} L {x-58*s} {y-90*s} L {x-72*s} {y-90*s} Z", 0.44, INK),
         p(f"M {x+58*s} {y-30*s} L {x+72*s} {y-30*s} L {x+72*s} {y-90*s} L {x+58*s} {y-90*s} Z", 0.44, INK),
         line(x - 50 * s, y - 30 * s, x + 50 * s, y - 34 * s, 0.40, INK),
         p(f"M {x-24*s} {y-56*s} L {x+18*s} {y-58*s} L {x+16*s} {y-42*s} L {x-22*s} {y-40*s} Z", 0.46, INK),
         circ(x - 18 * s, y - 36 * s, 7 * s, 0.40, INK),
         circ(x + 12 * s, y - 37 * s, 7 * s, 0.40, INK),
         line(x - 26 * s, y - 58 * s, x - 38 * s, y - 70 * s, 0.28, INK),
         line(x - 80 * s, y, x + 80 * s, y, 0.16, LIGHT)]
    return b


def geng(x, y, s=1.0):
    """一杯羹：一耳杯承羹，上有三缕热气。"""
    b = [p(f"M {x-40*s} {y-46*s} L {x+40*s} {y-46*s} Q {x+34*s} {y-8*s} {x} {y-6*s} "
           f"Q {x-34*s} {y-8*s} {x-40*s} {y-46*s} Z", 0.58, INK),
         line(x - 44 * s, y - 46 * s, x + 44 * s, y - 46 * s, 0.42, INK),
         p(f"M {x+40*s} {y-38*s} Q {x+58*s} {y-30*s} {x+52*s} {y-20*s} Q {x+44*s} {y-18*s} {x+40*s} {y-24*s}", 0.34, INK),
         p(f"M {x-16*s} {y-58*s} Q {x-10*s} {y-74*s} {x-18*s} {y-86*s}", 0.22, LIGHT),
         p(f"M {x+2*s} {y-58*s} Q {x+8*s} {y-78*s} {x} {y-92*s}", 0.22, LIGHT),
         p(f"M {x+18*s} {y-58*s} Q {x+24*s} {y-72*s} {x+16*s} {y-84*s}", 0.22, LIGHT),
         line(x - 52 * s, y, x + 60 * s, y, 0.16, LIGHT)]
    return b


def bi(x, y, s=1.0):
    """壁垒：夯土之壁，上立女墙，壁外一道深堑。"""
    b = [p(f"M {x-70*s} {y-70*s} L {x-58*s} {y-70*s} L {x-58*s} {y-82*s} L {x-46*s} {y-82*s} L {x-46*s} {y-70*s} "
           f"L {x-10*s} {y-70*s} L {x-10*s} {y-82*s} L {x+2*s} {y-82*s} L {x+2*s} {y-70*s} "
           f"L {x+40*s} {y-70*s} L {x+40*s} {y-82*s} L {x+52*s} {y-82*s} L {x+52*s} {y-70*s} "
           f"L {x+70*s} {y-70*s} L {x+70*s} {y-34*s} L {x-70*s} {y-34*s} Z", 0.52, INK),
         line(x - 70 * s, y - 44 * s, x + 70 * s, y - 44 * s, 0.26, INK),
         line(x - 70 * s, y - 34 * s, x + 70 * s, y - 34 * s, 0.34, INK),
         p(f"M {x-76*s} {y-18*s} L {x+76*s} {y-18*s} L {x+70*s} {y-4*s} L {x-70*s} {y-4*s} Z", 0.30, LIGHT),
         line(x - 84 * s, y, x + 84 * s, y, 0.16, LIGHT)]
    return b


def gou(x, y, s=1.0):
    """鸿沟：一带深沟横贯，沟心一道水线，旁立界石。"""
    b = [p(f"M {x-84*s} {y-44*s} L {x-30*s} {y-44*s} L {x-18*s} {y-14*s} L {x+18*s} {y-14*s} "
           f"L {x+30*s} {y-44*s} L {x+84*s} {y-44*s}", 0.54, INK),
         p(f"M {x-14*s} {y-30*s} Q {x} {y-22*s} {x+14*s} {y-30*s}", 0.30, INK),
         line(x - 20 * s, y - 20 * s, x + 20 * s, y - 20 * s, 0.18, LIGHT),
         p(f"M {x+58*s} {y-44*s} L {x+66*s} {y-72*s} L {x+70*s} {y-72*s} L {x+78*s} {y-44*s} Z", 0.44, INK),
         line(x + 64 * s, y - 62 * s, x + 72 * s, y - 62 * s, 0.26, RED),
         line(x - 90 * s, y, x + 90 * s, y, 0.16, LIGHT)]
    return b


def huang_wu(x, y, s=1.0):
    """黄屋车：舆上张赤盖，盖沿垂缨，前有左纛。"""
    b = [p(f"M {x-26*s} {y-46*s} L {x+26*s} {y-46*s} L {x+22*s} {y-22*s} L {x-22*s} {y-22*s} Z", 0.52, INK),
         circ(x - 40 * s, y - 16 * s, 15 * s, 0.50, INK),
         circ(x + 40 * s, y - 16 * s, 15 * s, 0.50, INK),
         line(x - 55 * s, y - 16 * s, x + 55 * s, y - 16 * s, 0.28, INK),
         line(x, y - 46 * s, x, y - 76 * s, 0.34, INK),
         p(f"M {x-40*s} {y-76*s} Q {x} {y-92*s} {x+40*s} {y-76*s}", 0.44, RED),
         line(x - 40 * s, y - 76 * s, x + 40 * s, y - 76 * s, 0.30, RED),
         line(x - 34 * s, y - 78 * s, x - 36 * s, y - 64 * s, 0.18, RED),
         line(x - 8 * s, y - 80 * s, x - 10 * s, y - 66 * s, 0.18, RED),
         line(x + 20 * s, y - 80 * s, x + 18 * s, y - 66 * s, 0.18, RED),
         p(f"M {x+30*s} {y-40*s} L {x+46*s} {y-58*s} L {x+50*s} {y-48*s} L {x+34*s} {y-32*s} Z", 0.30, GOLD),
         line(x - 70 * s, y, x + 66 * s, y, 0.16, LIGHT)]
    return b


FIGS = {
    "sh007-16a-peng-cheng": ("大风·睢水·三匝", "彭城之战　五十六万、三万人、大风",
        [(feng, "大风"), (shui, "睢水"), (wei, "三匝")],
        "大风从西北起，折木发屋，扬沙石，窈冥昼晦",
        "汉卒十余万人皆入睢水，睢水为之不流", "七"),

    "sh007-17a-xing-yang": ("太牢之具·黄屋车·甬道", "荥阳相持　间范增、诳楚、绝粮道",
        [(tai_lao, "太牢之具"), (huang_wu, "黄屋车"), (yong, "甬道")],
        "为太牢具，举欲进之；见使者，详惊愕曰：吾以为亚父使者",
        "纪信乘黄屋车，傅左纛，曰：城中食尽，汉王降", "七"),

    "sh007-18a-guang-wu": ("高俎·一杯羹·壁垒", "成皋广武　太公置俎上、分我一杯羹",
        [(zu, "高俎"), (geng, "一杯羹"), (bi, "壁垒")],
        "为高俎，置太公其上，告汉王曰：今不急下，吾烹太公",
        "吾翁即若翁，必欲烹而翁，则幸分我一杯羹", "七"),

    "sh007-19a-wai-huang": ("外黄之城·睢阳之路·汜水", "外黄少年　十三岁儿说项王、汜水之败",
        [(cheng, "外黄之城"), (lambda a, b: chuan(a, b, 0.78), "汜水"), (chang_jian, "自刭之剑")],
        "外黄令舍人儿年十三，往说项王，乃赦外黄当坑者",
        "大司马咎、长史翳、塞王欣皆自刭汜水上", "七"),

    "sh007-20a-hong-gou": ("鸿沟·归车·平国君之印", "鸿沟之约　中分天下、归太公吕后",
        [(gou, "鸿沟"), (lambda a, b: che(a, b, 0.92), "归车"), (xi, "平国君之印")],
        "割鸿沟以西者为汉，鸿沟而东者为楚",
        "项王许之，即归汉王父母妻子", "七"),
}


BFIGS = {
    "sh007-16b-peng-cheng": ("彭城之战", "五十六万·三万·一日",
        [("五十六万", "汉王部五诸侯兵，凡五十六万人，东伐楚。", "众"),
         ("三万", "项王自以精兵三万人，南从鲁出胡陵。", "精"),
         ("一日", "晨击汉军，日中，大破之。", "半日")],
        "众者易散，精者难当", "七"),

    "sh007-17b-xing-yang": ("荥阳相持", "甬道·反间·疽发背",
        [("甬道", "汉筑甬道属之河，以取敖仓粟；楚数侵夺之。", "绝粮"),
         ("反间", "陈平之计：太牢迎亚父使，恶食待项王使。", "一饭"),
         ("疽发背", "范增大怒，请骸骨；未至彭城，疽发背而死。", "疽发背")],
        "一饭之间，去一亚父", "七"),

    "sh007-18b-guang-wu": ("成皋广武", "高俎·杯羹·十五日",
        [("高俎", "置太公其上：今不急下，吾烹太公。", "烹"),
         ("杯羹", "吾翁即若翁，幸分我一杯羹。", "一杯"),
         ("十五日", "谨守成皋，勿与战；我十五日必诛彭越。", "十五日")],
        "为天下者不顾家——此语救了太公，也伤了人情", "七"),

    "sh007-19b-wai-huang": ("外黄少年", "十三岁·争下·自刭",
        [("十三岁", "外黄令舍人儿年十三，说项王勿坑降者。", "一童子"),
         ("争下", "东至睢阳，闻之皆争下项王。", "争下"),
         ("自刭", "曹咎渡兵汜水，大败，三人皆自刭。", "汜水")],
        "一言活一城，一怒丧三将", "七"),

    "sh007-20b-hong-gou": ("鸿沟之约", "中分·归质·东归",
        [("中分", "割鸿沟以西为汉，以东为楚。", "一画"),
         ("归质", "项王许之，即归汉王父母妻子。", "归质"),
         ("东归", "项王已约，乃引兵解而东归。", "解兵")],
        "沟画了，兵解了，天下未定", "七"),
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
