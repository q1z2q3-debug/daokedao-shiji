# -*- coding: utf-8 -*-
"""秦始皇本纪 章七至章十六 二十图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, tree, DARK, LIGHT, RED, GOLD, mountain)
from gen_batch_001x import ding, che
from gen_batch_003x import jian_ce
from gen_batch_004y import city3, juan_shu2
from gen_batch_005x import ge, jue
from gen_batch_005z4 import he_shui
from gen_batch_005z5 import fang_sheng, zhan_dao
from gen_batch_005z6 import yin_
from gen_batch_006x import gong, jun_bei, jing_xing, bi_shou, bai_yi, dai_shan, fu_che

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def tong_ren(x, y, s=1.0):
    """金人：铜铸立人，长身、拱手、承以方座。"""
    b = [rect(x - 30 * s, y - 8 * s, 60 * s, 8 * s, 0.12, DARK),
         circ(x, y - 78 * s, 7.5 * s, 0.12, DARK),
         p(f"M {x-11*s} {y-70*s} L {x+11*s} {y-70*s} L {x+17*s} {y-8*s} L {x-17*s} {y-8*s} Z", 0.13, DARK),
         line(x - 11 * s, y - 66 * s, x - 20 * s, y - 40 * s, 0.09, DARK),
         line(x + 11 * s, y - 66 * s, x + 20 * s, y - 40 * s, 0.09, DARK),
         line(x - 20 * s, y - 40 * s, x - 8 * s, y - 34 * s, 0.07, LIGHT),
         line(x + 20 * s, y - 40 * s, x + 8 * s, y - 34 * s, 0.07, LIGHT),
         line(x, y - 66 * s, x, y - 10 * s, 0.04, LIGHT),
         line(x - 30 * s, y - 8 * s, x + 30 * s, y - 8 * s, 0.05, LIGHT)]
    return b


def tai_shan(x, y, s=1.0):
    """泰山封禅：山脊之上立坛，坛上立石，山下松。"""
    b = [p(f"M {x-74*s} {y} L {x-56*s} {y-28*s} L {x-40*s} {y-8*s} L {x-18*s} {y-56*s} L {x} {y-72*s} "
           f"L {x+22*s} {y-40*s} L {x+42*s} {y-6*s} L {x+58*s} {y-24*s} L {x+74*s} {y} Z", 0.12, DARK),
         line(x - 56 * s, y - 28 * s, x - 40 * s, y - 8 * s, 0.05, LIGHT),
         line(x - 18 * s, y - 56 * s, x, y - 72 * s, 0.05, LIGHT),
         line(x + 22 * s, y - 40 * s, x + 42 * s, y - 6 * s, 0.05, LIGHT),
         # 封坛
         p(f"M {x-17*s} {y-72*s} L {x-13*s} {y-84*s} L {x+13*s} {y-84*s} L {x+17*s} {y-72*s} Z", 0.11, DARK),
         line(x - 17 * s, y - 78 * s, x + 17 * s, y - 78 * s, 0.05, LIGHT),
         # 立石
         rect(x - 5 * s, y - 104 * s, 10 * s, 20 * s, 0.09, DARK),
         line(x - 74 * s, y, x + 74 * s, y, 0.04, LIGHT)]
    return b


def lang_tai(x, y, s=1.0):
    """琅邪台：三层台基，台上立碑，旁有阶。"""
    b = [rect(x - 66 * s, y - 12 * s, 132 * s, 12 * s, 0.11, DARK),
         rect(x - 52 * s, y - 26 * s, 104 * s, 14 * s, 0.10, DARK),
         rect(x - 38 * s, y - 38 * s, 76 * s, 12 * s, 0.09, DARK),
         # 台阶
         line(x - 20 * s, y - 38 * s, x - 20 * s, y - 12 * s, 0.05, LIGHT),
         line(x + 20 * s, y - 38 * s, x + 20 * s, y - 12 * s, 0.05, LIGHT),
         # 碑
         rect(x - 8 * s, y - 92 * s, 16 * s, 54 * s, 0.11, DARK),
         p(f"M {x-10*s} {y-92*s} Q {x} {y-100*s} {x+10*s} {y-92*s}", 0.09, DARK),
         line(x - 8 * s, y - 72 * s, x + 8 * s, y - 72 * s, 0.05, LIGHT),
         line(x - 8 * s, y - 56 * s, x + 8 * s, y - 56 * s, 0.05, LIGHT),
         line(x - 72 * s, y, x + 72 * s, y, 0.04, LIGHT)]
    return b


def zhui(x, y, s=1.0):
    """铁椎：方体大椎，短柄缠绳，落地有尘。"""
    b = [p(f"M {x-24*s} {y-56*s} L {x+24*s} {y-56*s} L {x+30*s} {y-8*s} L {x-30*s} {y-8*s} Z", 0.16, DARK),
         line(x - 30 * s, y - 40 * s, x + 30 * s, y - 40 * s, 0.06, LIGHT),
         line(x - 30 * s, y - 24 * s, x + 30 * s, y - 24 * s, 0.06, LIGHT),
         line(x - 27 * s, y - 48 * s, x + 27 * s, y - 48 * s, 0.04, LIGHT),
         # 柄
         line(x, y - 56 * s, x, y - 96 * s, 0.14, DARK),
         p(f"M {x-44*s} {y} Q {x-30*s} {y-12*s} {x-18*s} {y-4*s}", 0.05, LIGHT),
         p(f"M {x+18*s} {y-4*s} Q {x+32*s} {y-14*s} {x+44*s} {y}", 0.05, LIGHT),
         line(x - 64 * s, y, x + 64 * s, y, 0.04, LIGHT)]
    for i in range(3):
        yy = y - 66 * s - i * 10 * s
        b.append(line(x - 7 * s, yy, x + 7 * s, yy, 0.05, LIGHT))
    return b


def hai_shi(x, y, s=1.0):
    """海畔之石：崖石临海，石上题痕，水波在下。"""
    b = [p(f"M {x-56*s} {y-8*s} L {x-52*s} {y-52*s} L {x-30*s} {y-88*s} L {x+2*s} {y-70*s} "
           f"L {x+30*s} {y-96*s} L {x+54*s} {y-60*s} L {x+58*s} {y-8*s} Z", 0.13, DARK),
         line(x - 40 * s, y - 40 * s, x - 20 * s, y - 64 * s, 0.05, LIGHT),
         line(x + 6 * s, y - 52 * s, x + 26 * s, y - 74 * s, 0.05, LIGHT),
         line(x - 14 * s, y - 44 * s, x + 2 * s, y - 44 * s, 0.05, LIGHT),
         line(x - 14 * s, y - 34 * s, x + 2 * s, y - 34 * s, 0.05, LIGHT)]
    for i in range(3):
        yy = y - 2 * s + i * 8 * s
        w = 0.07 if i == 0 else 0.05
        col = DARK if i == 0 else LIGHT
        b.append(p(f"M {x-70*s} {yy} Q {x-40*s} {yy-6*s} {x-10*s} {yy} T {x+50*s} {yy}", w, col))
    return b


def chi_tang(x, y, s=1.0):
    """兰池：夜池，水纹、苇、月，一人影微行。"""
    b = [circ(x + 44 * s, y - 88 * s, 10 * s, 0.06, LIGHT),
         line(x + 44 * s, y - 88 * s, x + 44 * s, y - 96 * s, 0.04, LIGHT),
         p(f"M {x-70*s} {y-6*s} Q {x} {y-22*s} {x+70*s} {y-6*s}", 0.07, LIGHT),
         p(f"M {x-64*s} {y} Q {x} {y-14*s} {x+64*s} {y}", 0.09, DARK),
         p(f"M {x-54*s} {y+6*s} Q {x} {y-4*s} {x+54*s} {y+6*s}", 0.06, LIGHT)]
    # 苇
    for i in range(4):
        cx = x - 52 * s + i * 13 * s
        b.append(line(cx, y - 4 * s, cx + 2 * s, y - 30 * s - i * 2 * s, 0.06, DARK))
    # 微行人
    b += bai_yi(x + 8 * s, y - 12 * s, 0.62)
    b.append(line(x - 70 * s, y + 8 * s, x + 70 * s, y + 8 * s, 0.03, LIGHT))
    return b


def chang_cheng(x, y, s=1.0):
    """长城：山脊为基，垣墙随脊，垛口如齿，一端立亭。"""
    pts = [(x - 58 * s, y - 30 * s), (x - 34 * s, y - 16 * s), (x - 10 * s, y - 52 * s),
           (x + 14 * s, y - 30 * s), (x + 38 * s, y - 46 * s), (x + 60 * s, y - 14 * s)]
    b = [p(f"M {x-74*s} {y} L {x-58*s} {y-30*s} L {x-34*s} {y-16*s} L {x-10*s} {y-52*s} "
           f"L {x+14*s} {y-30*s} L {x+38*s} {y-46*s} L {x+60*s} {y-14*s} L {x+74*s} {y} Z", 0.08, LIGHT)]
    for i in range(len(pts) - 1):
        x0, y0 = pts[i]
        x1, y1 = pts[i + 1]
        b.append(line(x0, y0 - 10 * s, x1, y1 - 10 * s, 0.12, DARK))
        b.append(line(x0, y0, x1, y1, 0.12, DARK))
        b.append(line(x0, y0 - 10 * s, x0, y0, 0.07, DARK))
        n = max(3, int(abs(x1 - x0) / 16))
        for j in range(n):
            t = (j + 0.5) / n
            px = x0 + (x1 - x0) * t
            py = y0 + (y1 - y0) * t - 10 * s
            b.append(line(px, py, px, py - 7 * s, 0.06, DARK))
    b.append(line(x0, y1, x1, y1, 0.0, DARK)) if False else None
    b += [rect(x - 12 * s, y - 64 * s, 14 * s, 14 * s, 0.08, DARK),
          p(f"M {x-17*s} {y-64*s} L {x-12*s} {y-72*s} L {x+4*s} {y-72*s} L {x+9*s} {y-64*s} Z", 0.07, DARK),
          line(x - 74 * s, y, x + 74 * s, y, 0.04, LIGHT)]
    return b


def huo(x, y, s=1.0):
    """焚书之火：三焰上腾，火焰之间残简。"""
    b = [line(x - 64 * s, y, x + 64 * s, y, 0.04, LIGHT)]
    flames = ((-36, 1.0), (0, 1.35), (34, 1.05))
    for dx, k in flames:
        cx = x + dx * s
        b.append(p(f"M {cx-14*k*s} {y} Q {cx-20*k*s} {y-28*k*s} {cx-8*k*s} {y-48*k*s} "
                   f"Q {cx-2*k*s} {y-60*k*s} {cx} {y-72*k*s} Q {cx+2*k*s} {y-58*k*s} {cx+6*k*s} {y-40*k*s} "
                   f"Q {cx+16*k*s} {y-20*k*s} {cx+14*k*s} {y} Z", 0.10, DARK))
        b.append(p(f"M {cx-6*k*s} {y-4*s} Q {cx-8*k*s} {y-24*k*s} {cx-2*k*s} {y-40*k*s}", 0.05, LIGHT))
    # 残简
    b += [rect(x - 52 * s, y - 6 * s, 26 * s, 8 * s, 0.07, LIGHT),
          rect(x + 30 * s, y - 4 * s, 24 * s, 7 * s, 0.07, LIGHT)]
    b.append(circ(x - 58 * s, y - 24 * s, 1.6 * s, 0.08, LIGHT))
    b.append(circ(x + 48 * s, y - 30 * s, 1.4 * s, 0.08, LIGHT))
    return b


def shu_jian(x, y, s=1.0):
    """简册一束：竹简十枚，编绳两道，卷其一端（师古之书）。"""
    b = [rect(x - 34 * s, y - 74 * s, 68 * s, 66 * s, 0.06, DARK)]
    for i in range(9):
        xx = x - 34 * s + (i + 1) * 6.8 * s
        b.append(line(xx, y - 74 * s, xx, y - 8 * s, 0.05, LIGHT))
    for yy in (y - 60 * s, y - 24 * s):
        b.append(line(x - 36 * s, yy, x + 36 * s, yy, 0.06, LIGHT))
    b.append(line(x - 56 * s, y, x + 56 * s, y, 0.04, LIGHT))
    return b


def hong_gou(x, y, s=1.0):
    """鸿沟：两堤夹水，堤上决口，水从缺口外泄。"""
    b = [p(f"M {x-72*s} {y-30*s} L {x-20*s} {y-34*s} L {x-18*s} {y-22*s} L {x+8*s} {y-24*s} "
           f"L {x+10*s} {y-30*s} L {x+72*s} {y-26*s}", 0.11, DARK),
         p(f"M {x-72*s} {y+14*s} L {x+72*s} {y+18*s}", 0.08, LIGHT)]
    for i in range(3):
        yy = y - 8 * s + i * 8 * s
        b.append(p(f"M {x-70*s} {yy} Q {x-24*s} {yy-5*s} {x+20*s} {yy} T {x+70*s} {yy}", 0.07, DARK if i == 1 else LIGHT))
    # 决口：水外泄
    for i in range(3):
        xx = x + 4 * s + i * 7 * s
        b.append(p(f"M {xx} {y-2*s} Q {xx-2*s} {y+14*s} {xx-6*s} {y+26*s}", 0.06, LIGHT))
    b.append(line(x - 72 * s, y + 34 * s, x + 72 * s, y + 34 * s, 0.03, LIGHT))
    return b


def song(x, y, s=1.0):
    """松：一本直上，三层针叶，层间露干。"""
    b = [line(x, y, x, y - 92 * s, 0.14, DARK),
         p(f"M {x-34*s} {y-56*s} Q {x-18*s} {y-72*s} {x} {y-78*s} Q {x+18*s} {y-72*s} {x+34*s} {y-56*s}", 0.11, DARK),
         p(f"M {x-28*s} {y-72*s} Q {x-14*s} {y-86*s} {x} {y-92*s} Q {x+14*s} {y-86*s} {x+28*s} {y-72*s}", 0.10, DARK),
         p(f"M {x-40*s} {y-38*s} Q {x-20*s} {y-52*s} {x} {y-56*s} Q {x+20*s} {y-52*s} {x+40*s} {y-38*s}", 0.11, DARK)]
    for i in range(5):
        ax = x - 30 * s + i * 15 * s
        b.append(line(ax, y - 52 * s, ax * 0.92 + x * 0.08, y - 76 * s, 0.05, LIGHT))
    b.append(p(f"M {x-10*s} {y} Q {x} {y+6*s} {x+10*s} {y}", 0.05, LIGHT))
    return b


def chi_dao(x, y, s=1.0):
    """驰道：一道自近及远，两道车辙，旁植里程之标，道上有车。"""
    b = [p(f"M {x-66*s} {y} L {x-8*s} {y-92*s}", 0.11, DARK),
         p(f"M {x+66*s} {y} L {x+8*s} {y-92*s}", 0.11, DARK),
         p(f"M {x-40*s} {y-6*s} L {x-6*s} {y-88*s}", 0.05, LIGHT),
         p(f"M {x+40*s} {y-6*s} L {x+6*s} {y-88*s}", 0.05, LIGHT),
         line(x - 70 * s, y, x + 70 * s, y, 0.05, LIGHT)]
    # 里程之标：道旁立木
    for i in range(3):
        t = 0.18 + i * 0.28
        px = x + 66 * s - 58 * s * t
        yy = y - 92 * s * t
        b.append(line(px + 6 * s, yy, px + 6 * s, yy - 16 * s, 0.06, DARK))
    return b


def hu_fu(x, y, s=1.0):
    """虎符：一符剖为两半，虎形，脊上错金铭。"""
    b = [p(f"M {x-56*s} {y-20*s} L {x-44*s} {y-54*s} Q {x-20*s} {y-64*s} {x} {y-60*s} "
           f"Q {x+20*s} {y-64*s} {x+40*s} {y-52*s} L {x+50*s} {y-38*s} L {x+38*s} {y-20*s} Z", 0.13, DARK),
         p(f"M {x-56*s} {y-20*s} L {x-30*s} {y-24*s} L {x-4*s} {y-18*s} L {x+18*s} {y-26*s} L {x+38*s} {y-20*s}", 0.07, LIGHT),
         # 剖线
         p(f"M {x-2*s} {y-60*s} L {x-8*s} {y-44*s} L {x+2*s} {y-34*s} L {x-6*s} {y-24*s} L {x} {y-18*s}", 0.12, DARK),
         # 眼、耳
         circ(x + 22 * s, y - 54 * s, 2.2 * s, 0.08, DARK),
         p(f"M {x+30*s} {y-60*s} Q {x+36*s} {y-66*s} {x+40*s} {y-58*s}", 0.06, DARK),
         # 铭
         line(x - 24 * s, y - 36 * s, x - 12 * s, y - 36 * s, 0.05, GOLD),
         line(x - 24 * s, y - 30 * s, x - 12 * s, y - 30 * s, 0.05, GOLD),
         line(x - 70 * s, y, x + 70 * s, y, 0.04, LIGHT)]
    return b


def zhang(x, y, s=1.0):
    """亭障：方垣一匝，一门一楼，垣外列燧。"""
    b = [p(f"M {x-44*s} {y} L {x-44*s} {y-40*s} L {x+44*s} {y-40*s} L {x+44*s} {y} Z", 0.12, DARK),
         # 垛口
         rect(x - 48 * s, y - 46 * s, 96 * s, 6 * s, 0.09, DARK),
         # 门
         p(f"M {x-7*s} {y} L {x-7*s} {y-24*s} Q {x} {y-30*s} {x+7*s} {y-24*s} L {x+7*s} {y} Z", 0.06, LIGHT),
         # 望楼
         rect(x + 16 * s, y - 66 * s, 20 * s, 20 * s, 0.09, DARK),
         p(f"M {x+12*s} {y-66*s} L {x+16*s} {y-74*s} L {x+36*s} {y-74*s} L {x+40*s} {y-66*s} Z", 0.07, DARK),
         # 燧火
         p(f"M {x-30*s} {y-46*s} L {x-30*s} {y-58*s}", 0.05, LIGHT),
         circ(x - 30 * s, y - 62 * s, 3 * s, 0.06, LIGHT),
         line(x - 64 * s, y, x + 64 * s, y, 0.04, LIGHT)]
    return b
def zhao_ban(x, y, s=1.0):
    """秦诏版：长方铜板，界格之内竖行诏文，四角有钉。"""
    b = [rect(x - 40 * s, y - 58 * s, 80 * s, 58 * s, 0.10, DARK),
         rect(x - 36 * s, y - 54 * s, 72 * s, 50 * s, 0.03, LIGHT)]
    for i in range(5):
        xx = x - 30 * s + i * 15 * s
        b.append(line(xx, y - 52 * s, xx, y - 6 * s, 0.05, DARK))
    for i in range(6):
        yy = y - 46 * s + i * 7 * s
        b.append(line(x - 34 * s, yy, x + 34 * s, yy, 0.05, DARK))
    for dx in (-36, 34):
        for dy in (-52, -6):
            b.append(circ(x + dx * s, y + dy * s, 1.8 * s, 0.08, DARK))
    b.append(line(x - 56 * s, y, x + 56 * s, y, 0.04, LIGHT))
    return b



FIGS = {
    "sh006-07a-mie-wei-chu": ("鸿沟之水·大梁之城·楚王之印", "灭魏灭楚　水灌、虏王、项燕",
        [(hong_gou, "鸿沟"), (lambda a, b: city3(a, b, 1.0), "大梁"), (lambda a, b: yin_(a, b, 1.15), "楚王玺")],
        "二十二年，王贲攻魏，引河沟灌大梁", "二十三年，虏荆王；项燕立昌平君为荆王", "六"),

    "sh006-08a-mie-yan-qi": ("辽东之山·代王之旗·齐王之玺", "灭燕灭齐　四字了六国",
        [(lambda a, b: mountain(a, b + 40, 0.9), "辽东"), (dai_shan, "代"), (lambda a, b: yin_(a, b, 1.15), "齐王玺")],
        "攻燕辽东，得燕王喜。还攻代，虏代王嘉", "秦使将军王贲从燕南攻齐，得齐王建", "六"),

    "sh006-09a-yi-di-hao": ("皇帝之玺·诏版·德水", "议帝号　去泰著皇、五德",
        [(lambda a, b: yin_(a, b, 1.22), "皇帝玺"), (zhao_ban, "诏版"), (lambda a, b: he_shui(a, b, 0.9), "德水")],
        "去「泰」，著「皇」，采上古「帝」位号，号曰「皇帝」", "更名河曰德水，以为水德之始", "六"),

    "sh006-10a-jun-xian": ("郡界之石·金人·同轨之车", "郡县之制　三十六郡、收兵、同轨",
        [(jun_bei, "郡界"), (tong_ren, "金人"), (lambda a, b: fu_che(a, b, 0.95), "同轨")],
        "分天下以为三十六郡，郡置守、尉、监", "收天下兵，聚之咸阳，销以为钟鐻，金人十二", "六"),

    "sh006-11a-chu-xun": ("泰山之坛·五大夫松·驰道", "初巡与泰山　封禅、刻石",
        [(tai_shan, "泰山"), (song, "五大夫松"), (lambda a, b: chi_dao(a, b) + che(a + 18, b - 22, 0.40), "驰道")],
        "遂上泰山，立石，封，祠祀", "下，风雨暴至，休于树下，因封其树为五大夫", "六"),

    "sh006-12a-lang-ya": ("琅邪之台·童男女·泗水之鼎", "琅邪与求仙　刻石、入海、求鼎",
        [(lang_tai, "琅邪台"), (lambda a, b: bai_yi(a - 10, b + 6, 0.85) + bai_yi(a + 14, b + 6, 0.8), "童男女"), (lambda a, b: ding(a, b, 0.85), "泗水鼎")],
        "南登琅邪，大乐之，留三月……作琅邪台，立石刻", "遣徐巿发童男女数千人，入海求仙人", "六"),

    "sh006-13a-zhi-fu": ("铁椎·海畔之石·之罘", "之罘与博狼沙　一椎、两刻、大索",
        [(zhui, "博狼沙"), (hai_shi, "之罘"), (lambda a, b: jing_xing(a, b, 0.9), "上党")],
        "至阳武博狼沙中，为盗所惊。求弗得，乃令天下大索十日", "登之罘，刻石", "六"),

    "sh006-14a-san-shi-nian": ("兰池之夜·碣石·三十万兵", "三十年至三十二年　微行、刻石、击胡",
        [(chi_tang, "兰池"), (hai_shi, "碣石"), (hu_fu, "虎符三十万")],
        "夜出逢盗兰池，见窘，武士击杀盗", "蒙恬发兵三十万人北击胡，略取河南地", "六"),

    "sh006-15a-lu-liang": ("岭南之水·长城·亭障", "取陆梁与筑长城　三郡、四十四县",
        [(lambda a, b: mountain(a - 16, b - 18, 0.70) + he_shui(a + 6, b + 10, 0.76) + jun_bei(a + 54, b + 8, 0.34), "陆梁三郡"), (chang_cheng, "长城"), (zhang, "亭障")],
        "略取陆梁地，为桂林、象郡、南海", "城河上为塞……筑亭障以逐戎人", "六"),

    "sh006-16a-fen-shu": ("咸阳宫之宴·简册·焚书之火", "焚书　置酒、颂、谏、令",
        [(lambda a, b: gong(a, b, 0.92), "咸阳宫"), (shu_jian, "诗书"), (huo, "焚")],
        "始皇置酒咸阳宫，博士七十人前为寿", "臣请史官非秦记皆烧之", "六"),
}


BFIGS = {
    "sh006-07b-mie-wei-chu": ("灭魏灭楚", "水灌大梁·虏王立王·项燕自杀",
        [("水灌", "王贲引鸿沟灌大梁，城坏而王降。攻不下之城，可以不攻。", "鸿沟"),
         ("立王", "荆王被虏，项燕立昌平君为荆王，反秦淮南。亡国不等于亡其心。", "昌平君"),
         ("二死", "二十四年破荆军，昌平君死，项燕自杀。宗室与名将俱尽，楚乃真亡。", "项燕")],
        "攻不下之城，可以不攻", "六"),

    "sh006-08b-mie-yan-qi": ("灭燕灭齐", "四字了六国·守西界·天下大酺",
        [("四字", "得燕王喜、虏代王嘉、降越君、得齐王建。史笔之简，见其事之速。", "得"),
         ("西界", "齐守西界，不通秦。最后一个亡的，是最久没打的。", "西界"),
         ("大酺", "五月天下大酺：统一后第一件事，是让人同乐。", "大酺")],
        "最后一个亡的，往往是最久没打的", "六"),

    "sh006-09b-yi-di-hao": ("议帝号", "去泰著皇·除谥法·数以六为纪",
        [("帝号", "群臣上「泰皇」，王去泰著皇、采帝号，自造「皇帝」。造词者比承词者更有力量。", "皇帝"),
         ("除谥", "「子议父，臣议君，甚无谓」：帝号是加冕，除谥是免审。", "除谥"),
         ("数六", "水德、十月朔、尚黑、数以六为纪；「刚毅戾深……然后合五德之数」。", "六")],
        "凡是把时间写成数目的人，都低估了时间", "六"),

    "sh006-10b-jun-xian": ("郡县之制", "三十六郡·收兵铸人·书同文字",
        [("郡县", "守掌民、尉掌兵、监掌察。一郡之内，无人可独专。", "守尉监"),
         ("收兵", "天下兵器聚咸阳，销为钟鐻、金人十二。刀锋变成站岗的像。", "金人"),
         ("同文", "一法度衡石丈尺、车同轨、书同文字：郡县会反，字与尺不会。", "同文")],
        "又复立国，是树兵也", "六"),

    "sh006-11b-chu-xun": ("初巡与泰山", "封禅望祭·刻石颂德·顺承勿革",
        [("封禅", "上泰山、封、祠祀，下禅梁父。借鲁儒之礼，为秦之权加一层天。", "封禅"),
         ("刻石", "「顺承勿革」「永承重戒」：刻石不是记功，是立法。", "勿革"),
         ("封树", "风雨暴至，休于树下，封其树为五大夫。恩赏之滥，与刑戮之酷同出一手。", "五大夫")],
        "路先于制度：兵可到，令可到", "六"),

    "sh006-12b-lang-ya": ("琅邪与求仙", "颂德刻石·三神山·赭湘山",
        [("颂德", "「功盖五帝，泽及牛马」——颂词越满，越见其虚。", "五帝"),
         ("三神山", "蓬莱、方丈、瀛洲，童男女数千入海。求仙是国策，不是癖好。", "三神山"),
         ("赭湘", "求仙求鼎皆不得，怒而伐湘山之树，赭其山。", "赭")],
        "怒无所泄，则及草木", "六"),

    "sh006-13b-zhi-fu": ("之罘与博狼沙", "大索十日·永偃戎兵·道上党入",
        [("大索", "「为盗所惊」，求弗得，令天下大索十日。一案动一国。", "十日"),
         ("偃兵", "石上「永偃戎兵」，路上有人行刺。石上的永恒，正是石下的不安。", "偃兵"),
         ("回关", "旋之琅邪，道上党入。看完了海，仍要回到山。", "上党")],
        "最要紧的事，常常写得最短", "六"),

    "sh006-14b-san-shi-nian": ("三十年至三十二年", "亡秦者胡·坏城郭·米石千六百",
        [("亡胡", "卢生奏图书「亡秦者胡也」，发三十万北击胡。谶语应验，应在胡亥。", "胡"),
         ("坏城", "坏城郭、决通堤防、夷去险阻：把防御工事改成交通网络。", "坏城"),
         ("米价", "米石千六百。秦法之严与米价之贵并看，民之困可知。", "千六百")],
        "无事二字，是史家最重的留白", "六"),

    "sh006-15b-lu-liang": ("取陆梁与筑长城", "三种人·以河为塞·狱吏筑城",
        [("三种人", "逋亡人、赘婿、贾人充南征。最苦的役，给最没有退路的人。", "逋亡"),
         ("以河为塞", "四十四县沿河而置，城河上为塞。先借地形，再筑人工。", "四十四"),
         ("狱吏", "治狱不直者，筑长城及南越地。罪与役可以互换。", "筑城")],
        "长城的核心不是墙体，是这条信息链", "六"),

    "sh006-16b-fen-shu": ("焚书", "师古之谏·时变异也·以吏为师",
        [("师古", "淳于越以殷周封建立论：「事不师古而能长久者，非所闻也。」", "师古"),
         ("时变", "李斯以「时变异也」破之：统一文字是此，焚书亦是此。", "时变"),
         ("吏师", "「以吏为师」：不是不要知识，是知识必须出自官府。", "吏师")],
        "禁书是为了禁议，禁议是为了定一尊", "六"),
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
