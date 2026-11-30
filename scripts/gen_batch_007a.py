# -*- coding: utf-8 -*-
"""项羽本纪 章一至五 十图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, DARK, LIGHT, RED, GOLD, tree, mountain, INK, person)
from gen_batch_006x import jun_bei
from gen_batch_003x import jian_ce
from gen_batch_005z6 import yin_
from gen_batch_006x import jun_bei
from gen_batch_006y import shu_jian

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def jian_qi(x, y, s=1.0):
    """剑：斜置。剑首、缠柄、剑格、长刃收锋、脊线；下置剑鞘。"""
    import math
    ux, uy = 0.60, -0.80
    def q(t, off=0):
        return (x - 66 * s + ux * t * s + uy * off * s, y + uy * t * s - ux * off * s)
    b = [circ(*q(6), 7 * s, 0.55, INK),
         circ(*q(10), 3 * s, 0.30, INK),
         p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" % (q(12, 5) + q(40, 5) + q(40, -5) + q(12, -5)), 0.48, INK),
         line(*q(16, 5), *q(16, -5), 0.24, LIGHT),
         line(*q(24, 5), *q(24, -5), 0.24, LIGHT),
         line(*q(32, 5), *q(32, -5), 0.24, LIGHT)]
    b += [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" % (q(40, 14) + q(44, 14) + q(44, -14) + q(40, -14)), 0.65, INK),
          p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" % (q(44, 7) + q(128, 3.5) + q(150, 0) + q(128, -3.5)), 0.65, INK),
          p("M %.1f %.1f L %.1f %.1f" % (q(44, 0) + q(148, 0)), 0.30, LIGHT),
          p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" % (q(8, -16) + q(70, -16) + q(70, -26) + q(8, -26)), 0.42, DARK),
          line(x - 92 * s, y + 26 * s, x + 92 * s, y + 26 * s, 0.16, LIGHT)]
    return b


def ding(x, y, s=1.0):
    """圆鼎：双立耳着于口沿、鼓腹、弦纹、三足短壮。y 为足底。"""
    cy, rx, ry = y - 92 * s, 58 * s, 30 * s
    b = [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f L %.1f %.1f Q %.1f %.1f %.1f %.1f Z" % (
              x - rx, cy, x, cy - ry, x + rx, cy,
              x + rx, cy + ry * 1.15, x, cy + ry * 1.7, x - rx, cy + ry * 1.15), 0.60, INK),
         p("M %.1f %.1f Q %.1f %.1f %.1f %.1f" % (x - rx, cy, x, cy + ry * 0.55, x + rx, cy), 0.32, INK),
         line(x - rx + 5 * s, cy + 14 * s, x + rx - 5 * s, cy + 14 * s, 0.20, LIGHT),
         line(x - rx + 9 * s, cy + 30 * s, x + rx - 9 * s, cy + 30 * s, 0.20, LIGHT)]
    for dx in (-40, 40):
        b += [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" % (
                  x + (dx - 8) * s, cy + 4 * s, x + (dx - 8) * s, cy - 24 * s,
                  x + (dx + 8) * s, cy - 24 * s, x + (dx + 8) * s, cy + 4 * s), 0.46, INK)]
    for dx in (-26, 26):
        b += [p("M %.1f %.1f Q %.1f %.1f %.1f %.1f L %.1f %.1f Q %.1f %.1f %.1f %.1f Z" % (
                  x + (dx - 10) * s, cy + ry * 1.45, x + (dx - 10) * s, y - 16 * s, x + (dx - 12) * s, y,
                  x + (dx + 12) * s, y, x + (dx + 10) * s, y - 16 * s, x + (dx + 10) * s, cy + ry * 1.45), 0.52, INK)]
    b += [p("M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" % (x - 8 * s, cy + ry * 1.55, x - 5 * s, y, x + 5 * s, y, x + 8 * s, cy + ry * 1.55), 0.52, INK),
          p("M %.1f %.1f L %.1f %.1f L %.1f %.1f" % (x - 26 * s, cy + 4 * s, x - 16 * s, cy + 16 * s, x - 26 * s, cy + 26 * s), 0.18, LIGHT),
          p("M %.1f %.1f L %.1f %.1f L %.1f %.1f" % (x + 26 * s, cy + 4 * s, x + 16 * s, cy + 16 * s, x + 26 * s, cy + 26 * s), 0.18, LIGHT),
          line(x - 76 * s, y, x + 76 * s, y, 0.16, LIGHT)]
    return b


def zu(x, y, s=1.0):
    """卒：人形一具，持戈。"""
    ht = 104 * s
    b = person(x, y, ht, 24 * s, INK)
    b += [line(x + 26 * s, y - 4 * s, x + 26 * s, y - ht * 0.98, 0.30, INK),
          p(f"M {x+26*s} {y-ht*0.98} L {x+40*s} {y-ht*1.04} L {x+40*s} {y-ht*0.90} L {x+26*s} {y-ht*0.86} Z", 0.30, INK),
          p(f"M {x-13*s} {y-ht*0.72} L {x-11*s} {y-ht*0.60} L {x+11*s} {y-ht*0.60} L {x+13*s} {y-ht*0.72} Z", 0.24, LIGHT)]
    return b


def qi(x, y, s=1.0):
    """军旗：长杆、方旗齿边、旗缨，旁立一卒。"""
    b = [line(x - 10 * s, y, x - 10 * s, y - 100 * s, 0.55, INK),
         p(f"M {x-10*s} {y-100*s} L {x+38*s} {y-95*s} L {x+38*s} {y-56*s} L {x-10*s} {y-61*s} Z", 0.62, INK),
         line(x + 2 * s, y - 86 * s, x + 28 * s, y - 82 * s, 0.20, LIGHT),
         line(x + 2 * s, y - 74 * s, x + 28 * s, y - 70 * s, 0.20, LIGHT),
         p(f"M {x+38*s} {y-95*s} L {x+50*s} {y-89*s} L {x+38*s} {y-83*s}", 0.34, INK),
         line(x - 58 * s, y, x + 60 * s, y, 0.16, LIGHT)]
    b += zu(x - 58 * s, y, s * 0.74)
    return b


def chuan(x, y, s=1.0):
    """渡船：舟身带舷、横梁、桅、一主帆一侧帆、舵桨、水纹。"""
    b = [p(f"M {x-78*s} {y-30*s} Q {x} {y+8*s} {x+78*s} {y-30*s} L {x+68*s} {y-52*s} L {x-68*s} {y-52*s} Z", 0.60, INK),
         line(x - 66 * s, y - 52 * s, x + 66 * s, y - 52 * s, 0.30, INK),
         line(x - 44 * s, y - 44 * s, x - 44 * s, y - 16 * s, 0.20, LIGHT),
         line(x - 14 * s, y - 44 * s, x - 14 * s, y - 10 * s, 0.20, LIGHT),
         line(x + 18 * s, y - 44 * s, x + 18 * s, y - 10 * s, 0.20, LIGHT),
         p(f"M {x+64*s} {y-46*s} L {x+86*s} {y-62*s} L {x+88*s} {y-50*s} L {x+66*s} {y-44*s} Z", 0.26, INK),
         line(x + 4 * s, y - 52 * s, x + 4 * s, y - 138 * s, 0.46, INK),
         p(f"M {x+7*s} {y-132*s} L {x+60*s} {y-104*s} L {x+60*s} {y-64*s} L {x+7*s} {y-70*s} Z", 0.46, INK),
         p(f"M {x+1*s} {y-132*s} L {x-48*s} {y-108*s} L {x-48*s} {y-74*s} L {x+1*s} {y-78*s} Z", 0.36, INK),
         line(x + 7 * s, y - 126 * s, x + 56 * s, y - 98 * s, 0.20, LIGHT),
         line(x + 7 * s, y - 114 * s, x + 56 * s, y - 86 * s, 0.20, LIGHT),
         line(x + 7 * s, y - 100 * s, x + 56 * s, y - 74 * s, 0.20, LIGHT),
         p(f"M {x-46*s} {y-132*s} L {x-4*s} {y-128*s} L {x-4*s} {y-96*s} L {x-46*s} {y-92*s} Z", 0.24, DARK),
         line(x + 4 * s, y - 138 * s, x + 18 * s, y - 146 * s, 0.20, INK),
         p(f"M {x-96*s} {y+2*s} Q {x-78*s} {y-8*s} {x-60*s} {y+2*s}", 0.22, LIGHT),
         p(f"M {x-86*s} {y+20*s} Q {x-68*s} {y+28*s} {x-50*s} {y+20*s}", 0.22, LIGHT),
         line(x - 100 * s, y + 40 * s, x + 100 * s, y + 40 * s, 0.13, LIGHT)]
    return b


def cang_tou(x, y, s=1.0):
    """苍头：人形一具，青布裹首，巾尾垂后。"""
    ht = 118 * s
    hy = y - ht + ht * 0.075
    hr = ht * 0.075
    b = person(x, y, ht, 24 * s, INK)
    b += [p(f"M {x-14*s} {hy+3*s} Q {x-11*s} {hy-14*s} {x} {hy-16*s} Q {x+11*s} {hy-14*s} {x+14*s} {hy+3*s}", 0.46, INK),
          line(x - 14 * s, hy + 3 * s, x + 14 * s, hy + 3 * s, 0.30, INK),
          p(f"M {x+13*s} {hy} Q {x+20*s} {hy+8*s} {x+17*s} {hy+20*s}", 0.28, INK),
          line(x - 52 * s, y, x + 54 * s, y, 0.13, LIGHT)]
    return b


def yang(x, y, s=1.0):
    """羊：侧身。椭圆羊毛身（背脊作扇贝线）、四细足、右颈出首、卷角、耳、短尾。"""
    cx, cy = x - 10 * s, y - 72 * s
    rx, ry = 40 * s, 25 * s
    b = [p(f"M {cx-rx} {cy} Q {cx-rx} {cy-ry} {cx} {cy-ry} Q {cx+rx} {cy-ry} {cx+rx} {cy} Q {cx+rx} {cy+ry} {cx} {cy+ry} Q {cx-rx} {cy+ry} {cx-rx} {cy} Z", 0.54, INK),
         p(f"M {cx+rx-4*s} {cy-12*s} L {cx+rx+8*s} {cy-30*s} L {cx+rx+20*s} {cy-34*s}", 0.44, INK),
         p(f"M {cx+rx+20*s} {cy-34*s} Q {cx+rx+22*s} {cy-48*s} {cx+rx+34*s} {cy-48*s} Q {cx+rx+46*s} {cy-46*s} {cx+rx+42*s} {cy-34*s} Q {cx+rx+38*s} {cy-24*s} {cx+rx+26*s} {cy-24*s} Z", 0.44, INK),
         p(f"M {cx+rx+40*s} {cy-32*s} L {cx+rx+52*s} {cy-28*s} L {cx+rx+50*s} {cy-38*s} L {cx+rx+42*s} {cy-42*s}", 0.24, INK),
         p(f"M {cx+rx+24*s} {cy-46*s} Q {cx+rx+18*s} {cy-60*s} {cx+rx+30*s} {cy-62*s} Q {cx+rx+42*s} {cy-60*s} {cx+rx+36*s} {cy-44*s}", 0.30, INK),
         p(f"M {cx+rx+30*s} {cy-60*s} Q {cx+rx+38*s} {cy-68*s} {cx+rx+46*s} {cy-58*s}", 0.22, INK),
         line(cx + rx + 36 * s, cy - 46 * s, cx + rx + 39 * s, cy - 46 * s, 0.18, INK),
         circ(cx + rx + 30 * s, cy - 50 * s, 1.6 * s, 0.30, INK),
         line(cx + rx + 44 * s, cy - 27 * s, cx + rx + 48 * s, cy - 34 * s, 0.20, INK)]
    for dx in (-30, -16, 8, 22):
        b.append(line(cx + dx * s, cy + ry - 2 * s, cx + dx * s, y, 0.28, INK))
    b.append(p(f"M {cx-rx} {cy-6*s} Q {cx-rx-12*s} {cy-12*s} {cx-rx-10*s} {cy-24*s}", 0.26, INK))
    for i in range(5):
        sx = cx - rx + 6 * s + i * 16 * s
        b.append(p(f"M {sx} {cy-ry+2*s} Q {sx+4*s} {cy-ry-8*s} {sx+8*s} {cy-ry+2*s}", 0.26, DARK))
    b.append(line(cx - rx - 24 * s, y, cx + rx + 60 * s, y, 0.13, LIGHT))
    return b


def yin_shou(x, y, s=1.0):
    """印绶：方印、鼻钮、印文格、绶带挽结垂于侧。"""
    b = [rect(x - 28 * s, y - 88 * s, 56 * s, 56 * s, 0.58, INK),
         rect(x - 21 * s, y - 81 * s, 42 * s, 42 * s, 0.30, INK),
         line(x - 21 * s, y - 60 * s, x + 21 * s, y - 60 * s, 0.20, INK),
         line(x, y - 81 * s, x, y - 39 * s, 0.20, INK),
         p(f"M {x-9*s} {y-88*s} L {x-9*s} {y-99*s} L {x+9*s} {y-99*s} L {x+9*s} {y-88*s} Z", 0.42, INK),
         p(f"M {x+2*s} {y-99*s} Q {x+30*s} {y-104*s} {x+34*s} {y-80*s} Q {x+38*s} {y-58*s} {x+26*s} {y-50*s}", 0.30, INK),
         circ(x + 32 * s, y - 72 * s, 6 * s, 0.26, INK),
         p(f"M {x+32*s} {y-64*s} L {x+26*s} {y-46*s}", 0.26, INK),
         p(f"M {x+32*s} {y-64*s} L {x+42*s} {y-44*s}", 0.26, INK),
         line(x - 58 * s, y, x + 62 * s, y, 0.13, LIGHT)]
    return b


def men(x, y, s=1.0):
    """辕门：双柱、横楣、悬旆、门内立戟，门外画地线。"""
    b = [line(x - 58 * s, y, x - 58 * s, y - 120 * s, 0.55, INK),
         line(x + 58 * s, y, x + 58 * s, y - 120 * s, 0.55, INK),
         line(x - 62 * s, y - 118 * s, x + 62 * s, y - 118 * s, 0.55, INK),
         line(x - 62 * s, y - 110 * s, x + 62 * s, y - 110 * s, 0.26, INK),
         line(x - 58 * s, y - 104 * s, x - 48 * s, y - 80 * s, 0.26, INK),
         line(x + 58 * s, y - 104 * s, x + 48 * s, y - 80 * s, 0.26, INK),
         p(f"M {x-10*s} {y-108*s} L {x-10*s} {y-66*s} L {x+20*s} {y-72*s} L {x+20*s} {y-102*s} Z", 0.34, INK),
         p(f"M {x+20*s} {y-102*s} L {x+30*s} {y-96*s} L {x+20*s} {y-88*s}", 0.26, INK),
         line(x + 34 * s, y, x + 34 * s, y - 96 * s, 0.30, INK),
         p(f"M {x+34*s} {y-96*s} L {x+48*s} {y-90*s} L {x+46*s} {y-76*s} L {x+34*s} {y-80*s} Z", 0.26, INK),
         line(x - 80 * s, y, x + 80 * s, y, 0.14, LIGHT),
         line(x - 92 * s, y - 6 * s, x - 80 * s, y, 0.14, LIGHT),
         line(x + 92 * s, y - 6 * s, x + 80 * s, y, 0.14, LIGHT)]
    return b


def yue(x, y, s=1.0):
    """钺：宽弧刃、长方内、穿孔、短柄、缚绳。"""
    b = [p(f"M {x-34*s} {y-72*s} L {x-34*s} {y-20*s} Q {x-34*s} {y-4*s} {x-18*s} {y-2*s} L {x+30*s} {y-4*s} Q {x+40*s} {y-24*s} {x+38*s} {y-44*s} Q {x+36*s} {y-66*s} {x+26*s} {y-72*s} Z", 0.58, INK),
         p(f"M {x-26*s} {y-64*s} L {x-26*s} {y-14*s} Q {x-24*s} {y-8*s} {x-14*s} {y-8*s} L {x+26*s} {y-10*s} Q {x+32*s} {y-30*s} {x+30*s} {y-52*s} L {x+20*s} {y-64*s} Z", 0.26, INK),
         circ(x - 2 * s, y - 40 * s, 3.5 * s, 0.22, INK),
         p(f"M {x-26*s} {y-8*s} L {x-14*s} {y+42*s} L {x+22*s} {y+42*s} L {x+30*s} {y-10*s}", 0.44, INK),
         line(x - 22 * s, y + 8 * s, x + 26 * s, y + 8 * s, 0.20, LIGHT),
         line(x - 20 * s, y + 20 * s, x + 24 * s, y + 20 * s, 0.20, LIGHT),
         line(x - 20 * s, y + 34 * s, x + 24 * s, y + 34 * s, 0.20, LIGHT),
         line(x - 52 * s, y + 46 * s, x + 52 * s, y + 46 * s, 0.13, LIGHT)]
    return b


FIGS = {
    "sh007-01a-xiang-ji": ("学书学剑·扛鼎·剑器", "项籍少时　学书不成、学剑不成、力能扛鼎",
        [(lambda a, b: jian_ce(a, b, 0.95), "学书"), (jian_qi, "学剑"), (lambda a, b: ding(a, b, 0.96), "扛鼎")],
        "籍曰：「书足以记名姓而已。剑一人敌，不足学，学万人敌。」",
        "籍长八尺馀，力能扛鼎，才气过人", "七"),

    "sh007-02a-hui-ji": ("郡守印绶·剑·八千子弟旗", "会稽起兵　斩守、佩印绶、举吴中兵",
        [(yin_shou, "郡守印绶"), (jian_qi, "斩守之剑"), (qi, "八千子弟")],
        "籍遂拔剑斩守头。项梁持守头，佩其印绶",
        "使人收下县，得精兵八千人", "七"),

    "sh007-03a-chen-ying": ("苍头·渡船·陈婴之众", "陈婴与渡淮　异军苍头、八千渡江西",
        [(cang_tou, "苍头"), (chuan, "渡江之船"), (lambda a, b: qi(a, b, 0.86), "二万人")],
        "少年欲立婴便为王，异军苍头特起",
        "项梁乃以八千人渡江而西", "七"),

    "sh007-04a-xue-hui": ("辕门·钺·会薛之简", "薛之会　诛鸡石、会诸别将",
        [(men, "辕门"), (yue, "诛鸡石之钺"), (lambda a, b: shu_jian(a, b, 0.92), "会薛之简")],
        "项梁乃引兵入薛，诛鸡石",
        "项梁闻陈王定死，召诸别将会薛计事", "七"),

    "sh007-05a-fan-zeng": ("羊·王玺·楚旗", "范增与立怀王　牧羊民间、立以为王",
        [(yang, "牧羊"), (lambda a, b: yin_shou(a, b, 0.9), "怀王之玺"), (lambda a, b: qi(a, b, 0.92), "楚旗")],
        "乃求楚怀王孙心民间，为人牧羊，立以为楚怀王",
        "楚虽三户，亡秦必楚", "七"),
}


BFIGS = {
    "sh007-01b-xiang-ji": ("少年项羽", "一学·一怒·一志",
        [("学书", "学书不成，去；学剑，又不成。", "所学太小"),
         ("万人敌", "剑一人敌，不足学，学万人敌。", "略知其意"),
         ("可代", "彼可取而代也——梁掩其口曰族矣。", "已见其量")],
        "不肯竟学：此其所以兴，亦其所以败", "七"),

    "sh007-02b-hui-ji": ("会稽起兵", "先制·眴目·慴伏",
        [("先制", "守通曰：先即制人，后则为人所制。", "反被人先"),
         ("眴目", "梁眴籍曰可行矣，籍遂拔剑斩守。", "不必多言"),
         ("慴伏", "击杀数十百人，一府莫敢起。", "众乃皆伏")],
        "起事之始，只在「可行矣」三字之间", "七"),

    "sh007-03b-chen-ying": ("陈婴之母", "暴名·所属·名族",
        [("暴名", "强立为长，众二万；母曰暴得大名不祥。", "不祥"),
         ("所属", "事成犹得封侯，事败易以亡。", "易以亡"),
         ("名族", "项氏世世将家，我倚名族，亡秦必矣。", "以兵属梁")],
        "知止者不王，故其后得侯", "七"),

    "sh007-04b-xue-hui": ("薛之会", "首事·倍约·会薛",
        [("首事", "陈王先首事，未闻所在。", "名分所系"),
         ("倍约", "秦嘉倍陈王而立景驹，逆无道。", "进兵击之"),
         ("会薛", "入薛诛鸡石，召诸别将会薛计事。", "沛公亦至")],
        "名分既正，兵乃可用", "七"),

    "sh007-05b-fan-zeng": ("范增与怀王", "三户·立后·从望",
        [("三户", "楚虽三户，亡秦必楚。", "一言定局"),
         ("立后", "求怀王孙心于民间，牧羊而立之。", "从民所望"),
         ("从望", "王号一立，江东之众乃有名可归。", "武信君")],
        "亡国之裔，牧羊之孙，一朝而为天下望", "七"),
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
