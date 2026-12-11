#!/bin/bash
# usage: resolve_known.sh <pr> <findings-file> <verified:yes>
# Resolves only thread IDs listed in the findings file; refuses unless 3rd arg is "yes".
set -u
SS=<SCRATCH>
pr="$1"; f="$2"; ok="${3:-}"
[ "$ok" = "yes" ] || { echo "REFUSE: verification not passed"; exit 1; }
known=$(grep -oE '^=== PRRT_[A-Za-z0-9_-]+' "$f" | cut -c5- | tr '\n' ' ')
[ -n "$known" ] || { echo "REFUSE: no known ids"; exit 1; }
bash "$SS/bin/threads.sh" "$pr" | jq -r 'select(.isResolved==false)|.id' | while read -r id; do
  case " $known " in *" $id "*) gh api graphql -f query='mutation($t:ID!){resolveReviewThread(input:{threadId:$t}){thread{isResolved}}}' -f t="$id" -q .data.resolveReviewThread.thread.isResolved | sed "s/^/$id /";; *) echo "UNKNOWN $id";; esac
done
