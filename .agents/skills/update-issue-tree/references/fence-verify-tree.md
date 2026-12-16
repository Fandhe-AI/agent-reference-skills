# 検証のツリー読み取りのフェンス

```bash
# ルートと全 Phase 親の sub-issues を「親 番号 state ラベル 題名」のタブ区切りで出す（GitHub へは書き込まない）。
# GraphQL の 1 回で読み（ノード数は約 212,100 で上限 500,000 の内側）、失敗・errors・形の崩れ・100 件（ラベルは 20 件）に
# 収まらないときは stderr に知らせて REST の全ページ読みへ戻る。別リポジトリの子は、REST と同じくその子孫を辿らない（番号が現在のリポジトリの同番号 issue と区別できないため）。題名はシェルへ展開しない
Q='query($owner:String!,$name:String!,$root:Int!){repository(owner:$owner,name:$name){nameWithOwner r:issue(number:$root){subIssues(first:100){pageInfo{hasNextPage} nodes{number state title repository{nameWithOwner} labels(first:20){pageInfo{hasNextPage} nodes{name}} subIssues(first:100){pageInfo{hasNextPage} nodes{number state title labels(first:20){pageInfo{hasNextPage} nodes{name}}}}}}}}}'
ROWS=''
USE_REST=1
if GQL=$(gh api graphql -F owner='{owner}' -F name='{repo}' -F root="${ROOT_NUMBER}" -f query="${Q}" 2>/dev/null); then
  # 成功と空のツリー（行 0 件）を区別するため、jq の終了コードだけで REST へ戻るかを決める
  if ROWS=$(printf '%s\n' "${GQL}" | jq -r --argjson root "${ROOT_NUMBER}" '
    def lab: [.labels.nodes[].name] | join(",");
    def full: type == "object" and .pageInfo.hasNextPage == false and all(.nodes[]; .labels.pageInfo.hasNextPage == false);
    def row($p): [$p, .number, (.state | ascii_downcase), lab, .title] | @tsv;
    def same($cur): (.repository.nameWithOwner? // "" | ascii_downcase) == $cur and $cur != "";
    (.data.repository.r.subIssues // null) as $s
    | (.data.repository.nameWithOwner // "" | ascii_downcase) as $cur
    | if (.errors // null) != null or ($s | type) != "object" or ($s | full | not)
        or ($s.nodes | all(.[]; (same($cur) | not) or ((.subIssues | type) == "object" and (.subIssues | full)))) == false
      then error("fallback")
      else ($s.nodes[] | row($root)), ($s.nodes[] | select(same($cur)) | .number as $p | .subIssues.nodes[] | row($p)) end'); then
    USE_REST=0
  else
    ROWS=''
  fi
fi

# REST の正本。全ページ（1 ページ最大 100 件）を読み、取得できなければ非ゼロ。
# 6 列目に子のリポジトリ（owner/name）を足す（呼び出し側で別リポジトリの子を辿らないために使い、出力前に落とす）
rest_rows() {
  local P="${1}" R
  R=$(gh api --paginate "repos/{owner}/{repo}/issues/${P}/sub_issues?per_page=100") || return 1
  printf '%s\n' "${R}" | jq -r --argjson p "${P}" '.[] | [$p, .number, .state, ([.labels[].name] | join(",")), .title, (.repository_url | sub("^.*/repos/"; ""))] | @tsv'
}

if [[ "${USE_REST}" -eq 1 ]]; then
  echo "注意: GraphQL の一括読み取りを使えない（失敗・応答の形の崩れ・1 ページに収まらない）ので REST で全ページ読む" >&2
  CUR=$(gh api "repos/{owner}/{repo}" --jq .full_name) || { echo "エラー: 現在のリポジトリ名を読めない" >&2; exit 1; }
  TOP=$(rest_rows "${ROOT_NUMBER}") || { echo "エラー: ルート #${ROOT_NUMBER} の sub-issues を読めない" >&2; exit 1; }
  ROWS=$(printf '%s\n' "${TOP}" | cut -f1-5)
  # 子の番号はリポジトリごとの採番なので、現在のリポジトリの子だけを辿る（別リポジトリの子は辿らない）
  PHASES=$(printf '%s\n' "${TOP}" | awk -F'\t' -v cur="${CUR}" '$6 == cur { print $2 }')
  while IFS= read -r PN; do
    [[ "${PN}" =~ ^[1-9][0-9]*$ ]] || continue
    SUB=$(rest_rows "${PN}") || { echo "エラー: #${PN} の sub-issues を読めない" >&2; exit 1; }
    ROWS="${ROWS}"$'\n'"$(printf '%s\n' "${SUB}" | cut -f1-5)"
  done <<EOF2
${PHASES}
EOF2
fi
printf '%s\n' "${ROWS}"
```
