#!/usr/bin/env python3
"""計測専用（2026-12-02）: SAR Markdown の「API operations defined by」節で、同じ節の同じ operation 名が複数のモデルに
割り当たる項目（SAR が operation 名で畳んでいるもの。s3 と s3control の PutBucketTagging 等）を数え、
畳まれていない operation だけから各モデルの API Reference の名前空間（op_links.link_of）を数える。何も書き出さない。

使い方: python3 -I measure_collapsed.py <api-models-aws dir> <sar full.md>"""
import sys, os, csv, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from md_ops import load_md, model_keys  # noqa: E402
from gen_ops import Model, boto_for  # noqa: E402
from op_links import link_of  # noqa: E402


def main():
    model_dir, full_md = sys.argv[1], sys.argv[2]
    rows = list(csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'services.tsv'), encoding='utf-8'), delimiter='\t'))
    md = load_md(full_md)
    mops = {r['id']: {o.split('#')[1] for o in Model(os.path.join(model_dir, r['file'])).ops} for r in rows}
    boto_of = {r['id']: boto_for(r, None) for r in rows}
    keys = {r['id']: model_keys(r, boto_of[r['id']]) for r in rows}
    group = collections.defaultdict(set)
    items = []
    for p, svc in md.items():
        for op, sdk, acts in svc['opitems']:
            t = [mid for mid in mops if (set(boto_of[mid]) & set(sdk) if sdk else p in keys[mid]) and op in mops[mid]]
            items.append((p, op, sdk, acts, t))
            group[(p, op)] |= set(t)
    coll = {k: v for k, v in group.items() if len(v) > 1}
    print('items', len(items), 'groups', len(group), 'collapsed groups', len(coll),
          'models involved', len({m for v in coll.values() for m in v}))
    print('collapsed by prefix', collections.Counter(p for p, _ in coll).most_common(30))
    votes = collections.defaultdict(collections.Counter)
    for p, op, sdk, acts, t in items:
        if (p, op) in coll:
            continue
        for mid in t:
            for a in acts:
                pp, _, n = a.partition(':')
                ent = md.get(pp, {}).get('actions', {}).get(n) if pp in md else None
                lk = link_of(ent['doc_url']) if ent else None
                if lk and lk[1] == op:
                    votes[mid][lk[0]] += 1
    inv = sorted({m for v in coll.values() for m in v})
    for m in inv:
        v = votes.get(m, collections.Counter())
        tot = sum(v.values())
        top = v.most_common(2)
        print('NS', m, 'total', tot, top)


if __name__ == '__main__':
    main()
