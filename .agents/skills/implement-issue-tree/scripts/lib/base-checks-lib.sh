#!/usr/bin/env bash
# base-checks-lib.sh — observe-pr.sh が base ブランチの最新コミットのチェックを取る問い合わせと、応答の検証・名前ごとの結論だけを持つ純関数（source 専用）
#
# - 契約: exit せず、git・gh・ネットワークを呼ばない。結果は標準出力と return 値。set -e / set -u / trap / exit は置かない。macOS（bash 3.2）と Linux で動く
# - 前提: lib/observe-checks-lib.sh（CHECKS_JQ_DEFS・CHECKS_CLASSIFY_DEFS）を先に source する。分類と重複排除はその規則をそのまま使う
# - 応答の JSON は標準入力で渡す（大きな JSON を引数にすると Linux の 1 引数 128 KiB 上限で E2BIG になる）。形が崩れた入力は何も出力せず return 1（0 件へ畳まない）
# - チェックは observe-snapshot-lib.sh と同じ REST 形 {id, name, status, conclusion, app:{id, slug}} / {id:null, context, state, createdAt} へ写す（EXPECTED の StatusContext は除く）
# - statusCheckRollup が null で oid が取れた応答だけ「チェック 0 件」。ref が無い・Commit でない・oid が 40 桁 16 進でない・errors がある応答は取得失敗
# - 結論（base_checks_verdict・base_checks_all）: 名前ごとに 3 = 不合格が 1 件でもある / 2 = 未完了がある / 1 = 合格だけ / 0 = base の最新コミットにその名前が無い。
#   check-run の name と commit status の context は同じ名前空間（failed-checks の names と同じ）。0 と 2 は「base の不合格の証拠にならない」側
# 単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象。読み込み済み変数でのガードは置かない（環境から継承した変数で偽の関数が使われるのを防ぐ）。

# 値はすべて gh api graphql の -F / -f 変数で渡し、クエリへ埋め込まない。読み取りの query だけ。cc は 2 ページ目以降の after カーソル。
# shellcheck disable=SC2016  # GraphQL の $変数は gh に渡す文字列であり、シェルで展開しない
BASE_CHECKS_QUERY='query BaseChecks($owner:String!,$name:String!,$qn:String!,$cc:String){repository(owner:$owner,name:$name){ref(qualifiedName:$qn){target{__typename oid ... on Commit{statusCheckRollup{contexts(first:100,after:$cc){pageInfo{hasNextPage endCursor}nodes{__typename ... on CheckRun{databaseId name status conclusion checkSuite{databaseId app{databaseId slug}}} ... on StatusContext{context state createdAt}}}}}}}}}'

