# Step 1 のツリー取得のフェンス

```bash
ROOT_NUMBER="<ルート issue 番号>"

# --granularity の値は代入前にエージェント側でも同じ正規表現（^[1-9][0-9]*h$）で検証し、
# 不一致なら**このフェンスを実行せず**ユーザーに再指定を求める（未信頼値を生成済みシェルへ
# 埋め込まない）。優先順位は --granularity > ルートのマーカー > 既定 2h の順。
# --granularity で渡された時間を実際の値で代入する（実行時にエージェントが置き換える）
# 例: --granularity 4h が指定された場合 → GRANULARITY_ARG="4h" / 未指定の場合は空文字
GRANULARITY_ARG="<--granularity で渡された時間（未指定なら空文字）>"

if [[ -n "${GRANULARITY_ARG}" ]]; then
  GRANULARITY="${GRANULARITY_ARG}"
  GRANULARITY_SOURCE="--granularity 引数"
else
  # ルート本文の取得失敗とマーカー不在は分離する。取得失敗は「粒度を既定へ倒さず中止」する
  # （gh issue view 自体の失敗を || true で握り潰すと、権限エラー・issue 不在等を
  # 「マーカーなし」と誤読して既定 2h へサイレントに倒れてしまうため）
  ROOT_BODY=$(gh issue view "${ROOT_NUMBER}" --json body --jq '.body') \
    || { echo "エラー: ルート issue #${ROOT_NUMBER} の本文を取得できません。粒度を既定へ倒さず中止します。"; exit 1; }
  # 既存ルート本文の <!-- granularity: Nh --> マーカーから継承する。マーカーが無ければ既定 2h
  # （|| true は grep のマーカー不在にのみ掛かる。gh issue view 自体の失敗は上で既に処理済み）
  ROOT_GRANULARITY=$(printf '%s\n' "${ROOT_BODY}" \
    | grep -oE '<!-- granularity: [1-9][0-9]*h -->' | head -1 | grep -oE '[1-9][0-9]*h' || true)
  if [[ -n "${ROOT_GRANULARITY}" ]]; then
    GRANULARITY="${ROOT_GRANULARITY}"
    GRANULARITY_SOURCE="ルート issue #${ROOT_NUMBER} のマーカー"
  else
    GRANULARITY="2h"
    GRANULARITY_SOURCE="既定値"
  fi
fi

# 許可する構文は正整数 + h のみ（例: 1h / 2h / 4h）。引用符・空白・コマンド置換・0h・単位なしは
# ここで拒否する（ROOT_GRANULARITY はマーカー抽出時点で同じ正規表現を通しているが、
# GRANULARITY_ARG はユーザー入力の生値のため、代入元によらずこの検証を必ず通す）
if ! printf '%s' "${GRANULARITY}" | grep -qE '(^[1-9][0-9]*h$)'; then
  echo "エラー: --granularity の値 '${GRANULARITY}' は不正です（許可: 正整数+h、例 2h）。中止します。"
  exit 1
fi

# 確定値と由来を必ず出力する（既定 2h と読み替えないことをここで可視化する）
echo "粒度基準: ${GRANULARITY}（由来: ${GRANULARITY_SOURCE}）"

# sub-issues を REST で全ページ取得する（ツリー取得の正本。GraphQL で読み切れない親の戻り先も兼ねる）
# gh のエラーは stdout に出るため、終了コードと応答の型で判定する。取得できないページがあれば
# 非ゼロで返す（取得済みのページだけで子の全件とみなすと、子のラベルを見る判定を誤るため）
fetch_sub_issues() {
  local PARENT="${1}"
  local PAGE=1
  while true; do
    RESULT=$(gh api \
      "repos/{owner}/{repo}/issues/${PARENT}/sub_issues?per_page=100&page=${PAGE}") \
      || { echo "エラー: #${PARENT} の sub-issues（${PAGE} ページ目）を取得できない。中止する。" >&2; return 1; }
    COUNT=$(printf '%s' "${RESULT}" | jq -e 'if type == "array" then length else error("not an array") end') \
      || { echo "エラー: #${PARENT} の sub-issues（${PAGE} ページ目）の応答が配列でない。中止する。" >&2; return 1; }
    printf '%s\n' "${RESULT}"
    if [ "${COUNT}" -lt 100 ]; then break; fi
    PAGE=$((PAGE + 1))
  done
}

# ルートから子を持つ issue を 1 段ずつ辿り、親ごとに {"parent":N,"children":[REST 形]} を 1 行出す。
# 同じ段の親は最大 25 件ずつ GraphQL の 1 回で読み、失敗・errors・形の崩れ・100 件（ラベルは 20 件）に
# 収まらない親は fetch_sub_issues へ戻る。第 2 引数が rest のときは GraphQL を使わない（書き込みの後の取り直し用）。
# 1 件でも取得できなければ何も出さず非ゼロ。下へ辿るのは対象リポジトリの子で sub_issues_summary.total が 0 でないものだけ。
# 深さは 8 段まで・同じ番号を 2 度読まない。gh へ渡す番号は正整数だけで、題名・ラベルは jq の中だけで扱う（シェルへ展開しない）
fetch_tree() {
  local ROOT="${1}" MODE="${2:-}" FULL LEVEL NEXT SEEN OUT DEPTH=0 REM BATCH CNT N NUMS QB GQL GOT LINE KIDS DOWN D
  [[ "${ROOT}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: ルートの番号が不正" >&2; return 1; }
  FULL=$(gh api "repos/{owner}/{repo}" --jq '.full_name') \
    || { echo "エラー: 対象リポジトリを取得できない。中止する。" >&2; return 1; }
  [[ "${FULL}" =~ ^[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] || { echo "エラー: 対象リポジトリの形が不正" >&2; return 1; }
  LEVEL="${ROOT}"; SEEN=" ${ROOT} "; OUT=""
  while [ -n "${LEVEL}" ]; do
    DEPTH=$((DEPTH + 1))
    [ "${DEPTH}" -le 8 ] || { echo "エラー: ツリーが 8 段を超える。中止する。" >&2; return 1; }
    NEXT=""; REM="${LEVEL}"
    while [ -n "${REM}" ]; do
      BATCH=""; CNT=0; NUMS=""; QB=""
      while [ -n "${REM}" ] && [ "${CNT}" -lt 25 ]; do
        N="${REM%% *}"
        case "${REM}" in *" "*) REM="${REM#* }" ;; *) REM="" ;; esac
        BATCH="${BATCH}${BATCH:+ }${N}"; CNT=$((CNT + 1))
        NUMS="${NUMS}${NUMS:+,}${N}"
        QB="${QB} i${N}:issue(number:${N}){subIssues(first:100){pageInfo{hasNextPage} nodes{number state stateReason title databaseId repository{nameWithOwner url} labels(first:20){pageInfo{hasNextPage} nodes{name}} subIssuesSummary{total}}}}"
      done
      GOT=""
      if [ "${MODE}" != "rest" ] \
        && GQL=$(gh api graphql -F owner='{owner}' -F name='{repo}' \
          -f query="query(\$owner:String!,\$name:String!){repository(owner:\$owner,name:\$name){${QB}}}" 2>/dev/null); then
        GOT=$(printf '%s\n' "${GQL}" | jq -c --argjson nums "[${NUMS}]" '
          def eok: type == "object" and (.number | type) == "number" and (.state == "OPEN" or .state == "CLOSED")
            and ((.stateReason | type) == "string" or .stateReason == null) and (.title | type) == "string"
            and (.databaseId | type) == "number"
            and (.repository.nameWithOwner | type) == "string" and (.repository.nameWithOwner | test("^[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$"))
            and (.repository.url | type) == "string" and (.repository.url | test("^https?://[A-Za-z0-9.-]+(:[0-9]{1,5})?/"))
            and .labels.pageInfo.hasNextPage == false and (.labels.nodes | type) == "array"
            and all(.labels.nodes[]; type == "object" and (.name | type) == "string")
            and (.subIssuesSummary.total | type) == "number";
          def nrm: .repository.nameWithOwner as $x | (.repository.url | capture("^https?://(?<h>[^/]+)").h) as $h
            | {number, title, state: (.state | ascii_downcase), state_reason: (if .stateReason == null then null else (.stateReason | ascii_downcase) end),
               id: .databaseId, labels: [.labels.nodes[] | {name}], sub_issues_summary: {total: .subIssuesSummary.total},
               repository_url: (if $h == "github.com" then "https://api.github.com/repos/" + $x else "https://" + $h + "/api/v3/repos/" + $x end)};
          (.data.repository // null) as $r
          | if (.errors // null) != null or ($r | type) != "object" then empty
            else $nums[] as $n | $r["i\($n)"] as $i
              | select(($i | type) == "object" and ($i.subIssues | type) == "object" and $i.subIssues.pageInfo.hasNextPage == false
                  and ($i.subIssues.nodes | type) == "array" and all($i.subIssues.nodes[]; eok))
              | {parent: $n, children: [$i.subIssues.nodes[] | nrm]} end') || GOT=""
      fi
      while [ -n "${BATCH}" ]; do
        N="${BATCH%% *}"
        case "${BATCH}" in *" "*) BATCH="${BATCH#* }" ;; *) BATCH="" ;; esac
        LINE=$(printf '%s\n' "${GOT}" | jq -c --argjson n "${N}" 'select(.parent == $n)') || return 1
        if [ -z "${LINE}" ]; then
          [ "${MODE}" = "rest" ] || echo "注意: #${N} は GraphQL で読み切れないので REST で全ページ読む" >&2
          KIDS=$(fetch_sub_issues "${N}") || return 1
          LINE=$(printf '%s\n' "${KIDS}" | jq -cs --argjson n "${N}" '
            {parent: $n, children: [.[][] | {number, title, state, state_reason, id, repository_url,
              labels: [.labels[] | {name}], sub_issues_summary: {total: .sub_issues_summary.total}}]}') \
            || { echo "エラー: #${N} の sub-issues の応答を読めない。中止する。" >&2; return 1; }
        fi
        OUT="${OUT}${LINE}"$'\n'
        DOWN=$(printf '%s\n' "${LINE}" | jq -r --arg full "${FULL}" '.children[]
          | select(((.repository_url | ascii_downcase) | endswith("/repos/" + ($full | ascii_downcase))) and .sub_issues_summary.total != 0) | .number') \
          || return 1
        while IFS= read -r D; do
          [ -n "${D}" ] || continue
          [[ "${D}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: 子の番号が不正。中止する。" >&2; return 1; }
          case "${SEEN}" in *" ${D} "*) echo "エラー: #${D} を 2 度読む（循環）。中止する。" >&2; return 1 ;; esac
          SEEN="${SEEN}${D} "; NEXT="${NEXT}${NEXT:+ }${D}"
        done <<EOF2
${DOWN}
EOF2
      done
    done
    LEVEL="${NEXT}"
  done
  printf '%s' "${OUT}"
}

# ルートから子を持つ issue までの全体を取得する（親ごとの行を stdout に出す。非ゼロなら棚卸しを止める）
fetch_tree "${ROOT_NUMBER}" || exit 1
```
