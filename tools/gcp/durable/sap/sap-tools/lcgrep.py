"""usage: python3 -I lcgrep.py <file>... -> 廃止・終了の語を含む行を、直前の日付見出しと共に出す"""
import sys, re
PAT = re.compile(r"deprecat|end of support|end-of-support|ended on|reache[sd] (the )?end|no longer (available|supported)|shut ?down|discontinu|retire|end of life|sunset|not supported after|will be removed|is removed", re.I)
D = re.compile(r"^#{1,4} (\w+ \d{1,2}, \d{4})\s*$")
for f in sys.argv[1:]:
    date = "-"
    for i, l in enumerate(open(f, encoding="utf-8"), 1):
        m = D.match(l)
        if m: date = m.group(1); continue
        if PAT.search(l): print(f"{f.rsplit('/',1)[-1]}:{i}\t[{date}]\t{l.strip()[:300]}")
