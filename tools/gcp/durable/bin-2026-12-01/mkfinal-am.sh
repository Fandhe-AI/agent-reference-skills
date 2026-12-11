#!/bin/bash
# 最終 PR の k 本目を clone で組み立てて push し PR を作る。使い方: mkfinal.sh <k> <title> <body-file>
set -euo pipefail
SS=<SCRATCH>
k=$1; title=$2; body=$3
cd "$SS/apimig/final-clone"
F=feat/gcp-apimig-final
br=feat/gcp-apimig-final-p$k
list="$SS/apimig/final-g$k.txt"
git fetch -q origin main
git switch -q -C "$br" origin/main
while IFS= read -r f; do [ -n "$f" ] && git checkout "$F" -- "$f"; done < "$list"
git add -A -- $(cat "$list")
# markdownlint（変更ファイルのみ）
npx -y markdownlint-cli2 --config .markdownlint.jsonc $(grep '\.md$' "$list") 2>&1 | tail -1
# 秘密情報パターン（件数のみ、fail-closed）
git diff --staged --diff-filter=ACMR --unified=0 | python3 -I "$SS/bin/secret_gate.py" || { echo "STOP: secret gate (review the listed lines, exit $?)"; exit 1; }
echo "diff bytes $(git diff --staged | wc -c) files $(git diff --staged --name-only | wc -l)"
git commit -q -m "$title" -m "$(printf '%s\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>' "$(sed -n '/^COMMIT-BODY$/,/^END-COMMIT-BODY$/p' "$body" | sed '1d;$d')")"
git push -q -u origin "$br" 2>&1 | grep -v '^remote:' || true
sed '/^COMMIT-BODY$/,/^END-COMMIT-BODY$/d' "$body" > "$body.pr.md"
gh pr create --repo Fandhe-AI/agent-reference-skills --base main --head "$br" --title "$title" --body-file "$body.pr.md" 2>&1 | grep -v '^hint:\|^  -\|^    gh event' | tail -1
git log -1 --format=%h
