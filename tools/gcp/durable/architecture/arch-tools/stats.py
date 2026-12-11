"""Usage: python3 -I stats.py <twin dir> <navtree.tsv> -> TSV: path lines fences(コードブロック数) langs(フェンスの言語) nav-breadcrumb。
フェンスは行頭（空白可）の ``` / ~~~ の開きを数える（閉じは数えない）。"""
import os, re, sys
d, nt = sys.argv[1], sys.argv[2]
bc = {}
for l in open(nt, encoding="utf-8"):
    p, b = l.rstrip("\n").split("\t", 1); bc.setdefault(p, b)
for f in sorted(os.listdir(d)):
    if not f.endswith(".md"): continue
    s = open(os.path.join(d, f), encoding="utf-8").read()
    n = s.count("\n") + (0 if s.endswith("\n") or not s else 1)
    fences, langs, inf, ch = 0, [], False, None
    for l in s.split("\n"):
        m = re.match(r"^\s*(```+|~~~+)\s*([\w+-]*)", l)
        if m:
            if not inf: inf, ch = True, m.group(1)[0]; fences += 1; langs.append(m.group(2) or "-")
            elif m.group(1)[0] == ch: inf = False
    p = f[:-3].replace("__", "/")
    print(p, n, fences, ",".join(sorted(set(langs))) or "-", bc.get(p, "(not in nav)"), sep="\t")
