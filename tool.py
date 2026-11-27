#!/usr/bin/env python3
"""Markdown to WeChat Official Account Inline-Styled HTML Converter."""
from __future__ import annotations

import argparse
import html
import re
import sys


def md_to_wechat_html(md: str) -> str:
    lines = md.splitlines()
    out = ['<section style="font-size:15px;line-height:1.75;color:#2c3e50;">']
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith("# "):
            out.append(f'<h1 style="font-size:20px;color:#0f172a;border-bottom:2px solid #0284c7;padding-bottom:6px;">{html.escape(s[2:])}</h1>')
        elif s.startswith("## "):
            out.append(f'<h2 style="font-size:17px;color:#0284c7;margin:16px 0 8px;">{html.escape(s[3:])}</h2>')
        elif s.startswith("> "):
            out.append(f'<blockquote style="border-left:4px solid #0284c7;padding:8px 12px;background:#f1f5f9;color:#475569;margin:10px 0;">{html.escape(s[2:])}</blockquote>')
        else:
            txt = html.escape(s)
            txt = re.sub(r"\*\*(.+?)\*\*", r'<strong style="color:#0f172a;">\1</strong>', txt)
            out.append(f'<p style="margin:8px 0;">{txt}</p>')
    out.append("</section>")
    return "\n".join(out)


def self_test() -> None:
    res = md_to_wechat_html("# 标题\n\n这是**加粗**正文\n\n> 引用")
    assert "<h1" in res and "<strong" in res and "<blockquote" in res
    print("SELF_TEST_OK markdown-wechat-fmt")


def main() -> int:
    parser = argparse.ArgumentParser(description="Markdown to WeChat HTML Converter")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    print(md_to_wechat_html("# 示例文章\n\n欢迎使用 **Markdown 公众号排版器**。"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
