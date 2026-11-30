# -*- coding: utf-8 -*-
"""项羽本纪 章十一至十五 十图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, DARK, LIGHT, RED, GOLD, INK)
from gen_batch_007a import qi, yin_shou
from gen_batch_007b import ge_b, chuan, hu_fu_b

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def chang_jian(x, y, s=1.0):
    """长铗：剑身斜出，剑格横陈，茎末系缑。"""
    b = [p(f"M {x-58*s} {y-104*s} L {x+46*s} {y-22*s} L {x+40*s} {y-14*s} L {x-64*s} {y-96*s} Z", 0.58, INK),
         line(x - 58 * s, y - 104 * s, x - 64 * s, y - 96 * s, 0.58, INK),
         p(f"M {x-70*s} {y-84*s} L {x-40*s} {y-104*s} L {x-34*s} {y-94*s} L {x-64*s} {y-74*s} Z", 0.44, INK),
         p(f"M {x-76*s} {y-72*s} L {x-64*s} {y-78*s} L {x-56*s} {y-62*s} L {x-68*s} {y-56*s} Z", 0.40, INK),
         p(f"M {x-70*s} {y-58*s} Q {x-84*s} {y-40*s} {x-80*s} {y-22*s}", 0.26, RED),
         line(x - 96 * s, y, x + 56 * s, y, 0.16, LIGHT)]
    return b


def zhi_jian(x, y, s=1.0):
    """生彘肩：一带髀骨之肩肉，皮在上一线，肉纹三道，骨出右端。"""
    b = [p(f"M {x-52*s} {y-88*s} Q {x-8*s} {y-104*s} {x+34*s} {y-88*s} "
           f"Q {x+54*s} {y-66*s} {x+44*s} {y-32*s} "
           f"Q {x+22*s} {y-12*s} {x-14*s} {y-14*s} Q {x-48*s} {y-18*s} {x-52*s} {y-54*s} "
           f"Q {x-54*s} {y-76*s} {x-52*s} {y-88*s} Z", 0.58, INK),
         p(f"M {x-46*s} {y-82*s} Q {x-4*s} {y-94*s} {x+30*s} {y-84*s}", 0.26, LIGHT),
         p(f"M {x-46*s} {y-72*s} Q {x-4*s} {y-86*s} {x+34*s} {y-74*s}", 0.40, INK),
         p(f"M {x-38*s} {y-50*s} Q {x} {y-62*s} {x+36*s} {y-50*s}", 0.22, LIGHT),
         p(f"M {x-32*s} {y-32*s} Q {x} {y-44*s} {x+32*s} {y-32*s}", 0.22, LIGHT),
         p(f"M {x+38*s} {y-56*s} L {x+70*s} {y-44*s} L {x+66*s} {y-34*s} L {x+36*s} {y-44*s} Z", 0.46, INK),
         circ(x + 68 * s, y - 42 * s, 5 * s, 0.30, INK),
         circ(x + 66 * s, y - 34 * s, 4 * s, 0.26, INK),
         line(x - 62 * s, y, x + 78 * s, y, 0.16, LIGHT)]
    return b


def yu_dou(x, y, s=1.0):
    """玉斗：方口、敛腹、四足，旁置一碎角。"""
    b = [p(f"M {x-30*s} {y-86*s} L {x+30*s} {y-86*s} L {x+26*s} {y-40*s} L {x-26*s} {y-40*s} Z", 0.58, INK),
         line(x - 33 * s, y - 86 * s, x + 33 * s, y - 86 * s, 0.44, INK),
         line(x - 30 * s, y - 74 * s, x + 30 * s, y - 74 * s, 0.22, LIGHT),
         p(f"M {x-34*s} {y-86*s} L {x-38*s} {y-104*s} L {x-26*s} {y-104*s} L {x-26*s} {y-86*s}", 0.36, INK),
         p(f"M {x+26*s} {y-86*s} L {x+26*s} {y-104*s} L {x+38*s} {y-104*s} L {x+34*s} {y-86*s}", 0.36, INK),
         p(f"M {x-24*s} {y-40*s} L {x-22*s} {y-24*s} L {x-12*s} {y-24*s} L {x-12*s} {y-40*s}", 0.34, INK),
         p(f"M {x+12*s} {y-40*s} L {x+12*s} {y-24*s} L {x+22*s} {y-24*s} L {x+24*s} {y-40*s}", 0.34, INK),
         p(f"M {x+40*s} {y-30*s} L {x+60*s} {y-44*s} L {x+64*s} {y-34*s} L {x+46*s} {y-22*s} Z", 0.42, INK),
         line(x - 70 * s, y, x + 70 * s, y, 0.16, LIGHT)]
    return b


def huo(x, y, s=1.0):
    """宫室之火：三舌炎上，下压一椽。"""
    b = [p(f"M {x} {y-8*s} Q {x-40*s} {y-30*s} {x-26*s} {y-70*s} Q {x-14*s} {y-52*s} {x-8*s} {y-64*s} "
           f"Q {x-4*s} {y-98*s} {x+10*s} {y-104*s} Q {x+6*s} {y-74*s} {x+16*s} {y-66*s} "
           f"Q {x+34*s} {y-46*s} {x+26*s} {y-22*s} Q {x+14*s} {y-6*s} {x} {y-8*s} Z", 0.58, RED),
         p(f"M {x-4*s} {y-46*s} Q {x+4*s} {y-64*s} {x+14*s} {y-52*s}", 0.30, RED),
         p(f"M {x-44*s} {y-2*s} L {x+42*s} {y-10*s} L {x+42*s} {y-2*s} L {x-44*s} {y+6*s} Z", 0.40, INK),
         p(f"M {x-20*s} {y+8*s} L {x+26*s} {y+4*s} L {x+26*s} {y+12*s} L {x-20*s} {y+16*s} Z", 0.32, INK),
         line(x - 58 * s, y, x + 56 * s, y, 0.16, LIGHT)]
    return b


def bo(x, y, s=1.0):
    """货宝：帛二束，束腰系绳；旁一小璧。"""
    b = []
    for dx in (-24, 22):
        b.append(p(f"M {x+dx-16*s} {y-78*s} L {x+dx+16*s} {y-78*s} L {x+dx+14*s} {y-10*s} L {x+dx-14*s} {y-10*s} Z", 0.50, INK))
        b.append(line(x + dx - 14 * s, y - 46 * s, x + dx + 14 * s, y - 46 * s, 0.34, RED))
        b.append(line(x + dx - 12 * s, y - 64 * s, x + dx + 12 * s, y - 64 * s, 0.18, LIGHT))
        b.append(line(x + dx - 12 * s, y - 26 * s, x + dx + 12 * s, y - 26 * s, 0.18, LIGHT))
    b += [circ(x + 54 * s, y - 34 * s, 16 * s, 0.44, INK),
          circ(x + 54 * s, y - 34 * s, 7 * s, 0.30, INK),
          line(x - 52 * s, y, x + 74 * s, y, 0.16, LIGHT)]
    return b


def ding_huo(x, y, s=1.0):
    """鼎镬：双耳、深腹、三足，足间三舌之火。"""
    b = [p(f"M {x-38*s} {y-92*s} L {x+38*s} {y-92*s} Q {x+42*s} {y-44*s} {x+28*s} {y-20*s} "
           f"L {x-28*s} {y-20*s} Q {x-42*s} {y-44*s} {x-38*s} {y-92*s} Z", 0.60, INK),
         line(x - 44 * s, y - 92 * s, x + 44 * s, y - 92 * s, 0.46, INK),
         p(f"M {x-44*s} {y-88*s} L {x-44*s} {y-104*s} L {x-32*s} {y-104*s} L {x-32*s} {y-88*s}", 0.42, INK),
         p(f"M {x+32*s} {y-88*s} L {x+32*s} {y-104*s} L {x+44*s} {y-104*s} L {x+44*s} {y-88*s}", 0.42, INK),
         line(x - 34 * s, y - 74 * s, x + 34 * s, y - 74 * s, 0.20, LIGHT),
         line(x - 34 * s, y - 50 * s, x + 34 * s, y - 50 * s, 0.20, LIGHT),
         line(x - 24 * s, y - 20 * s, x - 28 * s, y - 2 * s, 0.44, INK),
         line(x, y - 20 * s, x, y - 2 * s, 0.40, INK),
         line(x + 24 * s, y - 20 * s, x + 28 * s, y - 2 * s, 0.44, INK),
         p(f"M {x-30*s} {y-4*s} Q {x-22*s} {y-22*s} {x-12*s} {y-6*s} Q {x} {y-26*s} {x+12*s} {y-6*s} "
           f"Q {x+22*s} {y-22*s} {x+30*s} {y-4*s}", 0.36, RED),
         line(x - 52 * s, y, x + 52 * s, y, 0.16, LIGHT)]
    return b


def xi(x, y, s=1.0):
    """玺：方台、桥钮、印面朱痕。"""
    b = [p(f"M {x-38*s} {y-14*s} L {x+38*s} {y-14*s} L {x+38*s} {y-44*s} L {x-38*s} {y-44*s} Z", 0.58, INK),
         p(f"M {x-18*s} {y-44*s} L {x-18*s} {y-62*s} Q {x} {y-78*s} {x+18*s} {y-62*s} L {x+18*s} {y-44*s} Z", 0.52, INK),
         p(f"M {x-18*s} {y-62*s} L {x+18*s} {y-62*s}", 0.30, INK),
         line(x - 30 * s, y - 26 * s, x + 30 * s, y - 26 * s, 0.20, LIGHT),
         line(x - 30 * s, y - 18 * s, x + 30 * s, y - 18 * s, 0.20, LIGHT),
         p(f"M {x-56*s} {y-2*s} L {x+56*s} {y-6*s} L {x+54*s} {y+4*s} L {x-54*s} {y+10*s} Z", 0.34, RED),
         p(f"M {x-50*s} {y+18*s} L {x+50*s} {y+14*s} L {x+48*s} {y+24*s} L {x-48*s} {y+28*s} Z", 0.24, RED),
         line(x - 64 * s, y, x + 64 * s, y, 0.16, LIGHT)]
    return b


def tu(x, y, s=1.0):
    """版图：一轴横展，上画山川界线，朱笔分疆。"""
    b = [p(f"M {x-70*s} {y-70*s} L {x+70*s} {y-70*s} L {x+70*s} {y-6*s} L {x-70*s} {y-6*s} Z", 0.50, INK),
         line(x - 74 * s, y - 70 * s, x + 74 * s, y - 70 * s, 0.42, INK),
         line(x - 74 * s, y - 6 * s, x + 74 * s, y - 6 * s, 0.42, INK),
         p(f"M {x-58*s} {y-20*s} L {x-30*s} {y-44*s} L {x-8*s} {y-26*s} L {x+12*s} {y-48*s} "
           f"L {x+36*s} {y-24*s} L {x+56*s} {y-40*s}", 0.26, INK),
         line(x - 6 * s, y - 66 * s, x - 6 * s, y - 10 * s, 0.34, RED),
         line(x - 6 * s, y - 66 * s, x + 22 * s, y - 66 * s, 0.34, RED),
         line(x + 22 * s, y - 66 * s, x + 22 * s, y - 10 * s, 0.34, RED),
         line(x - 88 * s, y, x + 88 * s, y, 0.16, LIGHT)]
    return b


def che(x, y, s=1.0):
    """单车：舆在中，二轮分列，舆前双辕上扬，上有伞盖。"""
    b = [p(f"M {x-30*s} {y-52*s} L {x+28*s} {y-52*s} L {x+24*s} {y-24*s} L {x-26*s} {y-24*s} Z", 0.52, INK),
         line(x - 30 * s, y - 44 * s, x + 28 * s, y - 44 * s, 0.20, LIGHT),
         circ(x - 44 * s, y - 18 * s, 16 * s, 0.52, INK),
         circ(x + 44 * s, y - 18 * s, 16 * s, 0.52, INK),
         circ(x - 44 * s, y - 18 * s, 4 * s, 0.26, INK),
         circ(x + 44 * s, y - 18 * s, 4 * s, 0.26, INK),
         line(x - 60 * s, y - 18 * s, x + 60 * s, y - 18 * s, 0.30, INK),
         line(x + 26 * s, y - 36 * s, x + 58 * s, y - 52 * s, 0.36, INK),
         line(x - 26 * s, y - 36 * s, x - 54 * s, y - 52 * s, 0.30, INK),
         line(x, y - 52 * s, x, y - 84 * s, 0.34, INK),
         p(f"M {x-38*s} {y-86*s} Q {x} {y-96*s} {x+34*s} {y-86*s}", 0.40, INK),
         p(f"M {x-34*s} {y-84*s} L {x+30*s} {y-84*s}", 0.34, INK),
         line(x - 72 * s, y, x + 72 * s, y, 0.16, LIGHT)]
    return b


def jie(x, y, s=1.0):
    """节：竹柄三节，上端一筒，筒下垂三旄，旄短而飘。"""
    b = [line(x, y, x, y - 104 * s, 0.50, INK),
         p(f"M {x-3*s} {y-60*s} L {x+3*s} {y-60*s}", 0.24, LIGHT),
         p(f"M {x-3*s} {y-36*s} L {x+3*s} {y-36*s}", 0.24, LIGHT),
         p(f"M {x-9*s} {y-104*s} L {x+9*s} {y-104*s} L {x+9*s} {y-84*s} L {x-9*s} {y-84*s} Z", 0.46, INK),
         p(f"M {x-6*s} {y-84*s} Q {x-18*s} {y-76*s} {x-20*s} {y-64*s} L {x-14*s} {y-64*s} Q {x-12*s} {y-74*s} {x-3*s} {y-80*s}", 0.28, RED),
         p(f"M {x} {y-84*s} Q {x-3*s} {y-72*s} {x+0*s} {y-62*s} L {x+6*s} {y-62*s} Q {x+3*s} {y-74*s} {x+6*s} {y-82*s}", 0.28, RED),
         p(f"M {x+6*s} {y-84*s} Q {x+18*s} {y-76*s} {x+20*s} {y-66*s} L {x+14*s} {y-66*s} Q {x+12*s} {y-74*s} {x+3*s} {y-80*s}", 0.28, RED),
         line(x - 30 * s, y, x + 30 * s, y, 0.16, LIGHT)]
    return b


FIGS = {
    "sh007-11a-hong-men-xia": ("项庄之剑·生彘肩·玉斗", "鸿门宴下　舞剑、彘肩、碎斗",
        [(chang_jian, "项庄之剑"), (zhi_jian, "生彘肩"), (yu_dou, "玉斗")],
        "项庄拔剑起舞，项伯亦拔剑起舞，常以身翼蔽沛公",
        "亚父受玉斗，置之地，拔剑撞而破之", "七"),

    "sh007-12a-tu-xian-yang": ("宫室之火·货宝·鼎镬", "屠咸阳　烧宫室、收货宝、烹说者",
        [(huo, "宫室之火"), (bo, "货宝"), (ding_huo, "鼎镬")],
        "烧秦宫室，火三月不灭；收其货宝妇女而东",
        "富贵不归故乡，如衣绣夜行，谁知之者", "七"),

    "sh007-13a-fen-feng": ("汉王之玺·版图·九郡之舆", "分封十八王　王巴蜀、三分关中、都彭城",
        [(xi, "汉王之玺"), (tu, "版图"), (lambda a, b: qi(a, b, 0.80), "西楚之旗")],
        "故立沛公为汉王，王巴、蜀、汉中，都南郑",
        "项王自立为西楚霸王，王九郡，都彭城", "七"),

    "sh007-14a-yi-di": ("江中之舟·单车·无终之戈", "徙义帝　弑于江、废韩王、逐韩广",
        [(lambda a, b: chuan(a, b, 0.80), "江中之舟"), (che, "单车"), (ge_b, "无终之戈")],
        "乃阴令衡山、临江王击杀之江中",
        "韩王成无军功，项王不使之国，废以为侯，已又杀之", "七"),

    "sh007-15a-tian-rong": ("齐之旗·彭越之印·赵之节", "田荣反齐　并王三齐、与彭越印、陈馀复赵",
        [(lambda a, b: qi(a, b, 0.84), "齐之旗"), (yin_shou, "彭越之印"), (jie, "赵之节")],
        "荣因自立为齐王，而西击杀济北王田安，并王三齐",
        "陈馀悉发三县兵，与齐并力击常山，大破之", "七"),
}


BFIGS = {
    "sh007-11b-hong-men-xia": ("鸿门宴下", "东向·翼蔽·碎斗",
        [("东向", "项王、项伯东向坐，沛公北向坐。", "坐次"),
         ("翼蔽", "项伯拔剑起舞，常以身翼蔽沛公。", "以身当之"),
         ("碎斗", "亚父受玉斗，置之地，撞而破之。", "撞破")],
        "竖子不足与谋，吾属今为之虏矣", "七"),

    "sh007-12b-tu-xian-yang": ("屠咸阳", "三月火·衣绣夜行·沐猴而冠",
        [("三月火", "烧秦宫室，火三月不灭。", "火三月"),
         ("夜行", "富贵不归故乡，如衣绣夜行。", "东归"),
         ("沐猴", "说者曰：楚人沐猴而冠耳，果然。", "烹之")],
        "一把火烧了宫室，也烧了关中之望", "七"),

    "sh007-13b-fen-feng": ("分封十八王", "负约·距塞·政由羽出",
        [("负约", "巴、蜀亦关中地也——一字之转，掩其负约。", "一字"),
         ("距塞", "三分关中，王秦降将，以距塞汉王。", "三秦"),
         ("政由羽出", "自立为西楚霸王，王九郡，都彭城。", "霸王")],
        "天下之地，一手分之；天下之心，自此分之", "七"),

    "sh007-14b-yi-di": ("徙义帝", "如约·废侯·逐王",
        [("如约", "怀王曰：如约。三字，项王不能行。", "三字"),
         ("废侯", "韩王成无军功，不使之国，废以为侯。", "无军功"),
         ("逐王", "臧荼逐韩广，击杀之无终，并王其地。", "无终")],
        "约可以背，帝可以弑，侯可以废——分封之信，先自坏", "七"),

    "sh007-15b-tian-rong": ("田荣反齐", "三齐·三县·扞蔽",
        [("三齐", "田荣并王三齐，与彭越将军印，令反梁地。", "并王"),
         ("三县", "陈馀悉发三县兵，与齐并力击常山。", "三县兵"),
         ("扞蔽", "请以国为扞蔽——赵人以此自许。", "为扞蔽")],
        "不平则反：分封才毕，刀兵又起", "七"),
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
