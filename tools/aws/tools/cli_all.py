#!/usr/bin/env python3
"""CLI v2 リファレンスの全名前空間（<ns>/index.html、461 件）と、モデル由来のコマンド名を全件突合する（Phase 0-9）。
使い方: python3 -I cli_all.py <api-models-aws dir> <html dir> <out tsv>
- model 側: 到達可能 operation を xform(op, '-') し、CLI v2 の removals.py で消される名前を除く
- ref 側: 索引ページの <cmd>.html リンク
- ref-only = モデルに無い手書きコマンド（wait / customization 等。aws-cli スキルか各サービススキルの手書き対象）
- model-only = リファレンスに載らない operation（deprecated で _UNDOCUMENTED のもの等）
モデルの無い名前空間（s3 / configure / ddb 等）はページ上の全コマンドを手書き対象として数える。"""
import sys, os, re, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_ops import xform, cli_removals, Model

A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(A, 'services.tsv'), encoding='utf-8'), delimiter='\t'))
by_cli = {r['cli']: r for r in rows if r['cli'] and r['cli'] != '-'}
rem = cli_removals()
models, html, out = sys.argv[1:4]
tot = collections.Counter()
wait = 0
with open(out, 'w', encoding='utf-8') as w:
    w.write('ns\tmodel\tref\tmodel_cmds\tref_only\tmodel_only\n')
    for f in sorted(os.listdir(html)):
        ns = f[:-5]
        h = open(os.path.join(html, f), encoding='utf-8', errors='replace').read()
        ref = set(re.findall(r'href="([a-z0-9-]+)(?:/index)?\.html"', h)) - {'index'}
        r = by_cli.get(ns)
        if not r:
            tot['ns_no_model'] += 1
            tot['ref_only'] += len(ref)
            w.write(f'{ns}\t-\t{len(ref)}\t0\t{" ".join(sorted(ref))}\t\n')
            continue
        m = Model(os.path.join(models, r['file']))
        boto = {'s3api': 's3', 'deploy': 'codedeploy', 'configservice': 'config', 'eventsv2': 'eventbridgev2'}.get(ns, ns)
        gen = {xform(o.split('#')[1], '-') for o in m.ops} - {x for (s, x) in rem if s in (ns, boto)}
        ro, mo = sorted(ref - gen), sorted(gen - ref)
        wait += sum(1 for x in ro if x == 'wait')
        tot['ns_model'] += 1; tot['model_cmds'] += len(gen); tot['ref'] += len(ref); tot['ref_only'] += len(ro)
        tot['model_only'] += len(mo); tot['ns_with_ref_only'] += bool(ro)
        w.write(f'{ns}\t{r["id"]}\t{len(ref)}\t{len(gen)}\t{" ".join(ro)}\t{" ".join(mo)}\n')
print(dict(tot), 'of which wait', wait)
