#!/usr/bin/env python3
"""試行 PR 2〜4 のツリーを、リポジトリと同じ配置（<out>/skills/<skill>/...）で作る（2026-12-01、コーディネーター指示）。
使い方: python3 -I make_trial_trees_234.py <gen root（gen12）> <out root（$S）> [作るツリー名 ...（省略時は trial2〜4）]
- 出力: <out>/trial2, trial3, trial4（どれも新しいディレクトリ。既にあれば止まる）。SKILL.md は置かない（コーディネーターが書く）
- 各ページは gen root から写す（中身は変えない）。LICENSE.md も gen root のスキル直下から写す
- README（references/api/README.md・references/api/<model>/README.md・references/iam-actions/README.md）は、
  写したファイルを指す行だけ残した部分版にする（リンク先が試行ツリーに無い表の行を落とす。表以外の行は残す）
- 選び方（各 operations ページは同じモデルの shapes ページを全部指すので、最初の PR に shapes を全部入れてリンクを閉じる）:
  trial2 = aws-lambda / lambda（2015-03-31）の shapes-1・shapes-2・operations-3
  trial3 = aws-s3 / s3-control の shapes-1・shapes-2・operations-2（s3-1.md と s3-2.md は互いを指すので operations-1 と後半へ）
  trial4 = aws-dynamodb / dynamodb-streams の全ページと iam-actions/dynamodb.md
  trial2-lambda-web = trial2 の代替。aws-lambda / lambda-web の全ページと iam-actions/lambda.md（計画どおりの組。1 PR に収まり、
  request-line の fence を含む。`lambda` の operations ページには request-line の fence が無い）"""
import sys, os, re, shutil

src, out = sys.argv[1:3]
SPEC = {
    'trial2': ('aws-lambda', ['references/api/lambda/' + f for f in ['operations-3.md', 'shapes-1.md', 'shapes-2.md']]),
    'trial3': ('aws-s3', ['references/api/s3-control/' + f for f in ['operations-2.md', 'shapes-1.md', 'shapes-2.md']]),
    'trial4': ('aws-dynamodb', ['references/api/dynamodb-streams/' + f for f in ['operations-1.md', 'shapes-1.md']]
               + ['references/iam-actions/dynamodb.md']),
    'trial2-lambda-web': ('aws-lambda', ['references/api/lambda-web/' + f for f in ['operations-1.md', 'shapes-1.md']]
                          + ['references/iam-actions/lambda.md']),
}
WANT = sys.argv[3:] or ['trial2', 'trial3', 'trial4']
for t, (sk, files) in SPEC.items():
    if t not in WANT:
        continue
    root = os.path.join(out, t, 'skills', sk)
    os.makedirs(root, exist_ok=False)
    for f in files + ['LICENSE.md']:
        d = os.path.join(root, f)
        os.makedirs(os.path.dirname(d), exist_ok=True)
        shutil.copyfile(os.path.join(src, sk, f), d)
    # 部分版 README: 深い方から作る（api/<model>/README.md を先に作ってから api/README.md がそれを指せるようにする）
    idx = sorted({os.path.join(os.path.dirname(f), 'README.md') for f in files}, key=lambda x: -x.count('/'))
    idx += [x for x in ['references/api/README.md', 'references/iam-actions/README.md']
            if x not in idx and any(f.startswith(os.path.dirname(x) + '/') for f in files)]
    for x in idx:
        lines = open(os.path.join(src, sk, x), encoding='utf-8').read().split('\n')
        keep, dropped = [], 0
        for l in lines:
            m = re.search(r'\]\(([^)#\s]+)', l) if l.startswith('| ') else None
            if m and not m.group(1).startswith('http') and \
                    not os.path.exists(os.path.join(root, os.path.dirname(x), m.group(1))):
                dropped += 1
                continue
            keep.append(l)
        open(os.path.join(root, x), 'w', encoding='utf-8').write('\n'.join(keep))
        print(t, x, 'rows kept', sum(1 for l in keep if l.startswith('| ') and '](' in l), 'dropped', dropped)
    print(t, sk, 'pages copied', len(files) + 1)
