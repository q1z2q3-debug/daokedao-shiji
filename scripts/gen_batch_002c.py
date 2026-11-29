# -*- coding: utf-8 -*-
"""夏本纪 章三、章四 四图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, DARK, LIGHT, RED, GOLD)
from gen_batch_211_220 import drum, flag, water, six_flags
from figlib import person

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def dragon(x, y, s=1.0):
    """龙：正弦长身、独角、四足、尾分叉。"""
    b = []
    import math
    n = 36
    pts = []
    for i in range(n + 1):
        u = i / n
        px = x - 84 * s + u * 168 * s
        py = y - 26 * s - math.sin(u * math.pi * 2.2) * 15 * s
        pts.append((px, py))
    up = " L ".join("%.1f %.1f" % (px, py - 8 * s) for px, py in pts)
    dn = " L ".join("%.1f %.1f" % (px, py + 8 * s) for px, py in reversed(pts))
    b += [p("M %s L %s Z" % (up, dn), 0.42, DARK)]
    for i in range(3, n - 2, 4):
        px, py = pts[i]
        b += [line(px - 3 * s, py - 7 * s, px + 3 * s, py + 7 * s, 0.09, LIGHT)]
    # 首（右端）
    hx, hy = pts[-1]
    b += [p(f"M {hx-2*s} {hy-12*s} L {hx+12*s} {hy-16*s} L {hx+22*s} {hy-6*s} L {hx+20*s} {hy+4*s} L {hx+6*s} {hy+10*s} L {hx-2*s} {hy+9*s}", 0.44, DARK),
          line(hx + 8 * s, hy + 1 * s, hx + 20 * s, hy - 1 * s, 0.16, LIGHT),
          circ(hx + 9 * s, hy - 6 * s, 2.2 * s, 0.14, DARK),
          p(f"M {hx+2*s} {hy-14*s} L {hx-6*s} {hy-30*s} L {hx+4*s} {hy-26*s}", 0.30, DARK),
          p(f"M {hx+12*s} {hy-15*s} L {hx+28*s} {hy-24*s}", 0.14, LIGHT),
          p(f"M {hx+16*s} {hy+2*s} L {hx+30*s} {hy-4*s}", 0.12, LIGHT)]
    # 四足
    for i in (9, 21):
        px, py = pts[i]
        yb2 = py + 24 * s
        b += [p(f"M {px-5*s} {py+5*s} L {px-7*s} {yb2} L {px+6*s} {yb2} L {px+5*s} {py+5*s}", 0.18, DARK)]
        for j in (-7, 0, 6):
            b += [line(px + j * s, yb2, px + j * s - 3 * s, yb2 + 6 * s, 0.10, LIGHT)]
    # 背鬣
    for i in range(2, n - 4, 3):
        px, py = pts[i]
        b += [line(px, py - 8 * s, px - 3 * s, py - 15 * s, 0.10, LIGHT)]
    # 尾（左端分叉）
    tx, ty = pts[0]
    b += [p(f"M {tx} {ty-8*s} L {tx-15*s} {ty-16*s} L {tx-13*s} {ty-3*s}", 0.18, DARK),
          p(f"M {tx} {ty+8*s} L {tx-15*s} {ty+16*s} L {tx-13*s} {ty+3*s}", 0.18, DARK)]
    return b


def tai(x, y, s=1.0):
    """夏台：三级夯土台基，台上双柱架，前有阶。"""
    b = []
    for i, (hw, h) in enumerate(((52, 16), (44, 16), (34, 16))):
        yt = y - 16 * s - i * 16 * s
        b += [p(f"M {x-hw*s} {yt} L {x-hw*s+6*s} {yt-16*s} L {x+hw*s-6*s} {yt-16*s} L {x+hw*s} {yt} Z" if False else
                f"M {x-hw*s} {yt} L {x-hw*s+4*s} {yt-16*s} L {x+hw*s-4*s} {yt-16*s} L {x+hw*s} {yt} Z", 0.40, DARK)]
    # 阶
    for i in range(3):
        b += [line(x - 62 * s + i * 6 * s, y - i * 6 * s, x - 46 * s + i * 6 * s, y - i * 6 * s, 0.24, LIGHT)]
    # 台上柱与梁
    ytop = y - 48 * s
    b += [line(x - 16 * s, ytop, x - 16 * s, ytop - 34 * s, 0.30, DARK),
          line(x + 16 * s, ytop, x + 16 * s, ytop - 34 * s, 0.30, DARK),
          line(x - 26 * s, ytop - 34 * s, x + 26 * s, ytop - 34 * s, 0.34, DARK)]
    for i in range(4):
        b += [line(x - 26 * s + i * 17 * s, ytop - 34 * s, x - 26 * s + i * 17 * s, ytop - 22 * s, 0.12, LIGHT)]
    return b


def ge(x, y, s=1.0):
    """戈：长柲、横刃、下胡三穿、右内。"""
    b = []
    top = y - 138 * s
    b += [line(x, y, x, top, 0.30, DARK)]
    # 横刃（援）
    b += [p(f"M {x} {top+6*s} L {x+54*s} {top+2*s} L {x+54*s} {top-3*s} L {x} {top-6*s}", 0.38, DARK)]
    # 内（柲后短刃）
    b += [p(f"M {x} {top+5*s} L {x-16*s} {top+3*s} L {x-16*s} {top-3*s} L {x} {top-5*s}", 0.28, DARK)]
    # 胡（援下垂刃）与三穿
    b += [p(f"M {x} {top+6*s} L {x-1*s} {top+40*s} L {x+12*s} {top+38*s} L {x+12*s} {top+7*s}", 0.24, DARK)]
    for i in range(2):
        b += [circ(x + 6 * s, top + 20 * s + i * 11 * s, 2.0 * s, 0.10, LIGHT)]
    # 镦（下端）
    b += [p(f"M {x-4*s} {y} L {x-6*s} {y-12*s} L {x+6*s} {y-12*s} L {x+4*s} {y}", 0.26, DARK)]
    return b


def li_gu(x, y, s=1.0):
    """建鼓：横置鼓身，两端鼓面，木架承之，旁置双桴。"""
    b = []
    yt, yb = y - 96 * s, y - 22 * s
    # 鼓身
    b += [p(f"M {x-34*s} {yt} L {x+34*s} {yt} L {x+34*s} {yb} L {x-34*s} {yb} Z", 0.44, DARK)]
    # 两端鼓面（侧视椭圆弧）
    b += [p(f"M {x-34*s} {yt} Q {x-42*s} {(yt+yb)/2} {x-34*s} {yb}", 0.30, DARK),
          p(f"M {x+34*s} {yt} Q {x+42*s} {(yt+yb)/2} {x+34*s} {yb}", 0.30, DARK),
          p(f"M {x-34*s} {yt+10*s} L {x+34*s} {yt+10*s}", 0.14, LIGHT),
          p(f"M {x-34*s} {yb-10*s} L {x+34*s} {yb-10*s}", 0.14, LIGHT)]
    for i in range(4):
        b += [circ(x - 24 * s + i * 16 * s, yt + 10 * s, 2.0 * s, 0.08, LIGHT),
              circ(x - 24 * s + i * 16 * s, yb - 10 * s, 2.0 * s, 0.08, LIGHT)]
    # 木架
    b += [line(x - 30 * s, yb, x - 30 * s, yb + 4 * s, 0.20, DARK),
          p(f"M {x-44*s} {y} L {x-30*s} {yb+2*s} L {x-22*s} {yb+2*s} L {x-36*s} {y}", 0.26, DARK),
          p(f"M {x+44*s} {y} L {x+30*s} {yb+2*s} L {x+22*s} {yb+2*s} L {x+36*s} {y}", 0.26, DARK),
          line(x - 40 * s, y + 2 * s, x + 40 * s, y + 2 * s, 0.16, LIGHT)]
    # 双桴
    b += [p(f"M {x-78*s} {y-14*s} L {x-58*s} {y-58*s}", 0.22, DARK),
          circ(x - 78 * s, y - 14 * s, 3.2 * s, 0.20, DARK),
          p(f"M {x+78*s} {y-14*s} L {x+58*s} {y-58*s}", 0.22, DARK),
          circ(x + 78 * s, y - 14 * s, 3.2 * s, 0.20, DARK)]
    return b


def luo_rui(x, y, s=1.0):
    """洛汭：两水交汇，岸上五人立。"""
    b = []
    # 主河（横）与洛水（斜下）
    b += [p(f"M {x-104*s} {y-16*s} L {x+104*s} {y-6*s}", 0.34, DARK),
          p(f"M {x-104*s} {y-2*s} L {x+104*s} {y+8*s}", 0.34, DARK),
          p(f"M {x-30*s} {y-58*s} L {x-8*s} {y-2*s} L {x+8*s} {y-1*s}", 0.30, DARK),
          p(f"M {x-30*s} {y-58*s} L {x-22*s} {y-2*s}", 0.30, DARK)]
    # 岸线与五人
    b += [line(x - 46 * s, y - 8 * s, x + 52 * s, y - 4 * s, 0.16, LIGHT)]
    for i in range(5):
        px = x - 20 * s + i * 18 * s
        b += person(px, y - 6 * s, ht=44 * s, wd=13 * s)
    return b


FIGS = {
    "sh002-03a-gu-qi-luo": ("甘之战与洛汭", "启　一战、一失",
        [(li_gu, "战鼓"), (six_flags, "六军旗"), (luo_rui, "洛汭待五子")],
        "大战于甘，作《甘誓》，乃召六卿申之", "须于洛汭，作《五子之歌》", "二"),
    "sh002-04a-long-tai-ge": ("豢龙与夏台", "桀　祥瑞、囚、战",
        [(dragon, "天降二龙"), (tai, "夏台"), (ge, "鸣条之戈")],
        "天降龙二，有雌雄，孔甲不能食", "桀走鸣条，遂放而死", "二"),
}

BFIGS = {
    "sh002-03b-zheng-shi-shi": ("启", "争·誓·失",
        [("争", "有扈氏不服——第一个反对家天下的，是姒姓自家人。", "争"),
         ("誓", "数罪、奉天、立军法：用命赏于祖，不用命僇于社。", "誓"),
         ("失", "太康失国，五子须于洛汭。等人，是政权还在；等不到，才作歌。", "失")],
        "同姓不服，是第一道裂痕", "二"),
    "sh002-04b-de-pan-wang": ("桀", "德·畔·亡",
        [("德", "孔甲好方鬼神，事淫乱：把心思放在祥瑞上，治理就空了。", "德"),
         ("畔", "自孔甲以来诸侯多畔夏：亡因上推四世。", "畔"),
         ("亡", "囚汤而释之，汤修德而诸侯归。鸣条一败，夏亡。", "亡")],
        "末代之君，偿前代之债", "二"),
}

HDR = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="760" height="540" viewBox="0 0 760 540">\n'
FTR = '\n</svg>\n'


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, (title, sub, items, foot_text, quote, zh) in FIGS.items():
        open(os.path.join(OUT, key + ".svg"), "w", encoding="utf-8").write(HDR + mfig(title, sub, items, foot_text, quote, zh) + FTR)
        print("write", key)
    for key, (title, sub, rows, concl, zh) in BFIGS.items():
        open(os.path.join(OUT, key + ".svg"), "w", encoding="utf-8").write(HDR + bfig(title, sub, rows, concl, zh) + FTR)
        print("write", key)


if __name__ == "__main__":
    main()
