#!/bin/bash
# reflect ブランチを origin/main に rebase して push し PR を作る。使い方: pushreflect.sh <branch> <title>
set -euo pipefail
SS=<SCRATCH>
br=$1; title=$2; body="$SS/reflect-bodies/$br.md"
cd "$SS/reflect"
git fetch -q origin main
git switch -q "$br"
git rebase -q origin/main
d="$(git diff origin/main...HEAD)" || { echo "git diff failed"; exit 1; }
rc=0; a="$(printf '%s\n' "$d" | grep -E '^\+' | grep -vE '^\+\+\+')" || rc=$?
[ "$rc" -le 1 ] || { echo "grep failed $rc"; exit 1; }
rc=0; h="$(printf '%s\n' "$a" | grep -ciE '(password|passwd|secret|client_secret|api_?key|[a-z_]*token|aws_secret_access_key|private_?key)[[:space:]]*[:=][[:space:]]*[^[:space:]]{8,}')" || rc=$?
[ "$rc" -le 1 ] || { echo "grep failed $rc"; exit 1; }
echo "secret-pattern hits $h"; [ "$h" = 0 ] || [ "${ALLOW_SECRET_REVIEWED:-}" = "$br" ] || { echo "STOP: secret hits"; exit 1; }
echo "diff $(git diff --shortstat origin/main...HEAD) bytes $(git diff origin/main...HEAD | wc -c)"
git commit -q --amend -m "$title" -m "$(sed -n '/^COMMIT-BODY$/,/^END-COMMIT-BODY$/p' "$body" | sed '1d;$d')

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push -q --force-with-lease="$br:$LEASE" -u origin "$br" 2>&1 | grep -v '^remote:' || true
sed '/^COMMIT-BODY$/,/^END-COMMIT-BODY$/d' "$body" > "$SS/rv/$(basename "$br").pr.md"
gh pr edit --repo Fandhe-AI/agent-reference-skills "$br" --title "$title" --body-file "$SS/rv/$(basename "$br").pr.md" 2>&1 | tail -1
git log -1 --format=%h
