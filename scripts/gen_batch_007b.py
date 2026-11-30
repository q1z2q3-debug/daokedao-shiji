# -*- coding: utf-8 -*-
"""项羽本纪 章六至十 十图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, DARK, LIGHT, RED, GOLD, tree, mountain, INK, person)
from gen_batch_007a import qi, chuan

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def cheng(x, y, s=1.0):
    """城：厚垣、垛齿、门阙、垣内一楼。"""
    b = [p(f"M {x-70*s} {y} L {x-70*s} {y-64*s} L {x-58*s} {y-64*s} L {x-58*s} {y-76*s} "
           f"L {x-46*s} {y-76*s} L {x-46*s} {y-64*s} L {x-26*s} {y-64*s} L {x-26*s} {y-76*s} "
           f"L {x-14*s} {y-76*s} L {x-14*s} {y-64*s} L {x+14*s} {y-64*s} L {x+14*s} {y-76*s} "
           f"L {x+26*s} {y-76*s} L {x+26*s} {y-64*s} L {x+46*s} {y-64*s} L {x+46*s} {y-76*s} "
           f"L {x+58*s} {y-76*s} L {x+58*s} {y-64*s} L {x+70*s} {y-64*s} L {x+70*s} {y}", 0.55, INK),
         line(x - 70 * s, y - 6 * s, x + 70 * s, y - 6 * s, 0.30, INK),
         line(x - 70 * s, y, x + 70 * s, y, 0.16, LIGHT),
         p(f"M {x-16*s} {y} L {x-16*s} {y-44*s} L {x-6*s} {y-44*s} L {x-6*s} {y}", 0.40, INK),
         p(f"M {x+6*s} {y} L {x+6*s} {y-44*s} L {x+16*s} {y-44*s} L {x+16*s} {y}", 0.40, INK),
         p(f"M {x-20*s} {y-44*s} L {x-18*s} {y-52*s} L {x+18*s} {y-52*s} L {x+20*s} {y-44*s}", 0.30, INK),
         p(f"M {x-44*s} {y-64*s} L {x-44*s} {y-52*s} L {x+44*s} {y-52*s} L {x+44*s} {y-64*s} Z", 0.26, INK)]
    for i in range(3):
        b.append(line(x - 34 * s + i * 34 * s, y - 6 * s, x - 34 * s + i * 34 * s, y - 30 * s, 0.16, LIGHT))
    return b


def fu(x, y, s=1.0):
    """釜：敛口、鼓腹、双耳、三足。"""
    b = [p(f"M {x-40*s} {y-78*s} L {x-40*s} {y-46*s} Q {x-34*s} {y-10*s} {x} {y-8*s} "
           f"Q {x+34*s} {y-10*s} {x+40*s} {y-46*s} L {x+40*s} {y-78*s} Z", 0.58, INK),
         line(x - 44 * s, y - 78 * s, x + 44 * s, y - 78 * s, 0.42, INK),
         p(f"M {x-46*s} {y-76*s} L {x-46*s} {y-98*s} L {x-34*s} {y-98*s} L {x-34*s} {y-76*s}", 0.40, INK),
         p(f"M {x+34*s} {y-76*s} L {x+34*s} {y-98*s} L {x+46*s} {y-98*s} L {x+46*s} {y-76*s}", 0.40, INK),
         line(x - 36 * s, y - 60 * s, x + 36 * s, y - 60 * s, 0.16, LIGHT),
         line(x - 34 * s, y - 40 * s, x + 34 * s, y - 40 * s, 0.16, LIGHT),
         line(x - 22 * s, y - 14 * s, x - 26 * s, y, 0.40, INK),
         line(x + 22 * s, y - 14 * s, x + 26 * s, y, 0.40, INK),
         line(x, y - 10 * s, x, y, 0.34, INK),
         line(x - 50 * s, y, x + 50 * s, y, 0.16, LIGHT)]
    return b


def liang(x, y, s=1.0):
    """三日之粮：一囊粟，扎口，旁置一斗。"""
    b = [p(f"M {x-34*s} {y-26*s} Q {x-40*s} {y-66*s} {x-22*s} {y-82*s} Q {x} {y-92*s} {x+22*s} {y-82*s} "
           f"Q {x+40*s} {y-66*s} {x+34*s} {y-26*s} Q {x} {y-14*s} {x-34*s} {y-26*s} Z", 0.55, INK),
         p(f"M {x-22*s} {y-82*s} L {x-12*s} {y-100*s} L {x+12*s} {y-100*s} L {x+22*s} {y-82*s}", 0.40, INK),
         line(x - 10 * s, y - 100 * s, x - 4 * s, y - 92 * s, 0.20, LIGHT),
         line(x + 10 * s, y - 100 * s, x + 4 * s, y - 92 * s, 0.20, LIGHT),
         p(f"M {x+38*s} {y} L {x+40*s} {y-30*s} L {x+62*s} {y-30*s} L {x+64*s} {y} Z", 0.40, INK),
         line(x + 40 * s, y - 22 * s, x + 62 * s, y - 22 * s, 0.16, LIGHT),
         line(x - 46 * s, y, x + 70 * s, y, 0.16, LIGHT)]
    return b


def tan(x, y, s=1.0):
    """盟坛：三级方坛，坛上置牲血之盘。"""
    b = [p(f"M {x-64*s} {y} L {x-56*s} {y-18*s} L {x+56*s} {y-18*s} L {x+64*s} {y} Z", 0.55, INK),
         p(f"M {x-56*s} {y-18*s} L {x-48*s} {y-36*s} L {x+48*s} {y-36*s} L {x+56*s} {y-18*s} Z", 0.55, INK),
         p(f"M {x-48*s} {y-36*s} L {x-40*s} {y-54*s} L {x+40*s} {y-54*s} L {x+48*s} {y-36*s} Z", 0.55, INK),
         p(f"M {x-22*s} {y-54*s} L {x-22*s} {y-66*s} Q {x} {y-74*s} {x+22*s} {y-66*s} L {x+22*s} {y-54*s}", 0.40, INK),
         line(x - 8 * s, y - 70 * s, x + 8 * s, y - 70 * s, 0.30, RED),
         line(x - 40 * s, y - 27 * s, x + 40 * s, y - 27 * s, 0.16, LIGHT),
         line(x - 48 * s, y - 45 * s, x + 48 * s, y - 45 * s, 0.16, LIGHT),
         line(x - 72 * s, y, x + 72 * s, y, 0.16, LIGHT)]
    return b


def jue_b(x, y, s=1.0):
    """玉玦：环而有缺，缺口向上偏左；旁系一组绦。"""
    import math
    r1, r2 = 40 * s, 22 * s
    a0, a1 = math.radians(-160), math.radians(150)
    pts1, pts2 = [], []
    n = 12
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        pts1.append((x + r1 * math.cos(a), y - 20 * s + r1 * math.sin(a) * 0.86))
        pts2.append((x + r2 * math.cos(a), y - 20 * s + r2 * math.sin(a) * 0.86))
    d = "M %.1f %.1f " % pts1[0]
    d += " ".join("L %.1f %.1f" % q for q in pts1[1:])
    d += " L %.1f %.1f " % pts2[-1]
    for q in reversed(pts2[:-1]):
        d += "L %.1f %.1f " % q
    d += " Z"
    return [p(d, 0.55, INK),
            line(x - 56 * s, y, x + 56 * s, y, 0.16, LIGHT)]


def zhi(x, y, s=1.0):
    """卮：直筒酒器，三小足，一侧鋬，口沿双线。"""
    b = [p(f"M {x-26*s} {y-78*s} L {x-26*s} {y-16*s} Q {x-24*s} {y-6*s} {x-14*s} {y-6*s} "
           f"L {x+14*s} {y-6*s} Q {x+24*s} {y-6*s} {x+26*s} {y-16*s} L {x+26*s} {y-78*s} Z", 0.55, INK),
         line(x - 28 * s, y - 78 * s, x + 28 * s, y - 78 * s, 0.40, INK),
         line(x - 28 * s, y - 70 * s, x + 28 * s, y - 70 * s, 0.24, INK),
         p(f"M {x+26*s} {y-64*s} Q {x+46*s} {y-54*s} {x+40*s} {y-38*s} Q {x+34*s} {y-30*s} {x+26*s} {y-34*s}", 0.30, INK),
         line(x - 18 * s, y - 6 * s, x - 20 * s, y, 0.30, INK),
         line(x + 18 * s, y - 6 * s, x + 20 * s, y, 0.30, INK),
         line(x, y - 6 * s, x, y, 0.26, INK),
         line(x - 34 * s, y, x + 40 * s, y, 0.16, LIGHT)]
    return b


def bi_b(x, y, s=1.0):
    """白璧：同心圆环，内廓略小，外缘一线细纹。"""
    return [circ(x, y - 24 * s, 42 * s, 0.55, INK),
            circ(x, y - 24 * s, 22 * s, 0.45, INK),
            circ(x, y - 24 * s, 52 * s, 0.20, LIGHT),
            line(x - 56 * s, y, x + 56 * s, y, 0.16, LIGHT)]


def ge_b(x, y, s=1.0):
    """戈：横援、上胡、直内、短柲。"""
    b = [p(f"M {x-56*s} {y-70*s} L {x+26*s} {y-78*s} L {x+30*s} {y-70*s} L {x-48*s} {y-62*s} Z", 0.52, INK),
         p(f"M {x-46*s} {y-64*s} L {x-46*s} {y-44*s} L {x-32*s} {y-44*s} L {x-32*s} {y-62*s} Z", 0.34, INK),
         p(f"M {x+26*s} {y-78*s} L {x+56*s} {y-74*s} L {x+56*s} {y-66*s} L {x+28*s} {y-70*s} Z", 0.34, INK),
         line(x - 37 * s, y - 56 * s, x - 37 * s, y, 0.40, INK),
         p(f"M {x-37*s} {y-20*s} L {x-45*s} {y-30*s} L {x-37*s} {y-38*s}", 0.26, INK),
         line(x - 60 * s, y, x + 62 * s, y, 0.16, LIGHT)]
    return b


def xie_b(x, y, s=1.0):
    """械：颈枷一具，双孔、横板、竖夹，旁垂绳索。"""
    return [rect(x - 46 * s, y - 76 * s, 92 * s, 18 * s, 0.55, INK),
            rect(x - 30 * s, y - 58 * s, 14 * s, 42 * s, 0.42, INK),
            rect(x + 16 * s, y - 58 * s, 14 * s, 42 * s, 0.42, INK),
            circ(x - 14 * s, y - 67 * s, 5 * s, 0.30, INK),
            circ(x + 14 * s, y - 67 * s, 5 * s, 0.30, INK),
            p(f"M {x-46*s} {y-84*s} Q {x-20*s} {y-92*s} {x+4*s} {y-84*s}", 0.22, LIGHT),
            p(f"M {x+30*s} {y-58*s} Q {x+48*s} {y-34*s} {x+40*s} {y-8*s}", 0.22, LIGHT),
            line(x - 58 * s, y, x + 58 * s, y, 0.16, LIGHT)]


def hu_fu_b(x, y, s=1.0):
    """虎符：伏虎之形，背脊一线中剖，错金铭文四行。"""
    return [p(f"M {x-62*s} {y-46*s} Q {x-40*s} {y-62*s} {x-16*s} {y-58*s} Q {x+10*s} {y-62*s} {x+34*s} {y-52*s} "
             f"Q {x+52*s} {y-48*s} {x+58*s} {y-34*s} L {x+44*s} {y-30*s} Q {x+24*s} {y-34*s} {x} {y-30*s} "
             f"Q {x-28*s} {y-34*s} {x-52*s} {y-30*s} Z", 0.55, INK),
            p(f"M {x-4*s} {y-60*s} L {x-10*s} {y-48*s} L {x+2*s} {y-40*s} L {x-6*s} {y-30*s}", 0.36, INK),
            circ(x + 36 * s, y - 48 * s, 2.6 * s, 0.30, INK),
            p(f"M {x+46*s} {y-56*s} Q {x+52*s} {y-64*s} {x+56*s} {y-54*s}", 0.24, INK),
            line(x - 34 * s, y - 44 * s, x - 18 * s, y - 44 * s, 0.18, GOLD),
            line(x - 34 * s, y - 38 * s, x - 18 * s, y - 38 * s, 0.18, GOLD),
            line(x - 26 * s, y - 52 * s, x - 14 * s, y - 52 * s, 0.14, GOLD),
            line(x - 70 * s, y, x + 66 * s, y, 0.16, LIGHT)]

def jiang(x, y, s=1.0):
    """降旗：杆上横木，旗垂下不扬；地上两戈横置。"""
    return [line(x - 26 * s, y, x - 26 * s, y - 108 * s, 0.55, INK),
            line(x - 26 * s, y - 108 * s, x + 30 * s, y - 108 * s, 0.45, INK),
            p(f"M {x-22*s} {y-104*s} L {x+26*s} {y-104*s} L {x+22*s} {y-40*s} L {x-18*s} {y-40*s} Z", 0.55, INK),
            line(x - 14 * s, y - 96 * s, x + 18 * s, y - 96 * s, 0.20, LIGHT),
            line(x - 14 * s, y - 82 * s, x + 18 * s, y - 82 * s, 0.20, LIGHT),
            line(x - 20 * s, y - 50 * s, x + 22 * s, y - 50 * s, 0.20, LIGHT),
            p(f"M {x-58*s} {y-8*s} L {x-8*s} {y-4*s} L {x-8*s} {y+2*s} L {x-58*s} {y-2*s} Z", 0.34, INK),
            p(f"M {x+2*s} {y-6*s} L {x+50*s} {y-12*s} L {x+50*s} {y-6*s} L {x+2*s} {y} Z", 0.34, INK),
            line(x - 66 * s, y - 2 * s, x + 56 * s, y - 2 * s, 0.16, LIGHT)]

def jian_b(x, y, s=1.0):
    """简册：五枚竹简并立，双绳编联，简面有字痕。"""
    b = []
    for k in range(5):
        x0 = x - 40 * s + k * 17 * s
        b.append(p(f"M {x0} {y-104*s} L {x0+13*s} {y-104*s} L {x0+13*s} {y} L {x0} {y} Z", 0.45, INK))
        for j in range(4):
            b.append(line(x0 + 4 * s, y - (92 - j * 22) * s, x0 + 9 * s, y - (92 - j * 22) * s, 0.18, LIGHT))
    b += [line(x - 44 * s, y - 84 * s, x + 44 * s, y - 84 * s, 0.30, RED),
          line(x - 44 * s, y - 26 * s, x + 44 * s, y - 26 * s, 0.30, RED),
          line(x - 56 * s, y, x + 56 * s, y, 0.16, LIGHT)]
    return b

FIGS = {
    "sh007-06a-dong-e": ("东阿之城·齐楚之旗·戈", "东阿救齐　破秦军、逐田假、趣齐兵",
        [(cheng, "东阿"), (lambda a, b: qi(a, b, 0.86), "齐楚之旗"), (ge_b, "戈")],
        "与齐田荣、司马龙军救东阿，大破秦军於东阿",
        "田假为与国之王，穷来从我，不忍杀之", "七"),

    "sh007-07a-ding-tao": ("觞·谏简·丧旗", "项梁之死　骄色、宋义之谏、定陶之败",
        [(lambda a, b: zhi(a, b, 0.96), "觞"), (jian_b, "谏简"), (lambda a, b: jiang(a, b, 0.92), "丧旗")],
        "战胜而将骄卒惰者败",
        "秦果悉起兵益章邯，击楚军，大破之定陶，项梁死", "七"),

    "sh007-08a-ju-lu": ("釜甑·沉船·三日粮", "宋义之死与钜鹿　破釜沉舟、九战",
        [(fu, "釜"), (lambda a, b: chuan(a, b, 0.78), "沉船"), (liang, "三日粮")],
        "皆沉船，破釜甑，烧庐舍，持三日粮",
        "楚战士无不一以当十，楚兵呼声动天", "七"),

    "sh007-09a-zhang-han": ("盟坛·虎符·降旗", "章邯之降　殷虚之盟、新安坑卒",
        [(tan, "盟坛"), (hu_fu_b, "虎符"), (jiang, "降旗")],
        "项羽乃与期洹水南殷虚上。已盟，章邯见项羽而流涕",
        "楚军夜击阬秦卒二十馀万人新安城南", "七"),

    "sh007-10a-hong-men": ("玉玦·卮酒·白璧", "鸿门宴上　举玦者三、奉卮为寿、白璧一双",
        [(jue_b, "玉玦"), (lambda a, b: zhi(a, b, 0.98), "卮酒"), (bi_b, "白璧")],
        "范增数目项王，举所佩玉玦以示之者三",
        "我持白璧一双，欲献项王；玉斗一双，欲与亚父", "七"),
}


BFIGS = {
    "sh007-06b-dong-e": ("东阿救齐", "与国·趣兵·屠城阳",
        [("与国", "田假穷而来投，项梁曰不忍杀之。", "不忍"),
         ("趣兵", "齐曰：楚杀田假，乃发兵。齐遂不肯助楚。", "齐不助"),
         ("屠城阳", "沛公、项羽别攻城阳，屠之。", "城阳")],
        "救人之国，而不能收人之兵", "七"),

    "sh007-07b-ding-tao": ("项梁之死", "骄色·徐行·定陶",
        [("骄色", "再破秦军，益轻秦，有骄色。", "轻秦"),
         ("徐行", "宋义谓高陵君：徐行即免死，疾行则及祸。", "免死"),
         ("定陶", "秦悉起兵益章邯，大破楚军，项梁死。", "军破")],
        "战胜而将骄卒惰者败", "七"),

    "sh007-08b-ju-lu": ("宋义之死与钜鹿", "卿子冠军·帐中·膝行",
        [("卿子", "宋义号为卿子冠军，行至安阳，留四十六日不进。", "不进"),
         ("帐中", "项羽晨朝上将军宋义，即其帐中斩其头。", "斩头"),
         ("膝行", "诸侯将入辕门，无不膝行而前，莫敢仰视。", "莫敢仰视")],
        "破釜沉舟，而后诸侯属焉", "七"),

    "sh007-09b-zhang-han": ("章邯之降", "有功亦诛·殷虚·新安",
        [("亦诛", "有功亦诛，无功亦诛——陈馀一书，动其心。", "一书"),
         ("殷虚", "期于洹水南殷虚上，章邯流涕言赵高。", "流涕"),
         ("新安", "夜击坑秦卒二十余万人于新安城南。", "二十万")],
        "降者二十万，一夜而尽", "七"),

    "sh007-10b-hong-men": ("鸿门宴上", "曹无伤·项伯·婚姻",
        [("曹无伤", "左司马曹无伤使人言：沛公欲王关中。", "一言"),
         ("项伯", "项伯夜驰沛公军，私见张良，欲与俱去。", "夜驰"),
         ("婚姻", "沛公奉卮酒为寿，约为婚姻。", "为寿")],
        "一场大宴，先由一句密语开场", "七"),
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
