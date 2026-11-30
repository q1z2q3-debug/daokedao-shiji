# -*- coding: utf-8 -*-
"""秦本纪 章二十一至章二十四 八图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain)
from gen_batch_001x import ding
from gen_batch_003x import jian_ce
from gen_batch_004y import city3

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def comet(x, y, s=1.0):
    """彗星：一头数尾，芒指一方。"""
    hx, hy = x + 34 * s, y - 66 * s
    b = [circ(hx, hy, 7 * s, 0.14, DARK),
         circ(hx, hy, 3 * s, 0.06, LIGHT)]
    for i in range(4):
        dx = -6 * s + i * 3.2 * s
        b += [p(f"M {hx-6*s} {hy+dx*0.5} Q {hx-40*s} {hy+14*s+dx} {hx-86*s} {hy+30*s+dx*1.6}", 0.10, DARK if i % 2 == 0 else LIGHT)]
    # 芒
    for i in range(5):
        ang = -0.7 + i * 0.35
        b.append(line(hx + 10 * s, hy - 4 * s, hx + 10 * s + 16 * s, hy - 4 * s + ang * 26 * s, 0.06, LIGHT))
    # 地平与星点
    b += [line(x - 66 * s, y, x + 66 * s, y, 0.05, LIGHT)]
    for pts in ((-58, -46), (-30, -74), (10, -88), (52, -40)):
        b.append(circ(x + pts[0] * s, y + pts[1] * s, 1.6 * s, 0.08, LIGHT))
    return b


def guan(x, y, s=1.0):
    """函谷之关：两山之间一门，门上有楼，关门半掩。"""
    b = [p(f"M {x-70*s} {y} L {x-40*s} {y} L {x-34*s} {y-70*s} L {x-52*s} {y-96*s} L {x-70*s} {y-66*s} Z", 0.10, LIGHT),
         p(f"M {x+70*s} {y} L {x+40*s} {y} L {x+34*s} {y-70*s} L {x+52*s} {y-96*s} L {x+70*s} {y-66*s} Z", 0.10, LIGHT)]
    # 关城
    b += [rect(x - 22 * s, y - 62 * s, 44 * s, 62 * s, 0.16, DARK),
          # 门洞
          p(f"M {x-10*s} {y} L {x-10*s} {y-34*s} Q {x} {y-44*s} {x+10*s} {y-34*s} L {x+10*s} {y} Z", 0.10, LIGHT),
          # 门楼
          p(f"M {x-32*s} {y-62*s} L {x-24*s} {y-76*s} L {x+24*s} {y-76*s} L {x+32*s} {y-62*s} Z", 0.14, DARK),
          line(x - 28 * s, y - 70 * s, x + 28 * s, y - 70 * s, 0.05, LIGHT),
          # 门枢（半掩之门）
          line(x - 10 * s, y - 34 * s, x - 4 * s, y, 0.08, LIGHT),
          line(x - 66 * s, y, x + 66 * s, y, 0.04, LIGHT)]
    return b


def yi_que(x, y, s=1.0):
    """伊阙：二山对峙如阙，伊水中流。"""
    b = [p(f"M {x-70*s} {y} L {x-64*s} {y-44*s} L {x-40*s} {y-84*s} L {x-18*s} {y} Z", 0.14, DARK),
         line(x - 54 * s, y - 24 * s, x - 30 * s, y - 54 * s, 0.05, LIGHT),
         line(x - 60 * s, y - 12 * s, x - 34 * s, y - 40 * s, 0.05, LIGHT),
         p(f"M {x+70*s} {y} L {x+64*s} {y-44*s} L {x+40*s} {y-84*s} L {x+18*s} {y} Z", 0.14, DARK),
         line(x + 54 * s, y - 24 * s, x + 30 * s, y - 54 * s, 0.05, LIGHT),
         line(x + 60 * s, y - 12 * s, x + 34 * s, y - 40 * s, 0.05, LIGHT)]
    # 伊水
    for i in range(3):
        yy = y - 8 * s + i * 6 * s
        b.append(p(f"M {x-14*s} {yy} Q {x} {yy-3*s} {x+14*s} {yy}", 0.08, DARK if i == 0 else LIGHT))
    b.append(line(x - 70 * s, y, x + 70 * s, y, 0.04, LIGHT))
    return b


def chang_ping(x, y, s=1.0):
    """长平之垒：两山夹谷，中筑壁垒，垒上立旗。"""
    b = [p(f"M {x-70*s} {y} L {x-66*s} {y-30*s} L {x-48*s} {y-70*s} L {x-24*s} {y} Z", 0.10, LIGHT),
         p(f"M {x+70*s} {y} L {x+66*s} {y-30*s} L {x+48*s} {y-70*s} L {x+24*s} {y} Z", 0.10, LIGHT),
         # 垒墙
         p(f"M {x-26*s} {y} L {x-26*s} {y-34*s} L {x-18*s} {y-34*s} L {x-18*s} {y-42*s} L {x-6*s} {y-42*s} L {x-6*s} {y-34*s} "
           f"L {x+6*s} {y-34*s} L {x+6*s} {y-42*s} L {x+18*s} {y-42*s} L {x+18*s} {y-34*s} L {x+26*s} {y-34*s} L {x+26*s} {y} Z", 0.16, DARK),
         # 旗
         line(x, y - 42 * s, x, y - 80 * s, 0.12, DARK),
         p(f"M {x} {y-80*s} L {x+22*s} {y-72*s} L {x} {y-64*s} Z", 0.10, GOLD),
         # 谷道
         p(f"M {x-24*s} {y-2*s} Q {x} {y-8*s} {x+24*s} {y-2*s}", 0.06, LIGHT)]
    return b


FIGS = {
    "sh005-21a-hui-xing-guan-yin": ("彗星之见·函谷之关·相邦之印", "昭襄王一　天变、扣王、置相",
        [(comet, "彗星见"), (guan, "楚王入秦"), (lambda a, b: yin_(a, b, 0.95), "穰侯为相")],
        "二年，彗星见", "十年，楚怀王入朝秦，秦留之。十二年，穰侯魏冉为相", "五"),

    "sh005-22a-yi-que-ying-du": ("伊阙双山·郢都之城·武安之印", "昭襄王二　破韩魏、拔郢、封君",
        [(yi_que, "伊阙"), (city3, "郢为南郡"), (lambda a, b: yin_(a, b, 0.95), "武安君")],
        "十四年，左更白起攻韩、魏于伊阙，斩首二十四万", "二十九年，白起攻楚，取郢为南郡……白起为武安君", "五"),

    "sh005-23a-chang-ping-jiu-ding": ("长平之垒·邯郸之城·九鼎入秦", "昭襄王三　坑赵、围邯、取鼎",
        [(chang_ping, "长平"), (city3, "邯郸"), (lambda a, b: ding(a, b, 0.80), "九鼎")],
        "大破赵于长平，四十余万尽杀之", "五十二年，周民东亡，其器九鼎入秦。周初亡", "五"),

    "sh005-24a-ying-xing-fen-feng": ("嬴姓之谱·西垂之山·赵城", "太史公曰　分封、为赵、终始",
        [(jian_ce, "嬴姓分封"), (mountain, "西垂"), (city3, "赵城")],
        "秦之先为嬴姓，其后分封，以国为姓", "秦以其先造父封赵城，为赵氏", "五"),
}


BFIGS = {
    "sh005-21b-zhao-wang-yi": ("昭襄王一", "彗星三见·扣楚怀王·五国至盐氏",
        [("天变", "二年彗星见，四年复见，十一年又见；日食昼晦。兵连之世，天象被读作人事。", "彗星"),
         ("扣王", "十年楚怀王入朝，秦留之；怀王走赵，赵不受，还秦而死。以会盟为饵，是秦之外交常态。", "留王"),
         ("五国", "十一年齐韩魏赵宋中山共攻秦，至盐氏而还；秦与韩魏河北、封陵以和。合纵至城下而止。", "盐氏")],
        "以会为取，以留为质", "五"),

    "sh005-22b-bai-qi-yi-que": ("昭襄王二", "伊阙之战·郢都之拔·西帝之号",
        [("伊阙", "白起斩首二十四万，虏公孙喜，拔五城：韩魏之精锐，一战而空。", "廿四万"),
         ("郢都", "取郢为南郡，楚王走；白起封武安君。楚之根本，自此在秦之南郡。", "南郡"),
         ("西帝", "十九年王为西帝，齐为东帝，皆复去之。称帝者先自去号，是试探天下。", "西帝")],
        "战在一役，势在十年", "五"),

    "sh005-23b-chang-ping-zhi-huo": ("昭襄王三", "长平之杀·邯郸之围·九鼎入秦",
        [("长平", "赵受上党，秦因攻赵；白起大破之，「四十余万尽杀之」。此数字之酷，古今少比。", "四十万"),
         ("邯郸", "五大夫陵攻邯郸不拔，王龁代之；白起以罪死。胜势之下，亦有不能攻之城。", "邯郸"),
         ("九鼎", "西周君献邑三十六、口三万；五十二年九鼎入秦，周初亡。鼎一入关，名分尽归。", "九鼎")],
        "杀人四十万，取鼎九尊", "五"),

    "sh005-24b-tai-shi-gong-yue": ("太史公曰", "嬴姓分封·造父赵城·秦以赵氏",
        [("分封", "「其后分封，以国为姓」，徐、郯、莒、终黎、运奄、菟裘、将梁、黄、江、修鱼、白冥、蜚廉、秦氏，皆嬴姓之支。", "十三氏"),
         ("赵城", "造父封赵城而为赵氏；恶来一支五世至非子，蒙赵城之姓。秦赵同出，而战国相攻最烈。", "同出"),
         ("终始", "本纪止于庄襄，始皇自有本纪。一篇之末，只记姓氏所自来，不记天下之归谁。", "嬴姓")],
        "同出而相攻，是史家最冷的一笔", "五"),
}


HDR = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="760" height="540" viewBox="0 0 760 540">\n'
FTR = '\n</svg>\n'


def yin_(x, y, s=1.0):
    """印（本章复用）：方印鼻钮，界面四格。"""
    b = [p(f"M {x-40*s} {y-10*s} L {x-40*s} {y-66*s} L {x+40*s} {y-66*s} L {x+40*s} {y-10*s} Z", 0.14, DARK),
         p(f"M {x-28*s} {y-66*s} L {x-28*s} {y-74*s} L {x+28*s} {y-74*s} L {x+28*s} {y-66*s} Z", 0.10, LIGHT),
         p(f"M {x-11*s} {y-74*s} Q {x-11*s} {y-88*s} {x} {y-88*s} Q {x+11*s} {y-88*s} {x+11*s} {y-74*s}", 0.10, DARK),
         line(x - 40 * s, y - 38 * s, x + 40 * s, y - 38 * s, 0.07, LIGHT),
         line(x, y - 66 * s, x, y - 10 * s, 0.07, LIGHT),
         circ(x - 20 * s, y - 52 * s, 4.5 * s, 0.05, LIGHT),
         circ(x + 20 * s, y - 52 * s, 4.5 * s, 0.05, LIGHT),
         circ(x - 20 * s, y - 26 * s, 4.5 * s, 0.05, LIGHT),
         circ(x + 20 * s, y - 26 * s, 4.5 * s, 0.05, LIGHT),
         line(x - 62 * s, y, x + 62 * s, y, 0.04, LIGHT)]
    return b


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
