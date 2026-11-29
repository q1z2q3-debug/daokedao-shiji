# -*- coding: utf-8 -*-
"""周本纪 章一至章五 十图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD, wall_city, mountain, person, bird)
from gen_batch_003x import jian_ce
from gen_batch_003z import ju_qiao, yue2

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def ju_ji(x, y, s=1.0):
    """巨人迹：足掌成廓，五指在掌上缘，前后二印。"""
    b = []
    for dx, dy, sc in ((0, 0, 1.0), (30, -16, 0.66)):
        b += [p(f"M {x+dx*s-15*sc*s} {y+dy*s-38*sc*s} "
                f"C {x+dx*s-26*sc*s} {y+dy*s-16*sc*s} {x+dx*s-20*sc*s} {y+dy*s} {x+dx*s} {y+dy*s} "
                f"C {x+dx*s+20*sc*s} {y+dy*s} {x+dx*s+26*sc*s} {y+dy*s-16*sc*s} {x+dx*s+15*sc*s} {y+dy*s-38*sc*s} "
                f"C {x+dx*s+10*sc*s} {y+dy*s-52*sc*s} {x+dx*s-10*sc*s} {y+dy*s-52*sc*s} {x+dx*s-15*sc*s} {y+dy*s-38*sc*s} Z", 0.34, DARK)]
        for i, oy in enumerate((-2, -5, -6.5, -6, -3)):
            b += [circ(x + dx * s + (-12 + i * 6) * sc * s, y + dy * s + (oy - 46) * sc * s, 3.2 * sc * s, 0.12, DARK)]
    return b


def bing_shang(x, y, s=1.0):
    """冰上鸟翼：俯视之鸟，双翼展开覆于襁褓。"""
    b = [line(x - 62 * s, y, x + 62 * s, y, 0.16, DARK),
         p(f"M {x-50*s} {y-12*s} L {x+50*s} {y-16*s} L {x+56*s} {y-2*s} L {x-44*s} {y} Z", 0.12, LIGHT),
         # 襁褓
         p(f"M {x-15*s} {y-22*s} Q {x-20*s} {y-6*s} {x-6*s} {y-4*s} L {x+6*s} {y-4*s} Q {x+20*s} {y-6*s} {x+15*s} {y-22*s} Q {x} {y-30*s} {x-15*s} {y-22*s} Z", 0.18, DARK),
         # 鸟身
         p(f"M {x-9*s} {y-24*s} Q {x-12*s} {y-56*s} {x} {y-64*s} Q {x+12*s} {y-56*s} {x+9*s} {y-24*s} Z", 0.16, DARK),
         circ(x, y - 72 * s, 7 * s, 0.30, DARK),
         p(f"M {x+7*s} {y-72*s} L {x+18*s} {y-70*s} L {x+7*s} {y-66*s}", 0.18, DARK),
         # 双翼（展开，覆于襁褓之上）
         p(f"M {x-9*s} {y-56*s} C {x-42*s} {y-60*s} {x-62*s} {y-40*s} {x-56*s} {y-20*s} C {x-40*s} {y-14*s} {x-18*s} {y-26*s} {x-12*s} {y-38*s} Z", 0.26, DARK),
         p(f"M {x+9*s} {y-56*s} C {x+42*s} {y-60*s} {x+62*s} {y-40*s} {x+56*s} {y-20*s} C {x+40*s} {y-14*s} {x+18*s} {y-26*s} {x+12*s} {y-38*s} Z", 0.26, DARK),
         # 尾
         p(f"M {x-6*s} {y-30*s} L {x} {y-16*s} L {x+6*s} {y-30*s}", 0.14, DARK)]
    for i in range(3):
        b += [p(f"M {x-30*s+i*4*s} {y-52*s} L {x-46*s+i*4*s} {y-30*s}", 0.06, LIGHT),
              p(f"M {x+30*s-i*4*s} {y-52*s} L {x+46*s-i*4*s} {y-30*s}", 0.06, LIGHT)]
    return b


def sui(x, y, s=1.0):
    """稷穗：直茎结穗，穗粒成串下垂，颖芒短刺。"""
    b = [line(x, y, x, y - 104 * s, 0.22, DARK)]
    # 穗轴
    b += [p(f"M {x} {y-104*s} C {x-10*s} {y-118*s} {x-16*s} {y-126*s} {x-18*s} {y-140*s}", 0.18, DARK)]
    # 穗粒
    for i in range(7):
        yy = y - 108 * s - i * 5 * s
        xx = x - i * 2.6 * s
        b += [p(f"M {xx-4*s} {yy} Q {xx} {yy-6*s} {xx+4*s} {yy} Q {xx} {yy+6*s} {xx-4*s} {yy} Z", 0.10, DARK)]
    # 颖芒
    for i in range(5):
        yy = y - 110 * s - i * 6 * s
        xx = x - i * 2.4 * s
        b += [p(f"M {xx} {yy-4*s} L {xx-7*s} {yy-12*s}", 0.05, LIGHT)]
    # 叶与根
    b += [p(f"M {x} {y-56*s} Q {x-22*s} {y-64*s} {x-30*s} {y-42*s}", 0.08, LIGHT),
          p(f"M {x} {y-40*s} Q {x+20*s} {y-46*s} {x+28*s} {y-28*s}", 0.08, LIGHT),
          line(x - 24 * s, y, x + 24 * s, y, 0.10, LIGHT)]
    return b


def zhou(x, y, s=1.0):
    """舟：船身、桅、桨，鱼跃于侧。"""
    b = [p(f"M {x-52*s} {y-6*s} C {x-40*s} {y+4*s} {x+40*s} {y+4*s} {x+52*s} {y-6*s} L {x+38*s} {y-24*s} L {x-38*s} {y-24*s} Z", 0.28, DARK),
         line(x - 38 * s, y - 24 * s, x + 38 * s, y - 24 * s, 0.10, DARK),
         line(x, y - 24 * s, x, y - 74 * s, 0.16, DARK),
         p(f"M {x} {y-70*s} Q {x-18*s} {y-84*s} {x-34*s} {y-76*s}", 0.10, LIGHT),
         p(f"M {x+40*s} {y-14*s} L {x+58*s} {y-48*s}", 0.12, LIGHT),
         p(f"M {x-14*s} {y-40*s} Q {x-2*s} {y-56*s} {x+12*s} {y-42*s} Q {x-2*s} {y-34*s} {x-14*s} {y-40*s} Z", 0.12, LIGHT)]
    return b


def che_zhu(x, y, s=1.0):
    """木主之车：双轮、舆、中立木主。"""
    b = [circ(x - 30 * s, y - 14 * s, 15 * s, 0.18, DARK),
         circ(x + 30 * s, y - 14 * s, 15 * s, 0.18, DARK),
         line(x - 30 * s, y - 14 * s, x + 30 * s, y - 14 * s, 0.10, LIGHT),
         line(x - 46 * s, y - 30 * s, x + 46 * s, y - 30 * s, 0.16, DARK),
         p(f"M {x-34*s} {y-30*s} L {x-30*s} {y-52*s} L {x+30*s} {y-52*s} L {x+34*s} {y-30*s}", 0.12, DARK),
         # 木主
         p(f"M {x-11*s} {y-52*s} L {x-11*s} {y-104*s} L {x+11*s} {y-104*s} L {x+11*s} {y-52*s}", 0.24, DARK),
         line(x - 6 * s, y - 92 * s, x + 6 * s, y - 92 * s, 0.06, LIGHT),
         line(x - 6 * s, y - 82 * s, x + 6 * s, y - 82 * s, 0.06, LIGHT),
         line(x - 16 * s, y - 56 * s, x + 16 * s, y - 56 * s, 0.10, DARK)]
    return b


def bai_mao(x, y, s=1.0):
    """白旄：长杆、白旄、垂缨（杆高收至一百二十）。"""
    b = [line(x - 14 * s, y, x - 14 * s, y - 118 * s, 0.20, DARK),
         p(f"M {x-14*s} {y-112*s} C {x+4*s} {y-124*s} {x+32*s} {y-122*s} {x+46*s} {y-104*s} "
           f"C {x+32*s} {y-88*s} {x+4*s} {y-92*s} {x-14*s} {y-98*s} Z", 0.24, DARK),
         p(f"M {x-14*s} {y-112*s} L {x+6*s} {y-108*s}", 0.06, LIGHT)]
    for i in range(3):
        b += [p(f"M {x+8*s} {y-(104-i*7)*s} L {x+34*s} {y-(100-i*7)*s}", 0.05, LIGHT)]
    b += [p(f"M {x-14*s} {y-100*s} Q {x-28*s} {y-94*s} {x-26*s} {y-78*s}", 0.06, LIGHT)]
    return b


def tian_pan(x, y, s=1.0):
    """让畔之田：垄沟、田界土埂、二人揖让。"""
    b = []
    for i in range(4):
        yy = y - 10 * s - i * 14 * s
        b += [line(x - 56 * s, yy, x + 56 * s, yy, 0.08, LIGHT)]
    for i in range(5):
        xx = x - 56 * s + i * 28 * s
        b += [line(xx, y - 10 * s, xx + 6 * s, y - 52 * s, 0.06, LIGHT)]
    # 田界土埂
    b += [line(x, y - 4 * s, x, y - 58 * s, 0.22, DARK),
          p(f"M {x-12*s} {y-6*s} Q {x} {y-14*s} {x+12*s} {y-6*s}", 0.16, DARK)]
    # 二人揖让
    b += list(person(x - 30 * s, y - 58 * s, 54 * s, 14 * s))
    b += list(person(x + 30 * s, y - 58 * s, 54 * s, 14 * s))
    b += [line(x - 8 * s, y - 78 * s, x + 8 * s, y - 78 * s, 0.06, LIGHT)]
    return b


def yu_men(x, y, s=1.0):
    """羑里之门：双阙夹门，门内一枷。"""
    b = []
    for dx in (-52, 52):
        b += [p(f"M {x+(dx-14)*s} {y} L {x+(dx-14)*s} {y-86*s} L {x+(dx+14)*s} {y-86*s} L {x+(dx+14)*s} {y}", 0.24, DARK)]
    b += [line(x - 8 * s, y - 120 * s, x + 8 * s, y - 120 * s, 0.14, DARK),
          line(x, y - 120 * s, x, y - 96 * s, 0.10, DARK),
          p(f"M {x-28*s} {y} L {x-28*s} {y-92*s} L {x+28*s} {y-92*s} L {x+28*s} {y}", 0.10, LIGHT)]
    # 枷：二板夹颈
    b += [p(f"M {x-22*s} {y-30*s} L {x+22*s} {y-30*s} L {x+22*s} {y-44*s} L {x-22*s} {y-44*s} Z", 0.20, DARK),
          p(f"M {x-22*s} {y-56*s} L {x+22*s} {y-56*s} L {x+22*s} {y-70*s} L {x-22*s} {y-70*s} Z", 0.20, DARK),
          circ(x, y - 45 * s, 6 * s, 0.14, DARK)]
    return b


def city2(x, y, s=1.0):
    """城郭：环垣带雉堞，内起二室屋，中为门。"""
    b = [p(f"M {x-70*s} {y-8*s} L {x-70*s} {y-64*s} L {x-64*s} {y-64*s} L {x-64*s} {y-74*s} "
           f"L {x-54*s} {y-74*s} L {x-54*s} {y-64*s} L {x-40*s} {y-64*s} L {x-40*s} {y-74*s} "
           f"L {x-30*s} {y-74*s} L {x-30*s} {y-64*s} L {x+30*s} {y-64*s} L {x+30*s} {y-74*s} "
           f"L {x+40*s} {y-74*s} L {x+40*s} {y-64*s} L {x+54*s} {y-64*s} L {x+54*s} {y-74*s} "
           f"L {x+64*s} {y-74*s} L {x+64*s} {y-64*s} L {x+70*s} {y-64*s} L {x+70*s} {y-8*s}", 0.26, DARK),
         line(x - 70 * s, y - 8 * s, x + 70 * s, y - 8 * s, 0.16, DARK)]
    # 门
    b += [p(f"M {x-14*s} {y-8*s} L {x-14*s} {y-40*s} L {x+14*s} {y-40*s} L {x+14*s} {y-8*s}", 0.12, DARK),
          line(x, y - 40 * s, x, y - 8 * s, 0.06, LIGHT)]
    # 内室屋
    for dx in (-40, 40):
        b += [p(f"M {x+dx*s-20*s} {y-64*s} L {x+dx*s} {y-88*s} L {x+dx*s+20*s} {y-64*s}", 0.14, LIGHT),
              line(x + dx * s - 16 * s, y - 64 * s, x + dx * s - 16 * s, y - 44 * s, 0.06, LIGHT),
              line(x + dx * s + 16 * s, y - 64 * s, x + dx * s + 16 * s, y - 44 * s, 0.06, LIGHT)]
    return b


FIGS = {
    "sh004-01a-ju-ji-niao-yi": ("后稷之生", "弃　履迹·三弃三护",
        [(ju_ji, "巨人迹"), (bing_shang, "冰上鸟翼"), (sui, "稷穗")],
        "践之而身动如孕者；飞鸟以其翼覆荐之", "封弃于邰，号曰后稷", "四"),

    "sh004-02a-qi-ju-wei-bin": ("漆沮之渡与豳", "先公　度渭取材，国于豳",
        [(zhou, "漆沮之渡"), (city2, "豳邑"), (ju_qiao, "仓廪畜积")],
        "行者有资，居者有畜积，民赖其庆", "周道之兴自此始", "四"),

    "sh004-03a-liang-shan-qi-xia": ("梁山与岐下", "古公　逾梁山，止岐下",
        [(mountain, "梁山之逾"), (city2, "岐下城郭"), (jian_ce, "五官有司")],
        "逾梁山，止于岐下；营筑城郭室屋", "作五官有司，民皆歌乐之", "四"),

    "sh004-04a-you-li-rang-pan": ("羑里与让畔", "文王　囚而能出，让而能服",
        [(yu_men, "羑里之门"), (tian_pan, "让畔之田"), (city2, "丰邑")],
        "耕者皆让畔，民俗皆让长", "西伯盖受命之君", "四"),

    "sh004-05a-mu-zhu-huang-yue": ("木主与黄钺", "武王　载主而师，杖钺而誓",
        [(che_zhu, "木主之车"), (bai_mao, "白旄"), (yue2, "黄钺")],
        "为文王木主，载以车，中军", "左杖黄钺，右秉白旄", "四"),
}


BFIGS = {
    "sh004-01b-qi-sheng-de": ("弃", "弃·生·德",
        [("弃", "三弃三护：马牛避之，山林容之，飞鸟覆之——弃而不弃。", "弃"),
         ("生", "履迹而孕，是族源之自述；取其神其生之义，不必以形求之。", "践迹"),
         ("德", "为儿即好种麻菽，成人相地之宜：周之基，立于一艺。", "令德")],
        "周以农兴：一艺立国，胜过千言", "四"),

    "sh004-02b-shi-guan-fu-ye": ("先公", "失官·复业·归附",
        [("失官", "夏后氏去稷不务，不窋失官而奔戎狄：制度身份可夺，技艺不可夺。", "去稷"),
         ("复业", "公刘复修后稷之业，务耕种，行地宜，取材用：复兴自最朴素处起。", "复业"),
         ("归附", "行者有资，居者有畜积，百姓多徙而保归：人心随业而聚。", "保归")],
        "治绩只八字：行者有资，居者有畜积", "四"),

    "sh004-03b-rang-di-qu-bin": ("古公", "让地·去豳·归仁",
        [("让地", "予财、予地、予民，三让而不战：「民之在我，与其在彼，何异」。", "不忍"),
         ("去豳", "与私属去豳，度漆沮，逾梁山，止岐下：让是算清代价，不是畏战。", "去豳"),
         ("归仁", "豳人举国扶老携弱而复归，旁国闻仁亦归：人随德走，不随城走。", "皆归")],
        "立国在制度不在城墙：先作五官有司", "四"),

    "sh004-04b-yang-lao-jue-ping": ("文王", "养老·决平·受命",
        [("养老", "礼下贤者，日中不暇食以待士：德之所以聚人，因其耗己。", "不暇食"),
         ("决平", "虞芮入界，见让畔让长而自惭，未见西伯而俱让去。", "让畔"),
         ("受命", "献洛西之地以除炮烙；五伐而迁丰：德既立，势乃成。", "受命")],
        "未见其人，先见其俗——风俗是最强的说服", "四"),

    "sh004-05b-guan-bing-tian-ming": ("武王", "观兵·天命·倒兵",
        [("观兵", "八百诸侯皆曰可伐，武王曰未可，乃还师归：能收兵，才配再出兵。", "未可"),
         ("天命", "比干死、箕子囚、乐器奔周，三事定出师之名：名由人证。", "毕伐"),
         ("倒兵", "纣师虽众而无战心，皆倒兵以战，以开武王：人心之叛先于兵败。", "倒兵")],
        "誓辞之序：先数其罪，后约其法", "四"),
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
