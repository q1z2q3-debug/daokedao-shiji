# -*- coding: utf-8 -*-
"""构建《史记》站点：book/*.md -> docs/ch/*.html + docs/index.html + docs/shaonian.html
卷文件 SH001-名.md，章文件 SH001-01-名.md。"""
import os, re, json, shutil, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "book")
DOCS = os.path.join(ROOT, "docs")
CH = os.path.join(DOCS, "ch")
SITE = "https://q1z2q3-debug.github.io/daokedao-shiji"

CSS = """
:root{--paper:#F7F4EE;--ink:#25211D;--red:#994433;--brown:#7C6D5C;--line:#DCD5C8;}
*{box-sizing:border-box}
html,body{margin:0;background:var(--paper);color:var(--ink);overflow-x:hidden}
body{font-family:"Noto Serif CJK SC","Noto Serif SC","Songti SC","Source Han Serif SC",serif;font-size:17px;line-height:1.95;
 max-width:760px;margin:0 auto;padding:48px 28px 96px}
h1{font-size:30px;letter-spacing:3px;text-align:center;margin:6px 0 4px;font-weight:700}
.sub{text-align:center;color:var(--brown);font-size:13px;letter-spacing:1.5px;margin-bottom:6px}
h2{font-size:19px;margin:44px 0 12px;letter-spacing:2px;border-left:3px solid var(--red);padding-left:10px;font-weight:700}
h3{font-size:16px;margin:26px 0 8px;color:var(--red);letter-spacing:1px}
p{margin:0 0 14px;text-align:justify;text-justify:inter-ideograph}
blockquote{border-left:2px solid var(--line);margin:14px 0;padding:4px 0 4px 16px;color:#3B352F;font-size:16px}
blockquote p{letter-spacing:1.2px}
table{border-collapse:collapse;width:100%;margin:14px 0;font-size:15px}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left}
th{background:#FCFAF6}
figure{margin:26px 0;text-align:center}
figure img{width:100%;max-width:760px;border:1px solid var(--line);background:#F7F4EE}
figcaption{color:var(--brown);font-size:12.5px;letter-spacing:1px;margin-top:8px}
figure.figh iframe{width:100%;max-width:760px;height:600px;border:1px solid var(--line);background:#F7F4EE;display:block;margin:0 auto}
hr{border:none;border-top:1px solid var(--line);margin:36px 0}
.card{background:#FCFAF6;border-left:2px solid var(--red);padding:12px 16px;margin:14px 0;font-size:15.5px}
.foot{color:var(--brown);font-size:12px;text-align:center;margin-top:60px;letter-spacing:1px}
a{color:var(--red);text-decoration:none}
.toc{columns:2;column-gap:28px;font-size:15px}
.toc p{margin:0 0 8px;text-align:left}
.volbox{border:1px solid var(--line);background:#FCFAF6;padding:16px 20px;margin:20px 0}
.volbox .vt{font-size:16px;letter-spacing:2px;color:var(--red);margin:0 0 8px}
.volbox p{margin:0 0 6px;font-size:15.2px}
.audio{margin:22px 0 30px;padding:16px 18px 14px;background:#FCFAF6;border:1px solid var(--line)}
.audio .alab{font-size:12.5px;letter-spacing:2px;color:var(--red);margin-bottom:8px}
.audio audio{width:100%;max-width:560px;height:34px;display:block;margin:0 auto}
.audio .asec{margin-top:12px;font-size:12px;letter-spacing:1px;color:var(--brown)}
.audio .asec audio{height:28px;margin-top:6px}
.audio .anote{margin-top:10px;font-size:11.5px;color:var(--brown);letter-spacing:.5px;line-height:1.7}
.shaon{background:#FCFAF6;border:1px solid var(--line);padding:18px 22px;margin:22px 0}
.shaon .sh-t{font-size:13px;letter-spacing:2px;color:var(--red);margin:0 0 10px}
"""

AUDIO_BLOCK = """<div class="audio">
<div class="alab">朗读　·　{tracks_label}</div>
<audio controls preload="metadata" src="../audio/{key}/lang-du.mp3"></audio>
{alt}
<div class="anote">依原文朗读，篇题与章次不读出；配古琴底乐，不改速、不加拖腔。全库同一音色（豆包 TTS），非播音员录制。</div>
</div>
"""

SHELL = """<!doctype html><html lang="zh-Hans"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<style>{css}</style></head><body>
{body}
<div class="foot">{foot_head}<br>{foot_extra}</div>
</body></html>
"""

VOLS = [(1, 12, "十二本纪"), (13, 22, "十表"), (23, 30, "八书"),
        (31, 60, "三十世家"), (61, 130, "七十列传")]


