# -*- coding: utf-8 -*-
"""按卷重拼「## 二　原文全录」：从各章「## 二　原文」取段，段号转 #### 序号。
用法：python3 scripts/mk_vol_page.py SH006 秦始皇本纪
"""
import os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CN = "零一二三四五六七八九"


def cn_num(n):
    if n == 10:
        return "十"
    if n < 10:
        return CN[n]
    if n < 20:
        return "十" + CN[n % 10]
    return CN[n // 10] + "十" + (CN[n % 10] if n % 10 else "")


def blocks(path):
    s = open(path, encoding="utf-8").read()
    if "## 二　原文" not in s:
        return []
    seg = s.split("## 二　原文", 1)[1]
    seg = re.split(r"\n## ", seg, 1)[0]
    out = []
    for chunk in re.split(r"^### ", seg, flags=re.M)[1:]:
        lines = chunk.split("\n")[1:]
        txt = "\n".join(l.strip() for l in lines if l.strip() and not l.startswith("{{"))
        if txt:
            out.append(txt)
    return out


def main():
    code, title = sys.argv[1], sys.argv[2]
    vol = os.path.join(ROOT, "book", f"{code}-{title}.md")
    files = sorted(glob.glob(os.path.join(ROOT, "book", f"{code}-[0-9][0-9]-*.md")))
    body = ["## 二　原文全录", ""]
    for f in files:
        base = os.path.basename(f)[:-3]
        no = int(base.split("-")[1])
        name = base.split("-", 2)[2]
        body += [f"### 章{cn_num(no)}　{name}", ""]
        for i, t in enumerate(blocks(f), 1):
            body += [f"#### {i}", "", t, ""]
    s = open(vol, encoding="utf-8").read()
    head = s.split("## 二　原文全录")[0].rstrip() + "\n\n"
    open(vol, "w", encoding="utf-8").write(head + "\n".join(body).rstrip() + "\n")
    print(f"{code}: {len(files)} 章，{sum(len(blocks(f)) for f in files)} 段")


if __name__ == "__main__":
    main()
