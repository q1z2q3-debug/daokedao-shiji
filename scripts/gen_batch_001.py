# -*- coding: utf-8 -*-
"""SH001 五帝本纪（上）二图：图一宝鼎·璇玑·圭表；图二修德·授时·禅让。760×540。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, PAPER, INK, DARK, LIGHT, RED, SEAL, GOLD)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def ding(x, y, s=1.0):
    """方鼎：口沿双线、双立耳、直腹、四足外撇（足间留白要显）。y 为足底。"""
    top, bot = y - 118 * s, y - 62 * s
    b = [line(x - 62 * s, top, x + 62 * s, top, 0.17, DARK),
         line(x - 58 * s, top + 5 * s, x + 58 * s, top + 5 * s, 0.10, DARK),
         p(f"M {x-58*s} {top+5*s} L {x-54*s} {bot} L {x+54*s} {bot} L {x+58*s} {top+5*s}", 0.16, DARK)]
    for dx in (-36, 36):
        b += [p(f"M {x+(dx-7)*s} {top} L {x+(dx-7)*s} {top-18*s} L {x+(dx+7)*s} {top-18*s} L {x+(dx+7)*s} {top}", 0.09, DARK)]
    for dx in (-44, 44):
        b += [p(f"M {x+(dx-6)*s} {bot} L {x+(dx+(10 if dx>0 else -10))*s} {y} L {x+(dx+(10 if dx>0 else -10)+ (8 if dx>0 else -8))*s} {y} L {x+(dx+2)*s} {bot}", 0.16, DARK)]
    b += [line(x - 54 * s, top + 22 * s, x + 54 * s, top + 22 * s, 0.05, LIGHT),
          line(x - 50 * s, top + 28 * s, x - 26 * s, top + 40 * s, 0.04, LIGHT),
          line(x - 26 * s, top + 40 * s, x, top + 28 * s, 0.04, LIGHT),
          line(x, top + 28 * s, x + 26 * s, top + 40 * s, 0.04, LIGHT),
          line(x + 26 * s, top + 40 * s, x + 50 * s, top + 28 * s, 0.04, LIGHT)]
    return b


def xuanji(x, y, s=1.0):
    """璇玑玉衡：双环玉璧 + 斜置窥管。y 为圆心。"""
    return [circ(x, y, 46 * s, 0.16, DARK), circ(x, y, 30 * s, 0.12, DARK),
            circ(x, y, 10 * s, 0.10, DARK),
            # 窥管
            p(f"M {x-62*s} {y-26*s} L {x+46*s} {y+30*s}", 0.10, DARK),
            p(f"M {x-64*s} {y-38*s} L {x+44*s} {y+18*s}", 0.10, DARK),
            p(f"M {x-62*s} {y-40*s} L {x-62*s} {y-26*s}", 0.08, DARK),
            p(f"M {x+46*s} {y+16*s} L {x+46*s} {y+30*s}", 0.08, DARK),
            # 内环刻痕
            line(x - 22 * s, y - 20 * s, x - 14 * s, y - 26 * s, 0.04, LIGHT),
            line(x + 18 * s, y - 24 * s, x + 26 * s, y - 18 * s, 0.04, LIGHT)]


def guibiao(x, y, s=1.0):
    """圭表：横圭带刻度 + 立表 + 日影斜线 + 日轮。y 为圭面。"""
    b = [p(f"M {x-84*s} {y} L {x+84*s} {y} L {x+84*s} {y+16*s} L {x-84*s} {y+16*s} Z", 0.10, LIGHT),
         line(x - 84 * s, y, x + 84 * s, y, 0.09, DARK),
         line(x - 84 * s, y + 16 * s, x + 84 * s, y + 16 * s, 0.09, DARK)]
    for k in range(-8, 9):
        b.append(line(x + k * 9 * s, y, x + k * 9 * s, y + (6 if k % 2 else 9) * s, 0.05, LIGHT))
    b += [line(x, y, x, y - 74 * s, 0.14, DARK),                      # 表
          line(x - 5 * s, y, x + 5 * s, y, 0.08, DARK),
          p(f"M {x} {y-74*s} L {x+62*s} {y}", 0.06, LIGHT),           # 影
          circ(x - 52 * s, y - 86 * s, 12 * s, 0.09, RED)]            # 日
    return b


def fig001a():
    return mfig("五帝　宝鼎·璇玑·圭表", "获宝鼎，迎日推筴；在璇玑玉衡，以齐七政",
                [(lambda x, y: [line(x - 84, y + 40, x + 84, y + 40, 0.10, LIGHT)] + ding(x, y + 40, 0.95), "获宝鼎"),
                 (xuanji, "璇玑玉衡"),
                 (lambda x, y: guibiao(x, y + 18, 0.92), "圭表测影")],
                "图一 · 五帝本纪　宝鼎·璇玑·圭表", "迎日推筴，以齐七政。", "001")


def fig001b():
    return bfig("五帝　修德·授时·禅让", "修德振兵，敬授民时，不以天下之病而利一人",
                [("修德", "先兵后德，事功之外另立一根骨", "德"),
                 ("授时", "观象、定气、授农时，是「天子」最早的职分", "时"),
                 ("禅让", "帝位是天下的负担，能担者担之", "让")],
                "五帝之年不可考，故不编年而列德；此亦史法。", "001")


FIGS = [("sh001a-wu-di", fig001a), ("sh001b-de-shi", fig001b)]


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, fn in FIGS:
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 540" '
               'width="760" height="540">\n' + fn() + "\n</svg>\n")
        open(os.path.join(OUT, key + ".svg"), "w", encoding="utf-8").write(svg)
        print("wrote", key)


if __name__ == "__main__":
    main()
