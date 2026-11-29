# -*- coding: utf-8 -*-
"""周本纪 章十六至章廿一 十二图。760×540，纸墨五色白描。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as F
from figlib import (mfig, bfig, t, p, line, circ, rect, DARK, LIGHT, RED, GOLD, mountain, person)
from gen_batch_003x import jian_ce
from gen_batch_004y import city3
from gen_batch_004x import city2
from gen_batch_004y import jiu_ding

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "fig")
F.BANNER = "十 二 本 纪"


def gui_tab(x, y, s=1.0):
    """圭：玉版，下宽上收，首作圭角，身饰弦纹。天子赐命之器。"""
    b = [p(f"M {x-24*s} {y} L {x-16*s} {y-54*s} L {x-11*s} {y-82*s} L {x} {y-98*s} L {x+11*s} {y-82*s} L {x+16*s} {y-54*s} L {x+24*s} {y} Z", 0.22, DARK),
         line(x - 20 * s, y, x + 20 * s, y, 0.12, DARK),
         line(x - 15 * s, y - 18 * s, x + 15 * s, y - 18 * s, 0.05, LIGHT),
         line(x - 13 * s, y - 24 * s, x + 13 * s, y - 24 * s, 0.05, LIGHT),
         line(x - 5 * s, y - 64 * s, x + 5 * s, y - 64 * s, 0.05, LIGHT)]
    return b

def you(x, y, s=1.0):
    """卣：盛秬鬯之器，鼓腹、圈足、穹盖、提梁过顶。"""
    b = [p(f"M {x-26*s} {y-54*s} C {x-36*s} {y-32*s} {x-28*s} {y-12*s} {x} {y-12*s} "
           f"C {x+28*s} {y-12*s} {x+36*s} {y-32*s} {x+26*s} {y-54*s} Z", 0.22, DARK),
         line(x - 26 * s, y - 54 * s, x + 26 * s, y - 54 * s, 0.16, DARK),
         # 圈足
         p(f"M {x-14*s} {y-12*s} L {x-16*s} {y} L {x+16*s} {y} L {x+14*s} {y-12*s}", 0.12, DARK),
         # 穹盖
         p(f"M {x-24*s} {y-54*s} Q {x} {y-76*s} {x+24*s} {y-54*s}", 0.16, DARK),
         line(x - 24 * s, y - 54 * s, x + 24 * s, y - 54 * s, 0.10, LIGHT),
         circ(x, y - 78 * s, 4 * s, 0.14, DARK),
         # 提梁（过顶）
         p(f"M {x-27*s} {y-50*s} Q {x} {y-100*s} {x+27*s} {y-50*s}", 0.18, DARK),
         circ(x - 27 * s, y - 50 * s, 3 * s, 0.10, DARK),
         circ(x + 27 * s, y - 50 * s, 3 * s, 0.10, DARK),
         # 纹带
         line(x - 31 * s, y - 36 * s, x + 31 * s, y - 36 * s, 0.05, LIGHT),
         line(x - 30 * s, y - 26 * s, x + 30 * s, y - 26 * s, 0.05, LIGHT)]
    return b

def gong_shi(x, y, s=1.0):
    """弓矢：一弓一张，一矢斜倚。"""
    b = [p(f"M {x-16*s} {y-96*s} Q {x-52*s} {y-52*s} {x-16*s} {y-6*s}", 0.22, DARK),
         line(x - 16 * s, y - 96 * s, x - 16 * s, y - 6 * s, 0.10, DARK),
         line(x - 26 * s, y - 82 * s, x - 26 * s, y - 20 * s, 0.04, LIGHT)]
    # 矢：杆、镞、羽
    b += [line(x - 6 * s, y - 18 * s, x + 46 * s, y - 62 * s, 0.14, DARK),
          p(f"M {x+46*s} {y-62*s} L {x+58*s} {y-66*s} L {x+52*s} {y-56*s} Z", 0.18, DARK),
          p(f"M {x-2*s} {y-22*s} L {x-10*s} {y-12*s} L {x-4*s} {y-14*s} Z", 0.10, LIGHT),
          p(f"M {x+4*s} {y-26*s} L {x-4*s} {y-16*s} L {x+2*s} {y-18*s} Z", 0.10, LIGHT)]
    return b


def ding1(x, y, s=1.0):
    """鼎：一鼎，双立耳、鼓腹、三足。问鼎、九鼎震皆用之。"""
    b = [line(x - 34 * s, y - 74 * s, x + 34 * s, y - 74 * s, 0.22, DARK),
         p(f"M {x-32*s} {y-72*s} L {x-32*s} {y-36*s} Q {x} {y-20*s} {x+32*s} {y-36*s} L {x+32*s} {y-72*s}", 0.20, DARK),
         # 双耳
         p(f"M {x-28*s} {y-74*s} L {x-28*s} {y-92*s} L {x-14*s} {y-92*s} L {x-14*s} {y-74*s}", 0.14, DARK),
         p(f"M {x+14*s} {y-74*s} L {x+14*s} {y-92*s} L {x+28*s} {y-92*s} L {x+28*s} {y-74*s}", 0.14, DARK),
         # 纹带
         line(x - 31 * s, y - 58 * s, x + 31 * s, y - 58 * s, 0.05, LIGHT),
         # 三足
         line(x - 24 * s, y - 30 * s, x - 26 * s, y, 0.14, DARK),
         line(x + 24 * s, y - 30 * s, x + 26 * s, y, 0.14, DARK),
         line(x, y - 24 * s, x, y, 0.10, LIGHT),
         line(x - 34 * s, y, x + 34 * s, y, 0.10, LIGHT)]
    return b


def jian1(x, y, s=1.0):
    """剑：一柄直立，细身、宽格、缠柄。"""
    b = [p(f"M {x-5*s} {y-72*s} L {x} {y-88*s} L {x+5*s} {y-72*s} L {x+4*s} {y-30*s} L {x-4*s} {y-30*s} Z", 0.22, DARK),
         line(x - 14 * s, y - 30 * s, x + 14 * s, y - 30 * s, 0.18, DARK),
         p(f"M {x-4*s} {y-30*s} L {x-4*s} {y-8*s} L {x+4*s} {y-8*s} L {x+4*s} {y-30*s} Z", 0.14, DARK)]
    for i in range(3):
        b += [line(x - 5 * s, y - (24 - i * 6) * s, x + 5 * s, y - (20 - i * 6) * s, 0.05, LIGHT)]
    b += [line(x - 18 * s, y, x + 18 * s, y, 0.08, LIGHT)]
    return b


def ge(x, y, s=1.0):
    """戈：横援如刃，下胡带穿，右锋出尖，立柲承之。"""
    b = [line(x - 8 * s, y, x - 8 * s, y - 104 * s, 0.14, DARK),
         # 援（刃）
         p(f"M {x-8*s} {y-79*s} L {x+46*s} {y-77*s} L {x+58*s} {y-74*s} L {x+46*s} {y-71*s} L {x-8*s} {y-69*s} Z", 0.18, DARK),
         # 胡（细条下垂，有穿）
         p(f"M {x+4*s} {y-70*s} L {x+13*s} {y-70*s} L {x+13*s} {y-42*s} L {x+4*s} {y-42*s} Z", 0.14, DARK),
         circ(x + 9 * s, y - 55 * s, 2.6 * s, 0.10, DARK),
         # 内
         line(x - 8 * s, y - 77 * s, x - 26 * s, y - 77 * s, 0.10, DARK),
         line(x - 8 * s, y - 83 * s, x - 26 * s, y - 83 * s, 0.06, LIGHT),
         line(x - 34 * s, y, x + 30 * s, y, 0.06, LIGHT)]
    return b

def san_fen(x, y, s=1.0):
    """三分之地：一方土裂为三，界以朱线。三晋分晋之象。"""
    b = [line(x - 66 * s, y, x + 66 * s, y, 0.10, DARK)]
    for i in range(3):
        xx = x - 60 * s + i * 42 * s
        b += [p(f"M {xx} {y-4*s} L {xx} {y-52*s} L {xx+34*s} {y-52*s} L {xx+34*s} {y-4*s} Z", 0.16, DARK)]
        for j in range(3):
            b += [line(xx, y - (12 + j * 13) * s, xx + 34 * s, y - (12 + j * 13) * s, 0.08, LIGHT)]
        b += [line(xx + 17 * s, y - 4 * s, xx + 17 * s, y - 52 * s, 0.05, LIGHT)]
    for i in range(2):
        b += [line(x - 22 * s + i * 42 * s, y - 58 * s, x - 22 * s + i * 42 * s, y + 2 * s, 0.20, RED)]
    return b


def xi(x, y, s=1.0):
    """玺：方印，上作桥钮，印面双边框。封弟于河南、赐爵皆用之。"""
    b = [p(f"M {x-34*s} {y-74*s} L {x+34*s} {y-74*s} L {x+34*s} {y} L {x-34*s} {y} Z", 0.22, DARK),
         p(f"M {x-28*s} {y-68*s} L {x+28*s} {y-68*s} L {x+28*s} {y-6*s} L {x-28*s} {y-6*s} Z", 0.10, LIGHT),
         p(f"M {x-10*s} {y-74*s} L {x-10*s} {y-86*s} L {x+10*s} {y-86*s} L {x+10*s} {y-74*s}", 0.12, DARK)]
    # 印文（四字格）
    for i in range(2):
        for j in range(2):
            xx, yy = x - 16 * s + j * 32 * s, y - 56 * s + i * 28 * s
            b += [line(xx - 8 * s, yy + 8 * s, xx + 8 * s, yy + 8 * s, 0.06, LIGHT),
                  line(xx, yy + 8 * s, xx, yy - 6 * s, 0.06, LIGHT),
                  p(f"M {xx-6*s} {yy} L {xx+6*s} {yy-6*s}", 0.06, LIGHT)]
    return b


def zu(x, y, s=1.0):
    """俎：礼器之案，上置胙肉一方，束以朱绳。致文武胙用之。"""
    b = [p(f"M {x-46*s} {y-46*s} L {x+46*s} {y-46*s} L {x+46*s} {y-34*s} L {x-46*s} {y-34*s} Z", 0.20, DARK),
         line(x - 34 * s, y - 34 * s, x - 36 * s, y, 0.16, DARK),
         line(x + 34 * s, y - 34 * s, x + 36 * s, y, 0.16, DARK),
         line(x - 10 * s, y - 34 * s, x - 12 * s, y, 0.08, LIGHT),
         line(x + 10 * s, y - 34 * s, x + 12 * s, y, 0.08, LIGHT),
         # 胙肉（肉块轮廓，上作起伏）
         p(f"M {x-28*s} {y-46*s} L {x-30*s} {y-56*s} Q {x-22*s} {y-64*s} {x-8*s} {y-64*s} "
           f"Q {x+4*s} {y-70*s} {x+16*s} {y-62*s} Q {x+28*s} {y-58*s} {x+28*s} {y-46*s} Z", 0.18, DARK),
         line(x - 18 * s, y - 56 * s, x + 10 * s, y - 56 * s, 0.04, LIGHT),
         # 朱绳
         p(f"M {x-26*s} {y-50*s} Q {x-6*s} {y-44*s} {x+10*s} {y-50*s}", 0.10, RED),
         p(f"M {x+26*s} {y-52*s} Q {x+8*s} {y-46*s} {x-8*s} {y-52*s}", 0.10, RED)]
    return b

def mian(x, y, s=1.0):
    """冕：冠武承冕板，板前低后高，前垂五旒。诸侯皆王，则冕为共器。"""
    b = [# 冠武
         p(f"M {x-28*s} {y-72*s} Q {x} {y-98*s} {x+28*s} {y-72*s}", 0.18, DARK),
         line(x - 28 * s, y - 72 * s, x - 30 * s, y - 40 * s, 0.10, LIGHT),
         line(x + 28 * s, y - 72 * s, x + 30 * s, y - 40 * s, 0.10, LIGHT),
         # 冕板（前低后高）
         p(f"M {x-48*s} {y-84*s} L {x+46*s} {y-96*s} L {x+46*s} {y-88*s} L {x-48*s} {y-76*s} Z", 0.24, DARK),
         # 缨
         line(x - 2 * s, y - 74 * s, x - 6 * s, y - 46 * s, 0.06, LIGHT)]
    for i in range(5):
        xx = x - 36 * s + i * 13 * s
        b += [line(xx, y - 82 * s + i * 1.6 * s, xx, y - 44 * s + i * 1.6 * s, 0.04, LIGHT)]
        for j in range(4):
            b += [circ(xx, y - (72 - j * 7 + i * 1.6) * s, 2 * s, 0.10, DARK)]
    return b

def fu(x, y, s=1.0):
    """符：竹节之符剖为二，合齿相扣，束以朱绳。借道两周之所凭。"""
    b = [p(f"M {x-27*s} {y} L {x-27*s} {y-78*s} Q {x-27*s} {y-92*s} {x-12*s} {y-92*s} "
           f"Q {x-2*s} {y-92*s} {x-2*s} {y-78*s} L {x-2*s} {y} Z", 0.18, DARK),
         p(f"M {x+2*s} {y} L {x+2*s} {y-78*s} Q {x+2*s} {y-92*s} {x+12*s} {y-92*s} "
           f"Q {x+27*s} {y-92*s} {x+27*s} {y-78*s} L {x+27*s} {y} Z", 0.18, DARK)]
    # 合齿（左半凹、右半凸）
    for i in range(3):
        yy = y - 60 * s + i * 14 * s
        b += [p(f"M {x-2*s} {yy} L {x+6*s} {yy+5*s} L {x-2*s} {yy+10*s}", 0.10, DARK),
              p(f"M {x+2*s} {yy} L {x-6*s} {yy+5*s} L {x+2*s} {yy+10*s}", 0.10, DARK)]
    b += [line(x - 31 * s, y - 72 * s, x + 31 * s, y - 72 * s, 0.10, RED),
          line(x - 31 * s, y - 26 * s, x + 31 * s, y - 26 * s, 0.10, RED),
          line(x - 32 * s, y, x + 32 * s, y, 0.08, LIGHT)]
    return b

def jue(x, y, s=1.0):
    """爵：三足之饮器，左为长流，右作短尾，旁有鋬，口上二柱。周子南君比列侯。"""
    b = [p(f"M {x-26*s} {y-68*s} L {x-26*s} {y-46*s} Q {x-16*s} {y-30*s} {x} {y-28*s} "
           f"Q {x+16*s} {y-30*s} {x+26*s} {y-46*s} L {x+26*s} {y-68*s}", 0.20, DARK),
         line(x - 26 * s, y - 68 * s, x + 26 * s, y - 68 * s, 0.14, DARK),
         # 流（细长管状）
         p(f"M {x-26*s} {y-66*s} L {x-54*s} {y-76*s} L {x-58*s} {y-71*s} L {x-26*s} {y-60*s} Z", 0.16, DARK),
         # 尾（短而上翘）
         p(f"M {x+26*s} {y-66*s} L {x+46*s} {y-72*s} L {x+46*s} {y-68*s} L {x+26*s} {y-60*s} Z", 0.12, DARK),
         # 二柱
         line(x - 9 * s, y - 66 * s, x - 11 * s, y - 88 * s, 0.10, DARK),
         line(x + 9 * s, y - 66 * s, x + 11 * s, y - 88 * s, 0.10, DARK),
         p(f"M {x-16*s} {y-88*s} L {x-6*s} {y-88*s} L {x-8*s} {y-95*s} L {x-14*s} {y-95*s} Z", 0.10, DARK),
         p(f"M {x+6*s} {y-88*s} L {x+16*s} {y-88*s} L {x+14*s} {y-95*s} L {x+8*s} {y-95*s} Z", 0.10, DARK),
         # 鋬
         p(f"M {x+26*s} {y-58*s} Q {x+46*s} {y-48*s} {x+26*s} {y-38*s}", 0.10, DARK),
         # 三足
         line(x - 20 * s, y - 32 * s, x - 24 * s, y, 0.14, DARK),
         line(x + 20 * s, y - 32 * s, x + 24 * s, y, 0.14, DARK),
         line(x, y - 30 * s, x, y, 0.08, LIGHT),
         line(x - 34 * s, y, x + 34 * s, y, 0.06, LIGHT)]
    return b

FIGS = {
    "sh004-16a-gui-you-gong": ("圭·秬鬯·弓矢", "襄王　赐命、平戎、狩河阳",
        [(gui_tab, "珪"), (you, "秬鬯"), (gong_shi, "弓矢")],
        "赐晋文公珪鬯弓矢，为伯", "天王狩于河阳", "四"),

    "sh004-17a-ding-jian-ge": ("问鼎·弑君之剑·戈", "定王至景王　问鼎、弑君、争立",
        [(jiu_ding, "九鼎"), (jian1, "弑君之剑"), (ge, "子朝之戈")],
        "楚庄王伐陆浑之戎，使人问九鼎", "子朝攻杀猛", "四"),

    "sh004-18a-cheng-xi-ge": ("城周·封弟之玺·三晋分地", "敬王至考王　城周、分晋、封弟",
        [(city3, "诸侯城周"), (xi, "封弟之玺"), (san_fen, "三晋分地")],
        "晋率诸侯入敬王于周，诸侯城周", "封其弟于河南，是为桓公", "四"),

    "sh004-19a-ding-zu-mian": ("九鼎震·文武胙·王冕", "威烈王至显王　命侯、致胙、称王",
        [(jiu_ding, "九鼎震"), (zu, "文武胙"), (mian, "诸侯之冕")],
        "九鼎震。命韩、魏、赵为诸侯", "其后诸侯皆为王", "四"),

    "sh004-20a-ding-fu-gong": ("九鼎入秦·借道之符·攻周之弓", "赧王　分治、游说、献邑",
        [(jiu_ding, "九鼎入秦"), (fu, "借道之符"), (gong_shi, "攻周之弓")],
        "秦取九鼎宝器", "西周君奔秦，尽献其邑三十六", "四"),

    "sh004-21a-luo-feng-jue": ("洛邑·丰镐·周子南君之爵", "太史公曰　营洛、都镐、封后",
        [(city3, "洛邑"), (city2, "丰镐"), (jue, "周子南君")],
        "武王营之，成王使召公卜居，而周复都丰、镐", "封其后嘉三十里地，号曰周子南君", "四"),
}


BFIGS = {
    "sh004-16b-qin-di-shou": ("襄王", "亲·翟·狩",
        [("亲", "富辰曰「王弃亲亲翟，不可从」：东迁之后所依者晋、郑，弃亲而亲翟，是自撤藩篱。", "弃亲"),
         ("翟", "以翟女为后，绌之则翟人来诛，谭伯死、富辰死之：借来的兵，终成债主。", "翟后"),
         ("狩", "践土之会，诸侯毕朝，书讳曰「天王狩于河阳」：天子应召，而以「狩」掩之。", "河阳")],
        "名分可为讳，实权已移手", "四"),

    "sh004-17b-ding-shi-zheng": ("定王至景王", "鼎·弑·争",
        [("鼎", "王孙满对曰「在德不在鼎」：问鼎者问轻重，答者答在德。器不足以定天下。", "问鼎"),
         ("弑", "崔杼弑其君、晋杀厉公、田常弑简公：臣弑君，渐成列国常事。", "弑君"),
         ("争", "景王爱子朝，崩而子丐争立，国人立猛，子朝攻杀之：王室之乱，起于王室自己。", "争立")],
        "王室的敌人，先在王室之内", "四"),

    "sh004-18b-cheng-shi-feng": ("敬王至考王", "城·弑·封",
        [("城", "诸侯入敬王而「城周」：王居之城由诸侯筑之，则城非王之城。", "城周"),
         ("弑", "哀王立三月而弟杀之，思王立五月而少弟杀之：三王皆定王之子，兄弟相袭。", "三王相杀"),
         ("封", "考王封弟于河南以续周公，其后号东周惠公：一王畿裂为二，周自此只是地名。", "封弟")],
        "王畿既裂，周仅为名", "四"),

    "sh004-19b-ming-zuo-wang": ("威烈王至显王", "命·胙·王",
        [("命", "三家分晋而天子命为诸侯：天子自命其篡，是以自己的手拆自己的鼎。", "命侯"),
         ("胙", "致文武胙于秦孝公、秦惠王：以祭肉换安宁，祭肉出而王气尽。", "致胙"),
         ("王", "秦惠王称王，其后诸侯皆为王：王之号既众，则王之实无。", "称王")],
        "名器尽出，天子无以为赐", "四"),

    "sh004-20b-fen-shuo-xian": ("赧王", "分·说·献",
        [("分", "王赧时东西周分治，徙都西周：天子寄居于自己的一个邑。", "分治"),
         ("说", "苏代、史厌、苏厉、马犯、周勣，皆为周而说诸侯：以口舌续命，命在人之喜怒。", "游说"),
         ("献", "西周君奔秦，尽献其邑三十六、口三万；秦取九鼎，迁西周公于狐：周既不祀。", "献邑")],
        "以口舌续命者，命不在己", "四"),

    "sh004-21b-ying-yi-feng": ("太史公曰", "营·徙·封",
        [("营", "武王营洛、成王使召公卜居、居九鼎，而周仍都丰镐：营洛是布置，不是迁都。", "营洛"),
         ("徙", "至犬戎败幽王，周乃东徙洛邑：迁都非本谋，是败后之退。", "东徙"),
         ("封", "汉兴九十年，封周后嘉为周子南君，比列侯，奉其先祀：祀可续，政不复。", "封后")],
        "都邑可迁，祀可续，政不复", "四"),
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
