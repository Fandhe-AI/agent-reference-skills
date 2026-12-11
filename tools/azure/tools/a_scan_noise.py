#!/usr/bin/env python3 -I
"""learn の Markdown 本文（Accept: text/markdown）に混入する非本文要素を数える（Azure Phase 0 part A, item 2）。

clean_page.py の除去対象を決めるための計測器。コードフェンス内は数えない（# PREREQUISITES 等の誤検出を避ける）。
Usage: python3 -I a_scan_noise.py <file.md>...
標準出力: pattern<TAB>count<TAB>files<TAB>example
"""
import re
import sys
from collections import defaultdict

PATS = [
    ("frontmatter_lines", None),
    ("h1_learn_suffix", re.compile(r"^# .*\| Microsoft Learn\s*$")),
    ("tab_heading", re.compile(r"^#{1,6} \[[^\]]+\]\(#tab/[^)]+\)\s*$")),
    ("tab_group_end_dashes", None),
    ("zone_pivot_open", re.compile(r"^\s*::: ?zone (pivot|target)=")),
    ("zone_end", re.compile(r"^\s*::: ?zone-end")),
    ("moniker_open", re.compile(r"^\s*::: ?moniker range=")),
    ("moniker_end", re.compile(r"^\s*::: ?moniker-end")),
    ("callout_label_note", re.compile(r"^\s*Note\s*$")),
    ("callout_label_tip", re.compile(r"^\s*Tip\s*$")),
    ("callout_label_important", re.compile(r"^\s*Important\s*$")),
    ("callout_label_warning", re.compile(r"^\s*Warning\s*$")),
    ("callout_label_caution", re.compile(r"^\s*Caution\s*$")),
    ("docfx_callout_raw", re.compile(r"\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION|INCLUDE|div)")),
    ("other_versions_heading", re.compile(r"^## Other Supported Versions\s*$")),
    ("accept_param_link", re.compile(r"accept=text/markdown")),
    ("global_params_label", re.compile(r"^\s*Global Parameters\s*$")),
    ("relative_link", re.compile(r"\]\((?!https?:|/|#|mailto:)[^)\s]+\)")),
    ("root_relative_link", re.compile(r"\]\(/en-us/[^)\s]*\)")),
    ("image", re.compile(r"!\[[^\]]*\]\([^)]+\)")),
    ("escaped_underscore", re.compile(r"\\_")),
    ("superscript_caret", re.compile(r"\^[0-9a-z]{1,3}\^")),
    ("br_tag", re.compile(r"<br\s*/?>")),
    ("html_entity", re.compile(r"&(amp|lt|gt|quot|#\d+);")),
    ("in_this_article", re.compile(r"In this article", re.I)),
    ("feedback_block", re.compile(r"^#+ Feedback|Was this page helpful", re.I)),
    ("additional_resources", re.compile(r"^#+ Additional resources", re.I)),
    ("json_ld", re.compile(r"application/ld\+json|\"@context\"")),
    ("zero_width", re.compile("[​‌‍﻿]")),
    ("nbsp", re.compile(" ")),
    ("trailing_ws", re.compile(r"[ \t]+$")),
]


def main():
    cnt, files, ex = defaultdict(int), defaultdict(set), {}
    for path in sys.argv[1:]:
        t = open(path, encoding="utf-8", errors="replace").read()
        body = t
        if t.startswith("---\n"):
            e = t.find("\n---\n", 4)
            cnt["frontmatter_lines"] += t[:e].count("\n")
            files["frontmatter_lines"].add(path)
            body = t[e + 5:]
        in_f = False
        tab_open = False
        for ln in body.split("\n"):
            s = ln.strip()
            if s.startswith("```") or s.startswith("~~~"):
                in_f = not in_f
                continue
            if in_f:
                continue
            for name, rx in PATS:
                if rx is None:
                    continue
                m = rx.search(ln)
                if m:
                    cnt[name] += 1
                    files[name].add(path)
                    ex.setdefault(name, ln.strip()[:100])
                    if name == "tab_heading":
                        tab_open = True
            if s == "---" and tab_open:
                cnt["tab_group_end_dashes"] += 1
                files["tab_group_end_dashes"].add(path)
                ex.setdefault("tab_group_end_dashes", "---")
                tab_open = False
    for name, _ in PATS:
        print(f"{name}\t{cnt[name]}\t{len(files[name])}\t{ex.get(name, '')}")


if __name__ == "__main__":
    main()
