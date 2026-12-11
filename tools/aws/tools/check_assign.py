#!/usr/bin/env python3
"""service_map.py の割り当てを検査する（Phase 0-5 の孤児 0・重複 0）。
使い方: python3 -I check_assign.py <services.tsv> <iam_prefix.tsv> <sar json dir> [<out assign.tsv>]
- モデル側: services.tsv の 452 ID がちょうど 1 回 M に載る（孤児 = 未割り当て、余剰 = M にあるがモデルが無い）。
  重複は service_map.py の a() が assert で止める。
- SAR 側: 470 prefix それぞれの担当を、(1) S に直書き、(2) iam_prefix.tsv で対応付くモデルの担当、から導く。
  (1)(2) の両方にある / 複数モデルの担当が食い違う prefix を報告する。
- operation 数を担当スキル別に集計する（対象内 / OUT）。"""
import sys, os, csv, json, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from service_map import M, S, Q, L, P_OWNER


def main():
    svc, ipx, sar_dir = sys.argv[1:4]
    rows = list(csv.DictReader(open(svc, encoding='utf-8'), delimiter='\t'))
    ids = {r['id'] for r in rows}
    orphan = sorted(ids - set(M))
    extra = sorted(set(M) - ids)
    print('models', len(ids), 'assigned', len(set(M) & ids), 'orphans', len(orphan), orphan[:10], 'extra', len(extra), extra[:10])
    prefixes = {json.load(open(f, encoding='utf-8'))['Name'] for f in glob.glob(os.path.join(sar_dir, '*.json'))}
    via = collections.defaultdict(set)
    for line in open(ipx, encoding='utf-8'):
        c = line.rstrip('\n').split('\t')
        if c[0] in ('id', '#unmatched') or c[1] == '-':
            continue
        for p in c[1].split(','):
            via[p].add(M.get(c[0], '?'))
    owner, conflict, both = {}, [], []
    for p in sorted(prefixes):
        cands = set(via.get(p, set()))
        if p in S:
            if cands:
                both.append(p)
            cands.add(S[p])
        if p in P_OWNER and P_OWNER[p] in cands:
            owner[p] = P_OWNER[p]
            if len(cands) > 1:
                print('RESOLVED', p, sorted(cands), '->', P_OWNER[p])
        elif len(cands) == 1:
            owner[p] = next(iter(cands))
        elif len(cands) > 1:
            conflict.append((p, sorted(cands)))
    p_orphan = sorted(prefixes - set(owner) - {c[0] for c in conflict})
    s_extra = sorted(set(S) - prefixes)
    print('sar prefixes', len(prefixes), 'owned', len(owner), 'orphans', len(p_orphan), p_orphan[:10],
          'conflicts', len(conflict), 'in S and via model', len(both), both[:5], 'S not in SAR', len(s_extra), s_extra[:5])
    for c in conflict:
        print('CONFLICT', c)
    ops = collections.Counter()
    n = collections.Counter()
    for r in rows:
        ops[M.get(r['id'], '?')] += int(r['ops'])
        n[M.get(r['id'], '?')] += 1
    tin = sum(v for k, v in ops.items() if k != 'OUT')
    print('operations in-scope', tin, 'OUT', ops['OUT'], 'total', sum(ops.values()),
          '| services in-scope', sum(v for k, v in n.items() if k != 'OUT'), 'OUT', n['OUT'])
    print('legacy (L) ops', sum(int(r['ops']) for r in rows if r['id'] in L), 'services', len(L))
    print('needs confirmation (Q) entries', len(Q))
    for k in sorted(ops, key=lambda k: -ops[k]):
        print(f'  {k}\tservices {n[k]}\tops {ops[k]}')
    if len(sys.argv) > 4:
        with open(sys.argv[4], 'w', encoding='utf-8') as w:
            w.write('kind\tname\tskill\tops\tlegacy\tconfirm\n')
            for r in rows:
                w.write(f"model\t{r['id']}\t{M.get(r['id'], '?')}\t{r['ops']}\t{L.get(r['id'], '')}\t{Q.get(r['id'], '')}\n")
            for p in sorted(prefixes):
                w.write(f"prefix\t{p}\t{owner.get(p, '?')}\t\t\t{Q.get(p, '')}\n")
    sys.exit(1 if orphan or extra or p_orphan or conflict or s_extra else 0)


if __name__ == '__main__':
    main()
