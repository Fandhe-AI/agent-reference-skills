#!/usr/bin/env python3
"""refetch_unreachable.sh の result.tsv を prefix ごとに分類する（2026-12-02、Task 5）。
使い方: python3 -I refetch_summary.py <result.tsv> > summary.tsv（集計は標準エラー）
分類: twin-now-ok（.md twin が text/markdown で取れた）/ redirect-to-landing（.html が別 URL、多くはガイドの入口へ転送。
リンク先のページが無くなったもの）/ page-exists-no-twin（.html は同じ URL で 200 だが twin は 404 か HTML）/ page-404 /
other-<code>。"""
import csv, sys, collections
r = collections.defaultdict(dict)
for x in csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter='\t'):
    r[x['prefix']][x['kind']] = x
c = collections.Counter()
print('prefix\toutcome\ttwin_code\ttwin_type\thtml_code\thtml_url\thtml_effective_url')
for p, k in sorted(r.items()):
    t, h = k['twin'], k['html']
    if t['http_code'] == '200' and 'markdown' in t['content_type']:
        o = 'twin-now-ok'
    elif h['http_code'] == '200' and h['effective_url'].split('#')[0] != h['url'].split('#')[0]:
        o = 'redirect-to-landing' if h['effective_url'].endswith('/') else 'redirect-elsewhere'
    elif h['http_code'] == '200':
        o = 'page-exists-no-twin'
    elif h['http_code'] == '404':
        o = 'page-404'
    else:
        o = 'other-' + h['http_code']
    c[o] += 1
    print(p, o, t['http_code'], t['content_type'], h['http_code'], h['url'], h['effective_url'], sep='\t')
print(dict(c), file=sys.stderr)
