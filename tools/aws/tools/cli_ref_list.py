#!/usr/bin/env python3
"""AWS CLI v2 コマンドリファレンスの名前空間索引（<ns>/index.html、Phase 0 で取得した 461 件）から (名前空間, コマンド) の一覧を作る。
使い方: python3 -I cli_ref_list.py <html dir（$S/b/cli/svc）> <out tsv（$A/cli_ref_commands.tsv）>
gen_ops.py は CLI 列にこの一覧にあるコマンドだけを載せる（大文字小文字変換で作った名前を一覧で検証する。brief-trial-prep.md Task 2）。
抽出規則は cli_all.py と同じ（索引ページの <cmd>.html / <cmd>/index.html へのリンク、index を除く）。"""
import sys, os, re
html, out = sys.argv[1:3]
n = 0
with open(out, 'w', encoding='utf-8') as w:
    w.write('ns\tcommand\n')
    for f in sorted(os.listdir(html)):
        if not f.endswith('.html'):
            continue
        ns = f[:-5]
        h = open(os.path.join(html, f), encoding='utf-8', errors='replace').read()
        for c in sorted(set(re.findall(r'href="([a-z0-9-]+)(?:/index)?\.html"', h)) - {'index'}):
            w.write(f'{ns}\t{c}\n'); n += 1
print('namespaces', len([f for f in os.listdir(html) if f.endswith('.html')]), 'commands', n)
