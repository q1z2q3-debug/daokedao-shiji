# -*- coding: utf-8 -*-
"""秦本纪 章一至章四 八图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain, person, bird)
from gen_batch_003x import jian_ce
from gen_batch_001x import che
from gen_batch_005x import gui_tab, ge, jue
from gen_batch_004z import tian_kuai

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def luan(x, y, s=1.0):
    """玄鸟陨卵：一鸟展翼，卵落于地。"""
    b = [# 躯
         p(f"M {x-14*s} {y-70*s} Q {x-2*s} {y-84*s} {x+12*s} {y-72*s} Q {x+14*s} {y-62*s} {x+4*s} {y-60*s} "
           f"Q {x-12*s} {y-60*s} {x-14*s} {y-70*s} Z", 0.18, DARK),
         # 头、喙
         circ(x + 16 * s, y - 76 * s, 5 * s, 0.14, DARK),
         p(f"M {x+20*s} {y-77*s} L {x+30*s} {y-74*s} L {x+20*s} {y-72*s} Z", 0.12, DARK),
         # 翼（上扬）
         p(f"M {x-4*s} {y-72*s} Q {x+2*s} {y-96*s} {x+18*s} {y-94*s} Q {x+8*s} {y-78*s} {x+6*s} {y-70*s} Z", 0.14, DARK),
         # 尾羽
         p(f"M {x-14*s} {y-68*s} L {x-34*s} {y-78*s} L {x-30*s} {y-70*s} L {x-36*s} {y-62*s} L {x-14*s} {y-62*s} Z", 0.12, DARK),
         # 足
         line(x + 2 * s, y - 60 * s, x + 2 * s, y - 46 * s, 0.06, LIGHT),
         line(x + 8 * s, y - 61 * s, x + 8 * s, y - 46 * s, 0.06, LIGHT)]
    # 卵
    b += [p(f"M {x-12*s} {y-26*s} Q {x} {y-44*s} {x+12*s} {y-26*s} Q {x} {y-8*s} {x-12*s} {y-26*s} Z", 0.18, DARK),
          circ(x - 4 * s, y - 30 * s, 2 * s, 0.06, LIGHT),
          circ(x + 5 * s, y - 22 * s, 2 * s, 0.06, LIGHT),
          line(x - 40 * s, y, x + 40 * s, y, 0.06, LIGHT)]
    return b


def liu(x, y, s=1.0):
    """皂游：黑旗一杆，旗面下作三垂。舜赐柏翳皂游，许其「后嗣将大出」。"""
    b = [line(x - 30 * s, y, x - 30 * s, y - 104 * s, 0.16, DARK),
         p(f"M {x-30*s} {y-104*s} L {x+34*s} {y-98*s} L {x+34*s} {y-56*s} L {x-30*s} {y-60*s} Z", 0.22, DARK),
         line(x - 30 * s, y - 60 * s, x + 34 * s, y - 56 * s, 0.10, DARK)]
    # 三垂
    for i in range(3):
        xx = x - 22 * s + i * 20 * s
        b += [p(f"M {xx} {y-59*s} L {xx+12*s} {y-58.5*s} L {xx+11*s} {y-30*s} L {xx+6*s} {y-34*s} L {xx+1*s} {y-30*s} Z", 0.10, LIGHT)]
    b += [line(x - 40 * s, y, x + 10 * s, y, 0.06, LIGHT)]
    return b


def ma(x, y, s=1.0):
    """马：侧立之马，长躯、短颈、长头、四粗足，尾垂。非子养马、造父八骏皆用之。"""
    b = [# 躯干
         p(f"M {x-36*s} {y-44*s} L {x-36*s} {y-64*s} Q {x-10*s} {y-72*s} {x+14*s} {y-64*s} "
           f"L {x+14*s} {y-42*s} Q {x-10*s} {y-36*s} {x-36*s} {y-44*s} Z", 0.20, DARK),
         # 颈
         p(f"M {x+8*s} {y-62*s} L {x+18*s} {y-92*s} L {x+30*s} {y-90*s} L {x+18*s} {y-58*s} Z", 0.18, DARK),
         # 头（长，吻向右）
         p(f"M {x+14*s} {y-94*s} L {x+42*s} {y-98*s} L {x+46*s} {y-90*s} L {x+30*s} {y-86*s} L {x+16*s} {y-86*s} Z", 0.18, DARK),
         # 耳
         p(f"M {x+18*s} {y-94*s} L {x+21*s} {y-104*s} L {x+25*s} {y-95*s} Z", 0.10, DARK)]
    # 鬃
    for i in range(4):
        b += [line(x + (9 + i * 3) * s, y - (64 + i * 7) * s, x + (15 + i * 3) * s, y - (67 + i * 7) * s, 0.06, LIGHT)]
    # 四足（粗柱，足端稍外）
    for (ax, bx) in ((10, 10), (16, 18), (-26, -28), (-18, -16)):
        b += [p(f"M {x+ax*s} {y-42*s} L {x+(bx-3)*s} {y} L {x+(bx+3)*s} {y} L {x+(ax+4)*s} {y-42*s} Z", 0.12, DARK)]
    # 尾
    b += [p(f"M {x-36*s} {y-66*s} Q {x-48*s} {y-56*s} {x-44*s} {y-28*s} L {x-40*s} {y-30*s} Q {x-42*s} {y-54*s} {x-34*s} {y-58*s} Z", 0.12, DARK)]
    b += [line(x - 50 * s, y, x + 36 * s, y, 0.06, LIGHT)]
    return b


def jiu(x, y, s=1.0):
    """厩：三柱二横，栏中一槽。养马之处。"""
    b = [line(x - 60 * s, y, x - 60 * s, y - 60 * s, 0.16, DARK),
         line(x, y, x, y - 66 * s, 0.16, DARK),
         line(x + 60 * s, y, x + 60 * s, y - 60 * s, 0.16, DARK),
         line(x - 60 * s, y - 50 * s, x + 60 * s, y - 50 * s, 0.12, DARK),
         line(x - 60 * s, y - 20 * s, x + 60 * s, y - 20 * s, 0.12, DARK),
         # 槽
         p(f"M {x-20*s} {y-20*s} L {x-24*s} {y-8*s} L {x+24*s} {y-8*s} L {x+20*s} {y-20*s} Z", 0.12, DARK)]
    return b


def shi_guan(x, y, s=1.0):
    """石棺：霍太山之石棺，铭曰「帝令处父不与殷乱」。"""
    b = [p(f"M {x-40*s} {y-32*s} L {x-40*s} {y-6*s} L {x+40*s} {y-6*s} L {x+40*s} {y-32*s} Z", 0.22, DARK),
         p(f"M {x-46*s} {y-50*s} L {x-46*s} {y-34*s} L {x+46*s} {y-34*s} L {x+46*s} {y-50*s} Z", 0.20, DARK),
         line(x - 46 * s, y - 50 * s, x + 46 * s, y - 50 * s, 0.14, DARK),
         # 铭文三行
         line(x - 28 * s, y - 60 * s, x + 28 * s, y - 60 * s, 0.06, LIGHT)]
    for i in range(3):
        yy = y - 26 * s + i * 7 * s
        b += [line(x - 30 * s, yy, x + 30 * s, yy, 0.05, LIGHT)]
    b += [line(x - 50 * s, y, x + 50 * s, y, 0.06, LIGHT)]
    return b


def tan_xi(x, y, s=1.0):
    """畤：土坛三级，坛上立表一柱，祭上帝之处。秦襄公作西畤。"""
    b = [p(f"M {x-58*s} {y} L {x-58*s} {y-18*s} L {x+58*s} {y-18*s} L {x+58*s} {y} Z", 0.24, DARK),
         p(f"M {x-42*s} {y-18*s} L {x-42*s} {y-34*s} L {x+42*s} {y-34*s} L {x+42*s} {y-18*s} Z", 0.16, LIGHT),
         p(f"M {x-26*s} {y-34*s} L {x-26*s} {y-48*s} L {x+26*s} {y-48*s} L {x+26*s} {y-34*s} Z", 0.14, LIGHT),
         # 表
         line(x, y - 48 * s, x, y - 104 * s, 0.16, DARK),
         p(f"M {x-8*s} {y-104*s} L {x+8*s} {y-104*s} L {x+8*s} {y-96*s} L {x-8*s} {y-96*s} Z", 0.12, RED),
         line(x - 62 * s, y, x + 62 * s, y, 0.06, LIGHT)]
    return b


FIGS = {
    "sh005-01a-niao-gui-liu": ("玄鸟·玄圭·皂游", "女脩与柏翳　吞卵、佐禹、赐姓",
        [(luan, "玄鸟陨卵"), (gui_tab, "玄圭"), (liu, "皂游")],
        "玄鸟陨卵，女脩吞之，生子大业", "其赐尔皂游，尔后嗣将大出", "五"),

    "sh005-02a-shi-guan-ba-jun": ("石棺·八骏之驷·造父之车", "蜚廉至造父　材力、善走、善御",
        [(shi_guan, "霍太山石棺"), (ma, "八骏之一"), (che, "造父之车")],
        "为坛霍太山而报，得石棺", "长驱归周，一日千里以救乱", "五"),

    "sh005-03a-ma-jiu-ge": ("马·厩·七千之戈", "非子与秦仲　养马、附庸、伐戎",
        [(ma, "马大蕃息"), (jiu, "汧渭之厩"), (ge, "七千之兵")],
        "召使主马于汧渭之间，马大蕃息", "与兵七千人，使伐西戎，破之", "五"),

    "sh005-04a-xi-zhi-tan-tian": ("西畤·岐西之田·封爵之爵", "庄公与襄公　西垂、救周、始国",
        [(tan_xi, "西畤"), (tian_kuai, "岐西之田"), (jue, "封爵之爵")],
        "祠上帝西畤", "赐之岐以西之地，与誓，封爵之", "五"),
}


BFIGS = {
    "sh005-01b-luan-gui-xing": ("女脩与柏翳", "卵·圭·姓",
        [("卵", "玄鸟陨卵而吞之，生子大业：秦之始，记的是一个感生神话，不是一次征伐。", "吞卵"),
         ("圭", "禹受玄圭而曰「亦大费为辅」：秦之远祖，功在佐禹平水土。", "玄圭"),
         ("姓", "舜赐姓嬴氏，又赐皂游而许「后嗣将大出」：姓与望，皆自天子出。", "赐姓")],
        "秦之起点，是一枚卵、一块圭、一个姓", "五"),

    "sh005-02b-cai-yu-zhao": ("蜚廉至造父", "材·御·赵",
        [("材", "恶来有力、蜚廉善走，父子以材力事纣；武王伐纣，并杀恶来。材力可事人，亦可杀人。", "材力"),
         ("御", "造父以善御幸于穆王，八骏西巡，长驱归周救乱：一技之长，可致封邑。", "善御"),
         ("赵", "穆王以赵城封造父，赵氏由此始；大骆一族蒙赵城之宠而姓赵氏。秦赵同源。", "赵城")],
        "同源而异路：一支为赵，一支为秦", "五"),

    "sh005-03b-ma-fu-rong": ("非子与秦仲", "马·附庸·戎",
        [("马", "非子好马及畜，主马于汧渭之间而马大蕃息：秦之第一份功劳，是养马。", "蕃息"),
         ("附庸", "孝王「分土为附庸」，邑之秦，号秦嬴：不是诸侯，只是附庸。", "附庸"),
         ("戎", "秦仲死于戎，庄公昆弟五人伐戎破之，为西垂大夫：秦之位，以血换来。", "伐戎")],
        "由附庸而大夫，一步一战", "五"),

    "sh005-04b-rong-zhou-guo": ("庄公与襄公", "戎·周·国",
        [("戎", "世父曰「非杀戎王则不敢入邑」：秦之世仇在西，其志亦在西。", "世仇"),
         ("周", "犬戎杀幽王，襄公将兵救周，战甚力；以兵送平王，平王赐岐西之地。", "救周"),
         ("国", "「襄公于是始国，与诸侯通使聘享之礼」：自附庸至诸侯，秦始列于国。", "始国")],
        "周之难，秦之机", "五"),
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
