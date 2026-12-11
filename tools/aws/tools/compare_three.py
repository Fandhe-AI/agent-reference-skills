#!/usr/bin/env python3
"""base（修正前）→ prev（前回の修正）で変わった operation が、new（今回）でどうなったかを数える（2026-12-02、#1487 再レビュー P0-1）。
使い方: python3 -I compare_three.py <base root> <prev root> <new root> [--examples N]
出力: prev で変わった operation のうち new でさらに変わった数（サービス別）、prev で not listed だったもののうち new で
載るようになった数、例。加えて base → new で変わった operation の総数と内訳。"""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_op_actions import read_pages  # noqa: E402


def main():
    b, p, n = sys.argv[1:4]
    nex = int(sys.argv[sys.argv.index('--examples') + 1]) if '--examples' in sys.argv else 12
    B, P, N = read_pages(b), read_pages(p), read_pages(n)
    ch = [k for k in sorted(set(B) & set(P)) if B[k][0] != P[k][0]]
    nl = [k for k in ch if not P[k][0]]
    again = [k for k in ch if P[k][0] != N.get(k, (None,))[0]]
    rec = [k for k in nl if N.get(k, (None,))[0]]
    by = collections.Counter(k[0] for k in again)
    print(f'changed in prev {len(ch)} | of which changed again in new {len(again)} | prev not listed {len(nl)} | '
          f'now listed {len(rec)} | still not listed {len(nl) - len(rec)}')
    print('changed again by model', dict(by.most_common()))
    back = [k for k in ch if N.get(k, (None,))[0] == B[k][0]]
    print('back to the base mapping', len(back), dict(collections.Counter(k[0] for k in back).most_common()))
    for k in again[:nex]:
        print(f'EX {k[0]} {k[1]}: base {B[k][0] or "not listed"} | prev {P[k][0] or "not listed"} | new {N[k][0] or "not listed"}')
    for k in [k for k in nl if k not in rec][:nex]:
        print(f'STILL {k[0]} {k[1]}: base {B[k][0]} | new not listed')
    tot = collections.Counter()
    for k in sorted(set(B) & set(N)):
        x, y = B[k][0], N[k][0]
        if x != y:
            tot['mapped->mapped' if x and y else 'mapped->not listed' if x else 'not listed->mapped'] += 1
    print('base -> new changed', sum(tot.values()), dict(tot))


if __name__ == '__main__':
    main()
