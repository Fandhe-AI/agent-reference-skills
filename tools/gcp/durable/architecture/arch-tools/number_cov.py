"""Numeric values in each twin (percentages, values with units, nines, money-free) missing from the pages citing it.
usage: python3 -I number_cov.py <references dir> <twin dir> [category ...]"""
import os, re, sys
ref, twin = sys.argv[1], sys.argv[2]
cats = sys.argv[3:] or sorted(d for d in os.listdir(ref) if os.path.isdir(os.path.join(ref, d)))
UNIT = r'(?:%|(?:percent|ms|milliseconds?|seconds?|minutes?|hours?|days?|weeks?|months?|years?|GB|TB|PB|MB|Gbps|Mbps|GiB|TiB|vCPUs?|zones?|regions?|replicas?|nodes?|instances?|times)\b)'
PAT = re.compile(r'(?<![\w.$/-])(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s?(' + UNIT + r')', re.I)
def strip_links(t): return re.sub(r'\]\([^)]*\)', ']', re.sub(r'https?://\S+', '', t))
def norm(t): return re.sub(r'\s+', ' ', strip_links(t)).lower()
tot = miss = 0
for c in cats:
    by = {}
    for f in sorted(os.listdir(os.path.join(ref, c))):
        if not f.endswith('.md') or f == 'README.md': continue
        t = open(os.path.join(ref, c, f), encoding='utf-8').read()
        m = re.search(r'^source:\s*(\S+)', t, re.M)
        if m: by.setdefault(m.group(1), []).append(t)
    for src, texts in by.items():
        tw = os.path.join(twin, src.replace('https://docs.cloud.google.com/', '').strip('/').replace('/', '__') + '.md')
        if not os.path.exists(tw): continue
        page = norm(' '.join(texts)).replace(' percent', '%')
        seen = set()
        for m in PAT.finditer(norm(open(tw, encoding='utf-8').read())):
            v, u = m.group(1), m.group(2).lower()
            key = (v, u.rstrip('s'))
            if key in seen: continue
            seen.add(key); tot += 1
            u2 = '%' if u in ('%', 'percent') else u.rstrip('s')
            if not re.search(r'(?<![\d.])' + re.escape(v) + r'\s?-?' + re.escape(u2), page):
                miss += 1; print(f'NUM {c}\t{os.path.basename(tw)}\t{v} {u}')
print(f'values {tot} missing {miss}')
