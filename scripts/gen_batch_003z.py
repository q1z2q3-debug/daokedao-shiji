# -*- coding: utf-8 -*-
"""殷本纪 章五至章九 十图。760×540，纸墨五色白描。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD)
from gen_batch_003x import jian_ce
from gen_batch_001x import ding, yue

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def bu_gu(x, y, s=1.0):
    """卜骨：牛肩胛骨版，钻孔、灼痕、兆枝。"""
    b = [p(f"M {x-32*s} {y} L {x-40*s} {y-64*s} L {x-26*s} {y-106*s} L {x+14*s} {y-112*s} L {x+38*s} {y-72*s} L {x+34*s} {y} Z", 0.34, DARK),
         p(f"M {x-26*s} {y-30*s} Q {x} {y-38*s} {x+28*s} {y-30*s}", 0.10, LIGHT),
         p(f"M {x-24*s} {y-88*s} Q {x} {y-96*s} {x+24*s} {y-88*s}", 0.10, LIGHT)]
    # 钻孔
    for dx, dy in ((-14, -56), (4, -56), (-14, -76), (4, -76)):
        b += [circ(x + dx * s, y + dy * s, 5 * s, 0.12, DARK)]
    # 灼痕（实心小点）
    for dx, dy in ((-5, -56), (-5, -76), (13, -66)):
        b += [circ(x + dx * s, y + dy * s, 2.2 * s, 0.30, DARK)]
    # 兆枝
    for dx, dy, ang in ((-22, -50, 0), (-22, -70, 0), (12, -84, 0), (20, -46, 0)):
        b += [p(f"M {x+dx*s} {y+dy*s} L {x+(dx+2)*s} {y+(dy-10)*s}", 0.10, LIGHT),
              p(f"M {x+(dx+2)*s} {y+(dy-10)*s} L {x+(dx+9)*s} {y+(dy-14)*s}", 0.08, LIGHT)]
    return b


def gui_jia(x, y, s=1.0):
    """龟腹甲：版廓、中缝、甲纹、兆。"""
    b = [p(f"M {x-46*s} {y} Q {x-56*s} {y-62*s} {x-30*s} {y-118*s} Q {x} {y-136*s} {x+30*s} {y-118*s} Q {x+56*s} {y-62*s} {x+46*s} {y} Z", 0.34, DARK),
         line(x, y - 132 * s, x, y - 4 * s, 0.14, DARK)]
    for dx in (-34, -14, 14, 34):
        b += [p(f"M {x+dx*s} {y-6*s} Q {x+(dx*0.86)*s} {y-62*s} {x+(dx*0.6)*s} {y-114*s}", 0.09, LIGHT)]
    b += [circ(x - 22 * s, y - 54 * s, 4 * s, 0.12, DARK),
          circ(x + 16 * s, y - 76 * s, 4 * s, 0.12, DARK),
          p(f"M {x-22*s} {y-54*s} L {x-14*s} {y-64*s} L {x-6*s} {y-68*s}", 0.08, LIGHT),
          p(f"M {x+16*s} {y-76*s} L {x+24*s} {y-86*s} L {x+32*s} {y-90*s}", 0.08, LIGHT)]
    return b


def zhi_gu(x, y, s=1.0):
    """雉雊鼎耳：方鼎三口沿、双立耳、直腹、三足，一雉立耳上。"""
    top, bot = y - 128 * s, y - 74 * s
    b = [line(x - 48 * s, top, x + 48 * s, top, 0.20, DARK),
         line(x - 44 * s, top + 6 * s, x + 44 * s, top + 6 * s, 0.10, DARK),
         p(f"M {x-44*s} {top+6*s} L {x-40*s} {bot} L {x+40*s} {bot} L {x+44*s} {top+6*s}", 0.18, DARK),
         # 双耳
         p(f"M {x-34*s} {top} L {x-34*s} {top-22*s} L {x-22*s} {top-22*s} L {x-22*s} {top}", 0.12, DARK),
         p(f"M {x+22*s} {top} L {x+22*s} {top-22*s} L {x+34*s} {top-22*s} L {x+34*s} {top}", 0.12, DARK),
         # 腹纹
         line(x - 40 * s, top + 24 * s, x + 40 * s, top + 24 * s, 0.05, LIGHT),
         p(f"M {x-36*s} {top+32*s} L {x-16*s} {top+44*s} L {x} {top+32*s} L {x+16*s} {top+44*s} L {x+36*s} {top+32*s}", 0.04, LIGHT),
         # 三足
         p(f"M {x-32*s} {bot} L {x-36*s} {y} L {x-28*s} {y} L {x-24*s} {bot}", 0.14, DARK),
         p(f"M {x+32*s} {bot} L {x+28*s} {y} L {x+36*s} {y} L {x+24*s} {bot}", 0.14, DARK),
         p(f"M {x-4*s} {bot} L {x-8*s} {y} L {x+8*s} {y} L {x+4*s} {bot}", 0.10, LIGHT)]
    from figlib import bird as _bird
    b += list(_bird(x + 28 * s, y - 156 * s, 0.50 * s))
    b += [line(x + 28 * s, y - 150 * s, x + 30 * s, y - 128 * s, 0.06, LIGHT)]
    return b


def ban_zhu(x, y, s=1.0):
    """版筑：夹版、撑木、杵、土。"""
    # 夹版两面
    for dx in (-40, 40):
        b = []
    b = [p(f"M {x-40*s} {y-10*s} L {x-40*s} {y-116*s} L {x-14*s} {y-116*s} L {x-14*s} {y-10*s}", 0.24, DARK),
         p(f"M {x+14*s} {y-10*s} L {x+14*s} {y-116*s} L {x+40*s} {y-116*s} L {x+40*s} {y-10*s}", 0.24, DARK)]
    # 撑木
    for dy in (-96, -64, -34):
        b += [line(x - 44 * s, y + dy * s, x + 44 * s, y + dy * s, 0.12, LIGHT)]
    # 版内夯土层层
    for i in range(4):
        yy = y - 18 * s - i * 22 * s
        b += [p(f"M {x-14*s} {yy} Q {x} {yy-5*s} {x+14*s} {yy}", 0.08, LIGHT)]
    # 杵：柄 + 头
    b += [line(x + 56 * s, y - 96 * s, x + 56 * s, y - 20 * s, 0.16, DARK),
          p(f"M {x+44*s} {y-20*s} L {x+68*s} {y-20*s} L {x+64*s} {y-2*s} L {x+48*s} {y-2*s} Z", 0.20, DARK)]
    return b


def ou_ren(x, y, s=1.0):
    """偶人：方首、直身、双臂双腿、关节圆点、木座。"""
    b = [rect(x - 11 * s, y - 134 * s, 22 * s, 24 * s, 0.26, DARK),
         line(x, y - 110 * s, x, y - 100 * s, 0.12, DARK),
         p(f"M {x-13*s} {y-100*s} L {x-16*s} {y-56*s} L {x+16*s} {y-56*s} L {x+13*s} {y-100*s} Z", 0.24, DARK),
         # 双臂（斜下）
         line(x - 13 * s, y - 96 * s, x - 34 * s, y - 62 * s, 0.14, DARK),
         line(x + 13 * s, y - 96 * s, x + 34 * s, y - 62 * s, 0.14, DARK),
         # 双腿
         line(x - 9 * s, y - 56 * s, x - 9 * s, y - 8 * s, 0.16, DARK),
         line(x + 9 * s, y - 56 * s, x + 9 * s, y - 8 * s, 0.16, DARK),
         # 关节
         circ(x, y - 98 * s, 2.6 * s, 0.12, LIGHT),
         circ(x - 34 * s, y - 62 * s, 2.4 * s, 0.10, LIGHT),
         circ(x + 34 * s, y - 62 * s, 2.4 * s, 0.10, LIGHT),
         circ(x, y - 56 * s, 2.6 * s, 0.12, LIGHT),
         # 木座
         line(x - 22 * s, y - 6 * s, x + 22 * s, y - 6 * s, 0.22, DARK),
         line(x - 22 * s, y - 6 * s, x - 22 * s, y, 0.12, LIGHT),
         line(x + 22 * s, y - 6 * s, x + 22 * s, y, 0.12, LIGHT)]
    return b


def ge_nang(x, y, s=1.0):
    """革囊盛血：悬绳、束口、圆囊、束绳、下滴之血。"""
    b = [line(x, y - 158 * s, x, y - 132 * s, 0.12, DARK),
         rect(x - 9 * s, y - 132 * s, 18 * s, 18 * s, 0.18, DARK),
         # 囊身
         p(f"M {x-17*s} {y-114*s} C {x-44*s} {y-96*s} {x-44*s} {y-40*s} {x-26*s} {y-16*s} "
           f"C {x-12*s} {y-2*s} {x+12*s} {y-2*s} {x+26*s} {y-16*s} "
           f"C {x+44*s} {y-40*s} {x+44*s} {y-96*s} {x+17*s} {y-114*s}", 0.32, DARK),
         # 束绳
         line(x - 20 * s, y - 108 * s, x + 20 * s, y - 108 * s, 0.14, DARK),
         line(x - 18 * s, y - 116 * s, x + 18 * s, y - 100 * s, 0.08, LIGHT),
         line(x + 18 * s, y - 116 * s, x - 18 * s, y - 100 * s, 0.08, LIGHT),
         # 囊面折纹
         p(f"M {x-34*s} {y-60*s} Q {x} {y-44*s} {x+34*s} {y-60*s}", 0.08, LIGHT),
         # 下滴之血
         line(x - 4 * s, y - 2 * s, x - 4 * s, y + 12 * s, 0.08, RED),
         circ(x - 4 * s, y + 16 * s, 3.4 * s, 0.16, RED),
         line(x + 18 * s, y - 6 * s, x + 18 * s, y + 4 * s, 0.06, RED),
         circ(x + 18 * s, y + 8 * s, 2.6 * s, 0.14, RED)]
    return b


def gong_shi(x, y, s=1.0):
    """弓矢：横张之弓（弰在两端，弦直），一矢仰指。"""
    b = [p(f"M {x-54*s} {y-58*s} C {x-44*s} {y-30*s} {x-20*s} {y-18*s} {x} {y-18*s} "
           f"C {x+20*s} {y-18*s} {x+44*s} {y-30*s} {x+54*s} {y-58*s}", 0.26, DARK),
         line(x - 54 * s, y - 58 * s, x + 54 * s, y - 58 * s, 0.14, DARK),
         # 弰
         p(f"M {x-54*s} {y-58*s} L {x-50*s} {y-68*s}", 0.12, DARK),
         p(f"M {x+54*s} {y-58*s} L {x+50*s} {y-68*s}", 0.12, DARK),
         # 矢：自弦中上指
         line(x, y - 58 * s, x, y - 128 * s, 0.18, DARK),
         p(f"M {x-7*s} {y-128*s} L {x} {y-146*s} L {x+7*s} {y-128*s} Z", 0.14, DARK),
         # 羽
         line(x, y - 62 * s, x - 9 * s, y - 50 * s, 0.08, LIGHT),
         line(x, y - 74 * s, x - 9 * s, y - 62 * s, 0.08, LIGHT),
         line(x, y - 62 * s, x + 9 * s, y - 50 * s, 0.08, LIGHT),
         line(x, y - 74 * s, x + 9 * s, y - 62 * s, 0.08, LIGHT)]
    return b


def lu_tai(x, y, s=1.0):
    """鹿台：三级高台，上建台榭。"""
    b = []
    for i, hw in enumerate((74, 58, 42)):
        yt = y - i * 18 * s
        b += [line(x - hw * s, yt, x + hw * s, yt, 0.22, DARK)]
    b += [p(f"M {x-42*s} {y-36*s} L {x-42*s} {y-70*s} L {x+42*s} {y-70*s} L {x+42*s} {y-36*s}", 0.10, LIGHT)]
    # 台榭屋顶
    b += [p(f"M {x-52*s} {y-96*s} Q {x} {y-134*s} {x+52*s} {y-96*s}", 0.26, DARK),
          line(x - 52 * s, y - 96 * s, x + 52 * s, y - 96 * s, 0.16, DARK)]
    # 柱与窗
    for dx in (-34, -12, 12, 34):
        b += [line(x + dx * s, y - 96 * s, x + dx * s, y - 70 * s, 0.10, LIGHT)]
    b += [rect(x - 20 * s, y - 84 * s, 40 * s, 14 * s, 0.08, LIGHT),
          line(x - 72 * s, y - 8 * s, x + 72 * s, y - 8 * s, 0.14, LIGHT)]
    return b


def ju_qiao(x, y, s=1.0):
    """钜桥之仓：圆廪三座，锥顶，粟堆。"""
    b = []
    for cx_, sc in ((x - 44, 0.78), (x + 8, 0.95), (x + 58, 0.72)):
        h = 88 * sc
        w = 40 * sc
        b += [line(cx_ - w, y, cx_ - w, y - h, 0.20, DARK),
              line(cx_ + w, y, cx_ + w, y - h, 0.20, DARK),
              p(f"M {cx_-w} {y-h} L {cx_} {y-h-34*sc} L {cx_+w} {y-h}", 0.24, DARK),
              line(cx_ - w, y - h * 0.55, cx_ + w, y - h * 0.55, 0.08, LIGHT)]
    # 粟堆
    b += [p(f"M {x-24*s} {y} Q {x-4*s} {y-22*s} {x+22*s} {y}", 0.10, LIGHT),
          p(f"M {x+34*s} {y} Q {x+50*s} {y-16*s} {x+70*s} {y}", 0.10, LIGHT)]
    return b


def tong_zhu(x, y, s=1.0):
    """炮格之柱：铜柱立于炭上，柱表流膏。"""
    b = [rect(x - 44 * s, y - 16 * s, 88 * s, 18 * s, 0.20, DARK),
         line(x - 44 * s, y - 16 * s, x + 44 * s, y - 16 * s, 0.10, LIGHT),
         p(f"M {x-10*s} {y-16*s} L {x-10*s} {y-118*s} L {x+10*s} {y-118*s} L {x+10*s} {y-16*s}", 0.30, DARK),
         p(f"M {x-10*s} {y-118*s} Q {x} {y-130*s} {x+10*s} {y-118*s}", 0.18, DARK)]
    # 流膏
    for dy in (-104, -88, -72):
        b += [p(f"M {x-10*s} {y+dy*s} Q {x-16*s} {y+(dy-6)*s} {x-12*s} {y+(dy-16)*s}", 0.08, LIGHT)]
    # 炭与焰
    for dx in (-34, -18, 0, 18, 34):
        b += [p(f"M {x+dx*s} {y-20*s} Q {x+(dx+4)*s} {y-34*s} {x+dx*s} {y-46*s} Q {x+(dx-4)*s} {y-34*s} {x+dx*s} {y-20*s}", 0.10, RED)]
    return b


def qing(x, y, s=1.0):
    """编磬：木架悬磬，磬作倨句之形（右下收），上有穿孔。"""
    b = [line(x - 54 * s, y, x - 54 * s, y - 116 * s, 0.18, DARK),
         line(x + 54 * s, y, x + 54 * s, y - 116 * s, 0.18, DARK),
         line(x - 62 * s, y - 116 * s, x + 62 * s, y - 116 * s, 0.20, DARK),
         line(x, y - 116 * s, x - 6 * s, y - 104 * s, 0.10, DARK),
         p(f"M {x-44*s} {y-104*s} L {x+18*s} {y-104*s} L {x+34*s} {y-92*s} L {x-30*s} {y-84*s} L {x-44*s} {y-92*s} Z", 0.30, DARK),
         circ(x - 26 * s, y - 96 * s, 3.4 * s, 0.14, DARK),
         line(x - 30 * s, y - 90 * s, x + 16 * s, y - 90 * s, 0.06, LIGHT)]
    return b


def juan_shu(x, y, s=1.0):
    """卷简：一卷竹简横置，卷边作涡线。"""
    b = [p(f"M {x-56*s} {y-58*s} L {x+40*s} {y-58*s} Q {x+58*s} {y-58*s} {x+58*s} {y-38*s} Q {x+58*s} {y-18*s} {x+40*s} {y-18*s} L {x-56*s} {y-18*s} Z", 0.30, DARK),
         circ(x + 46 * s, y - 38 * s, 12 * s, 0.14, DARK),
         p(f"M {x+46*s} {y-30*s} Q {x+54*s} {y-38*s} {x+46*s} {y-46*s}", 0.08, LIGHT)]
    for i in range(6):
        b += [line(x - 46 * s + i * 14 * s, y - 56 * s, x - 46 * s + i * 14 * s, y - 20 * s, 0.06, LIGHT)]
    b += [line(x - 56 * s, y - 50 * s, x + 34 * s, y - 50 * s, 0.08, LIGHT),
          line(x - 56 * s, y - 28 * s, x + 34 * s, y - 28 * s, 0.08, LIGHT)]
    return b


def yue2(x, y, s=1.0):
    """玉钺：宽弧刃在上，阑与内在下，柄下承缨。"""
    b = [p(f"M {x-36*s} {y-118*s} C {x-36*s} {y-104*s} {x-20*s} {y-96*s} {x} {y-96*s} "
           f"C {x+20*s} {y-96*s} {x+36*s} {y-104*s} {x+36*s} {y-118*s}", 0.26, DARK),
         line(x - 36 * s, y - 96 * s, x + 36 * s, y - 96 * s, 0.18, DARK),
         p(f"M {x-24*s} {y-96*s} L {x-22*s} {y-76*s} L {x+22*s} {y-76*s} L {x+24*s} {y-96*s}", 0.16, DARK),
         line(x - 22 * s, y - 82 * s, x + 22 * s, y - 82 * s, 0.08, LIGHT),
         circ(x, y - 108 * s, 5 * s, 0.14, DARK),
         # 柄
         p(f"M {x-6*s} {y-76*s} L {x-6*s} {y-6*s} L {x+6*s} {y-6*s} L {x+6*s} {y-76*s}", 0.18, DARK),
         line(x - 12 * s, y - 6 * s, x + 12 * s, y - 6 * s, 0.12, DARK),
         # 缨
         p(f"M {x-8*s} {y-72*s} Q {x-22*s} {y-64*s} {x-20*s} {y-48*s}", 0.06, LIGHT),
         p(f"M {x+8*s} {y-72*s} Q {x+22*s} {y-64*s} {x+20*s} {y-48*s}", 0.06, LIGHT)]
    return b


FIGS = {
    "sh003-05a-qian-du-san-qi": ("迁都与卜筮", "盘庚　迁前有卜，迁后有诰",
        [(bu_gu, "卜骨"), (gui_jia, "龟腹甲"), (jian_ce, "盘庚三篇")],
        "乃五迁，无定处；殷民咨胥皆怨", "卜稽曰：其如台", "三"),

    "sh003-06a-ding-er-zhi": ("鼎耳与版筑", "武丁　异在鼎耳，贤在版筑",
        [(zhi_gu, "雉雊鼎耳"), (ban_zhu, "版筑之具"), (yue2, "玉钺授相")],
        "有飞雉登鼎耳而呴，武丁惧", "得说于傅险中，举以为相", "三"),

    "sh003-07a-ou-ren-she-tian": ("偶人与射天", "武乙　与偶博，仰射天",
        [(ou_ren, "偶人天神"), (ge_nang, "革囊盛血"), (gong_shi, "弓矢射天")],
        "为偶人，谓之天神；为革囊，盛血，卬而射之", "命曰射天", "三"),

    "sh003-08a-lu-tai-ju-qiao": ("鹿台钜桥与炮格", "纣　财聚于台，粟盈于仓，刑烈于柱",
        [(lu_tai, "鹿台"), (ju_qiao, "钜桥"), (tong_zhu, "炮格之柱")],
        "厚赋税以实鹿台之钱，而盈钜桥之粟", "有炮格之法", "三"),

    "sh003-09a-song-shu-shi": ("颂书诗三源", "太史公曰　以颂次契，采于书诗",
        [(qing, "商颂之磬"), (jian_ce, "尚书之简"), (juan_shu, "诗之卷")],
        "余以颂次契之事，自成汤以来，采于书诗", "殷路车为善，而色尚白", "三"),
}


BFIGS = {
    "sh003-05b-qian-yuan-ning": ("盘庚", "迁·怨·宁",
        [("迁", "五迁无定处，涉河南而治亳：迁是决断，不是逃难。", "五迁"),
         ("怨", "殷民咨胥皆怨：改革的第一反应，总是怨。", "皆怨"),
         ("宁", "行汤之政，然后百姓由宁：法复则民安。", "由宁")],
        "迁都之成，不在换地，在行汤之政", "三"),

    "sh003-06b-mo-meng-zhi": ("武丁", "默·梦·治",
        [("默", "三年不言，政归冢宰，以观国风：先看三年。", "不言"),
         ("梦", "梦得圣人而遍视皆非，营求于野乃得：梦为线索，不为结论。", "营求"),
         ("治", "举以为相，殷国大治；雉雊复至，仍以修政应之。", "大治")],
        "不问兆，问政——殷人政治的定力", "三"),

    "sh003-07b-bo-she-zhen": ("武乙", "博·射·震",
        [("博", "与偶人博，天神不胜则僇辱之：先辱其所畏。", "为博"),
         ("射", "革囊盛血，仰而射之，命曰射天：无人可射，乃射天。", "射天"),
         ("震", "猎于河渭，暴雷震死：史家不断语，只排次序。", "震死")],
        "权力的边界，往往在被它冒犯的那一处显形", "三"),

    "sh003-08b-cai-ju-wang": ("纣", "才·拒·亡",
        [("才", "资辨捷疾，材力过人：亡国之君不必是庸人。", "距谏"),
         ("拒", "知足以距谏，言足以饰非：才成了拒谏之器。", "饰非"),
         ("亡", "牧野兵败，鹿台赴火；殷亡而其姓不亡。", "赴火")],
        "才高不为德证；能把话说圆的人，最听不进话", "三"),

    "sh003-09b-zi-xing-fen": ("太史公曰", "子姓·分封·尚白",
        [("姓", "契为子姓，其后分封，以国为姓：政权终，族姓延。", "子姓"),
         ("封", "七氏并列：殷、来、宋、空桐、稚、北殷、目夷。", "七氏"),
         ("白", "孔子曰殷路车为善，而色尚白：以物结史。", "尚白")],
        "五百年兴亡，收在一辆车与一种颜色上", "三"),
}


HDR = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="760" height="540" viewBox="0 0 760 540">\n'
FTR = '\n</svg>\n'


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, (title, sub, items, foot, quote, zh) in FIGS.items():
        s = HDR + mfig(title, sub, items, foot, quote, zh) + FTR
        open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8").write(s)
        print("write", name)
    for name, (title, sub, rows, concl, zh) in BFIGS.items():
        s = HDR + bfig(title, sub, rows, concl, zh) + FTR
        open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8").write(s)
        print("write", name)


if __name__ == "__main__":
    main()
