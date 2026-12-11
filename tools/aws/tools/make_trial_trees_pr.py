#!/usr/bin/env python3
"""開いている試行 PR と同じファイル集合を、新しい生成物から作り直す（2026-12-02、make_trial_trees_234.py の後継。
brief-gen-fix.md Task 7）。

使い方: python3 -I make_trial_trees_pr.py <gen root> <out root（$A/out/trial-gen14）> <pr>=<name-only list> [...]
  <name-only list> は `gh pr diff <pr> --repo ... --name-only` の出力を保存したファイル（skills/<skill>/... の行）。
  SKILL.md の行があれば --skill-from <pr>=<pr の diff ファイル> で、その PR の diff の新規ファイルとして SKILL.md を取り出して置く
  （SKILL.md は生成物ではなく、PR に入っている手書きのもの。中身は変えない）。
- 出力: <out>/<pr>/skills/<skill>/...（既にあれば止まる）
- README（references/api/README.md・references/api/<model>/README.md・references/iam-actions/README.md）は
  make_trial_trees_234.py と同じく、写したファイルを指す行だけ残した部分版
- 最後に PR ごとのファイル・行数・バイト数を出す"""
import sys, os, re, shutil

src, out = sys.argv[1], sys.argv[2]
cut = sys.argv.index('--skill-from') if '--skill-from' in sys.argv else len(sys.argv)
specs = sys.argv[3:cut]
skill_from = dict(a.partition('=')[::2] for a in sys.argv[cut + 1:])


def skill_md_from_diff(diff_path, rel):
    """git diff の新規ファイル rel（skills/<skill>/SKILL.md）の中身（'+' 行）を返す。"""
    L = open(diff_path, encoding='utf-8').read().split('\n')
    i = L.index(f'+++ b/{rel}')
    body = []
    for l in L[i + 1:]:
        if l.startswith('diff --git '):
            break
        if l.startswith('@@'):
            continue
        if l.startswith('+'):
            body.append(l[1:])
        elif l.startswith('\\'):
            continue
        else:
            raise SystemExit(f'{rel}: not a new file in the diff (line {l[:40]!r})')
    return '\n'.join(body) + '\n'


for spec in specs:
    pr, _, lst = spec.partition('=')
    files = [l.strip() for l in open(lst, encoding='utf-8') if l.strip().startswith('skills/')]
    base = os.path.join(out, pr)
    os.makedirs(base, exist_ok=False)
    readmes = []
    for f in files:
        rel = f[len('skills/'):]
        d = os.path.join(base, 'skills', rel)
        os.makedirs(os.path.dirname(d), exist_ok=True)
        if rel.endswith('/SKILL.md') and rel.count('/') == 1:
            if pr in skill_from:
                open(d, 'w', encoding='utf-8').write(skill_md_from_diff(skill_from[pr], f))
            continue
        if os.path.basename(rel) == 'README.md':
            readmes.append(rel)
            continue
        shutil.copyfile(os.path.join(src, rel), d)
    for rel in sorted(readmes, key=lambda x: -x.count('/')):
        lines = open(os.path.join(src, rel), encoding='utf-8').read().split('\n')
        keep, dropped = [], 0
        for l in lines:
            m = re.search(r'\]\(([^)#\s]+)', l) if l.startswith('| ') else None
            if m and not m.group(1).startswith('http') and \
                    not os.path.exists(os.path.join(base, 'skills', os.path.dirname(rel), m.group(1))):
                dropped += 1
                continue
            keep.append(l)
        open(os.path.join(base, 'skills', rel), 'w', encoding='utf-8').write('\n'.join(keep))
        print(pr, rel, 'rows kept', sum(1 for l in keep if l.startswith('| ') and '](' in l), 'dropped', dropped)
    tl = tb = 0
    for f in files:
        p = os.path.join(base, f)
        if not os.path.exists(p):
            print(pr, 'MISSING', f)
            continue
        n = len(open(p, encoding='utf-8').read().splitlines())
        b = os.path.getsize(p)
        tl += n; tb += b
        print(f'{pr}\t{f}\t{n}\t{b}')
    print(f'{pr}\tTOTAL files {len(files)}\tlines {tl}\tbytes {tb}')
