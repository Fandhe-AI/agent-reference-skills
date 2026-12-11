"""apimig の生成物の規模（読み取り専用）。使い方: scale_apimig.py <out root> <hand root> <skill>...
カテゴリ別（gcloud / iam / rest / rest-schemas）・API 別のページ数・行数・バイト数と、版別の節数（REST は `- Versions:` 行、
rest-schemas は見出し末尾の `(版)`、無印は優先版）を出す。手書き部分（hand/<skill>/ の全 .md）の行数・バイト数も出す。"""
import os, re, sys, glob, collections
out, hand, skills = sys.argv[1], sys.argv[2], sys.argv[3:]
def st(fs):
    return len(fs), sum(sum(1 for _ in open(f, encoding='utf-8')) for f in fs), sum(os.path.getsize(f) for f in fs)
for sk in skills:
    print(f'== {sk}')
    refs = os.path.join(out, sk, 'references'); tot = [0, 0, 0]
    for cat in sorted(os.listdir(refs)):
        fs = sorted(glob.glob(os.path.join(refs, cat, '**', '*.md'), recursive=True))
        p, l, b = st(fs); tot = [tot[0] + p, tot[1] + l, tot[2] + b]
        print(f'  {cat:13s} pages={p:4d} lines={l:7d} bytes={b:9d}')
        if cat in ('rest', 'rest-schemas'):
            for api in sorted(d for d in os.listdir(os.path.join(refs, cat)) if os.path.isdir(os.path.join(refs, cat, d))):
                afs = sorted(glob.glob(os.path.join(refs, cat, api, '*.md'))); p, l, b = st(afs); ver = collections.Counter()
                for f in afs:
                    t = open(f, encoding='utf-8').read()
                    if cat == 'rest':
                        for m in re.finditer(r'^- Versions: (.+)$', t, re.M):
                            for v in m.group(1).split(','): ver[v.strip()] += 1
                    else:
                        for m in re.finditer(r'^### `[^`]+`(?: \(([^)]+)\))?$', t, re.M): ver[m.group(1) or 'preferred'] += 1
                print(f'    {api:22s} pages={p:3d} lines={l:6d} bytes={b:8d} sections/ver={dict(sorted(ver.items()))}')
    print(f'  {"total":13s} pages={tot[0]:4d} lines={tot[1]:7d} bytes={tot[2]:9d}')
    hfs = sorted(glob.glob(os.path.join(hand, sk, '**', '*.md'), recursive=True)); p, l, b = st(hfs)
    print(f'  {"hand":13s} pages={p:4d} lines={l:7d} bytes={b:9d}')