# base_checks_page
#   標準入力: gh api graphql（BASE_CHECKS_QUERY）の応答 1 ページ。
#   標準出力: 1 行の JSON {oid, runs, sts, next}。next は次ページの after カーソル（無ければ null）。
#   検証に失敗したら何も出力せず return 1（errors・ref が null・target が Commit でない・oid の形式・接続の形・知らない __typename・カーソルの形）。
#   nodes の null の要素は GitHub がこの接続で返すことがあるので読み飛ばす（null 以外の未知の __typename は取得失敗のまま）。
base_checks_page() {
  jq -ce '
    def low: if type == "string" then ascii_downcase else . end;
    if .errors != null then error("errors") else . end
    | .data.repository.ref.target as $t
    | if (($t | type) == "object" and $t.__typename == "Commit" and ($t.oid | type) == "string" and ($t.oid | test("^[0-9a-f]{40}$"))) then . else error("shape") end
    | ($t.statusCheckRollup | if . == null then {nodes: [], pageInfo: {hasNextPage: false}} else .contexts end) as $ctx
    | if (($ctx | type) == "object" and ($ctx.nodes | type) == "array" and ($ctx.pageInfo.hasNextPage | type) == "boolean") then . else error("shape") end
    | ($ctx.nodes | map(select(. != null))) as $nodes
    | if ([$nodes[] | select(.__typename != "CheckRun" and .__typename != "StatusContext")] | length) > 0 then error("typename") else . end
    | {oid: $t.oid,
      runs: [$nodes[] | select(.__typename == "CheckRun")
              | {id: .databaseId, name: .name, status: (.status | low), conclusion: (.conclusion | low),
                app: {id: (.checkSuite.app.databaseId? // null), slug: (.checkSuite.app.slug? // null)},
                check_suite: {id: (.checkSuite.databaseId? // null)}}],
      sts: [$nodes[] | select(.__typename == "StatusContext") | {id: null, context: .context, state: (.state | low), createdAt: (.createdAt // "")} | select(.state != "expected")],
      next: (if $ctx.pageInfo.hasNextPage == true then ($ctx.pageInfo.endCursor | if type == "string" and length > 0 then . else error("cursor") end) else null end)}' 2>/dev/null || return 1
}

# base_checks_verdict RUNS_JSON STATUSES_JSON NAMES_JSON（failed-checks の baseVerdict）
#   RUNS_JSON / STATUSES_JSON  base の最新コミットの check-run と commit status の配列（REST 形。重複は畳んでいなくてよい）
#   NAMES_JSON                 結論を知りたい名前の配列（文字列だけ）
#   標準出力: NAMES_JSON と同じ長さ・同じ順の整数の配列を 1 行で（3 不合格 / 2 未完了 / 1 合格 / 0 無し）。形が違う入力は何も出力せず return 1
base_checks_verdict() {
  printf '{"runs":%s,"sts":%s,"names":%s}' "${1:-null}" "${2:-null}" "${3:-null}" | jq -c "${CHECKS_JQ_DEFS}${CHECKS_CLASSIFY_DEFS}"'
    classified as $c
    | .names as $names
    | if (($names | type) == "array" and ($names | all(type == "string"))) then . else error("names") end
    | [$names[] | . as $nm
        | [range(0; $c.b | length) | select($c.n[.] == $nm) | $c.b[.]] as $bs
        | if ($bs | index("f")) != null then 3 elif ($bs | index("w")) != null then 2 elif ($bs | index("p")) != null then 1 else 0 end]' 2>/dev/null || return 1
}

# base_checks_all RUNS_JSON STATUSES_JSON
#   base の最新コミットにある名前すべての結論（base-checks --all-names）。名前は CHECKS_SAFE_NAME_RE（failed-checks の names と同じ形）に合うものだけ出す。
#   標準出力: {"names":[<安全な形の名前。重複なし・昇順>],"verdict":[<names と同じ長さ・同じ順の 1〜3>],"unsafe":<names に入らなかった名前の件数>,"total":<重複なしの名前の総数（許可外を含む）>} の 1 行。
#   結論は base_checks_verdict と同じ規則（3 不合格 / 2 未完了 / 1 合格。ある名前だけ出すので 0 は出ない）。総数の上限は呼び出し側が total で確かめる。形が違う入力は何も出力せず return 1
base_checks_all() {
  printf '{"runs":%s,"sts":%s}' "${1:-null}" "${2:-null}" | jq -c --arg re "${CHECKS_SAFE_NAME_RE}" "${CHECKS_JQ_DEFS}${CHECKS_CLASSIFY_DEFS}"'
    classified as $c
    | ($c.n | unique) as $all
    | [$all[] | select(type == "string" and test($re))] as $ok
    | {names: $ok,
      verdict: [$ok[] | . as $nm
        | [range(0; $c.b | length) | select($c.n[.] == $nm) | $c.b[.]] as $bs
        | if ($bs | index("f")) != null then 3 elif ($bs | index("w")) != null then 2 else 1 end],
      unsafe: (($all | length) - ($ok | length)),
      total: ($all | length)}' 2>/dev/null || return 1
}
