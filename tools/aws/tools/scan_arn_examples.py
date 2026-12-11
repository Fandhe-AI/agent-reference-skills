#!/usr/bin/env python3
"""モデルの説明にある ARN の例が、そのメンバー（またはシェイプ）の smithy.api#pattern に合うかを全モデルで調べる（2026-12-02、
#1487 round 3。説明の写し間違い（StorageLensAwsOrg.Arn の Region 付きの Organizations ARN 等）を見つける）。何も書き出さない。
使い方: python3 -I scan_arn_examples.py <api-models-aws dir> [--show N]
プレースホルダー（{ } < > $ や大文字の語、"..."）を含む例は照合しない。"""
import sys, os, re, json, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doc_tags import KNOWN  # noqa: E402

ARN = re.compile(r'arn:[A-Za-z0-9-]+:[A-Za-z0-9-]*:[^\s"\'`,;()\[\]]*')


def strip(d):
    # <i>us-east-1</i> のように例の途中に書式タグが入るので、書式タグ（doc_tags.KNOWN）は空文字に置き換える（空白にすると例が
    # 切れる）。<region> 等のプレースホルダーは残し、照合から外す
    return re.sub(r'</?([A-Za-z][A-Za-z0-9-]*)\b[^>]*>', lambda m: '' if m.group(1).lower() in KNOWN else m.group(0), d)


def main():
    root = sys.argv[1]
    show = int(sys.argv[sys.argv.index('--show') + 1]) if '--show' in sys.argv else 40
    c = collections.Counter(); bad = []
    for f in sorted(glob.glob(os.path.join(root, 'models', '*', 'service', '*', '*.json'))):
        mid = f.split(os.sep)[-4]
        sh = json.load(open(f, encoding='utf-8'))['shapes']
        for sid, s in sh.items():
            for mk, mv in list(s.get('members', {}).items()):
                d = mv.get('traits', {}).get('smithy.api#documentation', '')
                pat = mv.get('traits', {}).get('smithy.api#pattern') or sh.get(mv['target'], {}).get('traits', {}).get('smithy.api#pattern')
                if not d or not pat or 'arn' not in pat:
                    continue
                for ex in ARN.findall(strip(d)):
                    ex = ex.rstrip('.')
                    if re.search(r'[{}<>$*]|\.\.\.|[A-Z]{3,}', ex) or ex.endswith(':'):
                        c['skipped_placeholder'] += 1
                        continue
                    c['checked'] += 1
                    try:
                        ok = re.search(pat, ex) is not None
                    except re.error:
                        c['bad_pattern'] += 1
                        continue
                    if not ok:
                        c['mismatch'] += 1
                        bad.append((mid, sid.split('#')[1], mk, ex, pat))
    print(dict(c))
    by = collections.Counter(b[0] for b in bad)
    print('mismatch by model', dict(by.most_common()))
    for b in bad[:show]:
        print('  MISMATCH', b[0], f'{b[1]}.{b[2]}', b[3], '| pattern', b[4][:100])


if __name__ == '__main__':
    main()
