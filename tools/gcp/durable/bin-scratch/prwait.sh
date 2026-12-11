#!/bin/bash
# usage: prwait.sh PR... ; waits until all checks of each PR are non-pending, then prints summary
cd <REPO_ROOT>
sleep 45
for n in "$@"; do
  until s=$(gh pr checks "$n" --json name,bucket 2>/dev/null) && [ -n "$s" ] && echo "$s" | jq -e 'length>5 and all(.bucket!="pending")' >/dev/null; do sleep 30; done
done
for n in "$@"; do
  fails=$(gh pr checks "$n" --json name,bucket -q '[.[]|select(.bucket!="pass" and .bucket!="skipping")|.name]|join(",")')
  unres=$(gh api graphql -f query='query($n:Int!){repository(owner:"Fandhe-AI",name:"agent-reference-skills"){pullRequest(number:$n){mergeStateStatus reviewThreads(first:100){nodes{isResolved}}}}}' -F n="$n" --jq '.data.repository.pullRequest|"\(.mergeStateStatus) unresolved=\([.reviewThreads.nodes[]|select(.isResolved==false)]|length)"')
  echo "#$n fails=[$fails] $unres"
done
