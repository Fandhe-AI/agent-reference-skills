"""Usage: python3 -I pairdiff.py <twin dir> <pathA> <pathB> -> "<diff> <linesA> <linesB> A B"（空行除く +/- 行数）"""
import difflib, os, sys
d, a, b = sys.argv[1:4]
def r(p): return open(os.path.join(d, p.replace('/', '__') + '.md'), encoding='utf-8').read()
sa, sb = r(a), r(b)
la = [l.strip() for l in sa.splitlines() if l.strip()]; lb = [l.strip() for l in sb.splitlines() if l.strip()]
n = sum(1 for l in difflib.unified_diff(la, lb, lineterm='', n=0) if l[:1] in '+-' and not l.startswith(('+++', '---')))
print(n, sa.count('\n'), sb.count('\n'), a, b)
