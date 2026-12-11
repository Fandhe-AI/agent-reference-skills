"""Usage: python3 -I langlines.py <twin dir> -> 選定 twin の行数のうち、言語タブ見出し（### C++ / C# / Go / Java / PHP / Ruby）配下の行数（次の同レベル以上の見出しまで）。
JS/TS（Node.js）・Python・Rust・gcloud・REST・Console 等は数えない。TSV: file total other-lang ratio、最後に合計。"""
import os, re, sys
d = sys.argv[1]; L = re.compile(r"^(#{2,4}) (C\+\+|C#|Go|Java|PHP|Ruby)\s*$"); H = re.compile(r"^(#{1,6}) ")
T = O = 0; rows = []
for f in sorted(os.listdir(d)):
    if not f.endswith(".md"): continue
    ls = open(os.path.join(d, f), encoding="utf-8").read().split("\n")
    if ls and ls[-1] == "": ls = ls[:-1]
    lvl = None; o = 0; infence = False
    for l in ls:
        if l.startswith("```"): infence = not infence
        if not infence:
            m = H.match(l)
            if m:
                if L.match(l): lvl = len(L.match(l).group(1))
                elif lvl is not None and len(m.group(1)) <= lvl: lvl = None
        if lvl is not None: o += 1
    T += len(ls); O += o; rows.append((o, len(ls), f))
for o, t, f in sorted(rows, reverse=True)[:15]: print(f"{f}\t{t}\t{o}\t{o/t:.0%}")
print(f"TOTAL\t{T}\t{O}\t{O/T:.1%}")
