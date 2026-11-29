# -*- coding: utf-8 -*-
"""周本纪 章六至章十 十图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain, person)
from gen_batch_001x import ding
from gen_batch_003x import jian_ce

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def she_tan(x, y, s=1.0):
    """社坛：三级方坛，坛上立社石，侧树一株。"""
    b = [p(f"M {x-60*s} {y} L {x-60*s} {y-18*s} L {x+60*s} {y-18*s} L {x+60*s} {y} Z", 0.26, DARK),
         p(f"M {x-44*s} {y-18*s} L {x-44*s} {y-34*s} L {x+44*s} {y-34*s} L {x+44*s} {y-18*s} Z", 0.18, LIGHT),
         p(f"M {x-28*s} {y-34*s} L {x-28*s} {y-50*s} L {x+28*s} {y-50*s} L {x+28*s} {y-34*s} Z", 0.14, LIGHT)]
    # 社石：碑形直立，顶平而略斜
    b += [p(f"M {x-12*s} {y-50*s} L {x-10*s} {y-88*s} L {x+9*s} {y-92*s} L {x+12*s} {y-50*s} Z", 0.24, DARK),
          line(x - 4 * s, y - 66 * s, x + 5 * s, y - 70 * s, 0.04, LIGHT)]
    # 阶
    for i in range(3):
        b += [line(x - 66 * s, y - 6 * s - i * 6 * s, x - 60 * s, y - 6 * s - i * 6 * s, 0.06, LIGHT)]
    # 侧树
    b += [line(x + 78 * s, y, x + 78 * s, y - 54 * s, 0.14, DARK),
          p(f"M {x+78*s} {y-54*s} Q {x+60*s} {y-76*s} {x+56*s} {y-96*s}", 0.14, LIGHT),
          p(f"M {x+78*s} {y-62*s} Q {x+98*s} {y-84*s} {x+102*s} {y-104*s}", 0.14, LIGHT)]
    return b


def jiu_ding(x, y, s=1.0):
    """九鼎：三鼎成列于后，二鼎列于前，一大鼎居中。"""
    b = []
    for dx in (-56, -18, 18, 56):
        b += list(ding(x + dx * s, y - 56 * s, 0.22 * s))
    for dx, sc in ((-58, 0.30), (-29, 0.40), (0, 0.46), (29, 0.40), (58, 0.30)):
        b += list(ding(x + dx * s, y - 2 * s, sc * s))
    b += [line(x - 62 * s, y + 2 * s, x + 62 * s, y + 2 * s, 0.10, LIGHT)]
    return b


def city3(x, y, s=1.0):
    """城邑：雉堞环垣，垣内起二屋，中为门阙（屋顶压在垣内，轮廓不乱）。"""
    b = [p(f"M {x-68*s} {y} L {x-68*s} {y-70*s} L {x-60*s} {y-70*s} L {x-60*s} {y-80*s} "
           f"L {x-50*s} {y-80*s} L {x-50*s} {y-70*s} L {x-34*s} {y-70*s} L {x-34*s} {y-80*s} "
           f"L {x-24*s} {y-80*s} L {x-24*s} {y-70*s} L {x+24*s} {y-70*s} L {x+24*s} {y-80*s} "
           f"L {x+34*s} {y-80*s} L {x+34*s} {y-70*s} L {x+50*s} {y-70*s} L {x+50*s} {y-80*s} "
           f"L {x+60*s} {y-80*s} L {x+60*s} {y-70*s} L {x+68*s} {y-70*s} L {x+68*s} {y}", 0.22, DARK),
         line(x - 68 * s, y, x + 68 * s, y, 0.14, DARK),
         line(x - 60 * s, y - 6 * s, x + 60 * s, y - 6 * s, 0.06, LIGHT)]
    for dx in (-40, 40):
        b += [line(x + (dx - 16) * s, y - 6 * s, x + (dx - 16) * s, y - 34 * s, 0.08, LIGHT),
              line(x + (dx + 16) * s, y - 6 * s, x + (dx + 16) * s, y - 34 * s, 0.08, LIGHT),
              p(f"M {x+(dx-24)*s} {y-34*s} L {x+dx*s} {y-56*s} L {x+(dx+24)*s} {y-34*s} Z", 0.12, DARK),
              line(x + (dx - 22) * s, y - 34 * s, x + (dx + 22) * s, y - 34 * s, 0.10, DARK)]
    b += [p(f"M {x-14*s} {y} L {x-14*s} {y-48*s} L {x-6*s} {y-48*s} L {x-6*s} {y}", 0.12, DARK),
          p(f"M {x+6*s} {y} L {x+6*s} {y-48*s} L {x+14*s} {y-48*s} L {x+14*s} {y}", 0.12, DARK),
          line(x - 18 * s, y - 48 * s, x + 18 * s, y - 48 * s, 0.10, DARK)]
    return b


def yue_zhou(x, y, s=1.0):
    """大钺：竖柄，钺首左为銎、右为新月之刃（刃缘内凹）。"""
    b = [p(f"M {x-5*s} {y} L {x-5*s} {y-100*s} L {x+5*s} {y-100*s} L {x+5*s} {y}", 0.14, DARK),
         line(x - 11 * s, y - 4 * s, x + 11 * s, y - 4 * s, 0.10, DARK),
         # 钺首：凤字形
         p(f"M {x-8*s} {y-134*s} L {x+30*s} {y-140*s} "
           f"C {x+22*s} {y-128*s} {x+22*s} {y-110*s} {x+34*s} {y-98*s} L {x-8*s} {y-100*s} Z", 0.26, DARK),
         line(x - 8 * s, y - 128 * s, x + 22 * s, y - 132 * s, 0.06, LIGHT),
         line(x - 8 * s, y - 100 * s, x - 8 * s, y - 134 * s, 0.12, DARK),
         circ(x + 2 * s, y - 116 * s, 3.4 * s, 0.10, DARK)]
    for dx in (-13, 11):
        b += [p(f"M {x+dx*s} {y-100*s} Q {x+(dx*1.7)*s} {y-82*s} {x+(dx*1.3)*s} {y-66*s}", 0.05, LIGHT)]
    return b


def qing_jia(x, y, s=1.0):
    """编钟：簨簴二柱，悬二甬钟，钟作合瓦之形，于口上凹。"""
    b = [line(x - 48 * s, y, x - 48 * s, y - 104 * s, 0.18, DARK),
         line(x + 48 * s, y, x + 48 * s, y - 104 * s, 0.18, DARK),
         line(x - 56 * s, y - 104 * s, x + 56 * s, y - 104 * s, 0.20, DARK),
         line(x - 48 * s, y - 16 * s, x + 48 * s, y - 16 * s, 0.10, LIGHT)]
    for dx, sc in ((-24, 1.0), (26, 0.82)):
        bx = x + dx * s
        top = y - (96 - (1 - sc) * 10) * s
        b += [line(bx, y - 104 * s, bx, top - 8 * s, 0.06, DARK),
              circ(bx, top - 6 * s, 3.4 * s * sc, 0.10, DARK)]
        # 钟体：舞窄、铣宽、于口上凹
        b += [p(f"M {bx-9*s*sc} {top} L {bx+9*s*sc} {top} "
                f"L {bx+19*s*sc} {top+40*s*sc} "
                f"Q {bx} {top+50*s*sc} {bx-19*s*sc} {top+40*s*sc} "
                f"L {bx-9*s*sc} {top} Z", 0.24, DARK),
              line(bx - 13 * s * sc, top + 20 * s * sc, bx + 13 * s * sc, top + 20 * s * sc, 0.05, LIGHT),
              circ(bx - 5 * s * sc, top + 12 * s * sc, 1.8 * s, 0.06, LIGHT),
              circ(bx + 5 * s * sc, top + 12 * s * sc, 1.8 * s, 0.06, LIGHT)]
    return b


def xing_cuo2(x, y, s=1.0):
    """刑错：刑具木箱合盖，红封条横系；枷平置于箱上，钺立于箱侧。"""
    b = [p(f"M {x-54*s} {y} L {x-48*s} {y-46*s} L {x+48*s} {y-46*s} L {x+54*s} {y} Z", 0.26, DARK),
         line(x - 54 * s, y, x + 54 * s, y, 0.14, DARK),
         p(f"M {x-50*s} {y-50*s} L {x-54*s} {y-62*s} L {x+54*s} {y-62*s} L {x+50*s} {y-50*s} Z", 0.14, LIGHT),
         line(x - 46 * s, y - 16 * s, x + 46 * s, y - 16 * s, 0.05, LIGHT),
         line(x - 46 * s, y - 30 * s, x + 46 * s, y - 30 * s, 0.05, LIGHT)]
    # 红封条：横带二道
    b += [line(x - 52 * s, y - 44 * s, x + 52 * s, y - 44 * s, 0.16, RED),
          line(x - 52 * s, y - 34 * s, x + 52 * s, y - 34 * s, 0.16, RED)]
    # 枷：平置于箱盖，横板带颈孔
    b += [p(f"M {x-40*s} {y-66*s} L {x+30*s} {y-68*s} L {x+30*s} {y-82*s} L {x-40*s} {y-80*s} Z", 0.20, DARK),
          circ(x - 6 * s, y - 74 * s, 4.6 * s, 0.10, DARK),
          line(x - 34 * s, y - 74 * s, x + 24 * s, y - 76 * s, 0.04, LIGHT)]
    # 钺：立于箱右，柄接地
    b += [p(f"M {x+58*s} {y} L {x+58*s} {y-70*s} L {x+64*s} {y-70*s} L {x+64*s} {y} Z", 0.16, DARK),
          p(f"M {x+42*s} {y-86*s} L {x+68*s} {y-90*s} L {x+70*s} {y-66*s} L {x+44*s} {y-64*s} Z", 0.20, DARK),
          line(x + 46 * s, y - 66 * s, x + 48 * s, y - 84 * s, 0.05, LIGHT)]
    return b


def jiang_zhou(x, y, s=1.0):
    """江舟：弧形船身、竹篷、一篙，水波二重。"""
    b = [p(f"M {x-50*s} {y-4*s} C {x-40*s} {y+10*s} {x+40*s} {y+10*s} {x+50*s} {y-4*s} "
           f"L {x+38*s} {y-22*s} L {x-38*s} {y-22*s} Z", 0.24, DARK),
         line(x - 38 * s, y - 22 * s, x + 38 * s, y - 22 * s, 0.12, DARK),
         p(f"M {x-32*s} {y-22*s} C {x-34*s} {y-62*s} {x+34*s} {y-62*s} {x+32*s} {y-22*s}", 0.18, DARK),
         line(x - 32 * s, y - 22 * s, x + 32 * s, y - 22 * s, 0.10, LIGHT)]
    for i in range(5):
        b += [line(x - 24 * s + i * 12 * s, y - 24 * s, x - 20 * s + i * 10 * s, y - 56 * s, 0.05, LIGHT)]
    b += [line(x + 26 * s, y - 34 * s, x + 46 * s, y + 2 * s, 0.12, DARK)]
    for i in range(2):
        yy = y + 12 * s + i * 10 * s
        b += [p(f"M {x-48*s} {yy} Q {x-26*s} {yy-6*s} {x-6*s} {yy} Q {x+16*s} {yy+6*s} {x+36*s} {yy} "
                f"Q {x+48*s} {yy-4*s} {x+54*s} {yy}", 0.10, LIGHT)]
    return b


def juan_shu2(x, y, s=1.0):
    """卷书：一卷横置，右端作卷轴，束绳二道。"""
    b = [p(f"M {x-52*s} {y-58*s} L {x+22*s} {y-58*s} L {x+22*s} {y-18*s} L {x-52*s} {y-18*s} Z", 0.22, DARK),
         circ(x + 22 * s, y - 38 * s, 20 * s, 0.20, DARK),
         circ(x + 22 * s, y - 38 * s, 12 * s, 0.08, LIGHT)]
    for i in range(4):
        b += [line(x - 46 * s + i * 16 * s, y - 56 * s, x - 46 * s + i * 16 * s, y - 20 * s, 0.05, LIGHT)]
    b += [line(x - 52 * s, y - 48 * s, x + 22 * s, y - 48 * s, 0.08, DARK),
          line(x - 52 * s, y - 28 * s, x + 22 * s, y - 28 * s, 0.08, DARK)]
    return b


def jing_shui(x, y, s=1.0):
    """泾水：三重水波，岸上芦苇二茎。"""
    b = []
    for i in range(3):
        yy = y - 12 * s - i * 22 * s
        b += [p(f"M {x-64*s} {yy} C {x-34*s} {yy-12*s} {x-6*s} {yy+12*s} {x+14*s} {yy} "
                f"C {x+36*s} {yy-12*s} {x+52*s} {yy+10*s} {x+64*s} {yy-2*s}", 0.14, DARK)]
    b += [line(x - 40 * s, y + 14 * s, x + 56 * s, y + 10 * s, 0.10, LIGHT)]
    for dx in (-56, 54):
        b += [line(x + dx * s, y + 10 * s, x + dx * s, y - 40 * s, 0.10, LIGHT),
              p(f"M {x+dx*s} {y-40*s} Q {x+(dx+9)*s} {y-52*s} {x+(dx+3)*s} {y-64*s}", 0.06, LIGHT),
              p(f"M {x+dx*s} {y-40*s} Q {x+(dx-9)*s} {y-52*s} {x+(dx-3)*s} {y-62*s}", 0.05, LIGHT)]
    return b


def nv_che(x, y, s=1.0):
    """三女之车：一车二轮，舆中三人并立，后随一婢。"""
    b = [circ(x - 26 * s, y - 14 * s, 14 * s, 0.16, DARK),
         circ(x + 26 * s, y - 14 * s, 14 * s, 0.16, DARK),
         line(x - 40 * s, y - 26 * s, x + 40 * s, y - 26 * s, 0.14, DARK),
         p(f"M {x-34*s} {y-26*s} L {x-30*s} {y-46*s} L {x+30*s} {y-46*s} L {x+34*s} {y-26*s}", 0.12, DARK),
         line(x, y - 46 * s, x, y - 92 * s, 0.10, DARK),
         p(f"M {x-40*s} {y-92*s} Q {x} {y-108*s} {x+40*s} {y-92*s} Q {x} {y-86*s} {x-40*s} {y-92*s} Z", 0.12, LIGHT)]
    for dx in (-18, 0, 18):
        b += list(person(x + dx * s, y - 46 * s, 40 * s, 11 * s))
    b += list(person(x + 58 * s, y, 46 * s, 11 * s))
    return b


def miao(x, y, s=1.0):
    """先王庙：台基、四柱、中门、庑殿重檐。"""
    b = [p(f"M {x-82*s} {y} L {x-82*s} {y-8*s} L {x+82*s} {y-8*s} L {x+82*s} {y}", 0.20, DARK),
         line(x - 82 * s, y - 8 * s, x + 82 * s, y - 8 * s, 0.14, DARK)]
    # 柱与檐下墙
    for dx in (-62, -22, 22, 62):
        b += [line(x + dx * s, y - 8 * s, x + dx * s, y - 56 * s, 0.12, DARK)]
    b += [line(x - 72 * s, y - 52 * s, x + 72 * s, y - 52 * s, 0.10, LIGHT)]
    # 中门
    b += [p(f"M {x-12*s} {y-8*s} L {x-12*s} {y-46*s} L {x+12*s} {y-46*s} L {x+12*s} {y-8*s}", 0.12, DARK),
          line(x, y - 46 * s, x, y - 8 * s, 0.05, LIGHT)]
    # 屋顶：庑殿，出檐
    b += [p(f"M {x-92*s} {y-56*s} L {x-44*s} {y-92*s} L {x+44*s} {y-92*s} L {x+92*s} {y-56*s} Z", 0.22, DARK),
          line(x - 92 * s, y - 56 * s, x + 92 * s, y - 56 * s, 0.14, DARK),
          line(x - 44 * s, y - 92 * s, x + 44 * s, y - 92 * s, 0.14, DARK)]
    # 屋面瓦垄
    for i in range(5):
        xx = x - 70 * s + i * 35 * s
        b += [line(xx, y - 58 * s, x + (xx - x) * 0.52, y - 90 * s, 0.04, LIGHT)]
    return b


FIGS = {
    "sh004-06a-she-jiu-ding-luo": ("商社与洛邑", "武王　受命于社，营居于洛",
        [(she_tan, "商社之坛"), (jiu_ding, "九鼎"), (city3, "洛邑")],
        "除道，修社及商纣宫；立于社南", "营周居于雒邑而后去", "四"),

    "sh004-07a-yue-ding-jian": ("钺·礼器·诰简", "成王　征伐、制礼、诰命",
        [(yue_zhou, "大钺"), (qing_jia, "编钟"), (jian_ce, "诰命之简")],
        "周公旦把大钺，毕公把小钺，以夹武王", "兴正礼乐，度制于是改", "四"),

    "sh004-08a-miao-jian-xing-cuo": ("先王庙与刑错", "康王　立庙受命，刑具不用",
        [(miao, "先王庙"), (jian_ce, "诰命之简"), (xing_cuo2, "刑错之具")],
        "以太子钊见于先王庙，申告以王业之不易", "刑错四十余年不用", "四"),

    "sh004-09a-jiang-shang-jian-shu": ("江上·谏简·刑书", "昭穆　不返之舟，谏戎之书",
        [(jiang_zhou, "江上之舟"), (jian_ce, "祭公之谏"), (juan_shu2, "甫刑之书")],
        "昭王南巡狩不返，卒于江上；其卒不赴告，讳之也", "五刑之属三千", "四"),

    "sh004-10a-jing-shang-san-nv": ("泾上·三女·密城", "共王　游于泾上，密康公不献",
        [(jing_shui, "泾水"), (nv_che, "三女之车"), (city3, "密城")],
        "有三女奔之；康公不献，一年，共王灭密", "王室遂衰，诗人作刺", "四"),
}


BFIGS = {
    "sh004-06b-she-feng-mei": ("武王", "社·封·寐",
        [("社", "不先入宫，先修社、立于社南：受命需要一个可被看见的场所。", "社南"),
         ("封", "六命释囚散财在前，封建诸侯在后：先解人之困，再谈谁治此地。", "褒封"),
         ("寐", "「我未定天保，何暇寐」：大功之后不自安，是最可靠的自我审查。", "不寐")],
        "得天下而后睡不着，本纪最重的一笔", "四"),

    "sh004-07b-she-zheng-fan": ("成王", "摄·征·反",
        [("摄", "恐诸侯畔周乃摄政：摄是应危，不是夺权。", "摄政"),
         ("征", "管蔡武庚之乱，三年而毕定：周初最大一次危机。", "三年"),
         ("反", "七年而后「北面就群臣之位」：摄政之难，难在还政。", "北面")],
        "权还而人退，是本章之骨", "四"),

    "sh004-08b-gu-ming-kang-gao": ("康王", "顾命·康诰·刑错",
        [("顾命", "临终托孤，只让二公讲「王业之不易」：知难，则不敢轻用其权。", "不易"),
         ("康诰", "即位遍告诸侯，申明文武之业：合法性从祖而来，不从众而来。", "申之"),
         ("刑错", "四十余年不用刑：衡量一个时代，看它需要动用多少强制。", "刑错")],
        "治世的标志，是法不必用", "四"),

    "sh004-09b-hui-wu-guan-bing": ("昭穆", "讳·耀德·荒服",
        [("讳", "天子死而不赴告：承认它不体面。史家所省处，最当细读。", "讳之"),
         ("耀德", "先王耀德不观兵；有不至，先修意、修言、修文、修名、修德，后修刑。", "不观兵"),
         ("荒服", "得四白狼四白鹿以归，而自是荒服者不至：胜一仗而失一层秩序。", "不至")],
        "最贵的胜利，是赢了仗而坏了序", "四"),

    "sh004-10b-san-wei-mi-shi": ("共王", "三·备·亡",
        [("三", "兽三为群，人三为众，女三为粲：数至三而不可私聚。", "为粲"),
         ("备", "「众以美物归女，而何德以堪之」：无德而备物，物即为祸。", "不堪"),
         ("亡", "康公不献，一年而密灭；又懿王之时「诗人作刺」：衰先见于文体。", "作刺")],
        "一个时代开始被讽刺，说明它已不能自我辩护", "四"),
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
