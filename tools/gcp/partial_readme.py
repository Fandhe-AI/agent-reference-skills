#!/usr/bin/env python3
"""分割 PR 用のカテゴリ README を作る。生成物の完全版 README から、ブランチに実在するページの行だけを残して書き出す。
使い方: partial_readme.py <完全版 README> <書き出し先 README>（書き出し先ディレクトリの実ファイルで行を絞る）"""
import os, re, sys
src, dst = sys.argv[1], sys.argv[2]
d = os.path.dirname(dst)
out = []


def pages(root):
    return sum(1 for _, _, fs in os.walk(root) for f in fs if f.endswith('.md') and f != 'README.md')


for line in open(src).read().split('\n'):
    m = re.search(r'\]\(\./([^)]+)\)', line)
    if m and line.startswith('|') and not os.path.exists(os.path.join(d, m.group(1))):
        continue
    # 下位カテゴリの README への行は、そのカテゴリがまだ一部しか投入されていなければ説明に投入状況を足す
    if m and line.startswith('|') and m.group(1).endswith('/README.md'):
        sub = os.path.dirname(m.group(1))
        have, total = pages(os.path.join(d, sub)), pages(os.path.join(os.path.dirname(src), sub))
        if have < total:
            cells = line.split('|')
            # 下位の索引に載る行の件数を足し、完成時の総数と並べる（#1254 の Codex P2）
            # gcloud グループの「N commands across release tracks」も、収録済みページのコマンド数を並べる（#1265 の Codex P2）
            mc = re.match(r'\s*(\d+) (schemas|schema definitions|commands)\b', cells[2])
            if mc:
                got = 0
                unit = r'commands?' if mc.group(2) == 'commands' else r'(?:schemas|schema definitions)'
                for row in open(os.path.join(os.path.dirname(src), sub, 'README.md')).read().split('\n'):
                    mr = re.search(r'\|\s*(\d+) ' + unit + r'\b.*\]\(\./([^)]+)\)', row)
                    if mr and os.path.exists(os.path.join(d, sub, mr.group(2))):
                        got += int(mr.group(1))
                cells[2] = cells[2].replace(f'{mc.group(1)} {mc.group(2)}', f'{got} of {mc.group(1)} {mc.group(2)}', 1)
            # gcloud グループの行は公式リファレンスへ直接リンクする（#1265 r22 の Codex P2: 未収録ページを探す導線）
            mg = re.match(r'\s*gcloud ([a-z0-9-]+)\s*$', cells[1])
            ref = (f'[official reference](https://docs.cloud.google.com/sdk/gcloud/reference/{mg.group(1)})' if mg else 'official reference')
            cells[2] = cells[2].rstrip() + f' (partially added: {have} / {total} pages so far; for pages not listed, see the {ref}) '
            line = '|'.join(cells)
    out.append(line)
open(dst, 'w').write('\n'.join(out))
