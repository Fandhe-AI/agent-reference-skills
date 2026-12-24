#!/usr/bin/env python3
"""ツリー内の .md の秘密情報パターン一致を、値を A/a/9 の形に伏せて分類する（secret_shapes.py と同じ分類 + 形の表示）。
使い方: secret_shapes_tree.py <dir>。説明できない形が 1 件でもあれば exit 3、.md が 1 つも無いか、読めないディレクトリがあれば exit 2。"""
import collections, os, re, sys
RX = re.compile(r'(password|passwd|secret|client_secret|api_?key|[a-z_]*token|aws_secret_access_key|private_?key)\s*[:=]\s*(\S{8,})', re.I)
def shape(v):
    return re.sub(r'[a-z]', 'a', re.sub(r'[A-Z]', 'A', re.sub(r'[0-9]', '9', v)))
c = collections.Counter(); ex = collections.defaultdict(collections.Counter); per = collections.Counter(); seen = 0
root = sys.argv[1]
def stop(e): print('検査失敗: 読み取り', type(e).__name__); sys.exit(2)
for d, _, fs in os.walk(root, onerror=stop):
    for f in sorted(fs):
        if not f.endswith('.md'): continue
        seen += 1
        p = os.path.join(d, f)
        for ln in open(p, encoding='utf-8'):
            for k, v in RX.findall(ln):
                u = v.lstrip('"\'`')
                if u.startswith('$('): t = 'command substitution'
                elif u.startswith(('$', '{', '<')): t = 'variable or placeholder'
                elif re.match(r'(os\.(environ|getenv)|process\.env|getpass|None\b|null\b|true\b|false\b)', u): t = 'code reference'
                elif re.fullmatch(r'["\'`]?[A-Z_][A-Z0-9_]*["\'`,;)}\]]*', v): t = 'upper-case placeholder'
                elif re.fullmatch(r'["\'`]?your[-_a-z]*["\'`,;)}]*', v): t = 'your-* placeholder'
                else: t = 'UNEXPLAINED'
                c[t] += 1; per[(os.path.relpath(p, root), t)] += 1
                ex[t][f'{k.lower()} = {shape(v)}'] += 1
if not seen: sys.exit(2)  # ディレクトリ無しなどを「検出なし」にしない
for k, n in sorted(c.items()): print(f'{k}: {n}')
print('--- per file')
for (p, t), n in sorted(per.items()): print(f'{n:4d} {t:24s} {p}')
print('--- shapes (masked)')
for t in sorted(ex):
    for s, n in ex[t].most_common(): print(f'{t} | {n:3d} | {s}')
sys.exit(3 if c['UNEXPLAINED'] else 0)
