#!/bin/bash
# usage: CH=<chain clone> SKILL=<skill> refresh_pr_aiapis.sh IDX [commit-subject]
# （$SS/bin/refresh_pr.sh の空実行用の写し。gcp-ai-apis 系 4 スキルの PR 前検査で使う。作業場所は clone、origin はローカルの bare）
# 生成物から PR ブランチのファイルを再コピーし、分割カテゴリの部分 README を再生成して push する。
# main 取り込み時に README.md だけが衝突した場合は、部分 README を再生成して解決する（他ファイルの衝突は中止）。
set -e
cd "${CH:?}"
# 空実行用の写し: 作業場所を clone に変え、origin がローカルの bare であることを確かめてから進める
git remote -v | grep -q github.com && { echo 'STOP: origin is GitHub'; exit 1; }
i=$1; SK=${SKILL:-gcp-foundation}; br=feat/$SK-gen$i
msg=${2:-"fix($SK): 生成物を更新"}
git fetch -q origin
git checkout -q "$br"; git pull -q
if ! git merge -q --no-edit origin/main -m "chore: main を取り込む" >/dev/null 2>&1; then
  # SKILL.md は hand があれば下の partial_skill.py で作り直すので、README と同じく衝突を解決できる
  keep='/README\.md$'; [ -f "_/tools/gcp/hand/$SK/SKILL.md" ] && [ -z "$FULL_SKILL" ] && keep="$keep|^skills/$SK/SKILL\\.md$"
  bad=$(git diff --name-only --diff-filter=U | grep -vE "$keep" || true)
  if [ -n "$bad" ]; then echo "merge conflict $i: $bad"; git merge --abort; git checkout -q main; exit 1; fi
  for f in $(git diff --name-only --diff-filter=U); do git checkout -q --ours -- "$f"; git add -- "$f"; done
  git commit -q --no-edit -m "chore: main を取り込む"
fi
SK="$SK" python3 -I - "$i" <<'PY'
import json, shutil, subprocess, sys, os
i = int(sys.argv[1]); sk = os.environ['SK']; p = json.load(open(f'_/tools/gcp/out/plan-all-{sk}.json'))
x = next(e for e in p if e['idx'] == i)
gen = f'_/tools/gcp/out/{sk}/'
for f in x['files']:
    src = os.path.join(x.get('root') or gen.rstrip('/').rsplit('/', 1)[0], sk, f)
    dst = 'skills/' + sk + '/' + f
    if os.path.abspath(src) != os.path.abspath(dst): shutil.copyfile(src, dst)
# 計画に README を含まないディレクトリは、ブランチ上に存在するページだけを載せた部分 README を作る
dirs = set()
for f in x['files']:
    d = os.path.dirname(f)
    # 親カテゴリ（references/rest/ 等）の README も対象にする。references/ 直下までさかのぼる
    while d and d != 'references' and d not in dirs:
        dirs.add(d); d = os.path.dirname(d)
for d in sorted(dirs):
    rd = os.path.join(d, 'README.md')
    if rd in x['files'] or not os.path.exists(gen + rd):
        continue
    subprocess.run([sys.executable, '_/tools/gcp/partial_readme.py', gen + rd, 'skills/' + sk + '/' + rd], check=True)
# rest-schemas/<api>/ が未投入の間は、REST ページの Notes をブランチ上に実在する参照先（Discovery document）だけにする。
# 最終 PR（全ページを生成物から再コピー）で元の文に戻る
import glob, re
for f in x['files']:
    m = re.match(r'references/rest/([^/]+)/[^/]+\.md$', f)
    if not m or os.path.isdir(f'skills/{sk}/references/rest-schemas/{m.group(1)}'):
        continue
    pth = f'skills/{sk}/{f}'; s = open(pth).read()
    s2 = re.sub(r'^- Message schemas \(the request and response types named above\) are listed under `references/rest-schemas/[^`]+/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line\.$',
                '- Message schemas (the request and response types named above) are defined in the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.', s, flags=re.M)
    # 型名のリンク先（rest-schemas/）もブランチに無いので、リンクを外して型名とバージョンだけを残す（#1238 の Codex P1）。最終 PR で元に戻る
    s2 = re.sub(r'\[(`[^`]+`(?: \([^)]*\))?)\]\(\.\./\.\./rest-schemas/[^)]+\)', r'\1', s2)
    # 冒頭の「型名からその版の定義へリンクする」という説明も、リンクを外した間は Discovery document の schemas で引く案内にする（#1238 の Codex P2）
    s2 = s2.replace('applies to that version and links to the definition of that version,', 'applies to that version (look the type name up in the `schemas` section of the pinned Discovery document of that version, linked on the `Generated from` line in Notes),')
    if s2 != s: open(pth, 'w').write(s2)
# 分割された IAM ページ（<service>-N.md）が、後続 PR で入る同じ service の別パートへリンクしている間は、
# リンクを外してページ名だけを残し、公式の roles-permissions ページへ案内する（#1277 の Codex P2）。最終 PR で元に戻る
for f in x['files']:
    if not re.match(r'references/iam/[^/]+\.md$', f) or f.endswith('README.md'):
        continue
    pth = f'skills/{sk}/{f}'; s = open(pth).read()
    src = re.search(r'^source: (\S+)$', s, re.M)
    out = []
    for ln in s.split('\n'):
        miss = [m for m in re.finditer(r'\[([^\]]+\.md)\]\(\./([^)/]+\.md)\)', ln)
                if not os.path.exists(f'skills/{sk}/references/iam/{m.group(2)}')]
        if miss and src:
            last = miss[-1]
            for m in reversed(miss):
                rep = f'`{m.group(1)}`' + (f' (added in a later part of this skill; until then, see the official page {src.group(1)})' if m is last else '')
                ln = ln[:m.start()] + rep + ln[m.end():]
        out.append(ln)
    s2 = '\n'.join(out)
    if s2 != s: open(pth, 'w').write(s2)
PY
# gcp-bigquery の SQL 変換ページは、ブランチ上に実在するページだけをローカルリンク先にして作り直す（後続 PR のページへは公式 URL）
if [ "$SK" = gcp-bigquery ]; then python3 -I <SCRATCH>/bin/sqlref_branch.py "skills/$SK"; fi
# 分割投入中は、ブランチ上に実在するカテゴリだけを載せた部分版 SKILL.md にする（未投入カテゴリへの導線を Codex が P1 で指摘するため）
if [ -f "_/tools/gcp/hand/$SK/SKILL.md" ] && [ -z "$FULL_SKILL" ]; then python3 -I _/tools/gcp/partial_skill.py "_/tools/gcp/hand/$SK/SKILL.md" "skills/$SK" "skills/$SK/SKILL.md"; fi
npx -y markdownlint-cli2 --config .markdownlint.jsonc "skills/$SK/**/*.md" 2>&1 | tail -3
git add -A skills/$SK
if git diff --cached --quiet; then echo "no change $i"; else
git commit -q -m "$(printf '%s\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n' "$msg")"
fi
if [ "$(git rev-list --count origin/$br..HEAD)" -gt 0 ]; then git push -q; echo "pushed $i $(git log --oneline -1)"; else echo "nothing to push $i"; fi
git checkout -q main
