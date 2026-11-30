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


def nianbiao():
    s = head("十二诸侯年表·骨架", "表二　共和元年讫敬王四十三年　周为经、十二诸侯为纬", "十四")
    x0, x1 = 92, 700
    cols = ["周", "鲁", "齐", "晋", "秦", "楚", "宋", "卫", "陈", "蔡", "曹", "郑", "燕"]
    cw = (x1 - x0) / len(cols)
    top, hy = 176, 20
    s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="0.6"/>'
             % (x0, top, x1 - x0, hy, INK))
    for i, c in enumerate(cols):
        s.append(t(x0 + cw * (i + 0.5), top + 14, c, 8.2, RED if i == 0 else INK, "middle", "bold" if i == 0 else ""))
    rows = [("共和", "841—828", 14), ("宣王", "827—782", 46), ("幽王", "781—771", 11),
            ("平王", "770—720", 51), ("桓王", "719—697", 23), ("庄王", "696—682", 15),
            ("釐王", "681—677", 5), ("惠王", "676—652", 25), ("襄王", "651—619", 33),
            ("顷王", "618—613", 6), ("匡王", "612—607", 6), ("定王", "606—586", 21),
            ("简王", "585—572", 14), ("灵王", "571—545", 27), ("景王", "544—520", 25),
            ("敬王", "519—477", 43)]
    ry0, ry1 = top + hy, 424
    rh = (ry1 - ry0) / len(rows)
    for k, (nm, yrs, n) in enumerate(rows):
        y = ry0 + rh * k
        if k % 2 == 0:
            s.append('<rect x="%d" y="%.2f" width="%d" height="%.2f" fill="#FBF8F2"/>' % (x0, y, x1 - x0, rh))
        s.append(line(x0, y, x1, y, 0.32, LIGHT))
        s.append(t(x0 - 6, y + rh / 2 + 2.8, nm, 7.4, INK, "end", "bold"))
        s.append(t(x1 + 6, y + rh / 2 + 2.8, "前" + yrs, 6.2, DARK, "start"))
    s.append(line(x0, ry1, x1, ry1, 0.32, LIGHT))
    for i in range(1, len(cols)):
        s.append(line(x0 + cw * i, top, x0 + cw * i, ry1, 0.24, LIGHT))
    s.append('<rect x="%d" y="%d" width="%d" height="%.2f" fill="none" stroke="%s" stroke-width="0.6"/>'
             % (x0, top, x1 - x0, ry1 - top, INK))
    # 断限
    s.append(line(x0, ry1 + 10, x1, ry1 + 10, 0.28, GOLD))
    s.append(t(x0, ry1 + 27, "起：前841　共和元年——中国有连续纪年自此始", 7.6, RED, "start"))
    s.append(t(x1, ry1 + 27, "讫：前477　敬王四十三年　凡三六五年", 7.6, RED, "end"))
    s.append(t(380, ry1 + 46, "空格不为无：或无事可记，或未即位，或史阙——表以空当「无」。", 8.2, DARK, "middle"))
    s.append(t(380, 516, "图 · 年表骨架", 8.0, DARK, "middle"))
    return "".join(s)


FIGS["sh014-a-nian-biao"] = nianbiao