def conv(md_text, prefix="../"):
    def fig(m):
        key, cap = m.group(1).strip(), m.group(2).strip()
        if key.endswith(".html"):
            h = 600
            path = os.path.join(ROOT, "assets", "fig", key)
            if os.path.exists(path):
                mm = re.search(r"<!--h:(\d+)-->", open(path, encoding="utf-8").read(400))
                if mm:
                    h = int(mm.group(1))
            return ('<figure class="figh"><iframe src="%sassets/fig/%s" title="%s" '
                    'style="height:%dpx" loading="lazy" scrolling="no"></iframe>'
                    '<figcaption>%s</figcaption></figure>' % (prefix, key, cap, h, cap))
        return ('<figure><img src="%sassets/fig/%s.svg" alt="%s"><figcaption>%s</figcaption></figure>'
                % (prefix, key, cap, cap))
    md_text = re.sub(r"\{\{fig:([^|]+)\|([^}]+)\}\}", fig, md_text)
    r = subprocess.run(["pandoc", "-f", "markdown", "-t", "html", "--no-highlight"],
                       input=md_text, capture_output=True, text=True)
    return r.stdout


def audio_block(key):
    files = []
    for name in ("lang-du.mp3", "lang-du-2.mp3", "lang-du-3.mp3"):
        if os.path.exists(os.path.join(DOCS, "audio", key, name)):
            files.append(name)
    if not files:
        return ""
    extra = ""
    for i, name in enumerate(files[1:], start=2):
        extra += ('<div class="asec">续听　第%d段：<audio controls preload="metadata" '
                  'src="../audio/%s/%s"></audio></div>' % (i, key, name))
    label = "原文全章" if len(files) == 1 else "原文　分 %d 段" % len(files)
    return AUDIO_BLOCK.format(key=key, alt=extra, tracks_label=label)


def shaonian_of(md):
    m = re.search(r"## (?:[一二三四五六七八九十]+　)?少年读\s*(.+?)\s*$", md, re.S)
    return m.group(1).strip() if m else ""


