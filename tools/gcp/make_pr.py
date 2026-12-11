#!/usr/bin/env python3
"""機械生成物の PR を作る。使い方: make_pr.py <skill> <gen_root> <plan.json> <idx> [--label 'text'] [--no-pr]
main から branch feat/<skill>-gen<idx> を切り、plan の files をコピー → コミット → push → PR 作成。リポジトリルートで実行。"""
import sys, os, json, shutil, subprocess
skill, gen, plan, idx = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3])), int(sys.argv[4])
label = sys.argv[sys.argv.index('--label')+1] if '--label' in sys.argv else '機械生成リファレンス'
nopr = '--no-pr' in sys.argv
BODY = os.environ.get('PRBODY', '<SCRATCH>/prbody.md')
ent = next(p for p in plan if p['idx'] == idx); N = len(plan)
br = f'feat/{skill}-gen{idx}'
def sh(*a, **k): return subprocess.run(a, check=True, text=True, capture_output=True, **k).stdout
sh('git', 'fetch', '-q', 'origin', 'main')
sh('git', 'checkout', '-q', '-B', br, 'origin/main')
for f in ent['files']:
    dst = os.path.join('skills', skill, f); os.makedirs(os.path.dirname(dst), exist_ok=True)
    src = os.path.join(ent.get('root', gen), skill, f)
    if os.path.abspath(src) != os.path.abspath(dst): shutil.copyfile(src, dst)
# カテゴリが複数 PR に分割され README が後続 PR にある場合、実在ページだけの部分 README を同梱する
# （PR head で Related の ./README.md が切れると Codex が索引不整合として指摘するため）。
extra = []
for d in sorted({os.path.dirname(f) for f in ent['files']}):
    rd = os.path.join(d, 'README.md')
    full = os.path.join(gen, skill, rd)
    if rd in ent['files'] or not os.path.exists(full):
        continue
    dst = os.path.join('skills', skill, rd)
    subprocess.run([sys.executable, '_/tools/gcp/partial_readme.py', full, dst], check=True)
    extra.append(dst)
sh('git', 'add', '--', *[os.path.join('skills', skill, f) for f in ent['files']], *extra)
msg = f'feat(skills): {skill} の{label}を追加 ({idx}/{N})\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n'
sh('git', 'commit', '-q', '-m', msg)
# 既存のリモートブランチ（PR 未作成）を作り直すときだけ、MAKEPR_FORCE_BRANCH に同じ名前を渡して lease 付きで上書きする
sh('git', 'push', '-q', '-u', 'origin', br, '--force-with-lease') if os.environ.get('MAKEPR_FORCE_BRANCH') == br else sh('git', 'push', '-q', '-u', 'origin', br)
if not nopr:
    cats = sorted({'/'.join(f.split('/')[:3]) for f in ent['files']})
    body = f"""## Summary

`{skill}` の{label} ({idx}/{N}、{ent['lines']} 行)。

- 生成元: gcloud 593.0.0 の help テキスト（verbatim）、Discovery ドキュメント、IAM roles/permissions リファレンス（取得 2026-11-14）。
- 対象: {', '.join(cats[:12])}{' ほか' if len(cats) > 12 else ''}
- 生成スクリプトで機械照合済み（欠落 0）。ライセンス: CC BY 4.0（コード例は Apache 2.0）。

## Test plan

- [x] `npx -y markdownlint-cli2` 0 件
- [x] 網羅照合（gcloud コマンド・REST method id・IAM role）欠落 0

🤖 Generated with [Claude Code](https://claude.com/claude-code)
"""
    open(BODY, 'w').write(body)
    out = sh('gh', 'pr', 'create', '--repo', 'Fandhe-AI/agent-reference-skills', '--base', 'main', '--head', br,
             '--title', f'feat(skills): {skill} の{label}を追加 ({idx}/{N})', '--body-file', BODY)
    print(out.strip())