def liuguo():
    s = head("六国年表·国祚", "表三　前476—前207　二百七十年　周经既断，秦与六国并列", "十五")
    ys, ye = 178, 438
    def yy(year):  # 公元前年份 -> y
        return ye - (year - 207) / (476 - 207) * (ye - ys)
    states = [("周", 256, 12), ("秦", 207, 2), ("魏", 225, 4), ("韩", 230, 2),
              ("赵", 228, 3), ("楚", 223, 5), ("燕", 222, 4), ("齐", 221, 2)]
    x0, gap, bw = 96, 74, 26
    for i, (nm, endy, cut) in enumerate(states):
        x = x0 + i * gap
        ytop, yend = ys, yy(endy)
        col = RED if nm == "秦" else INK
        s.append(line(x, ytop, x, yend, 0.62 if nm in ("秦", "周") else 0.48, col))
        s.append(line(x + bw, ytop, x + bw, yend, 0.62 if nm in ("秦", "周") else 0.48, col))
        s.append(line(x, ytop, x + bw, ytop, 0.46, col))
        # 断口
        if nm == "秦":
            s.append(line(x - 5, ye, x + bw + 5, ye, 0.66, RED))
            s.append(t(x + bw / 2, ye + 16, "前207 秦亡", 6.4, RED, "middle"))
        else:
            s.append(line(x - 5, yend, x + bw + 5, yend, 0.5, RED if nm == "周" else DARK))
            s.append(t(x + bw / 2, yend - 6, nm, 8.4, col, "middle", "bold"))
            s.append(t(x + bw / 2, yend + 12, "前%d" % endy, 6.0, DARK, "middle"))
    s.append(t(x0 - 12, ys - 12, "前476　元王元年　表起", 6.4, RED, "start"))
    # 秦并天下标记（齐断处）
    yq = yy(221)
    s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="0.42" stroke-dasharray="6 4"/>'
             % (x0 - 12, yq, x0 + 7 * gap + bw + 14, yq, GOLD))
    s.append(t(x0 + 7 * gap + bw + 18, yq - 4, "前221 秦并天下", 6.4, GOLD, "start"))
    # 三家为诸侯
    y3 = yy(403)
    s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="0.42" stroke-dasharray="6 4"/>'
             % (x0 - 12, y3, x0 + 7 * gap + bw + 14, y3, GOLD))
    s.append(t(x0 + 7 * gap + bw + 18, y3 - 4, "前403 三家为诸侯", 6.4, GOLD, "start"))
    # 周亡
    yz = yy(256)
    s.append(t(x0 - 14, yz + 2, "周亡", 6.6, RED, "end"))
    s.append(t(380, 462, "周为经，至此断；秦自西垂而东，与六国并列，终兼六国而独为一列。", 8.2, DARK, "middle"))
    s.append(t(380, 494, "六国相继剪断，秦一柱到底——表之杀气，在长短上", 9.0, RED, "middle", "bold", 0.4))
    s.append(t(380, 516, "图 · 国祚", 8.0, DARK, "middle"))
    return "".join(s)


FIGS["sh015-a-guo-zuo"] = liuguo

def kedu():
    s = head("三刻度", "表四　秦楚之际月表　世·年·月，同一段史，三种尺", "十六")
    x0, x1 = 176, 690
    rows = [(196, "三代世表", "以世", 14, "十四世，跨千余年：一格难容一年", "共 14 格"),
            (286, "十二诸侯年表", "以年", 40, "三百六十五年：一年一格", "共 365 格（示意 40 齿）"),
            (376, "秦楚之际月表", "以月", 88, "八十余月：一月一格，事急则尺密", "共 88 格")]
    for y, nm, unit, n, note, cnt in rows:
        s.append(t(x0 - 14, y + 3, nm, 8.4, INK, "end", "bold"))
        s.append(t(x0 - 14, y + 18, unit, 7.2, RED, "end"))
        s.append(line(x0, y, x1, y, 0.5, INK if unit != "以月" else RED))
        for k in range(n + 1):
            x = x0 + (x1 - x0) * k / n
            h = 9 if unit != "以月" else 7
            s.append(line(x, y - h, x, y + h, 0.34 if unit != "以月" else 0.30, INK))
        s.append(t(x0, y - 13, note, 6.8, DARK, "start"))
        s.append(t(x1, y - 13, cnt, 6.8, DARK, "end"))
    # 三嬗
    s.append(line(176, 424, 690, 424, 0.5, GOLD))
    for k, (nm, xx) in enumerate((("陈涉", 230), ("项氏", 430), ("汉家", 620))):
        s.extend(circ(xx, 424, 4.2, 0.42, RED))
        s.append(t(xx, 442, nm, 8.0, RED, "middle", "bold"))
    s.append(t(340, 442, "号令三嬗", 7.4, DARK, "middle"))
    s.append(t(380, 470, "五年之间，号令三嬗——此事按年记则漏，故太史公降年为月。", 8.4, DARK, "middle"))
    s.append(t(380, 498, "尺愈密，则事愈显；亦愈难读——月表之难，在八十余格无以措手", 8.8, RED, "middle", "bold", 0.3))
    s.append(t(380, 516, "图 · 刻度", 8.0, DARK, "middle"))
    return "".join(s)


FIGS["sh016-a-ke-du"] = kedu

