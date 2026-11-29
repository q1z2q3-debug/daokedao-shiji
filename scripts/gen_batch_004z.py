# -*- coding: utf-8 -*-
"""周本纪 章十一至章十五 十图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain, person)
from gen_batch_003x import jian_ce
from gen_batch_003y import chao_tang
from gen_batch_001x import che
from gen_batch_004x import sui
from gen_batch_004y import city3

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def shan_chuan(x, y, s=1.0):
    """山川之禁：左山、右川，川上横木为关，禁民取材渔猎。"""
    b = list(mountain(x - 46 * s, y + 6 * s, 0.60 * s))
    for i in range(2):
        yy = y - 8 * s - i * 18 * s
        b += [p(f"M {x+2*s} {yy} C {x+18*s} {yy-8*s} {x+34*s} {yy+8*s} {x+50*s} {yy} "
                f"C {x+58*s} {yy-4*s} {x+64*s} {yy+2*s} {x+68*s} {yy}", 0.14, DARK)]
    # 关：二柱一横木，横于川上
    b += [line(x + 16 * s, y + 2 * s, x + 16 * s, y - 40 * s, 0.14, DARK),
          line(x + 52 * s, y + 2 * s, x + 52 * s, y - 40 * s, 0.14, DARK),
          line(x + 8 * s, y - 38 * s, x + 60 * s, y - 38 * s, 0.22, RED)]
    return b


def wu_jian(x, y, s=1.0):
    """卫巫监谤：巫者立中，手执铃，头上悬目为「监」。"""
    b = list(person(x, y - 4 * s, 86 * s, 18 * s))
    # 目（监）
    b += [p(f"M {x-20*s} {y-104*s} Q {x} {y-124*s} {x+20*s} {y-104*s} Q {x} {y-88*s} {x-20*s} {y-104*s} Z", 0.20, DARK),
          circ(x, y - 105 * s, 5 * s, 0.12, DARK)]
    # 铃
    b += [line(x + 16 * s, y - 50 * s, x + 34 * s, y - 62 * s, 0.08, DARK),
          circ(x + 36 * s, y - 64 * s, 6 * s, 0.14, DARK),
          line(x + 32 * s, y - 58 * s, x + 40 * s, y - 70 * s, 0.04, LIGHT)]
    # 地面
    b += [line(x - 44 * s, y, x + 50 * s, y, 0.10, LIGHT)]
    return b


def ji_tian(x, y, s=1.0):
    """籍田：井字田垄，界上立耒，旁置一束穗。"""
    b = []
    for i in range(4):
        yy = y - i * 16 * s
        b += [line(x - 60 * s, yy, x + 14 * s, yy, 0.18, DARK)]
    for i in range(4):
        xx = x - 60 * s + i * 25 * s
        b += [line(xx, y, xx, y - 48 * s, 0.18, DARK)]
    b += [line(x - 60 * s, y - 48 * s, x + 14 * s, y - 48 * s, 0.16, DARK)]
    # 耒：曲柄，双齿，加粗
    b += [p(f"M {x+34*s} {y+2*s} L {x+36*s} {y-70*s} L {x+44*s} {y-70*s} L {x+42*s} {y+2*s} Z", 0.16, DARK),
          line(x + 38 * s, y - 70 * s, x + 56 * s, y - 76 * s, 0.14, DARK),
          p(f"M {x+26*s} {y+2*s} L {x+26*s} {y-18*s} L {x+50*s} {y-18*s} L {x+50*s} {y+2*s}", 0.14, DARK)]
    return b


def hu_kou(x, y, s=1.0):
    """料民：户籍木牍，四行户口，束绳二道。"""
    b = [p(f"M {x-36*s} {y-88*s} L {x+36*s} {y-88*s} L {x+36*s} {y-4*s} L {x-36*s} {y-4*s} Z", 0.22, DARK),
         line(x - 30 * s, y - 80 * s, x + 30 * s, y - 80 * s, 0.06, LIGHT)]
    for i in range(4):
        yy = y - 68 * s + i * 16 * s
        b += [line(x - 28 * s, yy, x + 28 * s, yy, 0.05, LIGHT)]
        for j in range(4):
            xx = x - 22 * s + j * 14 * s
            b += [line(xx, yy + 2 * s, xx, yy + 10 * s, 0.14, DARK)]
    b += [line(x - 36 * s, y - 56 * s, x + 36 * s, y - 56 * s, 0.12, DARK),
          line(x - 36 * s, y - 20 * s, x + 36 * s, y - 20 * s, 0.12, DARK)]
    return b


def lie_shan(x, y, s=1.0):
    """山崩川竭：山体开裂，川流中断。"""
    b = list(mountain(x, y + 8 * s, 0.85 * s))
    # 裂纹
    b += [p(f"M {x} {y-72*s} L {x-6*s} {y-52*s} L {x+4*s} {y-40*s} L {x-4*s} {y-24*s} L {x+2*s} {y-8*s}", 0.24, RED),
          p(f"M {x+4*s} {y-40*s} L {x+18*s} {y-48*s}", 0.14, RED)]
    # 断川
    b += [p(f"M {x-62*s} {y+14*s} Q {x-40*s} {y+6*s} {x-20*s} {y+14*s} Q {x-8*s} {y+18*s} {x-2*s} {y+14*s}", 0.16, DARK),
          p(f"M {x+6*s} {y+14*s} Q {x+22*s} {y+4*s} {x+42*s} {y+6*s} Q {x+54*s} {y+8*s} {x+62*s} {y+2*s}", 0.16, DARK)]
    return b


def feng_sui(x, y, s=1.0):
    """烽燧：高台，台顶积薪举火，烟三缕。"""
    b = [p(f"M {x-34*s} {y} L {x-24*s} {y-96*s} L {x+24*s} {y-96*s} L {x+34*s} {y} Z", 0.26, DARK),
         line(x - 34 * s, y, x + 34 * s, y, 0.14, DARK),
         line(x - 22 * s, y - 62 * s, x + 22 * s, y - 62 * s, 0.06, LIGHT),
         p(f"M {x-26*s} {y-96*s} L {x+26*s} {y-96*s} L {x+20*s} {y-104*s} L {x-20*s} {y-104*s} Z", 0.14, LIGHT)]
    # 火
    b += [p(f"M {x-18*s} {y-104*s} Q {x-24*s} {y-126*s} {x-20*s} {y-140*s} "
            f"Q {x-8*s} {y-128*s} {x-6*s} {y-116*s} Q {x+2*s} {y-140*s} {x+12*s} {y-150*s} "
            f"Q {x+16*s} {y-132*s} {x+22*s} {y-140*s} Q {x+26*s} {y-120*s} {x+18*s} {y-104*s} Z", 0.26, RED),
          p(f"M {x-6*s} {y-104*s} Q {x-8*s} {y-118*s} {x} {y-128*s} Q {x+8*s} {y-116*s} {x+6*s} {y-104*s} Z", 0.20, GOLD)]
    for dx in (-30, 0, 30):
        b += [p(f"M {x+dx*s} {y-140*s} Q {x+(dx-10)*s} {y-152*s} {x+(dx+4)*s} {y-158*s}", 0.05, LIGHT)]
    return b


def tian_kuai(x, y, s=1.0):
    """井田：九区之田，界上阡陌纵横。"""
    b = []
    for i in range(4):
        yy = y - i * 14 * s
        b += [line(x - 60 * s, yy, x + 40 * s, yy, 0.16, DARK)]
    for i in range(4):
        xx = x - 60 * s + i * 33 * s
        b += [line(xx, y, xx, y - 42 * s, 0.16, DARK)]
    # 界（阡陌）加粗
    b += [line(x - 60 * s, y - 44 * s, x + 40 * s, y - 44 * s, 0.18, LIGHT)]
    return b


def men_jian(x, y, s=1.0):
    """门中一剑：双扉之门，门内竖剑一柄（细身、宽格、缠柄）。"""
    b = [p(f"M {x-54*s} {y} L {x-54*s} {y-86*s} L {x-44*s} {y-86*s} L {x-44*s} {y}", 0.20, DARK),
         p(f"M {x+44*s} {y} L {x+44*s} {y-86*s} L {x+54*s} {y-86*s} L {x+54*s} {y}", 0.20, DARK),
         line(x - 58 * s, y - 86 * s, x + 58 * s, y - 86 * s, 0.22, DARK),
         # 双扉
         p(f"M {x-40*s} {y} L {x-40*s} {y-80*s} L {x} {y-80*s} L {x} {y} Z", 0.10, LIGHT),
         p(f"M {x} {y} L {x} {y-80*s} L {x+40*s} {y-80*s} L {x+40*s} {y} Z", 0.10, LIGHT)]
    # 剑：细身，尖端二斜
    b += [p(f"M {x-4*s} {y-70*s} L {x} {y-82*s} L {x+4*s} {y-70*s} L {x+3*s} {y-28*s} L {x-3*s} {y-28*s} Z", 0.20, DARK),
          line(x - 13 * s, y - 28 * s, x + 13 * s, y - 28 * s, 0.18, DARK),
          p(f"M {x-3*s} {y-28*s} L {x-3*s} {y-8*s} L {x+3*s} {y-8*s} L {x+3*s} {y-28*s} Z", 0.14, DARK)]
    for i in range(3):
        b += [line(x - 4 * s, y - (22 - i * 6) * s, x + 4 * s, y - (18 - i * 6) * s, 0.05, LIGHT)]
    return b


def hui_meng(x, y, s=1.0):
    """会盟之坛：方坛三级，坛上二旗对立。"""
    b = [p(f"M {x-56*s} {y} L {x-56*s} {y-16*s} L {x+56*s} {y-16*s} L {x+56*s} {y} Z", 0.24, DARK),
         p(f"M {x-40*s} {y-16*s} L {x-40*s} {y-30*s} L {x+40*s} {y-30*s} L {x+40*s} {y-16*s} Z", 0.16, LIGHT)]
    for dx in (-24, 24):
        b += [line(x + dx * s, y - 30 * s, x + dx * s, y - 96 * s, 0.14, DARK),
              p(f"M {x+dx*s} {y-94*s} L {x+(dx+(14 if dx>0 else -14))*s} {y-80*s} L {x+dx*s} {y-66*s} Z", 0.18, RED)]
    b += [line(x - 4 * s, y - 30 * s, x + 4 * s, y - 30 * s, 0.08, DARK)]
    return b


FIGS = {
    "sh004-11a-shan-chuan-wei-wu": ("山川之禁·卫巫·彘", "厉王　专利于上，监谤于下",
        [(shan_chuan, "山川之禁"), (wu_jian, "卫巫监谤"), (city3, "彘")],
        "好利，近荣夷公；得卫巫，使监谤者", "厉王出奔于彘", "四"),

    "sh004-12a-chao-tang-ji-tian": ("二相之朝·籍田·户籍", "宣王　共理、亲耕、料民",
        [(chao_tang, "二相之朝"), (ji_tian, "籍田"), (hu_kou, "料民之牍")],
        "召公、周公二相行政，号曰共和", "不修籍于千亩；乃料民于太原", "四"),

    "sh004-13a-san-chuan-feng-sui": ("三川之竭·烽燧·骊山", "幽王　山崩川竭，烽火为戏",
        [(lie_shan, "三川竭、岐山崩"), (feng_sui, "烽燧"), (mountain, "骊山")],
        "是岁也，三川竭，岐山崩", "遂杀幽王骊山下", "四"),

    "sh004-14a-dong-qian-zhi-che": ("东迁之车·雒邑·许田", "平王　迁都、王畿、易田",
        [(che, "东迁之车"), (city3, "雒邑"), (tian_kuai, "许田")],
        "平王立，东迁于雒邑，辟戎寇", "许田，天子之用事太山田也", "四"),

    "sh004-15a-hei-jian-hui-meng": ("门中之剑·会盟之坛·赐伯之册", "庄王至惠王　内乱、称霸、赐命",
        [(men_jian, "黑肩之谋"), (hui_meng, "会盟之坛"), (jian_ce, "赐伯之册")],
        "周公黑肩欲杀庄王而立王子克", "惠王十年，赐齐桓公为伯", "四"),
}


BFIGS = {
    "sh004-11b-li-mi-kui": ("厉王", "利·弭·溃",
        [("利", "利者百物所生，天地百物皆将取焉，何可专也：专利即聚怨。", "专利"),
         ("弭", "「吾能弭谤矣，乃不敢言」：以沉默为治绩，是自欺之极。", "弭谤"),
         ("溃", "防民之口，甚于防水；水壅而溃，伤人必多。三年而畔，奔彘。", "壅溃")],
        "沉默不是服从，是压力", "四"),

    "sh004-12b-gong-ji-liao": ("宣王", "共·籍·料",
        [("共", "王位悬空十四年而不乱：二相共理，制度可依。", "共和"),
         ("籍", "不修籍于千亩，是弃「天子亲耕以劝农」之礼；败绩在后。", "不籍"),
         ("料", "「民不可料」：一入户籍，民便只是数。", "料民")],
        "中兴之验在诸侯来朝，其败在不修籍与料民", "四"),

    "sh004-13b-zhen-feng-wang": ("幽王", "震·烽·亡",
        [("震", "气失其序则川原塞，川原塞则山崩川竭：灾异是提示，非判决。", "三川竭"),
         ("烽", "烽燧一举，诸侯悉至；再举而无寇，信折而不可复。", "举烽"),
         ("亡", "废申后、去太子，申侯与犬戎攻之，兵莫至，杀于骊山。", "骊山")],
        "信折一次，不可复", "四"),

    "sh004-14b-qian-fang-bo-she": ("平王", "迁·方伯·射",
        [("迁", "东迁避戎，亦离根本之地：王畿自此只剩名分。", "东迁"),
         ("方伯", "「政由方伯」：问题不在谁在位，而在谁发令。", "方伯"),
         ("射", "繻葛之战，郑射伤桓王，王「去归」：权威以被伤不报而终。", "射王")],
        "名分尚在，号令已出", "四"),

    "sh004-15b-luan-ba-ci": ("庄王至惠王", "乱·霸·赐",
        [("乱", "黑肩欲立子克，王杀周公；惠王夺园为囿，五大夫作乱：衰自内起。", "内乱"),
         ("霸", "「齐桓公始霸」五字，是东周格局的定名。", "始霸"),
         ("赐", "「赐齐桓公为伯」：天子以名换兵，存亡系于霸主。", "赐伯")],
        "小利不忍，则大位不保", "四"),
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
