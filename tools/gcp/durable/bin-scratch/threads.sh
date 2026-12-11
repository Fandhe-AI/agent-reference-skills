#!/bin/bash
# usage: threads.sh <pr> — prints one JSON object per review thread (all pages): id, isResolved, path, line, body
set -u
pr="$1"; after=null
while :; do
  page=$(gh api graphql -f query='query($n:Int!,$a:String){repository(owner:"Fandhe-AI",name:"agent-reference-skills"){pullRequest(number:$n){reviewThreads(first:100,after:$a){pageInfo{hasNextPage endCursor} nodes{id isResolved path line comments(first:1){nodes{body}}}}}}}' -F n="$pr" $( [ "$after" = null ] || printf -- '-f a=%s' "$after" )) || exit 1
  printf '%s\n' "$page" | jq -c '.data.repository.pullRequest.reviewThreads.nodes[]|{id,isResolved,path,line,body:.comments.nodes[0].body}'
  [ "$(printf '%s\n' "$page" | jq -r '.data.repository.pullRequest.reviewThreads.pageInfo.hasNextPage')" = true ] || break
  after=$(printf '%s\n' "$page" | jq -r '.data.repository.pullRequest.reviewThreads.pageInfo.endCursor')
done