def junxian():
    s = head("郡国百格", "表五　汉兴以来诸侯王年表　汉郡十五 → 八九十", "十七")
    def grid(cx, cy, fill_n, label, sub):
        cell, n = 15, 10
        size = cell * n
        x0, y0 = cx - size / 2, cy - size / 2
        s.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="none" stroke="%s" stroke-width="0.6"/>'
                 % (x0, y0, size, size, INK))
        for k in range(n * n):
            r, c = divmod(k, n)
            x, y = x0 + c * cell, y0 + r * cell
            if k < fill_n:
                s.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s" opacity="0.34"/>'
                         % (x, y, cell, cell, RED))
            s.append(line(x, y, x + cell, y, 0.16, LIGHT))
            s.append(line(x, y, x, y + cell, 0.16, LIGHT))
        s.append(t(cx, y0 + size + 20, label, 8.6, INK, "middle", "bold"))
        s.append(t(cx, y0 + size + 36, sub, 7.4, DARK, "middle"))
    grid(258, 296, 15, "高祖末：汉郡十五", "同姓九国据山以东，大者五六郡")
    grid(512, 296, 85, "太初：汉郡八九十", "诸侯大国不过十余城，小侯数十里")
    s.append(t(385, 246, "一百格示天下", 7.2, DARK, "middle"))
    s.append(t(385, 420, "赤者汉郡，白者诸侯", 8.0, DARK, "middle"))
    s.append(line(60, 440, 700, 440, 0.3, GOLD))
    s.append(t(380, 462, "推恩分子弟：齐分为七、赵分为六、梁分为五、淮南分三", 8.2, DARK, "middle"))
    s.append(t(380, 490, "强本干，弱枝叶——削之者，非削其名，削其地", 9.0, RED, "middle", "bold", 0.4))
    s.append(t(380, 516, "图 · 郡国", 8.0, DARK, "middle"))
    return "".join(s)


FIGS["sh017-a-jun-guo"] = junxian

def hou_di():
    s = head("侯第谱", "表六　高祖功臣侯者年表　百四十有三　太初见侯五", "十八")
    cell, nx, ny = 18, 13, 11
    x0, y0 = 120, 196
    s.append(t(x0 + nx * cell / 2, y0 - 30, "功臣侯百四十有三", 8.6, INK, "middle", "bold"))
    s.append(t(x0 + nx * cell / 2, y0 - 14, "一格一侯", 7.4, DARK, "middle"))
    for k in range(nx * ny):
        r, c = divmod(k, nx)
        x, y = x0 + c * cell, y0 + r * cell
        alive = (k % 29 == 2)
        if alive:
            s.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s" opacity="0.46" stroke="%s" stroke-width="0.5"/>'
                     % (x + 1, y + 1, cell - 2, cell - 2, RED, RED))
        else:
            s.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="none" stroke="%s" stroke-width="0.45"/>'
                     % (x + 1, y + 1, cell - 2, cell - 2, LIGHT))
    s.append(t(x0 + nx * cell / 2, y0 + ny * cell + 20, "太初百年之间，见侯五", 8.4, RED, "middle"))
    s.append(t(x0 + nx * cell / 2, y0 + ny * cell + 38, "余皆坐法陨命亡国", 7.6, DARK, "middle"))
    bx, base, unit = 400, 394, 0.0035
    s.append(line(bx, base, bx + 200, base, 0.5, INK))
    for i, (lab, hu, note) in enumerate([("初封", 10000, "大侯不过万家"), ("文景", 40000, "萧曹绛灌至四万")]):
        h = hu * unit
        x = bx + 26 + i * 74
        s.append('<rect x="%.1f" y="%.1f" width="44" height="%.1f" fill="%s" opacity="0.30" stroke="%s" stroke-width="0.4"/>'
                 % (x, base - h, h, RED, INK))
        s.append(t(x + 22, base - h - 8, lab, 8.0, INK, "middle", "bold"))
        s.append(t(x + 22, base + 16, note, 7.4, DARK, "middle"))
    s.append(t(bx + 92, base - 172, "户", 8.0, DARK, "middle"))
    s.append(line(60, 442, 700, 442, 0.3, GOLD))
    s.append(t(380, 464, "封爵之誓：使河如带，泰山若厉，国以永宁，爰及苗裔", 8.4, DARK, "middle"))
    s.append(t(380, 492, "始未尝不欲固其根本，而枝叶稍陵夷衰微", 9.0, RED, "middle", "bold", 0.4))
    s.append(t(380, 518, "图 · 侯第", 8.0, DARK, "middle"))
    return "".join(s)


FIGS["sh018-a-hou-di"] = hou_di

