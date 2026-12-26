#!/usr/bin/env python3
"""gen_ops.pin_pages の自己テスト（2026-12-26）。使い方: python3 -I pin_pages_selftest.py（失敗は終了コード 1）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_ops import pin_pages  # noqa: E402


def run(where, old, items, sizes):
    pages = pin_pages((where, old), items, lambda x: x, lambda x: (sizes[x], sizes[x]), 1500, None, 'selftest')
    return [list(p) for p in pages]


bad = 0
for name, got, want in (
    ('grown tail is moved', run({'a': 1, 'b': 1}, {1: (1400, 1400)}, ['a', 'b'], {'a': 800, 'b': 800}), [['a'], ['b']]),
    ('a nearly page-sized tail stays', run({'a': 1, 'b': 1}, {1: (1490, 1490)}, ['a', 'b'], {'a': 20, 'b': 1510}),
     [['a', 'b']]),
    ('unchanged page is kept', run({'a': 1, 'b': 1}, {1: (1400, 1400)}, ['a', 'b'], {'a': 700, 'b': 700}), [['a', 'b']]),
):
    print(f'{name}: {"ok" if got == want else "NG " + repr(got)}')
    bad |= got != want
sys.exit(1 if bad else 0)
