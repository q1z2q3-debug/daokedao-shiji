# -*- coding: utf-8 -*-
"""秦本纪 章九至章十 四图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain, person)
from gen_batch_001x import che
from gen_batch_005x import xi, you
from gen_batch_005y import ma

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def wu_gu(x, y, s=1.0):
    """五羖羊皮：横杆一张，五张黑羊皮并挂，皮具首角与四足。"""
    b = [line(x - 62 * s, y - 92 * s, x + 62 * s, y - 92 * s, 0.14, DARK),
         line(x - 62 * s, y - 92 * s, x - 62 * s, y - 78 * s, 0.06, LIGHT),
         line(x + 62 * s, y - 92 * s, x + 62 * s, y - 78 * s, 0.06, LIGHT)]
    for i in range(5):
        xx = x - 48 * s + i * 24 * s
        # 皮身：上窄下展，下缘作毛边
        b += [p(f"M {xx-8*s} {y-88*s} L {xx-11*s} {y-44*s} L {xx-7*s} {y-40*s} L {xx-2*s} {y-44*s} "
               f"L {xx+3*s} {y-38*s} L {xx+8*s} {y-44*s} L {xx+11*s} {y-44*s} L {xx+8*s} {y-88*s} Z", 0.16, DARK),
              # 首与角
              circ(xx, y - 90 * s, 4 * s, 0.10, DARK),
              p(f"M {xx-9*s} {y-94*s} Q {xx-14*s} {y-102*s} {xx-10*s} {y-106*s}", 0.08, DARK),
              p(f"M {xx+9*s} {y-94*s} Q {xx+14*s} {y-102*s} {xx+10*s} {y-106*s}", 0.08, DARK),
              # 四足
              line(xx - 9 * s, y - 46 * s, xx - 12 * s, y - 30 * s, 0.06, LIGHT),
              line(xx + 9 * s, y - 46 * s, xx + 12 * s, y - 30 * s, 0.06, LIGHT)]
    b += [line(x - 66 * s, y - 30 * s, x + 66 * s, y - 30 * s, 0.04, LIGHT)]
    return b


FIGS = {
    "sh005-09a-wu-gu-ying-jian": ("五羖羊皮·迎蹇叔之车·授政之玺", "穆公一　赎贤、迎贤、授政",
        [(wu_gu, "五羖羊皮"), (che, "厚币迎蹇叔"), (xi, "授之国政")],
        "请以五羖羊皮赎之", "语三日，缪公大说，授之国政", "五"),

    "sh005-10a-zhan-che-han-yuan": ("战车·岐下之马·赐酒之器", "穆公二　韩原之战、一马之赦",
        [(che, "韩原战车"), (ma, "岐下善马"), (you, "赐酒赦罪")],
        "与晋惠公夷吾合战于韩地", "君子不以畜产害人……乃皆赐酒而赦之", "五"),
}


BFIGS = {
    "sh005-09b-yu-wang-shu-xian": ("穆公一·五羖大夫", "虞亡·赎贤·授政·让贤",
        [("虞亡", "晋假道于虞以伐虢，虞君贪璧马之赂，国亡而百里傒为虏：贤臣之弃，自君之贪始。", "贪赂"),
         ("赎贤", "以五羖羊皮赎之，压价以免楚人生疑：一国之相，价五张皮。", "五羖"),
         ("授政让贤", "释囚与语三日，先解其责——「非子罪也」，再授国政；受政即让，荐「世莫知」之蹇叔。用人第一句，定其终身尽力与否。", "非子罪")],
        "得贤，然后可以言治", "五"),

    "sh005-10b-shu-su-yu-jin": ("穆公二·韩原", "输粟·背德·韩原·取河西",
        [("输粟", "晋旱请粟，公孙支曰「饥穰更事」，百里傒曰「百姓何罪」：粮给晋民，不给晋君。", "泛舟"),
         ("背德", "秦饥而晋谋「因其饥伐之」：恩怨两清，秦之名正。", "闭籴"),
         ("韩原取河西", "晋君弃军争利，马骛而败；三百食马者推锋争死，穆公脱围而生得晋君；归君不杀而得河西、得质子。胜而能收。", "三百人")],
        "施德于人，收名于国", "五"),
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