def wu_yuan():
    s = head("侯者五源", "表七　惠景间侯者年表　孝惠讫孝景五十载　封者九十有余", "十九")
    src = [("追修高祖遗功臣", "旧勋未封"), ("从代来", "文帝自代入"), ("吴楚之劳", "景帝平七国"),
           ("诸侯子弟若肺腑", "支庶分封"), ("外国归义", "降王来附")]
    bx, bw, bh, gap = 96, 176, 36, 10
    y0 = 166
    for i, (a, b) in enumerate(src):
        y = y0 + i * (bh + gap)
        s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="0.8"/>' % (bx, y, bw, bh, INK))
        s.append(t(bx + bw / 2, y + 16, a, 8.4, INK, "middle", "bold"))
        s.append(t(bx + bw / 2, y + 30, b, 7.2, DARK, "middle"))
        s.append(line(bx + bw, y + bh / 2, 352, y + bh / 2, 0.4, LIGHT))
        s.append(line(352, y + bh / 2, 372, 300, 0.4, LIGHT))
    s.append('<rect x="372" y="252" width="150" height="96" fill="none" stroke="%s" stroke-width="1.0"/>' % RED)
    s.append(t(447, 286, "惠景五十载", 9.2, INK, "middle", "bold"))
    s.append(t(447, 306, "封者九十有余", 9.2, RED, "middle", "bold"))
    s.append(t(447, 326, "咸表始终", 7.6, DARK, "middle"))
    s.append(line(522, 300, 556, 300, 0.5, GOLD))
    s.append(t(566, 292, "吕氏诸吕", 8.2, DARK, "left"))
    s.append(t(566, 308, "亦在其中，后皆诛", 7.6, DARK, "left"))
    s.append(t(566, 326, "便侯之封，长沙之余", 7.6, DARK, "left"))
    s.append(line(60, 414, 700, 414, 0.3, GOLD))
    s.append(t(380, 438, "高祖八异姓王　→　独长沙全　→　禅五世无嗣绝　→　泽流枝庶", 8.6, DARK, "middle"))
    s.append(t(380, 462, "著令甲，称其忠；毋功而侯者数人", 7.8, DARK, "middle"))
    s.append(t(380, 486, "五源同流，皆当世仁义成功之著者", 9.0, RED, "middle", "bold", 0.4))
    s.append(t(380, 514, "图 · 五源", 8.0, DARK, "middle"))
    return "".join(s)


FIGS["sh019-a-wu-yuan"] = wu_yuan

def san_bian():
    s = head("三边封侯", "表八　建元以来侯者年表　北讨强胡　南诛劲越　将卒以次封", "二十")
    x0, x1, ax = 96, 676, 306
    s.append(line(x0, ax, x1, ax, 0.8, INK))
    def X(year):
        return x0 + (140 - year) / 39 * (x1 - x0)
    for yr in (140, 130, 120, 110, 100):
        s.append(line(X(yr), ax - 6, X(yr), ax + 6, 0.4, DARK))
        s.append(t(X(yr), ax + 20, "前%d" % yr, 6.6, DARK, "middle"))
    north = [(129, "卫青出上谷"), (127, "取河南地"), (123, "霍去病冠军侯"),
             (121, "取河西"), (119, "漠北决战")]
    others = [(138, "东瓯请降"), (111, "平南越"), (108, "定朝鲜")]
    for i, (yr, lab) in enumerate(north):
        h = 44 + (i % 2) * 34
        s.append(line(X(yr), ax, X(yr), ax - h, 0.4, LIGHT))
        s.append(t(X(yr), ax - h - 8, lab, 7.0, RED if i < 3 else DARK, "middle"))
    s.append(t(120, ax - 100, "北　匈奴", 8.4, INK, "left", "bold"))
    for i, (yr, lab) in enumerate(others):
        h = 44 + (i % 2) * 34
        s.append(line(X(yr), ax, X(yr), ax + h, 0.4, LIGHT))
        s.append(t(X(yr), ax + h + 14, lab, 7.0, INK, "middle"))
    s.append(t(120, ax + 96, "南　两越　东　朝鲜", 8.4, INK, "left", "bold"))
    s.append(line(x0, ax, X(101), ax, 0.3, GOLD))
    s.append(line(60, 448, 700, 448, 0.3, GOLD))
    s.append(t(380, 472, "二夷交侵，当盛汉之隆——功臣受封侔于祖考", 8.6, DARK, "middle"))
    s.append(t(380, 498, "岂以晏然不为边境征伐哉", 9.0, RED, "middle", "bold", 0.4))
    s.append(t(380, 522, "图 · 三边", 8.0, DARK, "middle"))
    return "".join(s)


FIGS["sh020-a-san-bian"] = san_bian

