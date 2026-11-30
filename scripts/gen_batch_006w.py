# -*- coding: utf-8 -*-
"""秦始皇本纪 章二十二至二十五 八图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, p, line, circ, rect, DARK, LIGHT, RED, GOLD, tree, mountain)
from gen_batch_003x import jian_ce
from gen_batch_005z6 import yin_
from gen_batch_006x import gong, huang, jun_bei
from gen_batch_006y import huo, shu_jian, zhang, hu_fu
from gen_batch_006z import a_fang, keng, nu, shi_bei, miao, wen_che, xi_shu, kuai_ji

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def zhu_qi(x, y, s=1.0):
    """揭竿之旗：竹竿一条，布旗一角，下立戍卒二人。"""
    b = [line(x - 8 * s, y, x - 8 * s, y - 96 * s, 0.12, DARK),
         p(f"M {x-8*s} {y-96*s} L {x+34*s} {y-88*s} L {x+34*s} {y-56*s} L {x-8*s} {y-64*s} Z", 0.10, DARK),
         line(x + 2 * s, y - 84 * s, x + 24 * s, y - 80 * s, 0.05, LIGHT),
         line(x + 2 * s, y - 74 * s, x + 24 * s, y - 70 * s, 0.05, LIGHT)]
    for i in range(2):
        cx = x - 28 * s + i * 16 * s
        b.append(circ(cx, y - 44 * s, 4 * s, 0.09, DARK))
        b.append(p(f"M {cx-6*s} {y-40*s} L {cx-7*s} {y} L {cx+7*s} {y} L {cx+6*s} {y-40*s} Z", 0.08, DARK))
    b.append(line(x - 58 * s, y, x + 50 * s, y, 0.04, LIGHT))
    return b


def xie(x, y, s=1.0):
    """械：颈枷一副，两孔一板，旁有绳索。"""
    b = [rect(x - 24 * s, y - 64 * s, 48 * s, 12 * s, 0.10, DARK),
         rect(x - 24 * s, y - 52 * s, 12 * s, 30 * s, 0.08, DARK),
         rect(x + 12 * s, y - 52 * s, 12 * s, 30 * s, 0.08, DARK),
         p(f"M {x-10*s} {y-64*s} q {0} {6*s} {4*s} {8*s}", 0.05, LIGHT),
         circ(x + 2 * s, y - 58 * s, 2 * s, 0.06, LIGHT),
         # 绳
         p(f"M {x-30*s} {y-70*s} Q {x-14*s} {y-82*s} {x+2*s} {y-76*s}", 0.05, LIGHT),
         line(x - 60 * s, y, x + 60 * s, y, 0.04, LIGHT)]
    return b


def lu(x, y, s=1.0):
    """鹿：身、四足、颈、角。"""
    b = [p(f"M {x-34*s} {y-46*s} Q {x-10*s} {y-56*s} {x+14*s} {y-46*s} L {x+16*s} {y-24*s} L {x-32*s} {y-24*s} Z", 0.12, DARK),
         p(f"M {x+12*s} {y-46*s} L {x+24*s} {y-66*s}", 0.10, DARK),
         circ(x + 27 * s, y - 70 * s, 7 * s, 0.10, DARK),
         p(f"M {x+30*s} {y-76*s} L {x+44*s} {y-88*s}", 0.05, DARK),
         p(f"M {x+31*s} {y-74*s} L {x+28*s} {y-90*s}", 0.05, DARK),
         p(f"M {x+35*s} {y-78*s} L {x+40*s} {y-92*s}", 0.05, DARK),
         line(x - 30 * s, y - 24 * s, x - 30 * s, y, 0.06, DARK),
         line(x - 20 * s, y - 24 * s, x - 20 * s, y, 0.06, DARK),
         line(x + 8 * s, y - 24 * s, x + 8 * s, y, 0.06, DARK),
         line(x + 14 * s, y - 24 * s, x + 14 * s, y, 0.06, DARK),
         p(f"M {x-34*s} {y-46*s} L {x-44*s} {y-52*s}", 0.05, LIGHT),
         line(x - 58 * s, y, x + 58 * s, y, 0.04, LIGHT)]
    return b


def ma(x, y, s=1.0):
    """白马：身、厚颈、头、四足、鬃尾。"""
    b = [p(f"M {x-40*s} {y-38*s} Q {x-8*s} {y-50*s} {x+14*s} {y-40*s} L {x+18*s} {y-18*s} L {x-38*s} {y-18*s} Z", 0.11, DARK),
         p(f"M {x+14*s} {y-40*s} L {x+30*s} {y-66*s} L {x+44*s} {y-70*s} L {x+46*s} {y-56*s} L {x+24*s} {y-22*s} Z", 0.10, DARK),
         p(f"M {x+42*s} {y-72*s} L {x+58*s} {y-66*s} L {x+58*s} {y-58*s} L {x+42*s} {y-58*s} Z", 0.08, DARK),
         line(x + 46 * s, y - 74 * s, x + 44 * s, y - 82 * s, 0.05, DARK),
         line(x - 30 * s, y - 18 * s, x - 30 * s, y, 0.06, DARK),
         line(x - 12 * s, y - 18 * s, x - 12 * s, y, 0.06, DARK),
         line(x + 8 * s, y - 18 * s, x + 8 * s, y, 0.06, DARK),
         line(x + 16 * s, y - 18 * s, x + 16 * s, y, 0.06, DARK),
         p(f"M {x-40*s} {y-38*s} Q {x-54*s} {y-30*s} {x-50*s} {y-6*s}", 0.07, DARK),
         line(x - 60 * s, y, x + 60 * s, y, 0.04, LIGHT)]
    for i in range(4):
        b.append(line(x + 16 * s + i * 4 * s, y - 44 * s - i * 5 * s,
                      x + 26 * s + i * 4 * s, y - 54 * s - i * 5 * s, 0.05, DARK))
    return b


def bi(x, y, s=1.0):
    """史笔：笔杆斜出，笔头聚锋，旁置墨与研。"""
    b = [p(f"M {x-34*s} {y-26*s} L {x-30*s} {y-16*s} L {x+22*s} {y-56*s} L {x+18*s} {y-64*s} Z", 0.12, DARK),
         p(f"M {x+18*s} {y-64*s} L {x+34*s} {y-78*s} L {x+40*s} {y-70*s} L {x+22*s} {y-56*s} Z", 0.09, DARK),
         line(x + 24 * s, y - 62 * s, x + 33 * s, y - 72 * s, 0.05, LIGHT),
         p(f"M {x-46*s} {y-10*s} Q {x-46*s} {y-22*s} {x-34*s} {y-22*s} Q {x-22*s} {y-22*s} {x-22*s} {y-10*s} Z", 0.09, DARK),
         line(x - 44 * s, y - 15 * s, x - 24 * s, y - 15 * s, 0.05, LIGHT),
         line(x - 56 * s, y, x + 48 * s, y, 0.04, LIGHT)]
    return b


def pu(x, y, s=1.0):
    """世系谱：一线直下，旁生支系，节点如豆。"""
    b = [line(x, y - 96 * s, x, y, 0.08, DARK)]
    nodes = [(0, -90), (-26, -66), (26, -66), (-40, -40), (0, -40), (40, -40), (-50, -14), (0, -14), (50, -14)]
    for i, (dx, dy) in enumerate(nodes):
        b.append(circ(x + dx * s, y + dy * s, 3.4 * s, 0.08, DARK))
        if i:
            b.append(line(x + dx * s, y + dy * s, x + dx * s, y + dy * s + 10 * s, 0.05, LIGHT))
    b.append(line(x - 26 * s, y - 66 * s, x + 26 * s, y - 66 * s, 0.06, DARK))
    b.append(line(x - 40 * s, y - 40 * s, x + 40 * s, y - 40 * s, 0.06, DARK))
    b.append(line(x - 50 * s, y - 14 * s, x + 50 * s, y - 14 * s, 0.06, DARK))
    b.append(line(x - 62 * s, y, x + 62 * s, y, 0.04, LIGHT))
    return b


FIGS = {
    "sh006-22a-er-shi": ("复作阿房·揭竿之旗·材士教射", "二世诛公子与复作阿房　复役、戍卒、材士",
        [(lambda a, b: a_fang(a, b, 0.70), "复作阿房"), (zhu_qi, "揭竿"), (nu, "材士教射")],
        "今释阿房宫弗就，则是章先帝举事过也", "七月，戍卒陈胜等反故荆地，为「张楚」", "六"),

    "sh006-23a-zhang-han": ("章邯之军·械·鹿", "章邯与李斯之死　赦徒、五刑、指鹿",
        [(lambda a, b: hu_fu(a, b, 0.95), "章邯之军"), (xie, "械"), (lu, "鹿")],
        "郦山徒多，请赦之，授兵以击之", "持鹿献於二世，曰：「马也。」", "六"),

    "sh006-24a-wang-yi": ("望夷之宫·白马素车·天子玺", "望夷宫与子婴　逼宫、降轵道",
        [(lambda a, b: gong(a, b, 0.86), "望夷宫"), (ma, "白马素车"), (lambda a, b: yin_(a, b, 1.0), "天子玺")],
        "二世乃斋於望夷宫，欲祠泾，沈四白马", "子婴即系颈以组，白马素车，奉天子玺符，降轵道旁", "六"),

    "sh006-25a-tai-shi": ("史笔·简册·世系谱", "太史公曰　过秦、世系、赞",
        [(bi, "史笔"), (shu_jian, "过秦之简"), (pu, "世系")],
        "秦之先伯翳，尝有勋於唐虞之际，受土赐姓", "右秦襄公至二世，六百一十岁", "六"),
}


BFIGS = {
    "sh006-22b-er-shi": ("二世诛公子", "戮于杜·将闾三呼·天下始摇",
        [("杜", "六公子戮死于杜。宗室之血，先于天下之乱。", "杜"),
         ("三呼", "将闾曰「天乎！吾无罪」，昆弟三人流涕拔剑自杀。无罪而死，最伤人心。", "将闾"),
         ("复役", "释阿房弗就，是章先帝举事过也——于是复作阿房，赋敛益重。", "复作")],
        "宗室尽而人心散，役复起而天下反", "六"),

    "sh006-23b-zhang-han": ("章邯与李斯之死", "赦徒为兵·要市于外·五刑",
        [("赦徒", "周章兵数十万至戏，章邯请赦郦山徒，授兵击之。以刑徒为军，国之本已空。", "郦山徒"),
         ("要市", "「章邯因以三军之众要市于外，以谋其上」——兵在外而君在内，秦之信已亡。", "要市"),
         ("五刑", "去疾、劫自杀，李斯下狱就五刑；赵高为丞相，指鹿为马。", "五刑")],
        "兵可以救一时，不能救无信之国", "六"),

    "sh006-24b-wang-yi": ("望夷宫与子婴", "一玺·一车·四十六日",
        [("逼宫", "阎乐将卒入宫，射上幄坐帏。二世求为郡王、万户侯、黔首，皆不许，乃自杀。", "望夷"),
         ("立婴", "赵高立二世兄子婴为秦王，去帝号；以黔首葬二世于杜南宜春苑。", "子婴"),
         ("降轵", "子婴刺杀赵高，三族其家；为秦王四十六日，素车白马，系颈以组，降轵道旁。", "轵道")],
        "四十六日，是一个王朝最后的长度", "六"),

    "sh006-25b-tai-shi": ("太史公曰", "三世不悟·忌讳之禁·仁义不施",
        [("三世", "始皇足己不问，二世因而不改，子婴孤立无辅。三主惑而终身不悟。", "三主"),
         ("忌讳", "「秦俗多忌讳之禁，忠言未卒于口而身为戮没」——所以无人敢谏。", "忌讳"),
         ("过秦", "「仁义不施而攻守之势异也」。贾生之论，史公录之，是为一篇之断。", "仁义")],
        "亡国之君，非无忠臣，是无敢言之门", "六"),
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