def main():
    os.makedirs(CH, exist_ok=True)
    dst = os.path.join(DOCS, "assets", "fig")
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(os.path.join(ROOT, "assets", "fig"), dst)

    maxno = int(os.environ.get("MAXNO", "999"))
    vols, chaps = [], []
    for f in sorted(os.listdir(BOOK)):
        if not f.endswith(".md"):
            continue
        mv = re.match(r"SH(\d{3})-(.+)$", f)
        if not mv or int(mv.group(1)) > maxno:
            continue
        num, rest = int(mv.group(1)), mv.group(2)[:-3]
        mc = re.match(r"(\d{2})-(.+)$", rest)
        raw = open(os.path.join(BOOK, f), encoding="utf-8").read()
        html = conv(raw)
        if mc:
            ci, title = int(mc.group(1)), mc.group(2)
            key = "sh%03d-%02d" % (num, ci)
            audio = audio_block(key)
            if audio:
                html = html.replace("</h1>", "</h1>" + audio, 1)
            chaps.append({"vol": num, "no": ci, "key": key, "title": title,
                          "html": html, "shaon": shaonian_of(raw),
                          "desc": "《史记》卷 %d 章 %d %s" % (num, ci, title)})
        else:
            vols.append({"no": num, "key": "sh%03d" % num, "title": rest,
                         "html": html, "shaon": shaonian_of(raw)})

    # 章页
    for c in chaps:
        v = [x for x in vols if x["no"] == c["vol"]]
        vtitle = v[0]["title"] if v else ""
        foot = "润泽说　道可道之史记　·　%s" % vtitle
        page = SHELL.format(
            title="%s · 道可道之史记" % c["title"],
            desc="%s —— 解题、原文、脉络、字义名物、今译、段旨、史鉴、分寸、存疑、跨典、少年读。" % c["desc"],
            canonical="%s/ch/%s.html" % (SITE, c["key"]),
            css=CSS, body=c["html"], foot_head=foot,
            foot_extra='<a href="../index.html">全书目录</a>　·　<a href="sh%03d.html">本卷</a>　·　<a href="../shaonian.html">少年读</a>'
                       % c["vol"])
        open(os.path.join(CH, c["key"] + ".html"), "w", encoding="utf-8").write(page)

    # 卷页：原文全录 + 章目录
    for v in vols:
        own = [c for c in chaps if c["vol"] == v["no"]]
        if own:
            v["html"] = v["html"].replace(
                "</h1>",
                "</h1><div class=\"volbox\"><p class=\"vt\">本卷分章</p>" +
                "".join('<p><a href="%s.html">章%d　%s</a></p>' % (c["key"], c["no"], c["title"]) for c in own) +
                "<p style=\"font-size:13px;color:#7C6D5C\">以下为卷原文全录，供通读与检索；逐节通释见各章。</p></div>", 1)
        page = SHELL.format(
            title="%s · 道可道之史记" % v["title"],
            desc="《史记》卷 %d　%s　原文全录与分章。" % (v["no"], v["title"]),
            canonical="%s/ch/%s.html" % (SITE, v["key"]),
            css=CSS, body=v["html"], foot_head="润泽说　道可道之史记",
            foot_extra='<a href="../index.html">全书目录</a>　·　<a href="../shaonian.html">少年读</a>')
        open(os.path.join(CH, v["key"] + ".html"), "w", encoding="utf-8").write(page)

    # 前言
    intro = os.path.join(BOOK, "前言.md")
    if os.path.exists(intro):
        raw = open(intro, encoding="utf-8").read()
        page = SHELL.format(
            title="前言 · 道可道之史记",
            desc="《史记》百三十篇通释体例：卷与章、十二节、分页、底本、朗读、图法、用字。",
            canonical="%s/intro.html" % SITE, css=CSS, body=conv(raw, prefix=""),
            foot_head="润泽说　道可道之史记　·　前言", foot_extra='<a href="index.html">全书目录</a>')
        open(os.path.join(DOCS, "intro.html"), "w", encoding="utf-8").write(page)

    # 首页
    nvol, nch = len(vols), len(chaps)
    idx = ('<h1>道可道之史记</h1><div class="sub">润泽说　·　百三十篇　·　一人一章</div>'
           '<p style="text-align:center;font-size:14px">'
           '<a href="intro.html">前言</a>　·　<a href="shaonian.html">少年读</a>　·　'
           '卷 %d / 130　·　章 %d</p><hr>' % (nvol, nch))
    for lo, hi, name in VOLS:
        vv = [v for v in vols if lo <= v["no"] <= hi]
        if not vv:
            continue
        idx += '<h3 style="margin:22px 0 8px;border:none;color:#994433">%s（%d–%d）　已收 %d 卷</h3>' % (name, lo, hi, len(vv))
        for v in vv:
            own = [c for c in chaps if c["vol"] == v["no"]]
            idx += '<div class="volbox"><p class="vt"><a href="ch/%s.html">第%03d篇　%s</a>　<span style="font-size:12px;color:#7C6D5C">%s</span></p>' % (
                v["key"], v["no"], v["title"], ("%d 章" % len(own)) if own else "单篇")
            for c in own:
                idx += '<p><a href="ch/%s.html">章%d　%s</a></p>' % (c["key"], c["no"], c["title"])
            idx += "</div>"
    open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8").write(
        SHELL.format(title="道可道之史记", desc="《史记》百三十篇通释，一人一章，附少年读。",
                     canonical=SITE + "/", css=CSS, body=idx,
                     foot_head="润泽说　道可道之史记", foot_extra=""))

    # 少年读汇总
    sh = ('<h1>少年读</h1><div class="sub">史记百三十篇　·　给孩子的一段话</div>'
          '<p style="text-align:center;font-size:13.5px;color:#7C6D5C">'
          '每章一段，二百余字：讲人和事，讲他做对了什么，末留一问。</p><hr>')
    for c in chaps:
        if not c["shaon"]:
            continue
        sh += '<div class="shaon"><p class="sh-t"><a href="ch/%s.html">%s</a></p>%s</div>' % (
            c["key"], c["title"], conv(c["shaon"], prefix=""))
    for v in vols:
        if not v.get("shaon"):
            continue
        sh += '<div class="shaon"><p class="sh-t"><a href="ch/%s.html">%s（单篇）</a></p>%s</div>' % (
            v["key"], v["title"], conv(v["shaon"], prefix=""))
    open(os.path.join(DOCS, "shaonian.html"), "w", encoding="utf-8").write(
        SHELL.format(title="少年读 · 道可道之史记", desc="《史记》少年读：每章一段，二百余字，末留一问。",
                     canonical=SITE + "/shaonian.html", css=CSS, body=sh,
                     foot_head="润泽说　道可道之史记　·　少年读", foot_extra='<a href="index.html">全书目录</a>'))

    json.dump({"version": open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip(),
               "total": 130, "vols": nvol, "chapters": nch,
               "list": [{"key": c["key"], "title": c["title"], "vol": c["vol"], "no": c["no"]} for c in chaps]},
              open(os.path.join(BOOK, "chapters.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("built %d vols, %d chapters" % (nvol, nch))


if __name__ == "__main__":
    main()