def tui_en():
    s = head("一诏百侯", "表九　建元已来王子侯者年表　推私恩分子弟邑　一人有庆天下赖之", "二十一")
    s.append('<rect x="250" y="150" width="260" height="52" fill="none" stroke="%s" stroke-width="1.0"/>' % RED)
    s.append(t(380, 170, "制诏御史", 8.8, INK, "middle", "bold"))
    s.append(t(380, 188, "诸侯王欲推私恩分子弟邑者，各条上", 7.2, DARK, "middle"))
    guo = ["赵", "河间", "中山", "长沙", "齐", "胶东", "城阳", "广川"]
    n = 4
    for i, g in enumerate(guo):
        x = 96 + i * 74
        s.append(line(380, 202, x + 26, 244, 0.4, LIGHT))
        s.append('<rect x="%d" y="244" width="52" height="26" fill="none" stroke="%s" stroke-width="0.7"/>' % (x, INK))
        s.append(t(x + 26, 261, g, 8.0, INK, "middle", "bold"))
        cnt = 2 + (i % 4)
        for k in range(cnt):
            s.append('<rect x="%.1f" y="286" width="10" height="10" fill="%s" opacity="0.34" stroke="%s" stroke-width="0.4"/>'
                     % (x + 26 - cnt * 6 + k * 12, RED, INK))
    s.append(t(380, 322, "每一小格，一王子侯", 7.4, DARK, "middle"))
    s.append(line(60, 350, 700, 350, 0.3, GOLD))
    s.append(t(380, 374, "一王分子弟，一国分为数国；分者百数十人", 8.6, DARK, "middle"))
    s.append(t(380, 398, "诸侯之地，自此不待削而自削", 8.6, INK, "middle"))
    s.append(t(380, 434, "盛哉，天子之德——一人有庆，天下赖之", 9.4, RED, "middle", "bold", 0.4))
    s.append(t(380, 462, "图 · 推恩", 8.0, DARK, "middle"))
    return "".join(s)


FIGS["sh021-a-tui-en"] = tui_en

def xiang_wei():
    s = head("相位之线", "表十　汉兴以来将相名臣年表　贤者记其治　不贤者彰其事", "二十二")
    data = [("萧何", 14, 0), ("曹参", 4, 0), ("陈平", 9, 0), ("张苍", 14, 0),
            ("申屠嘉", 12, 0), ("周亚夫", 4, 0), ("田蚡", 4, 1), ("石庆", 9, 1)]
    x0, unit, y0 = 214, 20, 192
    s.append(line(x0, 170, x0, 400, 0.6, INK))
    for i, (name, yr, wd) in enumerate(data):
        y = y0 + i * 26
        s.append(t(196, y + 9, name, 8.4, INK, "right", "bold"))
        s.append(line(x0, y + 4, x0 + 8, y + 4, 0.5, LIGHT))
        s.append('<rect x="%.1f" y="%.1f" width="%.1f" height="11" fill="%s" opacity="%.2f" stroke="%s" stroke-width="0.4"/>'
                 % (x0 + 8, y, yr * unit, RED if wd else INK, 0.26 if wd else 0.22, RED if wd else INK))
        s.append(t(x0 + 12 + yr * unit, y + 9, "%d年" % yr, 6.8, DARK, "left"))
    s.append(t(x0 - 4, 176, "丞相", 7.6, DARK, "right"))
    s.append(t(60, 408, "长者为久任，短者为速罢；一线之下，相权之轻重自见", 7.8, DARK, "left"))
    s.append(line(60, 428, 700, 428, 0.3, GOLD))
    s.append(t(380, 452, "国有贤相良将，民之师表也", 8.8, INK, "middle"))
    s.append(t(380, 476, "武朝相位，唯石庆谨厚得久，余多不终", 9.0, RED, "middle", "bold", 0.4))
    s.append(t(380, 504, "图 · 相位", 8.0, DARK, "middle"))
    return "".join(s)


FIGS["sh022-a-xiang-wei"] = xiang_wei

