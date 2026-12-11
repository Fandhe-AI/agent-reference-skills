#!/usr/bin/env python3 -I
"""AWS docs の .md twin に混入する非本文要素（ノイズ）の候補を、パターンごとに件数と例で列挙する調査用スクリプト。

clean_twin.py の除去規則を決める根拠に使う（除去はしない。読み取りのみ）。
Usage: python3 -I a_scan_twin_noise.py <twin.md> [<twin.md> ...]
"""
import re
import sys
from collections import Counter, defaultdict

PATTERNS = {
    "anchor_tag": re.compile(r'<a name="[^"]*"></a>'),
    "other_html_tag": re.compile(r"</?(?!a\b)[a-zA-Z][a-zA-Z0-9-]*(\s[^>]*)?>"),
    "did_this_help": re.compile(r"(Did this page help|Thanks for letting us know|Javascript is disabled|Document Conventions)", re.I),
    "json_ld": re.compile(r'"@context"|application/ld\+json'),
    "nav_prev_next": re.compile(r"^(Previous|Next)( topic)?:", re.I),
    "breadcrumb": re.compile(r"^(Documentation|AWS Documentation)\s*[>»]", re.I),
    "watermark_ws_in_json": re.compile(r'"Version":\s*"2012-10-17",[\t \u00a0]{2,}'),
    "tab_char_in_line": re.compile(r"\S\t"),
    "nbsp": re.compile("\u00a0"),
    "zero_width": re.compile("[\u200b\u200c\u200d\ufeff]"),
    "tab_separator": re.compile(r"^------\s*$"),
    "tab_heading": re.compile(r"^#### \[ .+ \]\s*$"),
    "md_relative_link": re.compile(r"\]\((?!https?://|#|mailto:)[^)]+\.md(#[^)]*)?\)"),
    "html_abs_link": re.compile(r"\]\(https://docs\.aws\.amazon\.com/[^)]+\.html"),
    "goto_sdk_link": re.compile(r"\]\(https://docs\.aws\.amazon\.com/goto/"),
    "see_also_heading": re.compile(r"^## See Also\s*$"),
    "constraints_ai": re.compile(r"Constraints \(AI generated\)|AI[- ]generated", re.I),
    "trailing_ws": re.compile(r"[ \t]+$"),
    "doubled_bold": re.compile(r"\*\*\*\* "),
    "moved_stub": re.compile(r"\(moved\)"),
    "image": re.compile(r"!\[[^\]]*\]\([^)]*\)"),
}


def main():
    tot = Counter()
    ex = defaultdict(list)
    for p in sys.argv[1:]:
        lines = open(p, encoding="utf-8", errors="replace").read().split("\n")
        lead_blank = 0
        for ln in lines:
            if ln.strip():
                break
            lead_blank += 1
        if lead_blank:
            tot["leading_blank_lines"] += lead_blank
            ex["leading_blank_lines"].append(p.rsplit("__", 1)[-1])
        in_fence = False
        for i, ln in enumerate(lines, 1):
            if ln.lstrip().startswith("```"):
                in_fence = not in_fence
            for k, rx in PATTERNS.items():
                if rx.search(ln):
                    if k == "other_html_tag" and in_fence:
                        continue
                    tot[k] += 1
                    if len(ex[k]) < 3:
                        ex[k].append(f"{p.rsplit('__', 1)[-1]}:{i}: {ln[:140]!r}")
    for k, v in sorted(tot.items(), key=lambda x: -x[1]):
        print(f"{k}\t{v}")
        for e in ex[k]:
            print(f"    {e}")


if __name__ == "__main__":
    main()
