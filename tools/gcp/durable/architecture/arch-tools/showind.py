"""Usage: python3 -I showind.py <twin.md> -> codeblocks.py と同じ判定で、インデントコードブロックの先頭行（行番号付き）を出す。"""
import re, sys
LI = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+")
ls = open(sys.argv[1], encoding="utf-8").read().split("\n"); inf = False; ch = None; ci = 0; pb = True; ii = False
for i, l in enumerate(ls, 1):
    m = re.match(r"^\s*(```+|~~~+)", l)
    if m:
        if not inf: inf, ch = True, m.group(1)[0]
        elif m.group(1)[0] == ch: inf = False
        continue
    if inf: continue
    if not l.strip(): pb = True; continue
    lead = len(l) - len(l.lstrip(" ")); mm = LI.match(l)
    if ii and lead >= ci + 4: pb = False; continue
    ii = False
    if pb and lead >= ci + 4 and not mm: print(i, l[:150]); ii = True
    elif mm: ci = len(mm.group(0))
    elif lead == 0: ci = 0
    pb = False
