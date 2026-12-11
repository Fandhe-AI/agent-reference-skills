"""codeblocks.py と同じ判定で、コード片の開始行（0 始まり）を返す。splits.py がチャンク単位のコード有無に使う。
返り値: (fenced_starts, npx_starts, indented_starts)。fenced_starts は npx skills だけのフェンスを含まない。"""
import re
from codeblocks_rules import LI, CODEISH
def scan(ls):
    F, N, I = [], [], []; inf = False; ch = None; body = []; st = 0; ci = 0; pb = True; ii = False
    for k, l in enumerate(ls):
        m = re.match(r"^\s*(```+|~~~+)", l)
        if m:
            if not inf: inf, ch, body, st = True, m.group(1)[0], [], k
            elif m.group(1)[0] == ch:
                inf = False
                (N if body and all(re.match(r"^\s*npx skills ", b) for b in body if b.strip()) else F).append(st)
            continue
        if inf: body.append(l); continue
        if not l.strip(): pb = True; continue
        lead = len(l) - len(l.lstrip(" ")) if not l.startswith("\t") else 4; mm = LI.match(l)
        if ii and lead >= ci + 4: pb = False; continue
        ii = False
        if pb and lead >= ci + 4 and not mm:
            ii = True
            if CODEISH.match(l): I.append(k)
        elif mm: ci = len(mm.group(0))
        elif lead == 0: ci = 0
        pb = False
    return F, N, I
