# -*- coding: utf-8 -*-
"""秦本纪 章十一至章十二 四图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain)
from gen_batch_001x import che
from gen_batch_005x import xi, ge

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def niu(x, y, s=1.0):
    """牛：侧立，方躯短颈低首，双角自额上出，四粗足。"""
    b = [# 躯（方而厚）
         p(f"M {x-8*s} {y-40*s} L {x-8*s} {y-64*s} L {x+30*s} {y-64*s} L {x+34*s} {y-52*s} L {x+30*s} {y-40*s} Z", 0.20, DARK),
         # 颈：自躯左前下斜
         p(f"M {x-8*s} {y-64*s} L {x-8*s} {y-42*s} L {x-30*s} {y-46*s} L {x-34*s} {y-62*s} Z", 0.16, DARK),
         # 首：接颈端，口鼻向下
         p(f"M {x-34*s} {y-62*s} L {x-30*s} {y-46*s} L {x-50*s} {y-40*s} L {x-56*s} {y-54*s} L {x-44*s} {y-64*s} Z", 0.18, DARK),
         # 双角：自额上分向外上
         p(f"M {x-52*s} {y-58*s} Q {x-64*s} {y-66*s} {x-66*s} {y-78*s}", 0.12, DARK),
         p(f"M {x-42*s} {y-64*s} Q {x-38*s} {y-78*s} {x-44*s} {y-86*s}", 0.12, DARK),
         circ(x - 46 * s, y - 54 * s, 2.6 * s, 0.10, DARK),
         line(x - 52 * s, y - 46 * s, x - 44 * s, y - 44 * s, 0.04, LIGHT),
         # 四足
         line(x - 4 * s, y - 40 * s, x - 6 * s, y, 0.16, DARK),
         line(x + 10 * s, y - 40 * s, x + 10 * s, y, 0.16, DARK),
         line(x + 22 * s, y - 40 * s, x + 20 * s, y, 0.16, DARK),
         line(x + 32 * s, y - 44 * s, x + 34 * s, y, 0.16, DARK),
         # 尾
         line(x + 30 * s, y - 60 * s, x + 40 * s, y - 32 * s, 0.08, DARK),
         line(x - 68 * s, y, x + 46 * s, y, 0.06, LIGHT)]
    return b


def jin_gu(x, y, s=1.0):
    """金鼓：鼓一面（侧立，双面蒙皮，下有架），钲一具（甬柄、钟体、枚）。"""
    b = [# 鼓身
         p(f"M {x-52*s} {y-46*s} Q {x-56*s} {y-70*s} {x-36*s} {y-72*s} L {x-20*s} {y-72*s} "
           f"Q {x-4*s} {y-70*s} {x-4*s} {y-46*s} Q {x-4*s} {y-26*s} {x-20*s} {y-26*s} L {x-36*s} {y-26*s} "
           f"Q {x-56*s} {y-28*s} {x-52*s} {y-46*s} Z", 0.22, DARK),
         # 两面蒙皮
         p(f"M {x-44*s} {y-68*s} Q {x-48*s} {y-46*s} {x-44*s} {y-30*s}", 0.10, DARK),
         p(f"M {x-16*s} {y-68*s} Q {x-12*s} {y-46*s} {x-16*s} {y-30*s}", 0.10, DARK),
         # 鼓钉
         circ(x - 38 * s, y - 58 * s, 1.8 * s, 0.06, LIGHT),
         circ(x - 30 * s, y - 58 * s, 1.8 * s, 0.06, LIGHT),
         circ(x - 24 * s, y - 58 * s, 1.8 * s, 0.06, LIGHT),
         circ(x - 38 * s, y - 38 * s, 1.8 * s, 0.06, LIGHT),
         circ(x - 30 * s, y - 38 * s, 1.8 * s, 0.06, LIGHT),
         circ(x - 24 * s, y - 38 * s, 1.8 * s, 0.06, LIGHT),
         # 架
         line(x - 40 * s, y - 26 * s, x - 44 * s, y, 0.10, DARK),
         line(x - 18 * s, y - 26 * s, x - 14 * s, y, 0.10, DARK)]
    # 钲：甬柄、钟体、枚
    b += [line(x + 26 * s, y - 96 * s, x + 26 * s, y - 78 * s, 0.14, DARK),
          p(f"M {x+16*s} {y-78*s} L {x+36*s} {y-78*s} L {x+44*s} {y-30*s} L {x+8*s} {y-30*s} Z", 0.20, DARK),
          line(x + 6 * s, y - 34 * s, x + 46 * s, y - 34 * s, 0.12, DARK),
          line(x + 12 * s, y - 74 * s, x + 40 * s, y - 74 * s, 0.05, LIGHT),
          circ(x + 20 * s, y - 66 * s, 2.2 * s, 0.08, DARK),
          circ(x + 32 * s, y - 66 * s, 2.2 * s, 0.08, DARK),
          circ(x + 20 * s, y - 52 * s, 2.2 * s, 0.08, DARK),
          circ(x + 32 * s, y - 52 * s, 2.2 * s, 0.08, DARK),
          line(x - 62 * s, y, x + 50 * s, y, 0.06, LIGHT)]
    return b


def cong_si(x, y, s=1.0):
    """从死之圹：封土一丘，圹门在下，三良立其侧，黄鸟在上。"""
    b = [# 封土（梯形）
         p(f"M {x-56*s} {y-22*s} L {x-24*s} {y-66*s} L {x+24*s} {y-66*s} L {x+56*s} {y-22*s} Z", 0.10, LIGHT),
         line(x - 56 * s, y - 22 * s, x + 56 * s, y - 22 * s, 0.12, DARK),
         # 圹门
         p(f"M {x-14*s} {y-22*s} L {x-14*s} {y-50*s} L {x+14*s} {y-50*s} L {x+14*s} {y-22*s} Z", 0.16, DARK),
         # 阶
         line(x - 10 * s, y - 40 * s, x + 10 * s, y - 40 * s, 0.04, LIGHT),
         line(x - 10 * s, y - 30 * s, x + 10 * s, y - 30 * s, 0.04, LIGHT),
         line(x - 62 * s, y, x + 62 * s, y, 0.06, LIGHT)]
    # 三良：首、身、足（立于圹右）
    for i, dx in enumerate((20, 36, 52)):
        b += [circ(x + dx * s, y - 44 * s, 4 * s, 0.10, DARK),
              p(f"M {x+(dx-5)*s} {y-39*s} L {x+(dx+5)*s} {y-39*s} L {x+(dx+3)*s} {y-8*s} L {x+(dx-3)*s} {y-8*s} Z", 0.10, DARK),
              line(x + (dx - 3) * s, y - 8 * s, x + dx * s, y, 0.06, LIGHT),
              line(x + (dx + 3) * s, y - 8 * s, x + dx * s, y, 0.06, LIGHT)]
    # 黄鸟（左上）
    b += [p(f"M {x-46*s} {y-80*s} Q {x-40*s} {y-92*s} {x-28*s} {y-88*s} Q {x-32*s} {y-80*s} {x-42*s} {y-76*s} Z", 0.10, DARK),
          circ(x + -42 * s, y - 88 * s, 3 * s, 0.08, DARK),
          p(f"M {x-40*s} {y-88*s} L {x-32*s} {y-86*s}", 0.06, LIGHT)]
    return b


FIGS = {
    "sh005-11a-xian-gao-niu-shi": ("弦高十二牛·秦师之车·肴阨之戈", "穆公三　犒师、远袭、伏击",
        [(niu, "弦高十二牛"), (che, "秦师东袭"), (ge, "肴阨之伏")],
        "持十二牛将卖之周，见秦兵……以牛十二劳军士", "遮秦兵于肴，击之，大破秦军", "五"),

    "sh005-12a-jin-gu-shi-er-guo": ("金鼓·十二国之玺·从死之圹", "穆公四　霸西戎、益国十二、从死百七十七",
        [(jin_gu, "天子贺金鼓"), (xi, "益国十二"), (cong_si, "从死百七十七")],
        "天子使召公过贺缪公以金鼓", "从死者百七十七人……秦人哀之，为作歌黄鸟", "五"),
}


BFIGS = {
    "sh005-11b-ku-shi-yao-bai": ("穆公三·纳重耳与肴之败", "哭师·肴败·素服郊迎",
        [("哭师", "二老不阻君军，只哭其子；不咒其败，只断其地——「汝军即败，必于肴阨矣」。识势者不尚空言。", "肴阨"),
         ("肴败", "弦高十二牛退千里之师，秦师灭滑而还；晋襄公墨衰绖遮击，秦军无一人得脱。败在信息，不在勇。", "无一人脱"),
         ("郊迎", "三将归，穆公素服郊迎而哭：「孤以不用百里傒、蹇叔言以辱三子。」不罚败将，先责己，故能再举。", "素服")],
        "败而能认，认而能用其败将", "五"),

    "sh005-12b-you-yu-ba-rong": ("穆公四·由余与霸西戎", "由余·女乐·霸西戎·黄鸟",
        [("由余", "「使人为之，亦苦民矣」；「此乃中国所以乱也」——最锋利的批评，出自不在局中的外人。", "苦民"),
         ("女乐", "遗女乐二八以夺戎王之志，为由余请以疏其间：不以兵取贤，而以乐夺其君。", "二八"),
         ("霸西戎", "用由余谋，益国十二，开地千里，天子贺以金鼓；而死后百七十七人从死，三良在焉。功与酷，同出一手。", "百七十七")],
        "东服强晋，西霸戎夷，死而弃民", "五"),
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
