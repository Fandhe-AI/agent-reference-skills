"""Usage: python3 -I links.py <twin dir[,dir...]> <known.txt> -> "<count>\t<path>" 対象接頭辞（tgt.TGT）へのリンクで known に無いもの（被リンク数順）"""
import os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tgt import TGT
from collections import Counter
known = {l.strip() for l in open(sys.argv[2]) if l.strip()}
c = Counter()
for f in [x for d in sys.argv[1].split(',') for x in glob.glob(d + '/*.md')]:
    s = open(f, encoding='utf-8').read()
    for u in set(re.findall(r'\]\((https://(?:docs\.)?cloud\.google\.com/[^)\s]+)\)', s)):
        p = re.sub(r'^https://(docs\.)?cloud\.google\.com/', '', re.sub(r'[?#].*', '', u)).rstrip('/')
        if TGT.match(p) and p not in known and not re.search(r'/(reference|rest|rpc)(/|$)|release-notes|/sla|/samples/|pricing|/deprecations|\.(png|svg|yaml|json|txt)$', p):
            c[p] += 1
for p, n in c.most_common(): print(f"{n}\t{p}")
