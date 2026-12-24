#!/bin/bash
# usage: SKILL=<skill> resolve_split.sh PR — 未解決スレッドのうち SKILL.md 導線 / 索引リンク (分割由来) の P2 に staged split の説明を返信して解決し、残りを表示する
# スレッドの取得に失敗したら非ゼロで終わる（OPEN が無いことを「指摘なし」と取り違えないため）。返信・解決に失敗したスレッドは OPEN として出す
set -o pipefail
cd <REPO_ROOT>
n=$1
SK=${SKILL:?SKILL を指定}
SPLIT="$SK は分割 PR で順に投入しており、本 PR はその途中の 1 本です。SKILL.md のツリー・マッピング表・探索手順と 各カテゴリの索引は、全パートが main に入った後の最終 PR で完全版の SKILL.md に差し替えて同期します（分割途中の部分版 SKILL.md・部分 README は意図的な staged split）。順にマージし、各 PR はマージ前に main を取り込んで部分 README を再生成します。"
gh api graphql -f query='query($n:Int!){repository(owner:"Fandhe-AI",name:"agent-reference-skills"){pullRequest(number:$n){reviewThreads(first:100){nodes{id isResolved path comments(first:1){nodes{body}}}}}}}' -F n=$n --jq '.data.repository.pullRequest.reviewThreads.nodes[]|select(.isResolved==false)|[.id,.path,(.comments.nodes[0].body|split("\n")[0])]|@tsv' | while IFS=$'\t' read -r id path head; do
  if [[ "$head" == *P2* ]] && [[ "$path" == */README.md || "$path" == */SKILL.md ]] && [[ "$head" == *SKILL.md* || "$head" == *索引* || "$head" == *導線* || "$head" == *探索* || "$head" == *Current\ Skills* || "$head" == *マッピング* || "$head" == *部分投入* || "$head" == *収録済み* || "$head" == *後続* || "$head" == *収録範囲* || "$head" == *案内* || "$head" == *収録一覧* || "$head" == *収録状況* ]]; then
    gh api graphql -f query='mutation($t:ID!,$b:String!){addPullRequestReviewThreadReply(input:{pullRequestReviewThreadId:$t,body:$b}){comment{id}} resolveReviewThread(input:{threadId:$t}){thread{isResolved}}}' -f t="$id" -f b="$SPLIT" >/dev/null && echo "resolved-split $path" || echo "OPEN $id $path :: resolve failed"
  else echo "OPEN $id $path :: $head"; fi
done
