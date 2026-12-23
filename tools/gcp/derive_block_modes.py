#!/usr/bin/env python3
"""block_modes.json を作る: main の再生成済みページの `### gcloud ...` ブロックごとに、add_runnable.py の書き換えモード
（default / noproj / norewrite。add_runnable.py の BLOCK_MODES の説明を参照）のうち main の例と一致するものを選ぶ。
使い方: derive_block_modes.py <main-root> --lists <merged.lst>... --out <json> --gen <default-root> <noproj-root> <norewrite-root>
出力は完全一致のキーだけ。収録の block_modes.json は、この出力を人がグループ単位の末尾 `*` キーにまとめたもので、`--out` で上書きすると失われる。
  <x>-root: run.sh の出力ルート（<root>/<skill>/references/gcloud/...）。merged.<skill>.lst は main の `skills/<skill>/references/...` の一覧。"""
import re, json, collections, argparse
ap = argparse.ArgumentParser()
ap.add_argument('main'); ap.add_argument('--lists', nargs='+'); ap.add_argument('--out')
ap.add_argument('--gen', nargs=3)
a = ap.parse_args()

def blocks(t):
    parts = re.split(r'(?m)^(?=### )', t)
    return {p.split('\n')[0]: p for p in parts[1:]}

def sig(b):
    """比較する部分: help 本文（text フェンス）と、続く runnable form の bash フェンス。Adapted 行・Notes の文面は比べない。"""
    return '\n'.join(re.findall(r'```(?:text|bash)\n.*?\n```', b, re.S))

modes = collections.defaultdict(collections.Counter)
for lst in a.lists:
    for line in open(lst, encoding='utf-8'):
        f = line.strip()
        if '/gcloud/' not in f: continue
        rel = f[len('skills/'):]
        try: M = blocks(open(f'{a.main}/{f}', encoding='utf-8').read())
        except OSError: continue
        G = []
        for r in a.gen:
            try: G.append(blocks(open(f'{r}/{rel}', encoding='utf-8').read()))
            except OSError: G.append({})
        for k, mb in M.items():
            key = ' '.join(w for w in k[4:].split() if w not in ('alpha', 'beta'))
            ok = [n for n, g in zip(('default', 'noproj', 'norewrite'), G) if k in g and sig(g[k]) == sig(mb)]
            # IAM のブロック（default / noproj / norewrite が全て同じ）は決められないので数えない
            if len(ok) == 3: continue
            if not ok:
                # どのモードの例とも一致しない（ID のプレースホルダー等、別の差が残る）: --project の有無だけで決める。
                # main に無く default の生成にあるときは noproj、それ以外は決めない
                _p = lambda b: '--project=PROJECT_ID' in ((re.search(r'```text\n(.*?)\n```', b, re.S) or [0, ''])[1].split('\nEXAMPLES\n')[-1] if '\nEXAMPLES\n' in ((re.search(r'```text\n(.*?)\n```', b, re.S) or [0, ''])[1]) else '')
                if k in G[0] and _p(G[0][k]) and not _p(mb): ok = ['noproj~']
                else: continue
            modes[key][ok[0] if len(ok) == 1 else '|'.join(ok)] += 1
out = {}
for key, c in sorted(modes.items()):
    # 1 つのモードに決まればそれを採る。ブロックで割れる場合は件数の多いモード（同数は先に数えた方）
    singles = collections.Counter()  # `noproj` と `noproj~` は同じモードなので件数を合算する
    for m, n in c.items():
        if '|' not in m: singles[m.rstrip('~')] += n
    if len(singles) == 1:
        out[key] = next(iter(singles))
    elif not singles and any('default' not in m.split('|') for m in c):
        out[key] = 'noproj'  # noproj と norewrite の両方が main と一致する（どちらでも同じ出力）: 変更の小さい noproj
    elif len(singles) > 1:
        out[key] = max(singles, key=singles.get)
json.dump(out, open(a.out, 'w', encoding='utf-8'), indent=0, sort_keys=True)
print(len(out), collections.Counter(out.values()))
