#!/usr/bin/env python3
"""2 つの生成物の operation ページの「- IAM actions:」行を比べる（2026-12-02、Task 1 の変更件数の集計）。
生成器は import しない（check_op_actions.read_pages でページだけを読む）。

使い方: python3 -I compare_op_actions.py <before root> <after root> [--examples N]
出力: 変わった operation の件数（スキル別・モデル別、mapped→mapped / mapped→not listed / not listed→mapped の内訳）と例。"""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_op_actions import read_pages  # noqa: E402


def skill_of(f, root):
    return os.path.relpath(f, root).split(os.sep)[0]


def main():
    a, b = sys.argv[1], sys.argv[2]
    nex = int(sys.argv[sys.argv.index('--examples') + 1]) if '--examples' in sys.argv else 10
    A, B = read_pages(a), read_pages(b)
    if set(A) != set(B):
        print('operation sets differ:', len(set(A) - set(B)), 'only before,', len(set(B) - set(A)), 'only after')
    kinds = collections.Counter()
    by_model = collections.Counter()
    by_skill = collections.Counter()
    ch = []
    for k in sorted(set(A) & set(B)):
        x, y = A[k][0], B[k][0]
        if x == y:
            continue
        kind = ('mapped->mapped' if x and y else 'mapped->not listed' if x else 'not listed->mapped')
        kinds[kind] += 1
        by_model[k[0]] += 1
        by_skill[skill_of(B[k][1], b)] += 1
        ch.append((k, x, y, os.path.relpath(B[k][1], b)))
    print('operations compared', len(set(A) & set(B)), 'changed', len(ch), dict(kinds))
    print('by skill', dict(by_skill.most_common()))
    print('by model', dict(by_model.most_common()))
    # 例: mapped->mapped を優先し、残りを not listed から
    ex = [c for c in ch if c[1] and c[2]] + [c for c in ch if not (c[1] and c[2])]
    for (mid, op), x, y, f in ex[:nex]:
        print(f'EX {mid} {op} ({f}): before {x or "not listed"} -> after {y or "not listed"}')


if __name__ == '__main__':
    main()
