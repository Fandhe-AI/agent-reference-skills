#!/usr/bin/env python3 -I
"""退役・非推奨の公式文を Markdown 本文から抜き出す（Azure Phase 0 part A, item 6）。

各ページの本文（フロントマター除く）を段落・箇条書き単位に分け、retire / deprecat / end of support / sunset /
no longer (available|supported|accept) を含む段落を原文のまま（改行だけ空白に畳む）出力する。日付らしき語
（月名 + 年、YYYY-MM-DD）を含むものを先に並べる。判断（収録可否）はしない — 引用の候補を並べるだけ。
ページの updated_at / git_commit_id も出す（引用の pin）。

Usage: python3 -I a_retire_quotes.py <fetch_log.tsv> <base_dir> <out.tsv> [max_per_page]
  fetch_log.tsv は a_fetch.py のログ（saved_path が相対なら base_dir 基準。絶対パスも可）
out: url, final_url, updated_at, git_commit_id, has_date, quote
"""
import os
import re
import sys

KW = re.compile(r"(retir|deprecat|end of support|end-of-support|sunset|no longer (available|supported|accept)|"
                r"will be (shut ?down|discontinued)|discontinu)", re.I)
DATE = re.compile(r"((January|February|March|April|May|June|July|August|September|October|November|December)"
                  r"( \d{1,2},)? \d{4}|\d{4}-\d{2}-\d{2})")


def split_fm(t):
    fm = {}
    if t.startswith("---\n"):
        e = t.find("\n---\n", 4)
        for ln in t[4:e].split("\n"):
            m = re.match(r"^([A-Za-z0-9_.-]+): ?(.*)$", ln)
            if m:
                fm[m.group(1)] = m.group(2).strip()
        t = t[e + 5:]
    return fm, t


def paras(body):
    out, cur, in_f = [], [], False
    for ln in body.split("\n"):
        if ln.strip().startswith("```"):
            in_f = not in_f
            continue
        if in_f:
            continue
        if not ln.strip() or re.match(r"^\s*([-*]|\d+\.)\s", ln) or ln.startswith("#") or ln.startswith("|"):
            if cur:
                out.append(" ".join(cur))
                cur = []
            if ln.strip():
                cur = [ln.strip()]
                if ln.startswith("#") or ln.startswith("|"):
                    out.append(" ".join(cur))
                    cur = []
            continue
        cur.append(ln.strip())
    if cur:
        out.append(" ".join(cur))
    return out


def main():
    log, base, out = sys.argv[1:4]
    mx = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    n = 0
    with open(out, "w", encoding="utf-8") as f:
        f.write("url\tfinal_url\tupdated_at\tgit_commit_id\thas_date\tquote\n")
        for ln in open(log, encoding="utf-8"):
            p = ln.rstrip("\n").split("\t")
            if len(p) < 9 or p[2] != "200" or not p[7]:
                continue
            path = p[7] if os.path.isabs(p[7]) else os.path.join(base, p[7])
            fm, body = split_fm(open(path, encoding="utf-8", errors="replace").read())
            hits = [x for x in paras(body) if KW.search(x)]
            hits.sort(key=lambda x: 0 if DATE.search(x) else 1)
            for q in hits[:mx]:
                f.write("\t".join([p[0], p[8], fm.get("updated_at", ""), fm.get("git_commit_id", ""),
                                   "yes" if DATE.search(q) else "no", q.replace("\t", " ")[:700]]) + "\n")
                n += 1
    print(f"quotes={n}")


if __name__ == "__main__":
    main()
