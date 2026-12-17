#!/usr/bin/env python3
"""iam-actions ページの docs twin snippet が、取得した twin とバイト単位で一致するかを確かめる（2026-12-01、ユーザー決定 7）。
選んだコード（iam_twins.py / gen_iam.py）とは独立に、公開ページだけを読む: 「Snippet taken from <URL> (lines a-b of the
Markdown twin」の行の URL を manifest.tsv の実効 URL（HTTP 200・Markdown）で引き、保存した twin の a..b 行を
"\\n" で連結したものと、直後の fence の本文が完全に一致すること、twin の sha256 が manifest の記録と同じことを見る。
使い方: python3 -I verify_twin_snippets.py <生成物のルート> <data/iam-twins dir> [--dump <dir>]
--dump を渡すと、照合した snippet の本文を <dir>/<n>.md に書く（secret_gate.py --root で検査するため。値は出力しない）。
終了コード: 不一致・引けない URL が 1 件でもあれば 1。"""
import sys, os, re, glob, csv, hashlib
root, tw = sys.argv[1], sys.argv[2]
dump = sys.argv[sys.argv.index('--dump') + 1] if '--dump' in sys.argv else None
man = {}
for r in csv.DictReader(open(os.path.join(tw, 'manifest.tsv'), encoding='utf-8'), delimiter='\t'):
    if r['http_code'] == '200' and 'markdown' in r['content_type'].lower():
        man[r['effective_url']] = r
PRE = re.compile(r'^Snippet taken from (https://docs\.aws\.amazon\.com/\S+)\.html \(lines (\d+)-(\d+) of its Markdown twin '
                 r'(https://docs\.aws\.amazon\.com/\S+)\.md, retrieved ')
n = bad = 0
pages = set()
for p in sorted(glob.glob(os.path.join(root, '**', 'references', 'iam-actions', '*.md'), recursive=True)):
    L = open(p, encoding='utf-8').read().split('\n')
    for i, l in enumerate(L):
        m = PRE.match(l)
        if not m:
            continue
        n += 1
        pages.add(p)
        url, a, b = m.group(4) + '.md', int(m.group(2)), int(m.group(3))
        if m.group(1) != m.group(4):  # docs ページと twin が同じページを指すこと
            bad += 1; print('NG page and twin URLs differ', p, i + 1); continue
        if i + 2 >= len(L) or L[i + 1] != '' or not L[i + 2].startswith('```'):
            bad += 1; print('NG fence not after preface', p, i + 1); continue
        j = i + 3
        while j < len(L) and L[j] != '```':
            j += 1
        body = '\n'.join(L[i + 3:j])
        r = man.get(url)
        if not r:
            bad += 1; print('NG url not in manifest', p, i + 1); continue
        raw = open(os.path.join(tw, 'tw', r['file']), 'rb').read()
        if hashlib.sha256(raw).hexdigest() != r['sha256']:
            bad += 1; print('NG twin sha256 differs from manifest', p, i + 1); continue
        src = '\n'.join(raw.decode('utf-8').split('\n')[a - 1:b])
        if src.encode() != body.encode():
            bad += 1; print('NG body differs from twin lines', p, i + 1); continue
        if dump:
            os.makedirs(dump, exist_ok=True)
            open(os.path.join(dump, f'{n}.md'), 'w', encoding='utf-8').write(body + '\n')
print(f'twin snippets checked {n} on {len(pages)} pages, mismatches {bad}')
sys.exit(1 if bad else 0)
