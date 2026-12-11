#!/bin/bash
# 最終 PR の k 本目を clone で組み立てて push し PR を作る。使い方: mkfinal.sh <k> <title> <body-file>
set -euo pipefail
SS=<SCRATCH>
k=$1; title=$2; body=$3
cd "$SS/final-ap"
F=feat/gcp-agent-platform-final
br=feat/gcp-agent-platform-final-p$k
list="$SS/rv/final-g$k.txt"
git fetch -q origin main
git switch -q -C "$br" origin/main
while IFS= read -r f; do [ -n "$f" ] && git checkout "$F" -- "$f"; done < "$list"
git add -A -- $(cat "$list")
# markdownlint（変更ファイルのみ）
npx -y markdownlint-cli2 --config .markdownlint.jsonc $(grep '\.md$' "$list") 2>&1 | tail -1
# 秘密情報パターン（件数のみ、fail-closed）
d="$(git diff --staged --diff-filter=ACMR)" || { echo "git diff failed"; exit 1; }
rc=0; a="$(printf '%s\n' "$d" | grep -E '^\+' | grep -vE '^\+\+\+')" || rc=$?
[ "$rc" -le 1 ] || { echo "grep failed $rc"; exit 1; }
rc=0; h="$(printf '%s\n' "$a" | grep -ciE '(password|passwd|secret|client_secret|api_?key|[a-z_]*token|aws_secret_access_key|private_?key)[[:space:]]*[:=][[:space:]]*[^[:space:]]{8,}')" || rc=$?
[ "$rc" -le 1 ] || { echo "grep failed $rc"; exit 1; }
echo "secret-pattern hits $h (rc=$rc)"; [ "$h" = 0 ] || { echo "STOP: secret hits"; exit 1; }
echo "diff bytes $(git diff --staged | wc -c) files $(git diff --staged --name-only | wc -l)"
git commit -q -m "$title" -m "$(printf '%s\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>' "$(sed -n '/^COMMIT-BODY$/,/^END-COMMIT-BODY$/p' "$body" | sed '1d;$d')")"
git push -q -u origin "$br" 2>&1 | grep -v '^remote:' || true
sed '/^COMMIT-BODY$/,/^END-COMMIT-BODY$/d' "$body" > "$body.pr.md"
gh pr create --repo Fandhe-AI/agent-reference-skills --base main --head "$br" --title "$title" --body-file "$body.pr.md" 2>&1 | grep -v '^hint:\|^  -\|^    gh event' | tail -1
git log -1 --format=%h