def li_zhi_qi():
    old = F.BANNER
    F.BANNER = "八　书"
    s = head("欲与饰", "书一　礼书　缘人情而制礼　依人性而作仪", "二十三")
    F.BANNER = old
    left = ["人体安驾乘", "目好五色", "耳乐钟磬", "口甘五味", "情好珍善"]
    mid = ["金舆错衡", "黼黻文章", "调谐八音", "庶羞酸咸", "琢磨圭璧"]
    right = ["大路越席", "皮弁布裳", "朱弦洞越", "大羹玄酒"]
    y0, h, gap = 176, 26, 12
    s.append(t(150, 160, "人之所欲", 8.4, INK, "middle", "bold"))
    s.append(t(310, 160, "为之饰", 8.4, INK, "middle", "bold"))
    s.append(t(500, 160, "俭以救其弊", 8.4, RED, "middle", "bold"))
    for i, a in enumerate(left):
        y = y0 + i * (h + gap)
        s.append('<rect x="90" y="%d" width="120" height="%d" fill="none" stroke="%s" stroke-width="0.6"/>' % (y, h, INK))
        s.append(t(150, y + 17, a, 7.6, INK, "middle"))
        s.append(line(210, y + h / 2, 246, y + h / 2, 0.4, LIGHT))
    for i, b in enumerate(mid):
        y = y0 + i * (h + gap)
        s.append('<rect x="246" y="%d" width="128" height="%d" fill="none" stroke="%s" stroke-width="0.6"/>' % (y, h, INK))
        s.append(t(310, y + 17, b, 7.6, INK, "middle"))
    for i, c in enumerate(right):
        y = y0 + 6 + i * (h + 22)
        s.append('<rect x="424" y="%d" width="166" height="%d" fill="none" stroke="%s" stroke-width="0.7"/>' % (y, h, RED))
        s.append(t(507, y + 17, c, 7.8, RED, "middle", "bold"))
    s.append(line(412, y0 + 2, 412, y0 + 6 + 3 * (h + 22) + h - 2, 0.5, GOLD))
    s.append(t(310, 372, "饰以表其能，俭以救其弊", 7.6, DARK, "middle"))
    s.append(t(380, 392, "上下有别，而奢不逾节", 7.4, DARK, "middle"))
    s.append(line(60, 408, 700, 408, 0.3, GOLD))
    s.append(t(380, 432, "事有宜适，物有节文", 9.0, INK, "middle"))
    s.append(t(380, 456, "礼者养也——养人之欲，给人之求", 9.4, RED, "middle", "bold", 0.4))
    s.append(t(380, 480, "欲不穷于物，物不屈于欲，二者相待而长", 7.6, DARK, "middle"))
    s.append(t(380, 508, "图 · 欲与饰", 8.0, DARK, "middle"))
    return "".join(s)


FIGS["sh023-a-yu-shi"] = li_zhi_qi

def wu_yin():
    old = F.BANNER
    F.BANNER = "八　书"
    s = head("五音双配", "书二　乐书　宫动脾而和正圣　宫为君商为臣", "二十四")
    F.BANNER = old
    cols = [("宫", "脾", "圣", "君"), ("商", "肺", "义", "臣"), ("角", "肝", "仁", "民"),
            ("徵", "心", "礼", "事"), ("羽", "肾", "智", "物")]
    yin_y, body_y, she_y = 236, 300, 356
    s.append(t(380, 178, "五音　配　五藏　配　五德", 8.2, DARK, "middle"))
    s.append(t(380, 400, "五音　配　君臣民事物", 8.2, DARK, "middle"))
    s.append(line(96, 214, 664, 214, 0.4, LIGHT))
    s.append(line(96, 384, 664, 384, 0.4, LIGHT))
    for i, (yin, zang, de, shi) in enumerate(cols):
        x = 150 + i * 116
        s.append(t(x, yin_y, yin, 17, INK, "middle", "bold"))
        s.append(t(x, body_y, zang, 8.4, DARK, "middle"))
        s.append(t(x, body_y + 16, "和正" + de, 7.4, RED, "middle"))
        s.append(line(x, 320, x, 344, 0.3, GOLD))
        s.append('<rect x="%.1f" y="%d" width="56" height="22" fill="none" stroke="%s" stroke-width="0.6"/>'
                 % (x - 28, she_y, INK))
        s.append(t(x, she_y + 15, shi, 8.2, INK, "middle"))
    s.append(line(60, 430, 700, 430, 0.3, GOLD))
    s.append(t(380, 452, "五者不乱，则无怗懘之音", 8.6, INK, "middle"))
    s.append(t(380, 472, "乐者，音之所由生也，其本在人心之感于物也", 7.8, DARK, "middle"))
    s.append(t(380, 486, "乐所以内辅正心，外异贵贱", 8.8, RED, "middle", "bold", 0.4))
    s.append(t(380, 510, "图 · 五音", 7.6, DARK, "middle"))
    return "".join(s)


FIGS["sh024-a-wu-yin"] = wu_yin












if __name__ == "__main__":
    main()
