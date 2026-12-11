"""usage: python3 -I pair.py <twin-dir> <slugA> <slugB> [--table] -> H2/H3 対応表・fenced block の共通/片側数・行集合の union 見込み"""
import sys, os, re, difflib
TW, A, B = sys.argv[1:4]; TABLE = "--table" in sys.argv
def load(s): return open(os.path.join(TW, "sap__docs__" + s + ".md"), encoding="utf-8").read()
OS = re.compile(r"\b(sles|suse linux enterprise server|suse|rhel|red hat enterprise linux|red hat|redhat|crm|pcs|crmsh|zypper|yum|dnf)\b", re.I)
def norm(h): return re.sub(r"\s+", " ", OS.sub("OS", h.lower())).strip(" `")
def heads(s):
    out = []; inside = False
    for i, l in enumerate(s.split("\n"), 1):
        if re.match(r"^[ \t]*(```|~~~)", l): inside = not inside; continue
        if inside: continue
        m = re.match(r"^(#{2,3}) (.+)$", l)
        if m: out.append((len(m.group(1)), m.group(2).strip(), i))
    return out
def blocks(s):
    bl = []; cur = None
    for l in s.split("\n"):
        if re.match(r"^[ \t]*(```|~~~)", l):
            if cur is None: cur = []
            else: bl.append("\n".join(x.strip() for x in cur).strip()); cur = None
            continue
        if cur is not None: cur.append(l)
    return bl
sa, sb = load(A), load(B)
ha, hb = heads(sa), heads(sb)
na = [f"{'#'*lv} {norm(t)}" for lv, t, _ in ha]; nb = [f"{'#'*lv} {norm(t)}" for lv, t, _ in hb]
sm = difflib.SequenceMatcher(None, na, nb, autojunk=False)
rows = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    L = max(i2 - i1, j2 - j1)
    for k in range(L):
        a = ha[i1 + k] if i1 + k < i2 else None; b = hb[j1 + k] if j1 + k < j2 else None
        rows.append((tag if tag != "replace" else "differ", a, b))
ba, bb = blocks(sa), blocks(sb)
from collections import Counter
ca, cb = Counter(ba), Counter(bb)
both = sum((ca & cb).values())
la = set(l.strip() for l in sa.split("\n") if l.strip()); lb_lines = [l for l in sb.split("\n")]
uniq_b = sum(1 for l in lb_lines if l.strip() and l.strip() not in la)
na_l, nb_l = sa.count("\n"), sb.count("\n")
print(f"PAIR {A} ({na_l}) | {B} ({nb_l}) sum {na_l+nb_l}")
print(f"  headings A {len(ha)} B {len(hb)} matched {sum(1 for r in rows if r[0]=='equal')} differ {sum(1 for r in rows if r[0]=='differ')} only-A {sum(1 for r in rows if r[0]=='delete')} only-B {sum(1 for r in rows if r[0]=='insert')}")
print(f"  blocks A {len(ba)} B {len(bb)} identical-in-both {both} only-A {len(ba)-both} only-B {len(bb)-both}")
print(f"  union estimate (A lines + B non-blank lines not in A) {na_l + uniq_b}  (B unique non-blank {uniq_b})")
if TABLE:
    print("| # | " + A + " (H2/H3, line) | " + B + " (H2/H3, line) | match |")
    print("|---|---|---|---|")
    for i, (tag, a, b) in enumerate(rows, 1):
        f = lambda x: f"{'#'*x[0]} {x[1].replace('|','\\|')} (L{x[2]})" if x else "—"
        print(f"| {i} | {f(a)} | {f(b)} | {tag} |")
