# -*- coding: utf-8 -*-
"""五帝本纪 六章 十二图（一人一章·一器一义）。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, DARK, LIGHT, RED, GOLD)

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


# ---- 器物原语 ----
def ding(x, y, s=1.0):
    """方鼎：口沿双线、双立耳、直腹、两足外撇。y 为足底。"""
    top, bot = y - 118 * s, y - 62 * s
    b = [line(x - 62 * s, top, x + 62 * s, top, 0.17, DARK),
         line(x - 58 * s, top + 5 * s, x + 58 * s, top + 5 * s, 0.10, DARK),
         p(f"M {x-58*s} {top+5*s} L {x-54*s} {bot} L {x+54*s} {bot} L {x+58*s} {top+5*s}", 0.16, DARK)]
    for dx in (-36, 36):
        b += [p(f"M {x+(dx-7)*s} {top} L {x+(dx-7)*s} {top-18*s} L {x+(dx+7)*s} {top-18*s} L {x+(dx+7)*s} {top}", 0.09, DARK)]
    for dx in (-44, 44):
        b += [p(f"M {x+(dx-6)*s} {bot} L {x+(dx+(11 if dx>0 else -11))*s} {y} L {x+(dx+(19 if dx>0 else -19))*s} {y} L {x+(dx+2)*s} {bot}", 0.16, DARK)]
    b += [line(x - 54 * s, top + 22 * s, x + 54 * s, top + 22 * s, 0.05, LIGHT),
          p(f"M {x-50*s} {top+28*s} L {x-25*s} {top+41*s} L {x} {top+28*s} L {x+25*s} {top+41*s} L {x+50*s} {top+28*s}", 0.04, LIGHT)]
    return b


def xuanji(x, y, s=1.0):
    """璇玑玉衡：双环玉璧 + 斜置窥管。y 为圆心。"""
    return [circ(x, y, 46 * s, 0.16, DARK), circ(x, y, 30 * s, 0.12, DARK), circ(x, y, 10 * s, 0.10, DARK),
            p(f"M {x-62*s} {y-26*s} L {x+46*s} {y+30*s}", 0.10, DARK),
            p(f"M {x-64*s} {y-38*s} L {x+44*s} {y+18*s}", 0.10, DARK),
            p(f"M {x-62*s} {y-40*s} L {x-62*s} {y-26*s}", 0.08, DARK),
            p(f"M {x+46*s} {y+16*s} L {x+46*s} {y+30*s}", 0.08, DARK)]


def guibiao(x, y, s=1.0):
    """圭表：横圭带刻度 + 立表 + 日影。y 为圭面。"""
    b = [line(x - 78 * s, y, x + 78 * s, y, 0.09, DARK),
         line(x - 78 * s, y + 14 * s, x + 78 * s, y + 14 * s, 0.09, DARK),
         p(f"M {x-78*s} {y} L {x-78*s} {y+14*s} M {x+78*s} {y} L {x+78*s} {y+14*s}", 0.09, DARK)]
    for k in range(-8, 9):
        b.append(line(x + k * 9 * s, y, x + k * 9 * s, y + (5 if k % 2 else 8) * s, 0.05, LIGHT))
    b += [line(x, y, x, y - 74 * s, 0.14, DARK),
          line(x - 5 * s, y - 74 * s, x + 5 * s, y - 74 * s, 0.10, DARK),
          line(x + 62 * s, y - 2 * s, x + 6 * s, y - 40 * s, 0.05, LIGHT),
          circ(x + 66 * s, y - 62 * s, 11 * s, 0.10, RED)]
    return b


def yue(x, y, s=1.0):
    """玉钺：刃在上、柄在下，刃身穿孔。y 为柄底。"""
    b = [line(x, y, x, y - 56 * s, 0.18, DARK),                       # 柄
         p(f"M {x-8*s} {y-52*s} L {x+8*s} {y-52*s} L {x+8*s} {y-6*s} L {x-8*s} {y-6*s} Z", 0.10, DARK),
         p(f"M {x-30*s} {y-56*s} L {x+30*s} {y-56*s} L {x+26*s} {y-98*s} L {x-26*s} {y-98*s} Z", 0.20, DARK),
         p(f"M {x-30*s} {y-56*s} Q {x} {y-44*s} {x+30*s} {y-56*s}", 0.20, DARK),  # 刃口弧
         circ(x, y - 78 * s, 6 * s, 0.10, DARK),
         line(x - 26 * s, y - 92 * s, x + 26 * s, y - 92 * s, 0.05, LIGHT)]
    return b



def cong(x, y, s=1.0):
    """玉琮：外方内圆，上下两节。y 为中心。"""
    b = [p(f"M {x-32*s} {y-50*s} L {x+32*s} {y-50*s} L {x+32*s} {y+50*s} L {x-32*s} {y+50*s} Z", 0.18, DARK),
         circ(x, y, 13 * s, 0.14, DARK),
         line(x - 32 * s, y, x + 32 * s, y, 0.08, DARK),
         line(x - 32 * s, y - 26 * s, x + 32 * s, y - 26 * s, 0.05, LIGHT),
         line(x - 32 * s, y + 26 * s, x + 32 * s, y + 26 * s, 0.05, LIGHT)]
    for dx in (-22, 22):
        for k in (-40, -14, 14, 40):
            b.append(line(x + dx * s, y + k * s, x + dx * s, y + (k + 10) * s, 0.04, LIGHT))
    return b



def bi(x, y, s=1.0):
    """苍璧：大圆环，谷纹。y 为圆心。"""
    b = [circ(x, y, 54 * s, 0.16, DARK), circ(x, y, 20 * s, 0.12, DARK)]
    for ang in range(0, 360, 40):
        import math
        r = 36 * s
        b.append(circ(x + r * math.cos(math.radians(ang)), y + r * math.sin(math.radians(ang)), 3.2 * s, 0.06, LIGHT))
    return b


def jian(x, y, s=1.0):
    """竹简：六枚竖简、双绳、字痕。y 为底。"""
    b = []
    for k in range(6):
        x0 = x - 42 * s + k * 14 * s
        b.append(p(f"M {x0} {y-104*s} L {x0+10*s} {y-104*s} L {x0+10*s} {y} L {x0} {y} Z", 0.10, DARK))
        for j in range(3):
            b.append(line(x0 + 3 * s, y - (86 - j * 26) * s, x0 + 7 * s, y - (86 - j * 26) * s, 0.04, LIGHT))
    b += [line(x - 44 * s, y - 84 * s, x + 40 * s, y - 84 * s, 0.06, LIGHT),
          line(x - 44 * s, y - 26 * s, x + 40 * s, y - 26 * s, 0.06, LIGHT)]
    return b


def gui(x, y, s=1.0):
    """日晷：圆盘、晷针、斜影、刻度。y 为底盘。"""
    import math
    b = [line(x - 72 * s, y, x + 72 * s, y, 0.16, DARK),
         line(x - 60 * s, y + 10 * s, x + 60 * s, y + 10 * s, 0.08, LIGHT),
         circ(x, y - 26 * s, 56 * s, 0.20, DARK),
         circ(x, y - 26 * s, 46 * s, 0.08, LIGHT),
         line(x, y - 26 * s, x, y - 82 * s, 0.20, DARK),
         line(x, y - 26 * s, x + 44 * s, y - 6 * s, 0.08, DARK),
         line(x, y - 26 * s, x - 40 * s, y - 50 * s, 0.06, LIGHT)]
    for ang in range(0, 360, 30):
        r1, r2 = 46 * s, 56 * s
        b.append(line(x + r1 * math.cos(math.radians(ang)), y - 26 * s + r1 * math.sin(math.radians(ang)),
                      x + r2 * math.cos(math.radians(ang)), y - 26 * s + r2 * math.sin(math.radians(ang)), 0.06, LIGHT))
    return b



def che(x, y, s=1.0):
    """彤车：双轮、窄舆、伞盖、辕。y 为轮底。"""
    wy = y - 26 * s
    b = []
    for dx in (-42, 42):
        b.append(circ(x + dx * s, wy, 24 * s, 0.20, DARK))
        b.append(circ(x + dx * s, wy, 6 * s, 0.08, DARK))
    b += [p(f"M {x-34*s} {wy-34*s} L {x+34*s} {wy-34*s} L {x+34*s} {wy-66*s} L {x-34*s} {wy-66*s} Z", 0.18, DARK),
          line(x - 34 * s, wy - 50 * s, x + 34 * s, wy - 50 * s, 0.05, LIGHT),
          p(f"M {x-58*s} {wy-66*s} Q {x} {wy-104*s} {x+58*s} {wy-66*s}", 0.20, DARK),
          line(x, wy - 100 * s, x, wy - 66 * s, 0.10, DARK),
          line(x + 34 * s, wy - 30 * s, x + 92 * s, wy - 16 * s, 0.14, DARK),
          line(x + 92 * s, wy - 16 * s, x + 92 * s, wy + 4 * s, 0.06, LIGHT)]
    return b



def lei(x, y, s=1.0):
    """耒耜：双线木柄、短踏木、大耜头。y 为土面。"""
    b = [p(f"M {x+34*s} {y-106*s} L {x+34*s} {y-96*s} L {x+4*s} {y-36*s} L {x+4*s} {y-46*s} Z", 0.14, DARK),
         p(f"M {x+48*s} {y-106*s} L {x+48*s} {y-96*s} L {x+18*s} {y-36*s} L {x+18*s} {y-46*s} Z", 0.14, DARK),
         line(x + 4 * s, y - 44 * s, x + 34 * s, y - 34 * s, 0.12, DARK),
         line(x + 18 * s, y - 44 * s, x + 50 * s, y - 34 * s, 0.12, DARK),
         p(f"M {x-44*s} {y+2*s} L {x+16*s} {y+2*s} L {x+10*s} {y-34*s} L {x-38*s} {y-34*s} Z", 0.22, DARK),
         p(f"M {x-44*s} {y+2*s} Q {x-14*s} {y+8*s} {x+16*s} {y+2*s}", 0.22, DARK),
         line(x - 6 * s, y - 28 * s, x + 12 * s, y - 28 * s, 0.06, LIGHT),
         line(x - 70 * s, y + 12 * s, x + 46 * s, y + 12 * s, 0.06, LIGHT),
         line(x - 52 * s, y + 20 * s, x + 24 * s, y + 20 * s, 0.04, LIGHT)]
    return b


def tao(x, y, s=1.0):
    """陶轮与陶罐：轮盘、轴、鼓腹罐。y 为底。"""
    b = [p(f"M {x-36*s} {y} L {x+36*s} {y} L {x+26*s} {y-20*s} L {x-26*s} {y-20*s} Z", 0.12, DARK),
         p(f"M {x-62*s} {y-34*s} Q {x} {y-46*s} {x+62*s} {y-34*s} Q {x} {y-22*s} {x-62*s} {y-34*s}", 0.22, DARK),
         line(x, y - 34 * s, x, y - 52 * s, 0.14, DARK),
         p(f"M {x-24*s} {y-52*s} L {x-30*s} {y-64*s} Q {x-34*s} {y-80*s} {x-22*s} {y-88*s} "
           f"L {x+22*s} {y-88*s} Q {x+34*s} {y-80*s} {x+30*s} {y-64*s} L {x+24*s} {y-52*s} Z", 0.22, DARK),
         line(x - 28 * s, y - 90 * s, x + 28 * s, y - 90 * s, 0.20, DARK),
         line(x - 24 * s, y - 96 * s, x + 24 * s, y - 96 * s, 0.10, DARK),
         p(f"M {x-46*s} {y-70*s} Q {x-30*s} {y-76*s} {x-20*s} {y-70*s}", 0.08, RED)]
    return b


def qin(x, y, s=1.0):
    """五弦琴：琴身、两端岳山、五弦、徽位。y 为底面。"""
    b = [p(f"M {x-76*s} {y} L {x+72*s} {y} L {x+72*s} {y-30*s} L {x-76*s} {y-30*s} Z", 0.22, DARK),
         p(f"M {x-76*s} {y-30*s} L {x-70*s} {y-44*s} L {x+72*s} {y-38*s} L {x+72*s} {y-30*s}", 0.18, DARK),
         p(f"M {x-70*s} {y-44*s} L {x+72*s} {y-38*s}", 0.14, DARK),
         p(f"M {x-62*s} {y-40*s} L {x-62*s} {y-6*s} L {x-54*s} {y-6*s} L {x-54*s} {y-40*s} Z", 0.16, DARK),
         p(f"M {x+50*s} {y-36*s} L {x+50*s} {y-6*s} L {x+58*s} {y-6*s} L {x+58*s} {y-36*s} Z", 0.16, DARK)]
    for k in range(5):
        b.append(line(x - 54 * s, y - (36 - k * 6) * s, x + 50 * s, y - (33 - k * 6) * s, 0.08, DARK))
    for k in (-36, -10, 16):
        b.append(circ(x + k * s, y - 20 * s, 2.4 * s, 0.04, DARK))
    return b


def dao_bi(x, y, s=1.0):
    """刀笔：书刀与笔。y 为底。"""
    b = [p(f"M {x-46*s} {y-10*s} L {x-10*s} {y-64*s} L {x+4*s} {y-52*s} L {x-32*s} {y+2*s} Z", 0.10, DARK),
         line(x - 46 * s, y - 10 * s, x - 52 * s, y - 20 * s, 0.07, DARK),
         line(x + 26 * s, y - 8 * s, x + 52 * s, y - 78 * s, 0.09, DARK),
         p(f"M {x+26*s} {y-8*s} L {x+18*s} {y-4*s} L {x+22*s} {y+2*s} L {x+30*s} {y-2*s} Z", 0.08, DARK),
         p(f"M {x+52*s} {y-78*s} L {x+58*s} {y-92*s} L {x+50*s} {y-88*s} Z", 0.07, RED)]
    return b


def tu(x, y, s=1.0):
    """舆图：卷轴、山川、界格。y 为底。"""
    b = [p(f"M {x-70*s} {y} L {x+70*s} {y} L {x+62*s} {y-96*s} L {x-62*s} {y-96*s} Z", 0.12, DARK),
         line(x - 70 * s, y, x - 62 * s, y - 96 * s, 0.06, LIGHT),
         line(x + 70 * s, y, x + 62 * s, y - 96 * s, 0.06, LIGHT),
         line(x - 20 * s, y - 96 * s, x - 20 * s, y, 0.04, LIGHT),
         line(x + 20 * s, y - 96 * s, x + 20 * s, y, 0.04, LIGHT),
         line(x - 62 * s, y - 56 * s, x + 62 * s, y - 56 * s, 0.04, LIGHT),
         p(f"M {x-46*s} {y-30*s} L {x-30*s} {y-58*s} L {x-14*s} {y-30*s}", 0.07, DARK),
         p(f"M {x+6*s} {y-26*s} Q {x+24*s} {y-44*s} {x+44*s} {y-30*s}", 0.06, DARK),
         p(f"M {x+30*s} {y-62*s} L {x+42*s} {y-84*s} L {x+54*s} {y-62*s}", 0.06, DARK)]
    return b


FIGS = [
    ("sh001-01a-ding-yue", "黄帝　宝鼎·玉钺·黄琮", "获宝鼎·振兵·礼地",
     [(ding, "得宝鼎，迎日推筴"), (yue, "修德振兵，习用干戈"), (cong, "有土德之瑞")],
     "黄帝　器以载政", "得鼎者得历"),
    ("sh001-01b-de-bing", "黄帝　修德·振兵·土德", "先兵后德，两战而后受尊",
     [("修德", "治五气，蓺五种，抚万民", "德"), ("振兵", "习用干戈，阪泉三战，涿鹿禽蚩尤", "兵"),
      ("土德", "取地之财而节用之，故号黄帝", "土")],
     "受命必在事后：德与功先立，名分后至", "节用水火材物"),
    ("sh001-02a-xuanji-bi", "颛顼　璇玑·苍璧·玉琮", "载时以象天·依鬼神以制义",
     [(xuanji, "载时以象天"), (bi, "絜诚以祭祀"), (cong, "依鬼神以制义")],
     "颛顼　六句德目，器其三", "日月所照，莫不砥属"),
    ("sh001-02b-jing-yuan", "颛顼　静渊·载时·絜诚", "无事迹而列德目，以气象见人",
     [("静渊", "静渊以有谋，疏通而知事", "渊"), ("载时", "养材以任地，载时以象天", "时"),
      ("絜诚", "治气以教化，絜诚以祭祀", "诚")],
     "四方砥属是德之效，非兵之效", "动静之物，大小之神"),
    ("sh001-03a-guibiao-li", "帝喾　圭表·历册·粟穗", "历日月而迎送之·取地之财而节用之",
     [(guibiao, "历日月而迎送之"), (jian, "明鬼神而敬事之"), (F.millet2, "抚教万民而利诲之")],
     "帝喾　以时授民，以节取地", "其动也时，其服也士"),
    ("sh001-03b-shi-zhong", "帝喾　普施·执中·知急", "八句排比，句句取中",
     [("普施", "普施利物，不于其身", "施"), ("执中", "溉执中而遍天下", "中"),
      ("知急", "顺天之义，知民之急", "急")],
     "中者两端皆到而不偏一隅", "日月所照，风雨所至"),
    ("sh001-04a-tongche-gui", "帝尧　彤车·日晷·玉瑞", "黄收纯衣，彤车乘白马·敬授民时",
     [(che, "彤车乘白马"), (gui, "敬授民时，四仲中星"), (bi, "揖五瑞，班瑞于群后")],
     "帝尧　车服以庸，授时为先", "其仁如天，其知如神"),
    ("sh001-04b-rang-xian", "帝尧　亲族·授时·让贤", "五试而后授，不以天下之病而利一人",
     [("亲族", "九族既睦，便章百姓", "族"), ("授时", "敬顺昊天，敬授民时", "时"),
      ("让贤", "终不以天下之病而利一人", "让")],
     "帝位不是家产，是天下的负担", "惟刑之静哉"),
    ("sh001-05a-li-tao-qin", "虞舜　耒耜·陶轮·五弦琴", "耕历山·陶河滨·尧赐琴",
     [(lei, "耕历山，历山之人皆让畔"), (tao, "陶河滨，器皆不苦窳"), (qin, "尧赐絺衣与琴")],
     "虞舜　三处民风之变，德之可验", "欲杀，不可得"),
    ("sh001-05b-xiao-ju-she", "虞舜　孝·举·摄", "孝可验，举可考，摄可试",
     [("孝", "父顽母嚚弟傲，而能和以孝", "验"), ("举", "举八恺八元，流四凶族", "进"),
      ("摄", "在璇玑玉衡以齐七政，五岁一巡狩", "试")],
     "天下明德皆自虞帝始", "舜让辟丹朱于南河之南"),
    ("sh001-06a-jian-bi-tu", "太史公曰　竹简·刀笔·舆图", "西至空桐，北过涿鹿，东渐于海，南浮江淮",
     [(jian, "《尚书》独载尧以来"), (dao_bi, "择其言尤雅者，著为本纪书首"), (tu, "余尝西至空桐，北过涿鹿")],
     "太史公曰　以脚证书，以雅定取", "非好学深思，心知其意"),
    ("sh001-06b-ze-ya", "太史公曰　择雅·存疑·知意", "七层自述，层层有界",
     [("择雅", "百家言黄帝，其文不雅驯", "雅"), ("存疑", "《书》缺有间，其轶时见于他说", "疑"),
      ("知意", "非好学深思，心知其意", "意")],
     "史家第一步是知道自己不知道", "不离古文者近是"),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, title, sub, items, foot, quote in FIGS:
        if key.split("-")[1].endswith("a"):
            body = mfig(title.split("　")[1], sub, items, foot, quote, "001")
            svg = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="760" height="540" viewBox="0 0 760 540">%s</svg>' % body
        else:
            body = bfig(title, sub, items, foot, "001")
            svg = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="760" height="540" viewBox="0 0 760 540">%s</svg>' % body
        open(os.path.join(OUT, key + ".svg"), "w", encoding="utf-8").write(svg)
        print("wrote", key)


if __name__ == "__main__":
    main()
