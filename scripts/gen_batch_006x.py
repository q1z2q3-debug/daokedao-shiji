# -*- coding: utf-8 -*-
"""秦始皇本纪 章一至章六 十二图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, person, DARK, LIGHT, RED, GOLD, mountain)
from gen_batch_001x import ding, che
from gen_batch_003x import jian_ce
from gen_batch_004y import city3, juan_shu2
from gen_batch_005x import jue
from gen_batch_005z4 import he_shui
from gen_batch_005z5 import ling_shu, zhan_dao
from gen_batch_005z6 import guan, yin_

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def fu_che(x, y, s=1.0):
    """辎车（徙蜀之车）：车厢、卷篷、双轮、车辕。"""
    b = [# 车厢
         rect(x - 40 * s, y - 72 * s, 70 * s, 52 * s, 0.13, DARK),
         # 卷篷：自车厢两侧起拱
         p(f"M {x-40*s} {y-72*s} Q {x-36*s} {y-98*s} {x-4*s} {y-100*s} Q {x+28*s} {y-98*s} {x+30*s} {y-72*s}", 0.10, DARK),
         # 篷索
         line(x - 34 * s, y - 76 * s, x - 30 * s, y - 94 * s, 0.05, LIGHT),
         line(x + 4 * s, y - 76 * s, x + 4 * s, y - 99 * s, 0.05, LIGHT),
         line(x + 24 * s, y - 76 * s, x + 27 * s, y - 95 * s, 0.05, LIGHT),
         # 车厢横带
         line(x - 40 * s, y - 44 * s, x + 30 * s, y - 44 * s, 0.06, LIGHT),
         # 双轮
         circ(x - 26 * s, y - 8 * s, 15 * s, 0.12, DARK),
         circ(x - 26 * s, y - 8 * s, 3.5 * s, 0.05, LIGHT),
         line(x - 41 * s, y - 8 * s, x - 11 * s, y - 8 * s, 0.04, LIGHT),
         line(x - 26 * s, y - 23 * s, x - 26 * s, y + 7 * s, 0.04, LIGHT),
         circ(x + 18 * s, y - 8 * s, 15 * s, 0.12, DARK),
         circ(x + 18 * s, y - 8 * s, 3.5 * s, 0.05, LIGHT),
         line(x + 3 * s, y - 8 * s, x + 33 * s, y - 8 * s, 0.04, LIGHT),
         line(x + 18 * s, y - 23 * s, x + 18 * s, y + 7 * s, 0.04, LIGHT),
         # 车辕
         p(f"M {x+30*s} {y-46*s} L {x+62*s} {y-26*s} L {x+62*s} {y-16*s}", 0.09, DARK),
         # 地面
         line(x - 60 * s, y + 12 * s, x + 70 * s, y + 12 * s, 0.04, LIGHT)]
    return b


def dai_shan(x, y, s=1.0):
    """代：双峰山脊，山脚一障城，城上立旗。"""
    b = [p(f"M {x-72*s} {y} L {x-52*s} {y-38*s} L {x-34*s} {y-12*s} L {x-14*s} {y-66*s} L {x+6*s} {y-24*s} "
           f"L {x+30*s} {y-58*s} L {x+52*s} {y-16*s} L {x+72*s} {y} Z", 0.12, DARK),
         line(x - 52 * s, y - 38 * s, x - 34 * s, y - 12 * s, 0.05, LIGHT),
         line(x - 14 * s, y - 66 * s, x + 6 * s, y - 24 * s, 0.05, LIGHT),
         line(x + 30 * s, y - 58 * s, x + 52 * s, y - 16 * s, 0.05, LIGHT),
         # 障城
         rect(x + 16 * s, y - 26 * s, 38 * s, 26 * s, 0.11, DARK),
         p(f"M {x+17*s} {y-22*s} L {x+22*s} {y-30*s} L {x+48*s} {y-30*s} L {x+53*s} {y-22*s} Z", 0.08, DARK),
         line(x + 35 * s, y - 26 * s, x + 35 * s, y - 54 * s, 0.10, DARK),
         p(f"M {x+35*s} {y-54*s} L {x+54*s} {y-44*s} L {x+35*s} {y-34*s} Z", 0.10, GOLD),
         line(x - 72 * s, y, x + 74 * s, y, 0.04, LIGHT)]
    return b


def ell(cx, cy, rx, ry, w, col):
    """椭圆轮廓（金饼截面）。"""
    k = 0.552
    return p(f"M {cx-rx} {cy} C {cx-rx} {cy-ry*k} {cx-rx*0.4} {cy-ry} {cx} {cy-ry} "
             f"C {cx+rx*0.4} {cy-ry} {cx+rx} {cy-ry*k} {cx+rx} {cy} "
             f"C {cx+rx} {cy+ry*k} {cx+rx*0.4} {cy+ry} {cx} {cy+ry} "
             f"C {cx-rx*0.4} {cy+ry} {cx-rx} {cy+ry*k} {cx-rx} {cy} Z", w, col)


def huang(x, y, s=1.0):
    """蝗虫：三虫，头、胸、腹三节，长翅覆背，后足屈折，蔽天之状。"""
    b = [line(x - 70 * s, y, x + 70 * s, y, 0.04, LIGHT)]
    spots = ((-42, -24, 1.25), (-6, -62, 1.40), (34, -28, 1.30), (-30, -84, 0.85), (46, -88, 0.80))
    for dx, dy, k in spots:
        cx, cy = x + dx * s, y + dy * s
        # 头
        b.append(circ(cx - 26 * k * s, cy - 2 * k * s, 4.6 * k * s, 0.10, DARK))
        # 胸
        b.append(p(f"M {cx-22*k*s} {cy-6*k*s} Q {cx-12*k*s} {cy-12*k*s} {cx-4*k*s} {cy-6*k*s} "
                   f"Q {cx-12*k*s} {cy+4*k*s} {cx-22*k*s} {cy+2*k*s} Z", 0.10, DARK))
        # 腹：三节
        b.append(p(f"M {cx-6*k*s} {cy-6*k*s} Q {cx+8*k*s} {cy-10*k*s} {cx+20*k*s} {cy-4*k*s}", 0.10, DARK))
        b.append(p(f"M {cx-4*k*s} {cy-2*k*s} Q {cx+8*k*s} {cy-2*k*s} {cx+21*k*s} {cy-1*k*s}", 0.08, DARK))
        b.append(line(cx + 2 * k * s, cy - 6 * k * s, cx + 2 * k * s, cy - 3 * k * s, 0.05, LIGHT))
        b.append(line(cx + 10 * k * s, cy - 7 * k * s, cx + 10 * k * s, cy - 3 * k * s, 0.05, LIGHT))
        # 长翅覆背
        b.append(p(f"M {cx-10*k*s} {cy-8*k*s} Q {cx+4*k*s} {cy-24*k*s} {cx+30*k*s} {cy-6*k*s} "
                   f"Q {cx+10*k*s} {cy-5*k*s} {cx-10*k*s} {cy-8*k*s} Z", 0.09, DARK))
        b.append(line(cx - 4 * k * s, cy - 12 * k * s, cx + 24 * k * s, cy - 8 * k * s, 0.05, LIGHT))
        # 后足两折
        b.append(p(f"M {cx-2*k*s} {cy+2*k*s} L {cx+10*k*s} {cy+18*k*s} L {cx+30*k*s} {cy+10*k*s}", 0.09, DARK))
        b.append(line(cx + 10 * k * s, cy + 18 * k * s, cx + 14 * k * s, cy + 26 * k * s, 0.06, LIGHT))
        # 前足
        b.append(p(f"M {cx-24*k*s} {cy+2*k*s} L {cx-30*k*s} {cy+12*k*s} L {cx-34*k*s} {cy+16*k*s}", 0.06, LIGHT))
        # 触角
        b.append(line(cx - 30 * k * s, cy - 4 * k * s, cx - 42 * k * s, cy - 14 * k * s, 0.06, DARK))
    for pts in ((-62, -88), (-18, -102), (26, -94), (60, -74)):
        b.append(circ(x + pts[0] * s, y + pts[1] * s, 1.4 * s, 0.08, LIGHT))
    return b


def jun_bei(x, y, s=1.0):
    """东郡界石：圭首石碑，下承趺座，碑面三横为界，中分。"""
    b = [p(f"M {x-26*s} {y-96*s} Q {x} {y-114*s} {x+26*s} {y-96*s} L {x+26*s} {y-4*s} L {x-26*s} {y-4*s} Z", 0.12, DARK),
         rect(x - 34 * s, y - 4 * s, 68 * s, 10 * s, 0.12, DARK),
         line(x - 18 * s, y - 78 * s, x + 18 * s, y - 78 * s, 0.06, LIGHT),
         line(x - 18 * s, y - 56 * s, x + 18 * s, y - 56 * s, 0.06, LIGHT),
         line(x - 18 * s, y - 34 * s, x + 18 * s, y - 34 * s, 0.06, LIGHT),
         line(x, y - 84 * s, x, y - 28 * s, 0.05, LIGHT),
         line(x - 26 * s, y - 4 * s, x - 34 * s, y + 6 * s, 0.05, LIGHT),
         line(x + 26 * s, y - 4 * s, x + 34 * s, y + 6 * s, 0.05, LIGHT),
         line(x - 70 * s, y + 6 * s, x + 70 * s, y + 6 * s, 0.04, LIGHT)]
    return b


def jing_xing(x, y, s=1.0):
    """井陉：两崖夹一隘，关楼当口，隘中盘道五折。"""
    b = [p(f"M {x-72*s} {y} L {x-66*s} {y-38*s} L {x-48*s} {y-88*s} L {x-30*s} {y-64*s} L {x-22*s} {y} Z", 0.13, DARK),
         line(x - 60 * s, y - 24 * s, x - 40 * s, y - 62 * s, 0.05, LIGHT),
         line(x - 56 * s, y - 12 * s, x - 34 * s, y - 46 * s, 0.05, LIGHT),
         p(f"M {x+72*s} {y} L {x+66*s} {y-34*s} L {x+50*s} {y-80*s} L {x+32*s} {y-58*s} L {x+24*s} {y} Z", 0.13, DARK),
         line(x + 60 * s, y - 20 * s, x + 42 * s, y - 56 * s, 0.05, LIGHT),
         line(x + 56 * s, y - 8 * s, x + 36 * s, y - 40 * s, 0.05, LIGHT),
         # 关楼
         rect(x - 9 * s, y - 82 * s, 18 * s, 22 * s, 0.08, LIGHT),
         p(f"M {x-14*s} {y-82*s} L {x-9*s} {y-90*s} L {x+9*s} {y-90*s} L {x+14*s} {y-82*s} Z", 0.08, LIGHT),
         p(f"M {x-3*s} {y-60*s} L {x-3*s} {y-72*s} Q {x} {y-76*s} {x+3*s} {y-72*s} L {x+3*s} {y-60*s} Z", 0.05, LIGHT)]
    # 盘道：之字形五折
    pts = [(x - 8 * s, y)]
    for i in range(5):
        yy = y - (i + 1) * 12 * s
        pts.append((x - 18 * s if i % 2 == 0 else x + 20 * s, yy))
    for i in range(len(pts) - 1):
        b.append(line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 0.07, DARK))
    b.append(line(x - 72 * s, y, x + 72 * s, y, 0.04, LIGHT))
    return b


def yi_shui(x, y, s=1.0):
    """易水：长波三道，水纹短笔，上下岸线。"""
    b = [line(x - 74 * s, y - 36 * s, x + 74 * s, y - 36 * s, 0.03, LIGHT)]
    for i in range(3):
        yy = y - 14 * s + i * 14 * s
        w = 0.09 if i == 1 else 0.07
        b.append(p(f"M {x-70*s} {yy} Q {x-34*s} {yy-10*s} {x} {yy} T {x+70*s} {yy}", w, DARK if i == 1 else LIGHT))
    for i in range(7):
        cx = x - 60 * s + i * 20 * s
        b.append(line(cx, y + 4 * s, cx + 9 * s, y - 4 * s, 0.04, LIGHT))
    b.append(line(x - 74 * s, y + 26 * s, x + 74 * s, y + 26 * s, 0.03, LIGHT))
    # 岸上送别二人（白衣冠）
    b += bai_yi(x - 46 * s, y - 26 * s, 1.0)
    b += bai_yi(x - 22 * s, y - 26 * s, 0.88)
    return b


def bai_yi(cx, by, s=1.0):
    """白衣送别者：冠、头、窄肩、宽袖短笔、长裾，白描不填面。"""
    b = [circ(cx, by - 54 * s, 7 * s, 0.10, DARK),
         p(f"M {cx-6*s} {by-61*s} L {cx-5*s} {by-70*s} L {cx+5*s} {by-70*s} L {cx+6*s} {by-61*s} Z", 0.08, DARK),
         p(f"M {cx-7*s} {by-47*s} L {cx+7*s} {by-47*s} L {cx+13*s} {by-2*s} L {cx-13*s} {by-2*s} Z", 0.10, DARK),
         p(f"M {cx-7*s} {by-45*s} L {cx-16*s} {by-26*s} L {cx-18*s} {by-10*s}", 0.08, DARK),
         p(f"M {cx+7*s} {by-45*s} L {cx+16*s} {by-26*s} L {cx+18*s} {by-10*s}", 0.08, DARK),
         line(cx, by - 47 * s, cx, by - 3 * s, 0.04, LIGHT),
         line(cx - 13 * s, by - 2 * s, cx + 13 * s, by - 2 * s, 0.04, LIGHT)]
    return b


def du_kang_tu(x, y, s=1.0):
    """督亢之图：展卷，左端卷轴，图面方格为界，系带两道。"""
    b = [# 图面（微斜）
         p(f"M {x-24*s} {y-74*s} L {x+56*s} {y-68*s} L {x+58*s} {y-18*s} L {x-22*s} {y-24*s} Z", 0.10, DARK),
         # 图面方格
         line(x - 4 * s, y - 68 * s, x - 2 * s, y - 24 * s, 0.05, LIGHT),
         line(x + 16 * s, y - 66 * s, x + 18 * s, y - 22 * s, 0.05, LIGHT),
         line(x + 36 * s, y - 64 * s, x + 38 * s, y - 20 * s, 0.05, LIGHT),
         line(x - 22 * s, y - 50 * s, x + 57 * s, y - 43 * s, 0.05, LIGHT),
         line(x - 23 * s, y - 36 * s, x + 57 * s, y - 30 * s, 0.05, LIGHT),
         # 左端卷轴（螺旋三圈）
         p(f"M {x-24*s} {y-74*s} L {x-34*s} {y-78*s} L {x-32*s} {y-20*s} L {x-22*s} {y-24*s} Z", 0.10, DARK),
         p(f"M {x-38*s} {y-78*s} L {x-54*s} {y-70*s} L {x-52*s} {y-26*s} L {x-32*s} {y-20*s}", 0.10, DARK),
         p(f"M {x-54*s} {y-70*s} L {x-70*s} {y-64*s} L {x-68*s} {y-30*s} L {x-52*s} {y-26*s}", 0.09, DARK),
         # 卷轴端面螺旋
         circ(x - 64 * s, y - 47 * s, 5.5 * s, 0.06, LIGHT),
         circ(x - 64 * s, y - 47 * s, 10 * s, 0.05, LIGHT),
         # 系带
         line(x - 12 * s, y - 76 * s, x - 12 * s, y - 23 * s, 0.05, LIGHT),
         p(f"M {x-12*s} {y-60*s} L {x-6*s} {y-56*s} L {x-12*s} {y-52*s}", 0.05, LIGHT),
         line(x - 74 * s, y + 2 * s, x + 62 * s, y + 2 * s, 0.04, LIGHT)]
    return b


def gong(x, y, s=1.0):
    """宫：离宫一殿，重檐、阶、门，两侧低垣。"""
    b = [# 台基
         rect(x - 56 * s, y - 16 * s, 112 * s, 16 * s, 0.14, DARK),
         # 殿身
         rect(x - 44 * s, y - 58 * s, 88 * s, 42 * s, 0.16, DARK),
         # 门
         p(f"M {x-10*s} {y-16*s} L {x-10*s} {y-42*s} Q {x} {y-50*s} {x+10*s} {y-42*s} L {x+10*s} {y-16*s} Z", 0.06, LIGHT),
         # 下檐
         p(f"M {x-54*s} {y-58*s} L {x-44*s} {y-70*s} L {x+44*s} {y-70*s} L {x+54*s} {y-58*s} Z", 0.14, DARK),
         # 上檐
         p(f"M {x-38*s} {y-70*s} L {x-24*s} {y-84*s} L {x+24*s} {y-84*s} L {x+38*s} {y-70*s} Z", 0.12, DARK),
         line(x - 24 * s, y - 84 * s, x + 24 * s, y - 84 * s, 0.08, DARK),
         # 脊饰
         line(x - 26 * s, y - 84 * s, x - 30 * s, y - 92 * s, 0.05, LIGHT),
         line(x + 26 * s, y - 84 * s, x + 30 * s, y - 92 * s, 0.05, LIGHT),
         # 阶
         line(x - 16 * s, y - 12 * s, x - 16 * s, y, 0.05, LIGHT),
         line(x + 16 * s, y - 12 * s, x + 16 * s, y, 0.05, LIGHT),
         # 两侧低垣
         rect(x - 76 * s, y - 30 * s, 18 * s, 30 * s, 0.08, LIGHT),
         rect(x + 58 * s, y - 30 * s, 18 * s, 30 * s, 0.08, LIGHT)]
    return b


def bi_shou(x, y, s=1.0):
    """匕首：短刃、格、柄、环首，斜置。"""
    b = [(x - 60 * s, y + 34 * s, x + 46 * s, y - 44 * s)]
    x0, y0, x1, y1 = b[0]
    import math
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    # 刃：尖
    tipx, tipy = x1 + 10 * s * ux, y1 + 10 * s * uy
    b[0] = p(f"M {x0+6*s*nx} {y0+6*s*ny} L {x1} {y1} L {tipx} {tipy} L {x1-6*s*nx} {y1-6*s*ny} Z", 0.12, DARK)
    # 中脊
    b.append(line(x0 + 4 * s * ux, y0 + 4 * s * uy, x1, y1, 0.05, LIGHT))
    # 格
    b.append(line(x0 + 8 * s * nx, y0 + 8 * s * ny, x0 - 8 * s * nx, y0 - 8 * s * ny, 0.10, DARK))
    # 柄
    b.append(p(f"M {x0-4*s*nx} {y0-4*s*ny} L {x0-32*s*ux-4*s*nx} {y0-32*s*uy-4*s*ny} "
               f"L {x0-32*s*ux+4*s*nx} {y0-32*s*uy+4*s*ny} L {x0+4*s*nx} {y0+4*s*ny} Z", 0.10, DARK))
    # 环首
    b.append(circ(x0 - 40 * s * ux, y0 - 40 * s * uy, 6.5 * s, 0.08, DARK))
    # 缠绳
    for i in range(3):
        t = 10 + i * 8
        b.append(line(x0 - t * s * ux + 5 * s * nx, y0 - t * s * uy + 5 * s * ny,
                      x0 - t * s * ux - 5 * s * nx, y0 - t * s * uy - 5 * s * ny, 0.05, LIGHT))
    # 地面
    b.append(line(x - 70 * s, y + 40 * s, x + 60 * s, y + 40 * s, 0.04, LIGHT))
    return b


def jin(x, y, s=1.0):
    """三十万金：金饼四叠，饼面作椭圆，旁散数枚。"""
    b = [line(x - 70 * s, y + 4 * s, x + 70 * s, y + 4 * s, 0.04, LIGHT)]
    stacks = ((-50, 0.9), (-17, 1.0), (16, 0.95), (48, 0.85))
    for dx, k in stacks:
        cx, cy = x + dx * s, y
        n = 5
        for i in range(n):
            yy = cy - i * 8.6 * k * s
            b.append(ell(cx, yy, 12 * k * s, 4.2 * k * s, 0.09, DARK))
        b.append(line(cx - 11 * k * s, cy + 3.8 * k * s, cx - 11 * k * s, cy - (n - 1) * 8 * k * s + 3.8 * k * s, 0.04, LIGHT))
        b.append(line(cx + 11 * k * s, cy + 3.8 * k * s, cx + 11 * k * s, cy - (n - 1) * 8 * k * s + 3.8 * k * s, 0.04, LIGHT))
    b.append(ell(x - 58 * s, y + 18 * s, 7 * s, 2.4 * s, 0.05, LIGHT))
    b.append(ell(x + 56 * s, y + 20 * s, 6 * s, 2.1 * s, 0.05, LIGHT))
    return b


FIGS = {
    "sh006-01a-han-dan-huang-dong-jun": ("邯郸之城·蝗虫蔽天·东郡", "始皇初　生于邯郸、蝗疫、初置东郡",
        [(lambda a, b: city3(a, b, 1.0), "邯郸"), (huang, "蝗蔽天"), (jun_bei, "东郡界")],
        "以秦昭王四十八年正月生于邯郸", "五年，取二十城，初置东郡。十月庚寅，蝗虫从东方来，蔽天", "六"),

    "sh006-02a-lao-ai-zhi-luan": ("太后之玺·蕲年之宫·徙蜀之车", "嫪毐之乱　矫玺、攻宫、迁蜀",
        [(lambda a, b: yin_(a, b, 1.30), "太后之玺"), (lambda a, b: gong(a, b, 1.25), "蕲年宫"), (lambda a, b: fu_che(a, b, 1.05), "徙蜀四千家")],
        "矫王御玺及太后玺以发县卒", "将欲攻蕲年宫为乱……夺爵迁蜀四千余家，家房陵", "六"),

    "sh006-03a-lv-bu-wei": ("文信之印·宾客之书·鸩酒", "吕不韦之死　相印、宾客、饮酖",
        [(lambda a, b: yin_(a, b, 1.30), "文信侯印"), (jian_ce, "宾客三千"), (lambda a, b: jue(a, b, 1.25), "饮酖")],
        "文信侯不韦死，窃葬", "诸侯宾客使者相望于道……乃饮酖而死", "六"),

    "sh006-04a-zhu-ke": ("逐客之令·三十万金·李斯之书", "逐客与尉缭　大索、赂臣、上书",
        [(ling_shu, "逐客令"), (jin, "三十万金"), (jian_ce, "李斯上书")],
        "大索，逐客，李斯上书说，乃止逐客令", "赂其豪臣，以乱其谋，不过亡三十万金，则诸侯可尽", "六"),

    "sh006-05a-mie-zhao": ("井陉之道·邯郸之城·代王之山", "灭赵　三路、围都、北走",
        [(jing_xing, "井陉"), (lambda a, b: city3(a, b, 1.0), "邯郸"), (dai_shan, "代")],
        "王翦将上地，下井陉……端和围邯郸城", "赵公子嘉率其宗数百人之代，自立为代王", "六"),

    "sh006-06a-jing-ke": ("督亢之图·匕首·易水", "荆轲刺秦　献图、藏刃、送别",
        [(du_kang_tu, "督亢图"), (bi_shou, "匕首"), (yi_shui, "易水")],
        "使荆轲刺秦王。秦王觉之，体解轲以徇", "风萧萧兮易水寒，壮士一去兮不复还", "六"),
}


BFIGS = {
    "sh006-01b-chu-zheng": ("始皇初", "委国事大臣·纳粟拜爵·成蟜之反",
        [("年少", "十三岁而王，「委国事大臣」。制度成熟，君主可以年幼。", "十三"),
         ("纳粟", "百姓纳粟千石拜爵一级。以爵易粮，短期得食，长期使爵轻。", "千石"),
         ("成蟜", "王弟长安君击赵而反，死屯留，军吏皆斩，民迁临洮。内争不书于战报。", "屯留")],
        "机器成熟，君主可以年幼", "六"),

    "sh006-02b-lao-ai": ("嫪毐之乱", "封侯擅政·矫玺发兵·车裂灭宗",
        [("封侯", "长信侯，山阳地，「事无小大皆决于毐」，又以太原郡为毐国。权出常轨。", "长信"),
         ("矫玺", "矫王御玺及太后玺，发县卒、卫卒、官骑、戎翟君公、舍人，攻蕲年宫。", "御玺"),
         ("酷罚", "二十人枭首，车裂以徇，灭其宗；迁蜀四千余家。不是量刑，是宣示。", "车裂")],
        "权力给错人，比给少了更危险", "六"),

    "sh006-03b-lv-bu-wei": ("吕不韦之死", "功亲两问·窃葬·籍门立法",
        [("两问", "「君何功于秦」「君何亲于秦」，徙处蜀。不是问句，是判决。", "何亲"),
         ("窃葬", "死不以国礼，曰「窃葬」。生的体面收回，死的体面也不给。", "窃葬"),
         ("籍门", "「自今以来，操国事不道如嫪毐、不韦者籍其门，视此」：一案立一法。", "籍门")],
        "不认功，也不认亲", "六"),

    "sh006-04b-wei-liao": ("逐客与尉缭", "大索逐客·三十万金·固止为尉",
        [("逐客", "因嫪毐之乱而大索逐客。李斯一书而令止：成于惧，止于利害。", "逐客"),
         ("赂臣", "三十万金赂诸侯豪臣，乱其谋。最省的打法，也是最贵的胜利。", "卅万"),
         ("尉缭", "「得志亦轻食人」，乃亡去；秦王固止，以为国尉。留身不留心。", "国尉")],
        "能容人之言，不能容人之去", "六"),

    "sh006-05b-mie-zhao": ("灭赵", "三路并进·母家之仇·母崩归途",
        [("三路", "王翦下井陉、端和出河内、羌瘣伐赵：先断其道，后围其都。", "井陉"),
         ("报仇", "秦王至邯郸，「诸尝与王生赵时母家有仇怨，皆阬之」。记了十九年。", "十九年"),
         ("母崩", "秦王还，从太原、上郡归，太后崩。生母死于归途，本纪只四字。", "太后崩")],
        "能忍与能狠，是同一种性格的两面", "六"),

    "sh006-06b-jing-ke": ("荆轲刺秦", "图穷匕见·体解以徇·蓟城之破",
        [("献图", "督亢之图、樊於期之首。图穷而匕首见，环柱而走，断股倚柱而骂。", "督亢"),
         ("体解", "「秦王觉之，体解轲以徇」。不泄愤，是宣示：刺君者，此刑。", "体解"),
         ("亡燕", "破燕易水之西，取蓟城，得太子丹之首；燕王东收辽东。一人之刺，一都之失。", "蓟城")],
        "把国运押在一把刀上，是无计可施", "六"),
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
