#!/usr/bin/env bash
# observe-snapshot-lib.sh — observe-pr.sh が PR の状態・チェック・レビュー・スレッドを GraphQL 1 回で取る問い合わせと、応答の検証・写像だけを持つ純関数（source 専用）
#
# - 契約: exit せず、git・gh・ネットワークを呼ばない。結果は標準出力と return 値。set -e / set -u / trap / exit は置かない。macOS（bash 3.2）と Linux で動く
# - 前提: snapshot_statuses_latest だけは lib/observe-checks-lib.sh（checks_latest）を先に source しておく
# - 応答の JSON は標準入力で渡す（大きな JSON を引数にすると Linux の 1 引数 128 KiB 上限で E2BIG になる）。形が崩れた入力は何も出力せず return 1（0 件へ畳まない）
# - チェックは REST と同じ形 {id, name, status, conclusion, app:{id, slug}} / {id:null, context, state} へ写し、分類・重複排除は observe-checks-lib.sh の規則をそのまま使う。
#   GraphQL の列挙値（COMPLETED・SUCCESS など）は小文字へ直す。rollup の CheckRun は REST と同様に再実行の古い分も返すので、重複は写像の後で畳む
# - 最新コミットの oid が headRefOid と一致しない応答は取得失敗（古い head のチェックを今の head のものとして数えない）。statusCheckRollup が null で oid が一致する場合だけチェック 0 件
# - StatusContext の EXPECTED（未報告の必須 context）は REST の status / statuses に現れないので、写像から外す（REST と同じ件数・判定にそろえる）
# - レビューの作者は GraphQL では Bot の login が `sonarcloud` のように [bot] なしで返る。__typename が Bot で login が slug か slug[bot] のものだけを App の作者とみなす
# merge-gate.sh も同じ問い合わせで check-runs・statuses・reviews を取る（check_suite.id は --org-workflows と --aggregate-checks の照合用）。
# 単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象。読み込み済み変数でのガードは置かない（環境から継承した変数で偽の関数が使われるのを防ぐ）。

# 値はすべて gh api graphql の -F / -f 変数で渡し、クエリへ埋め込まない。読み取りの query だけ。
# withChecks / withReviews / withThreads で要る接続だけを取り、cc / rc / tc は 2 ページ目以降の after カーソル。
# shellcheck disable=SC2016  # GraphQL の $変数は gh に渡す文字列であり、シェルで展開しない
SNAPSHOT_QUERY='query PrObserveSnapshot($owner:String!,$name:String!,$number:Int!,$withChecks:Boolean!,$withReviews:Boolean!,$withThreads:Boolean!,$cc:String,$rc:String,$tc:String){repository(owner:$owner,name:$name){pullRequest(number:$number){state headRefOid mergeable headRefName baseRefName isCrossRepository commits(last:1){nodes{commit{oid statusCheckRollup@include(if:$withChecks){contexts(first:100,after:$cc){pageInfo{hasNextPage endCursor}nodes{__typename ... on CheckRun{databaseId name status conclusion checkSuite{databaseId app{databaseId slug}}} ... on StatusContext{context state createdAt}}}}}}} reviews(first:100,after:$rc)@include(if:$withReviews){pageInfo{hasNextPage endCursor}nodes{author{__typename login}state commit{oid}}} reviewThreads(first:100,after:$tc)@include(if:$withThreads){pageInfo{hasNextPage endCursor}nodes{isResolved}}}}}'

