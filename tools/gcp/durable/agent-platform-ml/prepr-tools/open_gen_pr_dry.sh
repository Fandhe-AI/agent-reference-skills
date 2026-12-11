#!/bin/bash
# usage: open_gen_pr.sh <skill> <idx>
# 機械生成 idx の PR を手動手順で作る（ブランチ作成 → 部分版 SKILL.md → サイズ・秘密情報の検査 → PR 作成）。
SS=<SCRATCH>
B=$SS/bin
# DRY 版（空実行用の写し）: 作業場所を clone に変え、origin がローカルの bare であることを確かめる
cd "${CH:?}" || exit 1
git remote -v | grep -q github.com && { echo "STOP: origin is GitHub"; exit 1; }
Q=<SCRATCH>/apml/prepr
sk=${1:?skill}; i=${2:?idx}; br=feat/$sk-gen$i; P=_/tools/gcp/out/plan-all-$sk.json
REPO=Fandhe-AI/agent-reference-skills

[ -z "$(pgrep -f 'mkchain.sh')" ] && [ ! -d "$B/.wt.lock" ] && [ "$(git rev-parse --abbrev-ref HEAD)" = main ] && [ -z "$(git status --short)" ] || { echo "not idle"; exit 1; }
n=0  # DRY: PR list skipped
[ "$n" = 0 ] || { echo "PR already exists for $br"; exit 1; }
r=$(git ls-remote --heads origin "$br") || { echo "ls-remote failed"; exit 1; }
[ -z "$r" ] || { echo "branch already exists"; exit 1; }

python3 -I _/tools/gcp/make_pr.py "$sk" _/tools/gcp/out "$P" "$i" --label 'リファレンス' --no-pr > "$SS/open-$sk-$i.log" 2>&1; rc=$?
git checkout -q main
[ "$rc" = 0 ] || { echo "make_pr failed rc=$rc"; tail -3 "$SS/open-$sk-$i.log"; exit 1; }
SKILL=$sk CH="$CH" bash "$Q/refresh_pr_apml.sh" "$i" "feat($sk): 部分版 SKILL.md を収録済みカテゴリに合わせる" 2>&1 | tail -3
rc=${PIPESTATUS[0]}
git checkout -q main
[ "$rc" = 0 ] || { echo "refresh failed rc=$rc"; exit 1; }
git fetch -q origin || { echo "fetch failed"; exit 1; }

git merge-base --is-ancestor origin/main "origin/$br" || { echo "not based on main"; exit 1; }
sz=$(git diff "origin/main...origin/$br" | wc -c | tr -d ' ')
echo "diff bytes $sz"
[ -n "$sz" ] && [ "$sz" -lt 340000 ] || { echo "STOP: diff too large; PR not created"; exit 1; }

diff_txt="$SS/open-$sk-$i.diff"
git diff --diff-filter=ACMR "origin/main...origin/$br" > "$diff_txt" || { echo "scan failed: git diff"; exit 1; }
rc=0; added=$(grep -E '^\+' "$diff_txt") || rc=$?
[ "$rc" -le 1 ] || { echo "scan failed: grep added rc=$rc"; exit 1; }
rc=0; added=$(printf '%s\n' "$added" | grep -vE '^\+\+\+') || rc=$?
[ "$rc" -le 1 ] || { echo "scan failed: grep header rc=$rc"; exit 1; }
rc=0; hits=$(printf '%s\n' "$added" | grep -ciE '(password|passwd|secret|client_secret|api_?key|[a-z_]*token|aws_secret_access_key|private_?key)[[:space:]]*[:=][[:space:]]*[^[:space:]]{8,}') || rc=$?
[ "$rc" -le 1 ] || { echo "scan failed: grep pattern rc=$rc"; exit 1; }
echo "secret-pattern hits $hits (grep rc=$rc)"
if [ "$hits" != 0 ]; then
  # 一致した行は出さず、値の形だけを分類する。説明できない形（UNEXPLAINED）や分類器の失敗は止める（fail-closed）
  python3 -I "$B/secret_shapes.py" "$diff_txt"; src=$?
  [ "$src" = 0 ] || { echo "STOP: secret_shapes exit $src; review the pattern hits before creating the PR"; exit 1; }
  echo "all $hits pattern hits are placeholders or references by shape"
fi

N=$(python3 -I -c 'import json,sys;print(len(json.load(open(sys.argv[1]))))' "$P")
lines=$(git diff --shortstat "origin/main...origin/$br" | grep -oE '[0-9]+ insertion' | grep -oE '[0-9]+')
body="$SS/body-$sk-$i.md"
git diff --name-status "origin/main...origin/$br" | python3 -I "$B/mkbody_gen.py" "$sk" "$i" "$N" "$lines" "$body" || { echo "body failed"; exit 1; }
python3 -I - "$body" <<'EOF'
import sys
p = sys.argv[1]
s = open(p).read()
note = "- [ ] 実際の Google Cloud API への実行は未実施（機械生成ページは Discovery document と IAM リファレンスから生成）\n\n"
mark = "🤖 Generated with"
if mark in s:
    s = s.replace(mark, note + mark, 1)
else:
    s = s.rstrip("\n") + "\n\n" + note + "🤖 Generated with [Claude Code](https://claude.com/claude-code)\n"
open(p, "w").write(s)
EOF
[ "$?" = 0 ] || { echo "body edit failed"; exit 1; }
echo "DRY: would run: gh pr create --repo \"$REPO\" --base main --head \"$br\" --title \"feat(skills): $sk の機械生成リファレンスを追加 ($i/$N)\" --body-file \"$body\""
echo "DRY: pr view skipped"
git rev-parse --abbrev-ref HEAD
git status --short | wc -l
