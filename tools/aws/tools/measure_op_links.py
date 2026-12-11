#!/usr/bin/env python3
"""計測専用（2026-12-02）: md_ops.opmap の (model, operation) -> IAM action の各対応を、SAR Markdown の action 表の
リンク（action 名のリンク先が API Reference の operation ページか）と突き合わせる。何も書き出さない。

使い方: python3 -I measure_op_links.py <api-models-aws dir> <sar full.md>
出力: リンクの種類別の件数、モデルごとの「同名 operation ページへのリンク」の名前空間（URL のディレクトリ + API_<ns>_ の ns）の票、
同名 operation が複数の名前空間に現れる operation 名の数。"""
import sys, os, re, csv, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from md_ops import load_md, opmap  # noqa: E402
from gen_ops import Model, boto_for  # noqa: E402
from op_links import link_of  # noqa: E402


def main():
    model_dir, full_md = sys.argv[1], sys.argv[2]
    rows = list(csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'services.tsv'), encoding='utf-8'), delimiter='\t'))
    md = load_md(full_md)
    mops = {r['id']: {o.split('#')[1] for o in Model(os.path.join(model_dir, r['file'])).ops} for r in rows}
    auth, pref, stat = opmap(md, rows, mops, {r['id']: boto_for(r, None) for r in rows})
    kinds = collections.Counter()
    votes = collections.defaultdict(collections.Counter)
    for (mid, op), acts in auth.items():
        for a in acts:
            p, _, n = a.partition(':')
            ent = md.get(p, {}).get('actions', {}).get(n) if p in md else None
            if ent is None:
                kinds['action_not_in_md_table'] += 1
                continue
            lk = link_of(ent['doc_url'])
            if lk is None:
                kinds['link_not_api_page'] += 1
            elif lk[1] == op:
                kinds['link_same_op_name'] += 1
                votes[mid][lk[0]] += 1
            else:
                kinds['link_other_op_name'] += 1
    print('kinds', dict(kinds))
    multi = {m: dict(v) for m, v in votes.items() if len(v) > 1}
    print('models with votes', len(votes), 'models voting for >1 namespace', len(multi))
    for m, v in sorted(multi.items()):
        print('  MULTI', m, v)
    # 同名 operation が複数の名前空間のページを持つ operation 名
    pages = collections.defaultdict(set)
    for p, svc in md.items():
        for n, a in svc['actions'].items():
            lk = link_of(a['doc_url'])
            if lk:
                pages[lk[1]].add(lk[0])
    amb = {o: ns for o, ns in pages.items() if len(ns) > 1}
    print('operation names with API pages', len(pages), 'in >1 namespace', len(amb))
    for o in sorted(amb)[:15]:
        print('  AMB', o, sorted(amb[o]))


if __name__ == '__main__':
    main()
