#!/bin/bash
# usage: waitpr.sh <pr> <HEAD9> <initial-sleep>
# 初回 sleep の後、PR の検査に pending / queued / in_progress が無くなるまで 60 秒ごとに待つ（最大 90 分）。
# head が HEAD9 と違えば exit 3。最後に検査一覧と mergeState を出す。
set -u
pr=$1; head9=$2; s=${3:-600}
R=Fandhe-AI/agent-reference-skills
sleep "$s"
for i in $(seq 1 90); do
  h=$(gh pr view "$pr" --repo "$R" --json headRefOid -q '.headRefOid[0:9]' 2>/dev/null)
  [ "$h" = "$head9" ] || { echo "head changed: $h"; exit 3; }
  c=$(gh pr checks "$pr" --repo "$R" 2>/dev/null | grep -v '^hint\|^  -\|^    gh')
  n=$(printf '%s\n' "$c" | grep -c .)
  p=$(printf '%s\n' "$c" | grep -ciE 'pending|queued|in_progress')
  if [ "$n" -ge 5 ] && [ "$p" = 0 ]; then break; fi
  sleep 60
done
printf '%s\n' "$c" | awk -F'\t' '{print $1": "$2}'
gh pr view "$pr" --repo "$R" --json state,mergeStateStatus,headRefOid -q '"\(.state)\t\(.mergeStateStatus)\t\(.headRefOid[0:9])"'
