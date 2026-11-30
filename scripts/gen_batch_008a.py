# -*- coding: utf-8 -*-
"""十表八书 配图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import head, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD, INK, PAPER, SEAL, foot

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十　表"

HDR = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="760" height="540" viewBox="0 0 760 540">\n'
FTR = '\n</svg>\n'


def node(s, x, y, name, size=9.2, w=52, h=22, bold=False, op=1.0):
    s.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="none" stroke="%s" stroke-width="0.55"/>'
             % (x - w / 2, y - h / 2, w, h, INK))
    s.append(t(x, y + 3.2, name, size, INK, "middle", "bold" if bold else "", 0.2))


def link(s, x1, y1, x2, y2, dash=False, w=0.5):
    if dash:
        s.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.2f" '
                 'stroke-dasharray="5 5"/>' % (x1, y1, x2, y2, DARK, w))
    else:
        s.append(line(x1, y1, x2, y2, w, INK))


def shixi():
    s = head("三代世系总图", "三代世表　五帝所自出、夏殷周所自出", "十三")
    # 黄帝
    node(s, 380, 168, "黄帝", 10.0, 62, 24, True)
    # 二支
    node(s, 262, 222, "玄嚣", 9.2, 52, 22)
    node(s, 498, 222, "昌意", 9.2, 52, 22)
    link(s, 380, 180, 262, 211)
    link(s, 380, 180, 498, 211)
    # 玄嚣支
    node(s, 262, 272, "蟜极", 9.2, 52, 22)
    node(s, 262, 322, "喾", 9.6, 46, 22, True)
    link(s, 262, 233, 262, 261)
    link(s, 262, 283, 262, 311)
    # 喾三子
    node(s, 196, 374, "尧", 8.8, 38, 20)
    node(s, 262, 374, "契", 8.8, 38, 20)
    node(s, 328, 374, "后稷", 8.8, 44, 20)
    link(s, 262, 333, 196, 363)
    link(s, 262, 333, 262, 363)
    link(s, 262, 333, 328, 363)
    s.append(t(196, 402, "有唐", 7.0, DARK, "middle"))
    s.append(t(262, 402, "殷所出", 7.0, RED, "middle"))
    s.append(t(328, 402, "周所出", 7.0, RED, "middle"))
    # 昌意支
    node(s, 498, 272, "颛顼", 9.2, 52, 22)
    node(s, 498, 322, "鲧", 8.8, 38, 20)
    node(s, 498, 374, "禹", 9.2, 38, 20)
    link(s, 498, 233, 498, 261)
    link(s, 498, 283, 498, 311)
    link(s, 498, 333, 498, 363)
    s.append(t(498, 402, "夏后氏", 7.0, RED, "middle"))
    # 舜：颛顼六世孙，虚线
    node(s, 638, 374, "舜", 8.8, 38, 20)
    link(s, 522, 322, 630, 366, dash=True, w=0.42)
    s.append(t(638, 402, "有虞", 7.0, DARK, "middle"))
    s.append(t(580, 322, "颛顼—穷蝉—敬康", 6.6, DARK, "middle"))
    s.append(t(580, 336, "—句望—桥牛—瞽叟", 6.6, DARK, "middle"))
    # 三代之祖
    s.append(t(380, 450, "夏殷周皆自出黄帝：夏出颛顼，殷周出喾；三代表以世次并观，故曰「三代世表」。",
               8.4, DARK, "middle", "", 0.3))
    s.append(line(44, 470, 716, 470, 0.3, GOLD))
    s.append(t(380, 494, "世者，父子相传之次；表者，以次并列而见其升降", 9.0, RED, "middle", "bold", 0.5))
    s.append(t(380, 516, "图 · 世系", 8.0, DARK, "middle"))
    return "".join(s)


FIGS = {"sh013-a-shi-xi": shixi}


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn in FIGS.items():
        open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8").write(HDR + fn() + FTR)
        print("write", name)


if __name__ == "__main__":
    main()
