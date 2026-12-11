#!/usr/bin/env python3
"""check_skills.py を生成物全体にかけるための写しを作る（2026-12-02）。生成物には SKILL.md が無い（手書きで後から足す）ため、
aws-* の各ディレクトリに検査用の仮の SKILL.md（frontmatter 3 キーと「## 出典・ライセンス・改変」節だけ）を置く。
写しは配布しない。元の木は変えない。

使い方: python3 -I make_stub_skills.py <generated root> <dst（存在しないか空）> [--skip-dirs OUT]
--without-license <skill>: そのスキルの LICENSE.md を写さない（check_skills.py のライセンス検査の自己テスト用。削除はしない）。"""
import os, sys, shutil

STUB = '''---
name: {name}
description: >
  AWS (Amazon Web Services) の検査用の仮の説明。生成物の検査だけに使う。
user-invocable: false
---

# {name}

検査用の仮の SKILL.md（配布しない）。

## 出典・ライセンス・改変

出典は各ページの `source:` と `## Notes` の `- Source:` 行（docs.aws.amazon.com の Service Authorization Reference と
`aws/api-models-aws`）。ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する（文書は CC BY-SA 4.0、
コードは MIT-0、モデル由来の生成物は Apache-2.0）。

改変内容: 抜粋、再構成、Markdown 表への変換。

AWS does not endorse this skill.
'''


def main():
    src, dst = sys.argv[1], sys.argv[2]
    skip = set(sys.argv[sys.argv.index('--skip-dirs') + 1].split(',')) if '--skip-dirs' in sys.argv else set()
    nolic = sys.argv[sys.argv.index('--without-license') + 1] if '--without-license' in sys.argv else None
    if os.path.exists(dst) and os.listdir(dst):
        raise SystemExit(f'dst is not empty: {dst}')
    os.makedirs(dst, exist_ok=True)
    n = 0
    for name in sorted(os.listdir(src)):
        s = os.path.join(src, name)
        if not os.path.isdir(s) or name in skip:
            continue
        ign = (lambda d, fs: ['LICENSE.md'] if os.path.samefile(d, s) else []) if name == nolic else None
        shutil.copytree(s, os.path.join(dst, name), ignore=ign)
        if name.startswith('aws-') and not os.path.exists(os.path.join(dst, name, 'SKILL.md')):
            open(os.path.join(dst, name, 'SKILL.md'), 'w', encoding='utf-8').write(STUB.format(name=name))
            n += 1
    print('copied', len([x for x in os.listdir(dst)]), 'dirs, stub SKILL.md written', n,
          '| without LICENSE.md:', nolic or '-')


if __name__ == '__main__':
    main()
