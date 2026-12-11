"""Usage: python3 -I normdiff.py <twin dir> <prefA> <prefB> [replacements a=>b ...]
同名ページ（prefA/X と prefB/X）について、置換で製品名・パス差を正規化した後の diff 行数（difflib の +/- 行、空行除く）を出す。
出力: <diff> <linesA> <linesB> <X>"""
import difflib, os, sys
d, A, B = sys.argv[1], sys.argv[2], sys.argv[3]
reps = [r.split("=>") for r in sys.argv[4:]]
def norm(s):
    for a, b in reps: s = s.replace(a, b)
    return [l.strip() for l in s.splitlines() if l.strip()]
fa = {f[len(A):]: f for f in os.listdir(d) if f.startswith(A)}
fb = {f[len(B):]: f for f in os.listdir(d) if f.startswith(B)}
out = []
for k in sorted(set(fa) & set(fb)):
    sa = open(os.path.join(d, fa[k]), encoding="utf-8").read(); sb = open(os.path.join(d, fb[k]), encoding="utf-8").read()
    la, lb = norm(sa), norm(sb)
    n = sum(1 for l in difflib.unified_diff(la, lb, lineterm="", n=0) if l[:1] in "+-" and not l.startswith(("+++", "---")))
    out.append((n, sa.count("\n"), sb.count("\n"), k[:-3]))
for r in sorted(out, reverse=True): print(*r)
