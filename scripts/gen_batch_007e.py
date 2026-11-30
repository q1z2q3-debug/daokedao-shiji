# -*- coding: utf-8 -*-
"""项羽本纪 章二十一至二十五 十图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, DARK, LIGHT, RED, GOLD, INK)
from gen_batch_007a import qi, men, ding, chuan
from gen_batch_007b import cheng, jian_b
from gen_batch_007c import chang_jian, che, xi, jie

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"

import math


def zhang(x, y, s=1.0):
    """军帐：尖顶帷帐，前开一门帘，顶上一小旗。"""
    b = [p(f"M {x-62*s} {y} L {x-6*s} {y-92*s} L {x+6*s} {y-92*s} L {x+62*s} {y} Z", 0.52, INK),
         p(f"M {x-30*s} {y} L {x-2*s} {y-50*s} L {x+2*s} {y-50*s} L {x+30*s} {y} Z", 0.38, INK),
         line(x, y - 50 * s, x, y - 6 * s, 0.20, LIGHT),
         p(f"M {x-62*s} {y} L {x-54*s} {y+2*s} L {x+54*s} {y+2*s} L {x+62*s} {y}", 0.34, INK),
         line(x, y - 92 * s, x, y - 116 * s, 0.36, INK),
         p(f"M {x} {y-114*s} L {x+26*s} {y-108*s} L {x} {y-100*s} Z", 0.40, GOLD),
         line(x - 80 * s, y + 2 * s, x + 80 * s, y + 2 * s, 0.16, LIGHT)]
    return b


def an(x, y, s=1.0):
    """鞍：马鞍一副，前桥后桥，下垂双镫。"""
    b = [p(f"M {x-34*s} {y-46*s} Q {x} {y-64*s} {x+34*s} {y-46*s} "
           f"L {x+30*s} {y-24*s} Q {x} {y-38*s} {x-30*s} {y-24*s} Z", 0.54, INK),
         p(f"M {x-34*s} {y-46*s} Q {x-46*s} {y-58*s} {x-44*s} {y-22*s} L {x-30*s} {y-24*s}", 0.46, INK),
         p(f"M {x+34*s} {y-46*s} Q {x+46*s} {y-58*s} {x+44*s} {y-22*s} L {x+30*s} {y-24*s}", 0.46, INK),
         line(x - 20 * s, y - 22 * s, x - 22 * s, y + 10 * s, 0.30, INK),
         line(x + 20 * s, y - 22 * s, x + 22 * s, y + 10 * s, 0.30, INK),
         p(f"M {x-22*s} {y+10*s} Q {x-34*s} {y+20*s} {x-22*s} {y+26*s} Q {x-10*s} {y+20*s} {x-22*s} {y+10*s}", 0.34, INK),
         p(f"M {x+22*s} {y+10*s} Q {x+10*s} {y+20*s} {x+22*s} {y+26*s} Q {x+34*s} {y+20*s} {x+22*s} {y+10*s}", 0.34, INK),
         line(x - 56 * s, y + 22 * s, x + 56 * s, y + 22 * s, 0.16, LIGHT)]
    return b


def ge_si(x, y, s=1.0):
    """四面之歌：四隅各起三缕声纹，向中心荡开。"""
    b = []
    for sx, sy, dx, dy in ((-1, -1, 1, 1), (1, -1, -1, 1), (-1, 1, 1, -1), (1, 1, -1, -1)):
        cx, cy = x + sx * 66 * s, y + sy * 46 * s
        for k in range(3):
            r = (10 + k * 9) * s
            b.append(p(f"M {cx+dx*0*s} {cy+dy*(r+8)*s} "
                       f"Q {cx+dx*r*0.8*s} {cy+dy*r*0.8*s} {cx+dx*(r+6)*s} {cy+dy*0*s}", 0.40, INK))
        b.append(circ(cx, cy, 3.4 * s, 0.30, INK))
    b.append(circ(x, y, 4.2 * s, 0.26, GOLD))
    for k in range(3):
        b.append(circ(x - 14 * s + k * 14 * s, y + 34 * s, 2 * s, 0.18, INK))
    return b


def shi_xiang(x, y, s=1.0):
    """四向之阵：中心一聚，四队外向，各以双笔作镞。"""
    b = [circ(x, y, 7 * s, 0.30, DARK), circ(x, y, 2.6 * s, 0.22, DARK)]
    for a in (45, 135, 225, 315):
        c, si = math.cos(math.radians(a)), math.sin(math.radians(a))
        x2, y2 = x + c * 44 * s, y + si * 44 * s
        b.append(line(x + c * 8 * s, y + si * 8 * s, x2, y2, 0.46, INK))
        for k in (-1, 1):
            b.append(line(x2, y2,
                          x2 - c * 11 * s + si * k * 6 * s,
                          y2 - si * 11 * s - c * k * 6 * s, 0.46, INK))
        for k in (-1, 1):
            px, py = x + c * 30 * s - si * k * 11 * s, y + si * 30 * s + c * k * 11 * s
            b.append(circ(px, py, 2.4 * s, 0.22, INK))
    return b


def duan_bing(x, y, s=1.0):
    """短兵：一柄短刀，刃短而柄长。"""
    b = [p(f"M {x-46*s} {y-30*s} L {x+2*s} {y-42*s} L {x+8*s} {y-26*s} L {x-42*s} {y-14*s} Z", 0.56, INK),
         line(x - 44 * s, y - 22 * s, x + 4 * s, y - 34 * s, 0.20, LIGHT),
         line(x + 6 * s, y - 34 * s, x + 40 * s, y - 12 * s, 0.48, INK),
         line(x + 6 * s, y - 20 * s, x + 40 * s, y - 2 * s, 0.48, INK),
         p(f"M {x+40*s} {y-12*s} L {x+50*s} {y-26*s} L {x+42*s} {y-24*s} Z", 0.30, GOLD),
         line(x - 52 * s, y + 4 * s, x + 52 * s, y + 4 * s, 0.16, LIGHT)]
    return b


def jian_ce(x, y, s=1.0):
    """竹简：一编竹册，竖简并列，二道编绳。"""
    b = []
    for k in range(7):
        xk = x - 63 * s + k * 19 * s
        b.append(p(f"M {xk} {y-92*s} L {xk+15*s} {y-92*s} L {xk+15*s} {y+50*s} L {xk} {y+50*s} Z", 0.42, INK))
        for j in range(4):
            b.append(line(xk + 4 * s, y - (78 - j * 30) * s, xk + 11 * s, y - (78 - j * 30) * s, 0.16, LIGHT))
    for yy in (y - 74 * s, y + 30 * s):
        b.append(line(x - 66 * s, yy, x + 68 * s, yy, 0.46, RED))
        b.append(circ(x - 66 * s, yy, 2.6 * s, 0.20, RED))
    line(x - 76 * s, y + 50 * s, x + 78 * s, y + 50 * s, 0.16, LIGHT)
    return b


def bi_shi(x, y, s=1.0):
    """史笔：竹杆一管，铜箍，笔毫收锋，旁有墨点。"""
    b = [line(x - 54 * s, y - 58 * s, x + 14 * s, y + 8 * s, 0.50, INK),
         line(x - 46 * s, y - 52 * s, x + 6 * s, y + 1 * s, 0.18, LIGHT),
         p(f"M {x+14*s} {y+8*s} L {x+26*s} {y+22*s} L {x+18*s} {y+26*s} L {x+8*s} {y+14*s} Z", 0.44, GOLD),
         p(f"M {x+22*s} {y+24*s} L {x+56*s} {y+52*s} L {x+48*s} {y+34*s} L {x+30*s} {y+18*s} Z", 0.52, INK),
         line(x + 32 * s, y + 26 * s, x + 52 * s, y + 46 * s, 0.20, LIGHT),
         p(f"M {x-54*s} {y-58*s} L {x-64*s} {y-64*s} L {x-48*s} {y-66*s} Z", 0.32, GOLD),
         circ(x + 34 * s, y + 62 * s, 3.2 * s, 0.30, INK),
         circ(x + 46 * s, y + 56 * s, 2 * s, 0.22, INK),
         line(x - 70 * s, y + 68 * s, x + 62 * s, y + 68 * s, 0.16, LIGHT)]
    return b


def tong_tong(x, y, s=1.0):
    """重瞳：一目之中双瞳，外有眶。"""
    b = [p(f"M {x-54*s} {y} Q {x} {y-46*s} {x+54*s} {y} Q {x} {y+46*s} {x-54*s} {y} Z", 0.54, INK),
         circ(x - 12 * s, y, 13 * s, 0.44, INK),
         circ(x + 14 * s, y, 13 * s, 0.44, INK),
         circ(x - 12 * s, y, 4 * s, 0.32, DARK),
         circ(x + 14 * s, y, 4 * s, 0.32, DARK),
         p(f"M {x-30*s} {y-26*s} Q {x} {y-40*s} {x+30*s} {y-26*s}", 0.24, LIGHT),
         line(x - 64 * s, y + 34 * s, x + 64 * s, y + 34 * s, 0.16, LIGHT)]
    return b


def qi_28(x, y, s=1.0):
    """二十八骑：四队各七骑，绕山东一聚，骑以点加横画，不画人马。"""
    b = [p(f"M {x} {y-18*s} L {x-10*s} {y+6*s} L {x+10*s} {y+6*s} Z", 0.38, INK),
         line(x - 16 * s, y + 6 * s, x + 16 * s, y + 6 * s, 0.24, INK)]
    for gx, gy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        for k in range(7):
            cx = x + gx * 44 * s + (k % 4) * 13 * s - 20 * s
            cy = y + gy * 34 * s + (k // 4) * 16 * s
            b.append(circ(cx, cy, 2.2 * s, 0.20, INK))
            b.append(line(cx - 4 * s, cy + 6 * s, cx + 4 * s, cy + 6 * s, 0.30, INK))
    return b


def sword(x, y, s=1.0):
    """剑：直身、剑格、短柄、圆首，剑锋微收。"""
    b = [p(f"M {x-70*s} {y-40*s} L {x+6*s} {y+2*s} L {x+2*s} {y+12*s} L {x-72*s} {y-28*s} Z", 0.58, INK),
         line(x - 66 * s, y - 34 * s, x + 2 * s, y + 3 * s, 0.20, LIGHT),
         p(f"M {x+2*s} {y-2*s} L {x-10*s} {y-8*s} L {x-12*s} {y+16*s} L {x-2*s} {y+12*s} Z", 0.50, INK),
         line(x + 2 * s, y + 2 * s, x + 30 * s, y + 18 * s, 0.44, INK),
         line(x - 8 * s, y + 6 * s, x + 30 * s, y + 26 * s, 0.44, INK),
         line(x + 24 * s, y + 18 * s, x + 28 * s, y + 22 * s, 0.20, LIGHT),
         circ(x + 34 * s, y + 22 * s, 5 * s, 0.34, GOLD),
         line(x - 80 * s, y + 34 * s, x + 46 * s, y + 34 * s, 0.16, LIGHT)]
    return b


FIGS = {
    "sh007-21a-gai-xia": ("军帐·鞍·四面之歌", "垓下之围　夜饮帐中、四面楚歌、骓马不逝",
        [(zhang, "军帐"), (an, "骓马之鞍"), (ge_si, "四面楚歌")],
        "项王则夜起，饮帐中；有美人名虞，骏马名骓",
        "夜闻汉军四面皆楚歌：汉皆已得楚乎？是何楚人之多也", "七"),

    "sh007-22a-dong-cheng": ("四向之阵·短兵·二十八骑", "东城快战　溃围、斩将、刈旗",
        [(shi_xiang, "四队四向"), (duan_bing, "短兵"), (qi_28, "二十八骑")],
        "令四面骑驰下，期山东为三处",
        "愿为诸君快战，必三胜之：溃围、斩将、刈旗", "七"),

    "sh007-23a-wu-jiang": ("乌江之舟·骓马之鞍·自刎之剑", "乌江自刎　亭长舣船、赐马、短兵接战",
        [(lambda a, b: chuan(a, b, 0.66), "乌江之舟"), (an, "赐亭长之骓"), (sword, "自刎之剑")],
        "乌江亭长舣船待：江东虽小，地方千里，众数十万人，亦足王也",
        "纵江东父兄怜而王我，我何面目见之", "七"),

    "sh007-24a-lu-di": ("鲁门·礼器·项氏之印", "鲁地最后下　守礼死节、鲁公之葬、项氏不诛",
        [(men, "鲁之门"), (ding, "守礼之器"), (xi, "项氏之印")],
        "为其守礼义，为主死节，乃持项王头视鲁，鲁父兄乃降",
        "诸项氏枝属，汉王皆不诛；封项伯为射阳侯", "七"),

    "sh007-25a-tai-shi-gong": ("竹简·史笔·重瞳", "太史公曰　三年灭秦、五年亡国、天亡我之谬",
        [(jian_ce, "太史公之简"), (bi_shi, "史笔"), (tong_tong, "重瞳")],
        "羽岂其苗裔邪？何兴之暴也",
        "身死东城，尚不觉寤而不自责，过矣；乃引天亡我，岂不谬哉", "七"),
}


BFIGS = {
    "sh007-21b-gai-xia": ("垓下之围", "兵少食尽·四面楚歌·虞兮奈若何",
        [("兵少食尽", "项王军壁垓下，兵少食尽，汉军及诸侯兵围之数重。", "数重"),
         ("四面楚歌", "夜闻汉军四面皆楚歌，项王乃大惊。", "楚歌"),
         ("歌数阕", "力拔山兮气盖世……虞兮虞兮奈若何。美人和之，泣数行下。", "一歌")],
        "围不必破，歌足以破", "七"),

    "sh007-22b-dong-cheng": ("东城快战", "八百·二十八·三胜",
        [("八百", "直夜溃围南出，骑从者八百余人。", "夜出"),
         ("二十八", "渡淮而骑能属者百余人；至东城，乃有二十八骑。", "二十八"),
         ("三胜", "溃围、斩将、刈旗；亡其两骑耳。", "三胜")],
        "至死不肯认输——所以能战，所以终败", "七"),

    "sh007-23b-wu-jiang": ("乌江自刎", "何渡为·赐马·为若德",
        [("何渡为", "天之亡我，我何渡为；八千子弟无一人还。", "不渡"),
         ("赐马", "此马五岁，所当无敌，尝一日行千里，不忍杀之，以赐公。", "赐马"),
         ("为若德", "闻汉购我头千金、邑万户，吾为若德；乃自刎而死。", "自刎")],
        "不肯过江东——是气，也是结", "七"),

    "sh007-24b-lu-di": ("鲁地最后下", "守礼·鲁公礼葬·不诛",
        [("守礼", "鲁独不下，为其守礼义，为主死节。", "死节"),
         ("鲁公礼葬", "以鲁公礼葬项王谷城，汉王为发哀，泣之而去。", "发哀"),
         ("不诛", "诸项氏枝属皆不诛，封项伯为射阳侯，余皆赐姓刘。", "赐姓")],
        "仇人之礼，胜过千言", "七"),

    "sh007-25b-tai-shi-gong": ("太史公曰", "兴之暴·背关怀楚·天亡我之谬",
        [("兴之暴", "起陇亩之中，三年将五诸侯灭秦，分裂天下，号为霸王。", "三年"),
         ("背关怀楚", "放逐义帝而自立，怨王侯叛己；自矜功伐，不师古。", "背关"),
         ("岂不谬哉", "身死东城，尚不觉寤；乃引天亡我、非用兵之罪。", "不悟")],
        "史公一断：非天亡，乃自亡", "七"),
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
