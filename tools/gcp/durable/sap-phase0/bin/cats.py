"""usage: python3 -I cats.py <navdir> <sm-class.tsv> <twin-dir> <out.tsv>
全 sap/ パス（sitemap ∪ nav）に class・nav の節（L1 / L2）・twin の行数・文字数を付ける。"""
import sys, os, glob, collections
navdir, smc, twdir, out = sys.argv[1:5]
crumb = {}
for f in sorted(glob.glob(navdir + '/*.tsv')):
    for line in open(f, encoding='utf-8'):
        p, _, c = line.rstrip('\n').partition('\t')
        if not p.startswith('sap/'): continue
        if p not in crumb or len(c) > len(crumb[p]): crumb[p] = c
cls = {}
for line in open(smc, encoding='utf-8'):
    c, _, p = line.rstrip('\n').partition('\t')
    if p.startswith('sap/'): cls[p] = c
paths = sorted(set(cls) | set(crumb))
rows = []
for p in paths:
    f = os.path.join(twdir, p.replace('/', '__') + '.md')
    if os.path.exists(f):
        s = open(f, encoding='utf-8').read(); ln = s.count('\n'); ch = len(s)
    else: ln = ch = -1
    c = crumb.get(p, ''); parts = c.split(' > ')
    rows.append((p, cls.get(p, 'nav-only'), parts[0] if c else '', parts[1] if c and len(parts) > 2 else '', ln, ch))
with open(out, 'w', encoding='utf-8') as o:
    o.write('path\tclass\tnav1\tnav2\tlines\tchars\n')
    for r in rows: o.write('\t'.join(map(str, r)) + '\n')
print('paths', len(rows), 'with twin', sum(1 for r in rows if r[4] >= 0))
