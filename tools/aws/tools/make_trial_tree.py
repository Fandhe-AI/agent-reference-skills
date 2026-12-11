#!/usr/bin/env python3
"""試行 PR 4 本の 27 ファイルを、検査用の skills ツリーに写す（追加計測 2026-12-01）。
使い方: python3 -I make_trial_tree.py <after-3 root> <out（新しいディレクトリ）>
- 27 ファイル（4 本 + s3-control 後半。trial-prep.md の Task 7）をそのまま写す
- references/api/README.md・references/iam-actions/README.md・s3-control/README.md は、写したファイルを指す行だけ残した
  部分版を作る（試行 PR の部分版 README と同じ作り方）。ただし s3-control/README.md は 27 ファイルに後半を含むので全行残る
- SKILL.md は check_skills.py 用のスタブ（frontmatter 3 キー）"""
import sys, os, re, shutil
src, out = sys.argv[1:3]
os.makedirs(out, exist_ok=False)
FILES = {
    'aws-iam': ['references/api/sts/' + f for f in ['README.md', 'operations-1.md', 'operations-2.md', 'operations-3.md', 'shapes-1.md']]
               + ['references/iam-actions/sts.md'],
    'aws-lambda': ['references/api/lambda-web/' + f for f in ['README.md', 'operations-1.md', 'operations-2.md', 'shapes-1.md']]
                  + ['references/iam-actions/lambda.md'],
    'aws-s3': ['references/api/s3-control/' + f for f in ['README.md'] + [f'operations-{i}.md' for i in range(1, 7)]
               + [f'shapes-{i}.md' for i in range(1, 5)]] + ['references/iam-actions/s3.md'],
    'aws-dynamodb': ['references/api/dynamodb-streams/' + f for f in ['README.md', 'operations-1.md', 'shapes-1.md']]
                    + ['references/iam-actions/dynamodb.md'],
}
n = 0
for sk, fs in FILES.items():
    for f in fs:
        d = os.path.join(out, sk, f)
        os.makedirs(os.path.dirname(d), exist_ok=True)
        shutil.copyfile(os.path.join(src, sk, f), d)
        n += 1
    for idx in ['references/api/README.md', 'references/iam-actions/README.md']:
        lines = open(os.path.join(src, sk, idx), encoding='utf-8').read().split('\n')
        keep = []
        for l in lines:
            m = re.search(r'\]\(([^)#]+)', l) if l.startswith('| ') else None
            if m and not os.path.exists(os.path.join(out, sk, os.path.dirname(idx), m.group(1))):
                continue
            keep.append(l)
        open(os.path.join(out, sk, idx), 'w', encoding='utf-8').write('\n'.join(keep))
    open(os.path.join(out, sk, 'SKILL.md'), 'w', encoding='utf-8').write(
        f'---\nname: {sk}\ndescription: >\n  AWS (Amazon Web Services) の検査用スタブ\nuser-invocable: false\n---\n\n# {sk}\n')
print('copied', n)
