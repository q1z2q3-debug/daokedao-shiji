# -*- coding: utf-8 -*-
"""秦本纪 章五至章八 八图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain, person)
from gen_batch_003x import jian_ce
from gen_batch_004y import city3, xing_cuo2
from gen_batch_005x import xi, ge
from gen_batch_005y import tan_xi

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def chen_bao(x, y, s=1.0):
    """陈宝：石函开启，盖倚于左，函上宝珠一枚，光气上出。"""
    b = [# 函身
         p(f"M {x-40*s} {y} L {x-40*s} {y-34*s} L {x+40*s} {y-34*s} L {x+40*s} {y} Z", 0.20, DARK),
         line(x - 44 * s, y, x + 44 * s, y, 0.14, DARK),
         p(f"M {x-34*s} {y-34*s} L {x+34*s} {y-34*s} L {x+30*s} {y-28*s} L {x-30*s} {y-28*s} Z", 0.10, LIGHT),
         # 盖：斜倚函左
         p(f"M {x-40*s} {y-34*s} L {x-62*s} {y-62*s} L {x-18*s} {y-56*s} L {x-8*s} {y-34*s} Z", 0.09, LIGHT),
         line(x - 62 * s, y - 62 * s, x - 18 * s, y - 56 * s, 0.10, DARK)]
    # 宝珠：双环 + 心
    b += [circ(x + 8 * s, y - 50 * s, 13 * s, 0.10, DARK),
          circ(x + 8 * s, y - 50 * s, 6 * s, 0.05, LIGHT),
          circ(x + 8 * s, y - 50 * s, 2 * s, 0.10, RED)]
    # 光气
    for dx in (-16, -4, 8, 20):
        b += [line(x + dx * s, y - 68 * s, x + (dx - 3) * s, y - 84 * s, 0.05, LIGHT),
              line(x + (dx + 3) * s, y - 68 * s, x + dx * s, y - 86 * s, 0.05, LIGHT)]
    return b


def shi_jian(x, y, s=1.0):
    """史简：简册一编，简面有记事之笔。"""
    b = jian_ce(x, y, s)
    for i in range(4):
        xx = x - 34 * s + i * 22 * s
        for j in range(3):
            yy = y - 62 * s + j * 16 * s
            b += [line(xx - 6 * s, yy, xx + 5 * s, yy, 0.09, LIGHT),
                  line(xx + 5 * s, yy, xx + 3 * s, yy - 5 * s, 0.07, LIGHT)]
    return b


def she(x, y, s=1.0):
    """社：土坛一方，坛上社树一株（三簇树冠），坛右立石主。"""
    b = [p(f"M {x-46*s} {y} L {x-46*s} {y-18*s} L {x+46*s} {y-18*s} L {x+46*s} {y} Z", 0.24, DARK),
         line(x - 50 * s, y, x + 50 * s, y, 0.14, DARK),
         line(x - 50 * s, y - 18 * s, x + 50 * s, y - 18 * s, 0.06, LIGHT),
         line(x - 6 * s, y - 18 * s, x - 6 * s, y - 74 * s, 0.16, DARK),
         line(x - 6 * s, y - 48 * s, x - 24 * s, y - 62 * s, 0.08, DARK),
         line(x - 6 * s, y - 54 * s, x + 12 * s, y - 68 * s, 0.08, DARK),
         line(x - 6 * s, y - 70 * s, x - 6 * s, y - 92 * s, 0.10, DARK)]
    for (cx, cy, r) in ((-26, -66, 12), (-6, -90, 14), (14, -72, 11)):
        b += [p(f"M {x+(cx-r)*s} {y+(cy+6)*s} Q {x+cx*s} {y+(cy-r-4)*s} {x+(cx+r)*s} {y+(cy+6)*s} "
               f"Q {x+cx*s} {y+(cy+r)*s} {x+(cx-r)*s} {y+(cy+6)*s} Z", 0.10, DARK)]
    b += [p(f"M {x+48*s} {y} L {x+48*s} {y-44*s} L {x+60*s} {y-44*s} L {x+60*s} {y} Z", 0.14, DARK),
          line(x + 51 * s, y - 32 * s, x + 57 * s, y - 32 * s, 0.05, LIGHT),
          line(x + 51 * s, y - 20 * s, x + 57 * s, y - 20 * s, 0.05, LIGHT),
          line(x - 58 * s, y, x + 64 * s, y, 0.04, LIGHT)]
    return b


def lao(x, y, s=1.0):
    """牺牢：一俎之上，牛、羊、豕三牲之首并列，牛有曲角，羊有卷角，豕有长吻。"""
    b = [p(f"M {x-62*s} {y-14*s} L {x+62*s} {y-14*s} L {x+62*s} {y-6*s} L {x-62*s} {y-6*s} Z", 0.20, DARK),
         line(x - 54 * s, y - 6 * s, x - 54 * s, y, 0.10, DARK),
         line(x + 54 * s, y - 6 * s, x + 54 * s, y, 0.10, DARK),
         line(x - 66 * s, y, x + 66 * s, y, 0.06, LIGHT)]
    # 牛首（左）：方额，双曲角外挑
    b += [p(f"M {x-56*s} {y-14*s} L {x-56*s} {y-50*s} Q {x-56*s} {y-64*s} {x-42*s} {y-64*s} "
           f"L {x-24*s} {y-64*s} Q {x-12*s} {y-64*s} {x-12*s} {y-50*s} L {x-12*s} {y-14*s} Z", 0.18, DARK),
          p(f"M {x-55*s} {y-58*s} Q {x-70*s} {y-60*s} {x-72*s} {y-70*s}", 0.14, DARK),
          p(f"M {x-13*s} {y-58*s} Q {x+2*s} {y-60*s} {x+4*s} {y-70*s}", 0.14, DARK),
          circ(x - 42 * s, y - 42 * s, 2.6 * s, 0.08, LIGHT),
          circ(x - 28 * s, y - 42 * s, 2.6 * s, 0.08, LIGHT),
          line(x - 44 * s, y - 24 * s, x - 26 * s, y - 24 * s, 0.06, LIGHT),
          p(f"M {x-38*s} {y-24*s} L {x-38*s} {y-18*s}", 0.06, LIGHT)]
    # 羊首（中）：卷角
    b += [p(f"M {x-8*s} {y-14*s} L {x-8*s} {y-48*s} Q {x-8*s} {y-58*s} {x+4*s} {y-58*s} "
           f"Q {x+16*s} {y-58*s} {x+16*s} {y-48*s} L {x+16*s} {y-14*s} Z", 0.16, DARK),
          p(f"M {x-8*s} {y-52*s} Q {x-20*s} {y-58*s} {x-18*s} {y-68*s} Q {x-10*s} {y-64*s} {x-6*s} {y-52*s}", 0.10, DARK),
          p(f"M {x+16*s} {y-52*s} Q {x+28*s} {y-58*s} {x+26*s} {y-68*s} Q {x+18*s} {y-64*s} {x+14*s} {y-52*s}", 0.10, DARK),
          circ(x + 4 * s, y - 44 * s, 2.4 * s, 0.08, LIGHT),
          p(f"M {x-2*s} {y-42*s} L {x-4*s} {y-30*s} M {x+10*s} {y-42*s} L {x+12*s} {y-30*s}", 0.05, LIGHT)]
    # 豕首（右）：长吻，大耳
    b += [p(f"M {x+18*s} {y-14*s} L {x+18*s} {y-52*s} Q {x+18*s} {y-62*s} {x+32*s} {y-62*s} "
           f"Q {x+46*s} {y-62*s} {x+46*s} {y-50*s} L {x+46*s} {y-42*s} L {x+62*s} {y-42*s} L {x+62*s} {y-30*s} "
           f"L {x+46*s} {y-30*s} L {x+46*s} {y-14*s} Z", 0.18, DARK),
          p(f"M {x+24*s} {y-62*s} L {x+18*s} {y-76*s} L {x+34*s} {y-68*s} Z", 0.10, DARK),
          circ(x + 32 * s, y - 48 * s, 2.4 * s, 0.08, LIGHT),
          circ(x + 54 * s, y - 36 * s, 1.6 * s, 0.06, LIGHT),
          line(x + 50 * s, y - 32 * s, x + 60 * s, y - 32 * s, 0.04, LIGHT)]
    return b


def yi_cheng(x, y, s=1.0):
    """城邑：垣一周，四雉堞，中门双阙，垣内一殿（脊、檐、柱），基下水纹。"""
    b = [p(f"M {x-64*s} {y-6*s} L {x-64*s} {y-74*s} L {x-56*s} {y-74*s} L {x-56*s} {y-84*s} "
           f"L {x-46*s} {y-84*s} L {x-46*s} {y-74*s} L {x-36*s} {y-74*s} L {x-36*s} {y-84*s} "
           f"L {x-26*s} {y-84*s} L {x-26*s} {y-74*s} L {x+26*s} {y-74*s} L {x+26*s} {y-84*s} "
           f"L {x+36*s} {y-84*s} L {x+36*s} {y-74*s} L {x+46*s} {y-74*s} L {x+46*s} {y-84*s} "
           f"L {x+56*s} {y-84*s} L {x+56*s} {y-74*s} L {x+64*s} {y-74*s} L {x+64*s} {y-6*s}", 0.20, DARK),
         line(x - 64 * s, y - 6 * s, x + 64 * s, y - 6 * s, 0.12, DARK)]
    # 殿：檐、脊、柱（全在垣内）
    b += [p(f"M {x-46*s} {y-34*s} L {x-32*s} {y-56*s} L {x+32*s} {y-56*s} L {x+46*s} {y-34*s} Z", 0.14, DARK),
          line(x - 34 * s, y - 56 * s, x + 34 * s, y - 56 * s, 0.10, DARK),
          line(x - 28 * s, y - 34 * s, x - 28 * s, y - 6 * s, 0.08, LIGHT),
          line(x + 28 * s, y - 34 * s, x + 28 * s, y - 6 * s, 0.08, LIGHT)]
    # 中门与双阙
    b += [p(f"M {x-11*s} {y-6*s} L {x-11*s} {y-56*s} L {x+11*s} {y-56*s} L {x+11*s} {y-6*s} Z", 0.16, DARK),
          p(f"M {x-13*s} {y-56*s} L {x-4*s} {y-64*s} L {x-4*s} {y-56*s} Z", 0.08, LIGHT),
          p(f"M {x+13*s} {y-56*s} L {x+4*s} {y-64*s} L {x+4*s} {y-56*s} Z", 0.08, LIGHT)]
    for i in range(2):
        yy = y + 2 * s + i * 7 * s
        b += [p(f"M {x-50*s} {yy} Q {x-28*s} {yy-4*s} {x-6*s} {yy} Q {x+16*s} {yy+4*s} {x+38*s} {yy} Q {x+50*s} {yy-3*s} {x+58*s} {yy}", 0.04, LIGHT)]
    return b


def yong_cheng(x, y, s=1.0):
    """雍城：三重城垣之象，中起重檐之宫，前置大鼎。"""
    b = [p(f"M {x-68*s} {y} L {x-68*s} {y-60*s} L {x-58*s} {y-60*s} L {x-58*s} {y-70*s} "
           f"L {x-48*s} {y-70*s} L {x-48*s} {y-60*s} L {x+48*s} {y-60*s} L {x+48*s} {y-70*s} "
           f"L {x+58*s} {y-70*s} L {x+58*s} {y-60*s} L {x+68*s} {y-60*s} L {x+68*s} {y}", 0.20, DARK),
         line(x - 68 * s, y, x + 68 * s, y, 0.12, DARK),
         # 重檐宫
         p(f"M {x-42*s} {y-40*s} L {x-30*s} {y-62*s} L {x+30*s} {y-62*s} L {x+42*s} {y-40*s} Z", 0.14, DARK),
         p(f"M {x-34*s} {y-62*s} L {x-24*s} {y-78*s} L {x+24*s} {y-78*s} L {x+34*s} {y-62*s} Z", 0.10, LIGHT),
         line(x - 26 * s, y - 62 * s, x + 26 * s, y - 62 * s, 0.08, DARK),
         line(x - 36 * s, y - 40 * s, x - 36 * s, y, 0.08, LIGHT),
         line(x + 36 * s, y - 40 * s, x + 36 * s, y, 0.08, LIGHT)]
    # 门
    b += [p(f"M {x-9*s} {y} L {x-9*s} {y-30*s} L {x+9*s} {y-30*s} L {x+9*s} {y} Z", 0.14, DARK)]
    return b


def xian_yi(x, y, s=1.0):
    """县邑：左田界、中界石、右小邑垣。地悬于君，不封于臣。"""
    b = [# 左：田界（三垄，中一界）
         line(x - 64 * s, y, x - 64 * s, y - 44 * s, 0.06, LIGHT),
         line(x - 28 * s, y, x - 28 * s, y - 44 * s, 0.06, LIGHT),
         line(x - 46 * s, y, x - 46 * s, y - 44 * s, 0.04, LIGHT),
         line(x - 66 * s, y - 44 * s, x - 26 * s, y - 44 * s, 0.08, LIGHT),
         line(x - 66 * s, y - 30 * s, x - 26 * s, y - 30 * s, 0.05, LIGHT),
         line(x - 66 * s, y - 15 * s, x - 26 * s, y - 15 * s, 0.05, LIGHT),
         # 中：界石
         p(f"M {x-11*s} {y} L {x-11*s} {y-84*s} L {x+11*s} {y-84*s} L {x+11*s} {y} Z", 0.18, DARK),
         line(x - 7 * s, y - 68 * s, x + 7 * s, y - 68 * s, 0.05, LIGHT),
         line(x - 7 * s, y - 54 * s, x + 7 * s, y - 54 * s, 0.05, LIGHT),
         line(x - 7 * s, y - 40 * s, x + 7 * s, y - 40 * s, 0.05, LIGHT),
         line(x - 7 * s, y - 26 * s, x + 7 * s, y - 26 * s, 0.05, LIGHT),
         # 右：小邑
         p(f"M {x+24*s} {y} L {x+24*s} {y-42*s} L {x+32*s} {y-42*s} L {x+32*s} {y-50*s} "
           f"L {x+40*s} {y-50*s} L {x+40*s} {y-42*s} L {x+50*s} {y-42*s} L {x+50*s} {y-50*s} "
           f"L {x+58*s} {y-50*s} L {x+58*s} {y-42*s} L {x+62*s} {y-42*s} L {x+62*s} {y}", 0.16, DARK),
         p(f"M {x+38*s} {y} L {x+38*s} {y-30*s} L {x+48*s} {y-30*s} L {x+48*s} {y} Z", 0.10, DARK),
         # 基
         line(x - 66 * s, y, x + 66 * s, y, 0.12, DARK)]
    return b


FIGS = {
    "sh005-05a-fu-shi-chen-bao": ("鄜畤·陈宝·史简", "文公　祭天、得瑞、记事",
        [(tan_xi, "鄜畤·三牢"), (chen_bao, "陈宝"), (shi_jian, "初有史")],
        "十年，初为鄜畤，用三牢", "十九年，得陈宝；十三年，初有史以纪事", "五"),

    "sh005-06a-ping-yang-dang-she": ("平阳·荡社·亳战", "宁公　徙都、伐亳、灭社",
        [(yi_cheng, "平阳"), (she, "荡社"), (ge, "亳战")],
        "二年，公徙居平阳", "与亳战，亳王奔戎，遂灭荡社", "五"),

    "sh005-07a-chu-xian-san-yi": ("县邑·玺·三族之枷", "武公　初县、夷三族",
        [(xian_yi, "初县之界"), (xi, "县悬于君"), (xing_cuo2, "夷三族")],
        "十年，伐邽、冀戎，初县之", "诛三父等而夷三族", "五"),

    "sh005-08a-yong-cheng-mi-shi": ("雍城·密畤·牺牢", "德公宣成　居雍、作畤、祠天",
        [(yong_cheng, "雍城"), (tan_xi, "密畤"), (lao, "牺三百牢")],
        "初居雍城大郑宫，卜居雍", "四年，作密畤", "五"),
}


BFIGS = {
    "sh005-05b-dong-lie-zhi-qi": ("文公", "东猎·地至岐·岐东献周",
        [("东猎", "以兵七百人东猎，至汧渭之会而卜居营邑：徙都不是搬家，是一次带兵的试探。", "七百"),
         ("至岐", "伐戎而戎败走，收周余民，地至岐山：秦之疆，第一次推到周的腹地。", "收余民"),
         ("献周", "岐以东献之周：取其所可取，让其所当让，得地亦得名。", "献岐东")],
        "秦之东进，自此一步", "五"),

    "sh005-06b-san-fu-fei-li": ("宁公", "十岁立·三父废立·出子",
        [("十岁立", "宁公十岁即位，立十二年而卒：君之年幼，即臣之机会。", "幼主"),
         ("三父", "大庶长弗忌、威垒、三父废太子武公而立出子：君可以换，国不可问。", "废立"),
         ("出子", "出子五岁立，六年而被贼杀，三父等复立武公：三易其君，秦之内政第一次裂开。", "贼杀")],
        "君如棋，臣执子", "五"),

    "sh005-07b-cong-si-liu-shi-liu": ("武公", "从死六十六·子白不立·弟德公",
        [("从死", "初以人从死，从死者六十六人：秦之酷，与秦之强同岁而生。", "六十六"),
         ("子白", "有子一人名白，白不立，封平阳：有子不立，继统之序未定。", "不立"),
         ("弟德公", "立其弟德公：兄终弟及，短期安稳，长期埋乱。", "传弟")],
        "强与酷同根", "五"),

    "sh005-08b-yin-ma-yu-he": ("德公宣成", "卜居雍·饮马于河·九子莫立",
        [("卜居雍", "卜居雍而占吉：雍为都三百年，宗庙祭祀皆在焉。", "雍"),
         ("饮马于河", "占辞曰「后子孙饮马于河」：一句占辞，写成秦三百年的方向。", "至河"),
         ("莫立", "宣公九子莫立，成公七子莫立，两传皆弟：嫡长之序，终未立定。", "传弟")],
        "一句占辞，一部国策", "五"),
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
