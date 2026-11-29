# -*- coding: utf-8 -*-
"""殷本纪 章一、章二 四图。760×540，纸墨五色白描。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD)
from gen_batch_001x import yue

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def xuan_niao_luan(x, y, s=1.0):
    """玄鸟与卵：燕形在上，卵在下。"""
    from figlib import bird as _bird
    b = list(_bird(x - 4 * s, y - 74 * s, 1.55 * s))
    # 剪尾补充
    b += [p(f"M {x-34*s} {y-78*s} L {x-52*s} {y-92*s} L {x-46*s} {y-76*s} L {x-52*s} {y-62*s} L {x-34*s} {y-70*s}", 0.22, DARK)]
    # 卵
    b += [p(f"M {x-14*s} {y-2*s} Q {x-15*s} {y-34*s} {x} {y-38*s} Q {x+15*s} {y-34*s} {x+14*s} {y-2*s} Q {x} {y+4*s} {x-14*s} {y-2*s} Z", 0.40, DARK)]
    for dx, dy in ((-5, -24), (6, -18), (-2, -11)):
        b += [circ(x + dx * s, y + dy * s, 2.0 * s, 0.12, LIGHT)]
    b += [line(x - 32 * s, y + 4 * s, x + 32 * s, y + 4 * s, 0.14, LIGHT)]
    return b


def shang_qiu(x, y, s=1.0):
    """商丘：土丘三层，上有城垣，丘前立社树。"""
    b = []
    for i, (hw, h) in enumerate(((78, 12), (62, 12), (46, 12))):
        yt = y - 6 * s - i * 12 * s
        b += [p(f"M {x-hw*s} {yt} Q {x} {yt-10*s} {x+hw*s} {yt}", 0.30, DARK)]
    # 城垣
    ytop = y - 42 * s
    b += [p(f"M {x-40*s} {ytop} L {x-40*s} {ytop-22*s} L {x-32*s} {ytop-22*s} L {x-32*s} {ytop-30*s} L {x-24*s} {ytop-30*s} L {x-24*s} {ytop-22*s} L {x-8*s} {ytop-22*s} L {x-8*s} {ytop-30*s} L {x} {ytop-30*s} L {x} {ytop-22*s} L {x+16*s} {ytop-22*s} L {x+16*s} {ytop-30*s} L {x+24*s} {ytop-30*s} L {x+24*s} {ytop-22*s} L {x+40*s} {ytop-22*s} L {x+40*s} {ytop}", 0.34, DARK),
          line(x - 8 * s, ytop, x - 8 * s, ytop - 20 * s, 0.14, LIGHT),
          line(x + 8 * s, ytop, x + 8 * s, ytop - 20 * s, 0.14, LIGHT)]
    # 社树
    b += [p(f"M {x-72*s} {y-34*s} L {x-72*s} {y-14*s}", 0.18, DARK),
          p(f"M {x-72*s} {y-34*s} Q {x-84*s} {y-42*s} {x-80*s} {y-52*s} Q {x-76*s} {y-46*s} {x-72*s} {y-54*s} Q {x-68*s} {y-46*s} {x-64*s} {y-52*s} Q {x-60*s} {y-42*s} {x-72*s} {y-34*s}", 0.16, DARK)]
    return b


def ding_zu(x, y, s=1.0):
    """鼎俎：左鼎右俎，俎上有肉。"""
    b = list(ding(x - 34 * s, y, 0.86 * s))
    # 俎：面板 + 四足
    px, yt = x + 40 * s, y - 52 * s
    b += [line(px - 34 * s, yt, px + 34 * s, yt, 0.34, DARK),
          line(px - 34 * s, yt + 5 * s, px + 34 * s, yt + 5 * s, 0.16, LIGHT),
          for_each_leg(px, yt) if False else []]
    for dx in (-28, 28):
        b += [line(px + dx * s, yt + 5 * s, px + dx * s, y, 0.24, DARK),
              line(px + dx * s, y, px + (dx + 6) * s, y, 0.18, LIGHT)]
    # 肉（方肉一块，带骨点）
    b += [p(f"M {px-18*s} {yt-4*s} Q {px-22*s} {yt-22*s} {px-10*s} {yt-24*s} L {px+14*s} {yt-24*s} Q {px+22*s} {yt-20*s} {px+14*s} {yt-4*s} Z", 0.22, DARK),
          circ(px + 2 * s, yt - 14 * s, 1.8 * s, 0.10, LIGHT)]
    return b


def yuan_ding(x, y, s=1.0):
    """圆鼎：鼓腹、三足、双立耳、腹上弦纹。y 为足底。"""
    b = []
    y0 = y - 96 * s
    # 口沿
    b += [line(x - 44 * s, y0, x + 44 * s, y0, 0.44, DARK),
          line(x - 42 * s, y0 + 6 * s, x + 42 * s, y0 + 6 * s, 0.20, LIGHT)]
    # 腹
    b += [p(f"M {x-44*s} {y0} C {x-58*s} {y-60*s} {x-34*s} {y-34*s} {x} {y-34*s} C {x+34*s} {y-34*s} {x+58*s} {y-60*s} {x+44*s} {y0}", 0.44, DARK)]
    # 弦纹
    b += [p(f"M {x-50*s} {y-58*s} C {x-28*s} {y-70*s} {x+28*s} {y-70*s} {x+50*s} {y-58*s}", 0.14, LIGHT),
          p(f"M {x-48*s} {y-70*s} C {x-26*s} {y-80*s} {x+26*s} {y-80*s} {x+48*s} {y-70*s}", 0.10, LIGHT)]
    # 双耳
    for dx in (-28, 28):
        b += [p(f"M {x+(dx-8)*s} {y0} L {x+(dx-8)*s} {y0-18*s} L {x+(dx+8)*s} {y0-18*s} L {x+(dx+8)*s} {y0}", 0.26, DARK)]
    # 三足：前二后一
    b += [p(f"M {x-26*s} {y-38*s} L {x-32*s} {y-10*s} L {x-24*s} {y}", 0.30, DARK),
          p(f"M {x+26*s} {y-38*s} L {x+32*s} {y-10*s} L {x+24*s} {y}", 0.30, DARK),
          line(x - 8 * s, y - 36 * s, x + 8 * s, y - 36 * s, 0.14, LIGHT),
          p(f"M {x-4*s} {y-36*s} L {x} {y-8*s} L {x+4*s} {y-36*s}", 0.14, LIGHT)]
    return b


def net3(x, y, s=1.0):
    """网开三面：网只余三面，一面敞开，网外一鸟欲去。"""
    b = []
    b += [line(x - 46 * s, y - 34 * s, x + 46 * s, y - 34 * s, 0.26, DARK),
          line(x + 46 * s, y - 34 * s, x + 46 * s, y + 34 * s, 0.26, DARK),
          line(x - 46 * s, y + 34 * s, x + 46 * s, y + 34 * s, 0.26, DARK)]
    for i in range(4):
        b += [line(x + 46 * s - i * 23 * s, y - 34 * s, x + 46 * s - i * 23 * s, y + 34 * s, 0.10, LIGHT)]
    for i in range(3):
        b += [line(x - 46 * s, y - 34 * s + i * 22 * s, x + 46 * s, y - 34 * s + i * 22 * s, 0.10, LIGHT)]
    # 敞开处：两侧网绳卷起
    b += [p(f"M {x-46*s} {y-34*s} L {x-58*s} {y-28*s}", 0.16, LIGHT),
          p(f"M {x-46*s} {y+34*s} L {x-58*s} {y+28*s}", 0.16, LIGHT)]
    # 网绳系于两侧木桩
    for dy in (-34, 34):
        b += [p(f"M {x-46*s} {y+dy*s} L {x-62*s} {y+dy*s}", 0.20, DARK),
              p(f"M {x-62*s} {y+dy*s-8*s} L {x-62*s} {y+dy*s+8*s}", 0.18, DARK)]
    return b


def for_each_leg(px, yt):
    return []


def jian_ce(x, y, s=1.0):
    """简册：竹简紧排，两道编绳。"""
    b = []
    n = 9
    w = 12 * s
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * w
        b += [p(f"M {xx-w/2} {y-80*s} L {xx-w/2} {y-14*s} L {xx+w/2} {y-14*s} L {xx+w/2} {y-80*s}", 0.30, DARK)]
    # 两道编绳（压在简上）
    for yy in (y - 68 * s, y - 28 * s):
        b += [line(x - n * w / 2, yy, x + n * w / 2, yy, 0.34, DARK)]
    # 上下缘
    b += [line(x - n * w / 2, y - 80 * s, x + n * w / 2, y - 80 * s, 0.28, DARK),
          line(x - n * w / 2, y - 14 * s, x + n * w / 2, y - 14 * s, 0.28, DARK)]
    return b


FIGS = {
    "sh003-01a-xuanniao-mao-shang": ("玄鸟与商丘", "契　生、封、教",
        [(xuan_niao_luan, "玄鸟与卵"), (shang_qiu, "商丘"), (jian_ce, "五教简册")],
        "见玄鸟堕其卵，简狄取吞之，因孕生契", "封于商，赐姓子氏", "三"),
    "sh003-02a-ding-zu-wang-yue": ("鼎与网钺", "汤　人、德、兵",
        [(yuan_ding, "鼎俎"), (net3, "网开三面"), (yue, "钺")],
        "负鼎俎，以滋味说汤，致于王道", "汤自把钺以伐昆吾，遂伐桀", "三"),
}

BFIGS = {
    "sh003-01b-sheng-jiao-feng": ("契", "生·教·封",
        [("生", "玄鸟堕卵，简狄吞之而生契：族源之说，存而不辨。", "生"),
         ("教", "为司徒，敷五教，在宽：教化若用刑，则不成为教。", "教"),
         ("封", "封于商，赐姓子氏：有土有姓，殷之基立。", "封")],
        "先有天命，再有功，再有官，最后有土", "三"),
    "sh003-02b-de-wang-shi": ("汤", "德·网·誓",
        [("德", "网开三面：强者示弱一处，天下信其九处。", "德"),
         ("人", "伊尹负鼎而来，五反而后肯往：得人先于得众。", "人"),
         ("誓", "汤誓自明「匪台小子敢行举乱」：不自造罪名，只述众人之言。", "誓")],
        "取天下三条件：德及禽兽、得人、有辞", "三"),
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
