#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""图页公共壳（与 scripts/fig_html.py 内 CSS/page 同源，供 scripts/figs/ 下分篇图模块引用）"""

CSS = """
:root{--ink:#1B1A17;--dark:#3B3630;--light:#B9B1A3;--red:#8C2E23;--gold:#A8843C;--paper:#F7F4EE}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);
 font-family:"Songti SC","Source Han Serif SC","Noto Serif CJK SC",serif}
.wrap{padding:18px 22px 8px}
h1{font-size:22px;letter-spacing:5px;text-align:center;margin:6px 0 2px;font-weight:600}
.subline{text-align:center;font-size:12px;color:var(--dark);letter-spacing:1.5px;margin-bottom:10px}
hr{border:0;border-top:1px solid var(--gold);opacity:.45;margin:10px 0}
.tip{font-size:12.5px;color:var(--dark);letter-spacing:.5px}
"""


def page(title, sub, body, script="", extra_css="", height=470, tip=""):
    return f"""<!--h:{height}--><!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{CSS}{extra_css}</style></head>
<body><div class="wrap"><h1>{title}</h1><div class="subline">{sub}</div><hr>
{body}
<hr><div class="tip">{tip}</div></div>
<script>{script}</script></body></html>"""