# snapshot_page BRANCH BASE WITH_CHECKS WITH_REVIEWS WITH_THREADS
#   標準入力: gh api graphql の応答 1 ページ。BRANCH / BASE は bound（想定した PR か）の照合用。WITH_* は 0 か 1。
#   標準出力: 1 行の JSON {state, head, mergeable, bound, runs, sts, reviews, threads, next:{c, r, t}}。next は次ページのカーソル（無ければ null）。
#   検証に失敗したら何も出力せず return 1（errors の存在・state の語彙・headRefOid の形式・最新コミットとの一致・要求した接続の形）。
#   contexts の nodes の null の要素は GitHub がこの接続で返すことがあるので読み飛ばす（null 以外の未知の __typename は取得失敗のまま）。
snapshot_page() {
  jq -ce --arg br "${1:-}" --arg bs "${2:-}" --argjson wc "${3:-0}" --argjson wr "${4:-0}" --argjson wt "${5:-0}" '
    def low: if type == "string" then ascii_downcase else . end;
    def conn($on): if $on then (if type == "object" and (.nodes | type) == "array" and (.pageInfo.hasNextPage | type) == "boolean" then . else error("shape") end) else null end;
    def nextc($c): if $c != null and $c.pageInfo.hasNextPage == true then ($c.pageInfo.endCursor | if type == "string" and length > 0 then . else error("cursor") end) else null end;
    if .errors != null then error("errors") else . end
    | .data.repository.pullRequest as $p
    | if (($p | type) == "object" and ($p.state | IN("OPEN", "MERGED", "CLOSED")) and ($p.headRefOid | type) == "string" and ($p.headRefOid | test("^[0-9a-f]{40}$"))
          and ($p.commits.nodes | type) == "array" and ($p.commits.nodes | length) == 1 and $p.commits.nodes[0].commit.oid == $p.headRefOid) then . else error("shape") end
    | ($p.commits.nodes[0].commit.statusCheckRollup | if $wc == 1 then (if . == null then {nodes: [], pageInfo: {hasNextPage: false}} else (.contexts | conn(true) | .nodes |= map(select(. != null))) end) else null end) as $ctx
    | ($p.reviews | conn($wr == 1)) as $rev
    | ($p.reviewThreads | conn($wt == 1)) as $thr
    | {state: $p.state, head: $p.headRefOid,
      mergeable: (($p.mergeable // "UNKNOWN") | if IN("MERGEABLE", "CONFLICTING", "UNKNOWN") then . else "UNKNOWN" end),
      bound: (if ($p.headRefName == $br and $p.baseRefName == $bs and $p.isCrossRepository == false) then 1 else 0 end),
      runs: (if $ctx == null then [] else [$ctx.nodes[] | select(.__typename == "CheckRun")
              | {id: .databaseId, name: .name, status: (.status | low), conclusion: (.conclusion | low),
                app: {id: (.checkSuite.app.databaseId? // null), slug: (.checkSuite.app.slug? // null)},
                check_suite: {id: (.checkSuite.databaseId? // null)}}] end),
      sts: (if $ctx == null then [] else [$ctx.nodes[] | select(.__typename == "StatusContext") | {id: null, context: .context, state: (.state | low), createdAt: (.createdAt // "")} | select(.state != "expected")] end),
      reviews: (if $rev == null then [] else [$rev.nodes[] | {bot: (.author.__typename == "Bot"), login: (.author.login // ""), state: .state, oid: (.commit.oid // "")}] end),
      threads: (if $thr == null then [] else [$thr.nodes[] | if (.isResolved | type) == "boolean" then {resolved: .isResolved} else error("shape") end] end),
      next: {c: nextc($ctx), r: nextc($rev), t: nextc($thr)}}
    | if ($ctx != null and ([$ctx.nodes[] | select(.__typename != "CheckRun" and .__typename != "StatusContext")] | length) > 0) then error("typename") else . end' 2>/dev/null || return 1
}

# snapshot_statuses_latest
#   標準入力: commit status の配列（snapshot_page の sts を全ページ連ねたもの）。同じ context は createdAt が最大の 1 件に畳む（rollup は context ごとの最新を返すが、ページをまたぐ重複に備える）。
#   畳み方は observe-checks-lib.sh の checks_latest statuses と同じ（先に source しておく）: createdAt が無い・空・文字列でない要素と同時刻の要素は先後が決まらないので畳まず残す（fail-closed）。context が文字列でない要素もそのまま残す。
#   標準出力: 畳んだ配列を 1 行で。配列でなければ return 1。
snapshot_statuses_latest() {
  local j
  j=$(cat) || return 1
  checks_latest statuses "${j}"
}

# snapshot_reviews_counts SLUG HEAD
#   標準入力: snapshot_page の reviews（行の配列）。SLUG の App（Bot で login が SLUG か SLUG[bot]）が HEAD に付けたレビューを数える。
#   標準出力: 「DISMISSED を除く総数 APPROVED CHANGES_REQUESTED COMMENTED PENDING DISMISSED」。配列でなければ return 1。
snapshot_reviews_counts() {
  jq -r --arg l "${1:-}" --arg h "${2:-}" '
    if type == "array" then
      [.[] | select(.bot == true and (.login == $l or .login == ($l + "[bot]")) and .oid == $h) | .state] as $s
      | [ ($s | map(select(. != "DISMISSED")) | length),
          ($s | map(select(. == "APPROVED")) | length),
          ($s | map(select(. == "CHANGES_REQUESTED")) | length),
          ($s | map(select(. == "COMMENTED")) | length),
          ($s | map(select(. == "PENDING")) | length),
          ($s | map(select(. == "DISMISSED")) | length) ] | join(" ")
    else error("shape") end' 2>/dev/null || return 1
}

# snapshot_review_states SLUG HEAD
#   標準入力: snapshot_page の reviews（行の配列）。SLUG の App（Bot で login が SLUG か SLUG[bot]）が HEAD に付けたレビューの state を生のまま（DISMISSED も含めて）JSON 配列で 1 行出す（merge-gate の REST の reviews と同じ集合）。配列でなければ return 1。
snapshot_review_states() {
  jq -ce --arg l "${1:-}" --arg h "${2:-}" '
    if type == "array" then [.[] | select(.oid == $h and .bot == true and (.login | IN($l, $l + "[bot]"))) | .state]
    else error("shape") end' 2>/dev/null || return 1
}

# snapshot_app_runs_counts SLUG
#   標準入力: check-run の配列（REST 形。重複は畳まず全件）。app.slug が SLUG のものを (.conclusion // .status) で数える。
#   標準出力: 「総数 合格 未完了 不合格」。配列でなければ return 1。
snapshot_app_runs_counts() {
  jq -r --arg s "${1:-}" '
    if type == "array" then
      [.[] | select(.app.slug == $s) | (.conclusion // .status)] as $v
      | [ ($v | length),
          ($v | map(select(. == "success" or . == "neutral" or . == "skipped")) | length),
          ($v | map(select(. == "queued" or . == "in_progress" or . == "waiting" or . == "pending" or . == "requested")) | length),
          ($v | map(select(. != "success" and . != "neutral" and . != "skipped" and . != "queued" and . != "in_progress"
                          and . != "waiting" and . != "pending" and . != "requested")) | length) ] | join(" ")
    else error("shape") end' 2>/dev/null || return 1
}

# snapshot_threads_counts
#   標準入力: snapshot_page の threads（{resolved} の配列）。標準出力: 「総数 未解決」。配列でなければ return 1。
snapshot_threads_counts() {
  jq -r 'if type == "array" then [length, (map(select(.resolved == false)) | length)] | join(" ") else error("shape") end' 2>/dev/null || return 1
}

# snapshot_context_names
#   標準入力: {runs, sts}（snapshot_page の runs と sts）。check-run の名前と commit status の context をまとめた配列を 1 行で出す（required の照合用）。
snapshot_context_names() {
  jq -ce 'if (.runs | type) == "array" and (.sts | type) == "array" then [.runs[].name] + [.sts[].context] else error("shape") end' 2>/dev/null || return 1
}
