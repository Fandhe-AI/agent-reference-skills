#!/usr/bin/env python3
"""iam-actions ページの fence の候補として、サービス自身の docs twin にある IAM ポリシー例（`"<prefix>:` を含む fence）を
探す（追加計測 2026-12-01、標本調査）。取得は bash 側の curl、この script は URL の一覧づくりと、取得済み twin の解析だけ。
使い方:
  python3 -I policy_example_probe.py pick  <sar full.md> <n> <seed> <out tsv>      # 標本の prefix と「using IAM」の URL
  python3 -I policy_example_probe.py links <tsv> <twin dir> <out tsv>               # 1 段目の twin から例ページへのリンクを拾う
  python3 -I policy_example_probe.py scan  <tsv> <twin dir> [<tsv2>]                 # fence に `"<prefix>:` があるか
twin は <twin dir>/<番号>.md（1 段目）と <番号>-<k>.md（2 段目）。取得した twin は信頼しないデータとして読むだけ。"""
import sys, os, re, random, csv
mode = sys.argv[1]
TRIAL = ['sts', 'lambda', 's3', 'dynamodb']


def twin(u):
    u = u.split('#')[0]
    return u[:-5] + '.md' if u.endswith('.html') else (u + 'index.md' if u.endswith('/') else None)


if mode == 'pick':
    t = open(sys.argv[2], encoding='utf-8').read()
    n, seed, out = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    sec = {}
    for s in re.split(r'^### Actions, resources, and condition keys for ', t, flags=re.M)[1:]:
        p = re.search(r'\(service prefix: `([^`]+)`\)', s)
        u = re.search(r'Learn how to secure this service and its resources by \[[^\]]*\]\((https://[^)]+)\)', s)
        if p and p.group(1) not in sec:
            sec[p.group(1)] = u.group(1) if u else ''
    pool = sorted(p for p in sec if p not in TRIAL)
    pick = TRIAL + random.Random(seed).sample(pool, n - len(TRIAL))
    print('md prefixes', len(sec), 'with a "using IAM" link', sum(1 for v in sec.values() if v), 'picked', len(pick))
    with open(out, 'w', encoding='utf-8') as f:
        for i, p in enumerate(pick):
            f.write(f'{i}\t{p}\t{sec[p]}\t{twin(sec[p]) or ""}\n')
elif mode == 'links':
    rows = [l.split('\t') for l in open(sys.argv[2], encoding='utf-8').read().splitlines()]
    d, out = sys.argv[3], sys.argv[4]
    with open(out, 'w', encoding='utf-8') as f:
        for i, p, u, tw in rows:
            fp = os.path.join(d, f'{i}.md')
            if not tw or not os.path.exists(fp):
                continue
            base = tw.rsplit('/', 1)[0] + '/'
            txt = open(fp, encoding='utf-8', errors='replace').read()
            cand = []
            for text, href in re.findall(r'\[([^\]]+)\]\(([^)\s]+)\)', txt):
                h = href if href.startswith('http') else base + href
                if re.search(r'example', text + ' ' + h, re.I) and re.search(r'polic|iam', text + ' ' + h, re.I):
                    h2 = twin(h) if h.endswith(('.html', '/')) else (h.split('#')[0] if h.split('#')[0].endswith('.md') else None)
                    if h2 and h2.startswith('https://docs.aws.amazon.com/') and h2 not in cand:
                        cand.append(h2)
            for k, h in enumerate(cand[:2]):
                f.write(f'{i}-{k}\t{h}\n')
else:
    rows = [l.split('\t') for l in open(sys.argv[2], encoding='utf-8').read().splitlines()]
    d = sys.argv[3]
    src2 = {}
    if len(sys.argv) > 4:
        for l in open(sys.argv[4], encoding='utf-8').read().splitlines():
            k, h = l.split('\t'); src2[k] = h
    hit = 0
    for i, p, u, tw in rows:
        files = [(f'{i}.md', tw)] + [(f'{k}.md', h) for k, h in src2.items() if k.split('-')[0] == i]
        found = None
        for fn, url in files:
            fp = os.path.join(d, fn)
            if not os.path.exists(fp):
                continue
            L = open(fp, encoding='utf-8', errors='replace').read().split('\n')
            j = 0
            while j < len(L):
                m = re.match(r'^\s*(```+|~~~+)', L[j])
                if not m:
                    j += 1; continue
                k = j + 1
                while k < len(L) and not L[k].strip().startswith(m.group(1)):
                    k += 1
                body = '\n'.join(L[j + 1:k])
                if f'"{p}:' in body and '"Statement"' in body:
                    found = (url, j + 2, k, k - j - 1); break
                j = k + 1
            if found:
                break
        hit += bool(found)
        print(f'{p}\t{"HIT" if found else "none"}\t{found if found else u}')
    print('prefixes with a policy-example fence', hit, 'of', len(rows))
