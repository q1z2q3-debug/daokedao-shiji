# -*- coding: utf-8 -*-
"""夏本纪 前二章 四图（一器一义）。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, DARK, LIGHT, RED, GOLD)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


# ---------- 原语 ----------
def xuan_gui(x, y, s=1.0):
    """玄圭：梯首长条瑞玉，谷纹为饰，木座三梁双足。y 为底。"""
    b = []
    top, base = y - 162 * s, y - 30 * s
    w = 62 * s
    b += [p(f"M {x-w/2} {base} L {x-w/2} {top+26*s} L {x-w/3} {top+10*s} L {x} {top} L {x+w/3} {top+10*s} L {x+w/2} {top+26*s} L {x+w/2} {base} Z", 0.60, DARK)]
    b += [p(f"M {x-w/2+7*s} {base} L {x-w/2+7*s} {top+30*s} L {x-w/3+5*s} {top+16*s} L {x} {top+7*s} L {x+w/3-5*s} {top+16*s} L {x+w/2-7*s} {top+30*s} L {x+w/2-7*s} {base}", 0.18, LIGHT)]
    for r in range(4):
        yy = top + 76 * s + r * 22 * s
        b += [p(f"M {x-13*s} {yy} L {x-6*s} {yy-6*s} L {x} {yy} L {x+6*s} {yy-6*s} L {x+13*s} {yy}", 0.14, LIGHT)]
    # 木座：三梁 + 双足
    for i, (dy, hw) in enumerate(((0, 46), (9, 38), (18, 26))):
        b += [line(x - hw * s, base + dy * s, x + hw * s, base + dy * s, 0.50 - i * 0.06, DARK)]
    b += [line(x - 38 * s, base, x - 38 * s, y, 0.34, DARK), line(x + 38 * s, base, x + 38 * s, y, 0.34, DARK),
          line(x - 52 * s, y, x - 30 * s, y, 0.42, DARK), line(x + 30 * s, y, x + 52 * s, y, 0.42, DARK)]
    return b


def gui_ju_sheng(x, y, s=1.0):
    """规矩准绳：曲尺（矩）、圆规（规）、悬锤墨线（绳）。"""
    b = []
    # 矩：直角曲尺，刻度在尺面内侧
    bx = x - 62 * s
    b += [p(f"M {bx-34*s} {y-14*s} L {bx-34*s} {y-92*s} L {bx+34*s} {y-92*s}", 0.58, DARK),
          p(f"M {bx-24*s} {y-14*s} L {bx-24*s} {y-82*s} L {bx+34*s} {y-82*s}", 0.22, LIGHT)]
    for i in range(4):
        yy = y - 34 * s - i * 14 * s
        b += [line(bx - 34 * s, yy, bx - 25 * s, yy, 0.16, LIGHT)]
    for i in range(3):
        b += [line(bx + 6 * s + i * 12 * s, y - 92 * s, bx + 6 * s + i * 12 * s, y - 83 * s, 0.16, LIGHT)]
    # 规：枢 + 两脚 + 弧
    cx = x + 60 * s
    b += [circ(cx, y - 92 * s, 5.5 * s, 0.46, DARK),
          p(f"M {cx} {y-87*s} L {cx-26*s} {y-12*s}", 0.52, DARK),
          p(f"M {cx} {y-87*s} L {cx+26*s} {y-12*s}", 0.52, DARK),
          line(cx - 34 * s, y - 12 * s, cx - 18 * s, y - 12 * s, 0.28, DARK),
          line(cx + 18 * s, y - 12 * s, cx + 34 * s, y - 12 * s, 0.28, DARK)]
    # 绳：横绷墨线，两端小桩
    y0 = y - 140 * s
    b += [line(x - 84 * s, y0, x + 80 * s, y0, 0.18, LIGHT),
          p(f"M {x-84*s} {y0} L {x-84*s} {y0-14*s}", 0.34, DARK),
          p(f"M {x+80*s} {y0} L {x+80*s} {y0-14*s}", 0.34, DARK)]
    return b


def dao_he(x, y, s=1.0):
    """导河图：上游两山夹河，下游播为九河，入海。"""
    b = []
    for dx, h in ((-92, 40), (-62, 56)):
        b += [p(f"M {x+dx*s-17*s} {y-40*s} L {x+dx*s-6*s} {y-40*s-h*0.55*s} L {x+dx*s} {y-40*s-h*s} L {x+dx*s+8*s} {y-40*s-h*0.5*s} L {x+dx*s+17*s} {y-40*s}", 0.40, DARK),
              p(f"M {x+dx*s} {y-40*s-h*s} L {x+dx*s-4*s} {y-40*s-h*0.45*s}", 0.14, LIGHT)]
    b += [line(x - 118 * s, y - 40 * s, x - 36 * s, y - 40 * s, 0.18, LIGHT)]
    b += [p(f"M {x-86*s} {y-14*s} C {x-42*s} {y-24*s}, {x+2*s} {y+20*s}, {x+44*s} {y-2*s}", 0.55, DARK),
          p(f"M {x-86*s} {y-2*s} C {x-42*s} {y-12*s}, {x+2*s} {y+32*s}, {x+44*s} {y+10*s}", 0.55, DARK)]
    for i in range(9):
        y1 = y - 4 * s + i * 3.0 * s
        y2 = y - 34 * s + i * 8.6 * s
        b += [p(f"M {x+44*s} {y1} L {x+72*s} {y2}", 0.24, DARK)]
    b += [p(f"M {x+72*s} {y-36*s} L {x+72*s} {y+40*s}", 0.14, LIGHT)]
    for i in range(3):
        b += [p(f"M {x+76*s} {y-22*s+i*16*s} L {x+84*s} {y-26*s+i*16*s} L {x+92*s} {y-22*s+i*16*s} L {x+100*s} {y-26*s+i*16*s} L {x+108*s} {y-22*s+i*16*s}", 0.20, LIGHT)]
    return b


def wufu(x, y, s=1.0):
    """五服方图：同心五层方，右缘标甸侯绥要荒。"""
    b = []
    for i, (w, h) in enumerate(((150, 130), (120, 104), (90, 78), (60, 52), (30, 26))):
        b += [p(f"M {x-w/2*s} {y-h/2*s} L {x+w/2*s} {y-h/2*s} L {x+w/2*s} {y+h/2*s} L {x-w/2*s} {y+h/2*s} Z", 0.10 if i else 0.14, DARK)]
    labs = ("荒", "要", "绥", "侯", "甸")
    for i, lab in enumerate(labs):
        yy = y - 60 * s + i * 24 * s
        b += [line(x + (74 - i * 0) * s, yy, x + 96 * s, yy, 0.05, LIGHT), t(x + 100 * s, yy + 3, lab, 7.6, LIGHT, "start")]
    return b


def hui_ji(x, y, s=1.0):
    """会稽陵：土丘、松、石碑。"""
    b = []
    b += [p(f"M {x-104*s} {y-6*s} Q {x-40*s} {y-86*s} {x} {y-96*s} Q {x+46*s} {y-84*s} {x+104*s} {y-6*s}", 0.12, DARK),
          p(f"M {x-96*s} {y-20*s} Q {x-36*s} {y-78*s} {x} {y-86*s} Q {x+42*s} {y-76*s} {x+96*s} {y-20*s}", 0.05, LIGHT)]
    # 松
    for dx in (-58, -30):
        b += [line(x + dx * s, y - 40 * s, x + dx * s, y - 22 * s, 0.08, DARK),
              p(f"M {x+dx*s} {y-40*s} L {x+(dx-14)*s} {y-62*s} L {x+(dx-5)*s} {y-62*s} L {x+(dx-16)*s} {y-78*s} L {x+(dx-4)*s} {y-78*s} L {x+dx*s} {y-92*s} L {x+(dx+4)*s} {y-78*s} L {x+(dx+16)*s} {y-78*s} L {x+(dx+5)*s} {y-62*s} L {x+(dx+14)*s} {y-62*s} L {x+dx*s} {y-40*s}", 0.07, DARK)]
    # 碑
    b += [p(f"M {x+30*s} {y-2*s} L {x+30*s} {y-56*s} L {x+54*s} {y-64*s} L {x+54*s} {y-2*s} Z", 0.12, DARK),
          line(x + 40 * s, y - 40 * s, x + 46 * s, y - 40 * s, 0.05, LIGHT),
          line(x + 40 * s, y - 30 * s, x + 46 * s, y - 30 * s, 0.05, LIGHT)]
    return b


def jian_ce(x, y, s=1.0):
    """简册：竖排竹简，两道编绳。"""
    b = []
    n = 9
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * 15 * s
        b += [p(f"M {xx-5*s} {y-88*s} L {xx-5*s} {y-14*s} L {xx+5*s} {y-14*s} L {xx+5*s} {y-88*s}", 0.06, LIGHT)]
    b += [line(x - 72 * s, y - 74 * s, x + 72 * s, y - 74 * s, 0.08, DARK),
          line(x - 72 * s, y - 30 * s, x + 72 * s, y - 30 * s, 0.08, DARK),
          p(f"M {x-78*s} {y-88*s} L {x+78*s} {y-88*s} L {x+78*s} {y-10*s} L {x-78*s} {y-10*s}", 0.10, DARK)]
    return b


FIGS = {
    "sh002-01a-xuangui-zhunsheng": ("玄圭与规矩", "禹　治水以测量为始",
        [(xuan_gui, "玄圭"), (gui_ju_sheng, "准绳规矩"), (dao_he, "导河入海")],
        "帝锡禹玄圭，以告成功于天下", "左准绳，右规矩", "二"),

    "sh002-02a-wufu-hui": ("五服与会稽", "禹　受禅以制度为体",
        [(wufu, "五服方图"), (jian_ce, "简册"), (hui_ji, "会稽陵碑")],
        "州十二师，外薄四海，咸建五长", "东巡狩，至于会稽而崩", "二"),
}


BFIGS = {
    "sh002-01b-shu-dao-gong": ("禹（治水）", "疏·导·贡",
        [("疏", "决九川致四海，浚畎浍致之川：不与水争地，先给水让路。", "决"),
         ("导", "北播为九河，同为逆河入海：一条河分作九条，再合为一条入海。", "导"),
         ("贡", "行相地宜所有以贡：视土性、田等、路程定赋，三壤成赋。", "贡")],
        "治水之法，在导不在堵", "二"),

    "sh002-02b-zhi-ren": ("禹（受禅）", "知人·安民·让",
        [("知人", "知人则智，能官人：先把人认准，再让他去做事。", "知"),
         ("安民", "能安民则惠，黎民怀之：安在户口与粮，不在言辞。", "安"),
         ("让", "辞商均而诸侯自来；授益而诸侯去——人心换制，不在诏命。", "让")],
        "禅让之裂，不在启，在人心", "二"),
}


HDR = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="760" height="540" viewBox="0 0 760 540">\n'
FTR = '\n</svg>\n'


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, (title, sub, items, foot_text, quote, zh) in FIGS.items():
        svg = mfig(title, sub, items, foot_text, quote, zh)
        with open(os.path.join(OUT, key + ".svg"), "w", encoding="utf-8") as f:
            f.write(HDR + svg + FTR)
        print("write", key + ".svg")
    for key, (title, sub, rows, concl, zh) in BFIGS.items():
        svg = bfig(title, sub, rows, concl, zh)
        with open(os.path.join(OUT, key + ".svg"), "w", encoding="utf-8") as f:
            f.write(HDR + svg + FTR)
        print("write", key + ".svg")


if __name__ == "__main__":
    main()
