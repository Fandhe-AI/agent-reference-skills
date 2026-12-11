#!/usr/bin/env python3 -I
"""改名（旧名 → 現行名）を述べる公式文を Markdown 本文から抜き出す（Azure Phase 0 part A, item 4 の old_names.tsv 用）。

「formerly / previously (known as|called|named) / renamed / new name / now called / is now part of / now known as」を含む
段落・表セル・箇条書きを原文のまま出す。旧名 → 現行名の対応づけ自体は人が引用を見て old_names.tsv に書く
（記憶から旧名を補わないため、ここでは候補文の抽出だけを行う）。

Usage: python3 -I a_rename_quotes.py <fetch_log.tsv> <base_dir> <out.tsv>
out: url, final_url, updated_at, git_commit_id, quote
"""
import os
import re
import sys

KW = re.compile(r"(formerly|previously (known as|called|named)|\brenamed\b|new name|now called|now known as|"
                r"is now part of|has been renamed|rebrand)", re.I)


def main():
    log, base, out = sys.argv[1:4]
    n = 0
    with open(out, "w", encoding="utf-8") as f:
        f.write("url\tfinal_url\tupdated_at\tgit_commit_id\tquote\n")
        for ln in open(log, encoding="utf-8"):
            p = ln.rstrip("\n").split("\t")
            if len(p) < 9 or p[2] != "200" or not p[7]:
                continue
            path = p[7] if os.path.isabs(p[7]) else os.path.join(base, p[7])
            t = open(path, encoding="utf-8", errors="replace").read()
            fm = {}
            if t.startswith("---\n"):
                e = t.find("\n---\n", 4)
                for x in t[4:e].split("\n"):
                    m = re.match(r"^([A-Za-z0-9_.-]+): ?(.*)$", x)
                    if m:
                        fm[m.group(1)] = m.group(2).strip()
                t = t[e + 5:]
            seen = set()
            in_f = False
            for x in t.split("\n"):
                if x.strip().startswith("```"):
                    in_f = not in_f
                    continue
                if in_f or not KW.search(x):
                    continue
                q = x.strip()[:600]
                if q in seen:
                    continue
                seen.add(q)
                f.write("\t".join([p[0], p[8], fm.get("updated_at", ""), fm.get("git_commit_id", ""),
                                   q.replace("\t", " ")]) + "\n")
                n += 1
    print(f"rename_quotes={n}")


if __name__ == "__main__":
    main()
