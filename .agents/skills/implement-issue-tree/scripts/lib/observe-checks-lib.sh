#!/usr/bin/env bash
# observe-checks-lib.sh — observe-pr.sh の checks --until settled の分類だけを持つ純関数（source 専用）
#
# HEAD sha の check-run の配列と commit status の配列を、合格 / 未完了 / 不合格の件数に分類する（テストが表の全ケースを 1 回の bash 起動で渡せるよう切り出した）。
# - 契約: exit せず、git・gh・ネットワークを呼ばない。結果は標準出力と return 値。set -e / set -u / trap / exit は置かない
# - check-run: (.conclusion // .status) が success / neutral / skipped なら合格、queued / in_progress / waiting / pending / requested なら未完了、
#   それ以外（failure / cancelled / timed_out / action_required / stale / startup_failure・未知の語彙）は不合格。未知を合格にも未完了にも倒さない（merge-gate.sh と同じ側）
# - 重複: 同じ (app.id, name) の check-run は id が最大の 1 件だけを数える（REST は古い check suite の cancelled を新しい success と並べて返し、
#   gh pr checks と merge-gate.sh は最新だけを見るため）。commit status は同じ context の id 最大の 1 件。id か名前を持たない要素、app.id が数値でない（null・欠落）check-run は発行元を確かめられないので畳まずそのまま数える（新しい success が古い failure を消さない）。
#   GraphQL の rollup 由来の commit status は id が null なので、同じ context は createdAt（ISO 8601 の文字列比較）が最大の 1 件へ畳む。createdAt が無い・空・文字列でない要素と、同時刻で並ぶ要素は先後が決まらないので畳まずそのまま数える（fail-closed）
# - 進行中: status が未完了の語彙の check-run は conclusion を持っていても未完了
# - 入力の形: GraphQL の rollup の応答は lib/observe-snapshot-lib.sh が REST 形（小文字の語彙）へ写してから渡す。重複の畳み込みはこの規則のまま
# - commit status: state が success なら合格、pending なら未完了、それ以外は不合格。combined status の最上位の state は使わない（status が 0 件でも pending を返す）
# - 不合格の名前（checks_failed_names。failed-checks モード）: 不合格の check-run の name と commit status の context を、安全な文字集合
#   （CHECKS_SAFE_NAME_RE: 先頭が英数字・英数字と空白 . _ : / ( ) + , = @ # [ ] - だけ・100 文字以内）に合うものだけ重複なしの昇順で 20 件まで出す。
#   合わない名前・21 件目以降は unsafe に数える（名前は外部由来の文字列なので、形を絞って封筒に入れる）
# - 互換: macOS（bash 3.2）と Linux。paste・bc・mapfile・GNU 専用フラグを使わない
# 単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象。読み込み済み変数でのガードは置かない（環境から継承した変数で偽の関数が使われるのを防ぐ）。

# jq の共通定義（重複排除）。引数ではなく標準入力で JSON を渡す（Linux は 1 引数 128 KiB が上限で、大きな配列を --argjson で渡すと E2BIG になる）
CHECKS_JQ_DEFS='
  def rkey: if (.name | type) == "string" and ((.app.id? // null) | type) == "number" then [.app.id, .name] else null end;
  def skey: if (.context | type) == "string" then .context else null end;
  def dedup(kf):
    ([.[] | select((.id | type) == "number" and (kf != null))] | group_by(kf) | map(max_by(.id)))
    + [.[] | select(((.id | type) == "number" and (kf != null)) | not)];
  def sfold:
    def foldable: (.id | type) != "number" and (.context | type) == "string" and (.createdAt | type) == "string" and (.createdAt | length) > 0;
    ([.[] | select(foldable)] | group_by(.context) | map((map(.createdAt) | max) as $m | .[] | select(.createdAt == $m)))
    + [.[] | select(foldable | not)];
  def sdedup: dedup(skey) | sfold;
'

# checks_latest KIND JSON
#   KIND  runs（check-run の配列）か statuses（commit status の配列）。同じキーの重複を最新の 1 件に畳んだ配列を 1 行で出力する。
#   配列でない・解析できない入力は何も出力せず return 1。
checks_latest() {
  case "${1:-}" in
    runs) printf '%s' "${2:-null}" | jq -ce "${CHECKS_JQ_DEFS}"' if type == "array" and all(type == "object") then dedup(rkey) else error("shape") end' 2>/dev/null || return 1 ;;
    statuses) printf '%s' "${2:-null}" | jq -ce "${CHECKS_JQ_DEFS}"' if type == "array" and all(type == "object") then sdedup else error("shape") end' 2>/dev/null || return 1 ;;
    *) return 1 ;;
  esac
}

# 分類の共通定義（checks_classify と checks_failed_names が共有する）。classified は入力の形を確かめ、重複を最新の 1 件に畳んだ
# check-run と commit status を同じ並びで b（バケット p / w / f）と n（check-run の name・commit status の context）の 2 つの配列にする
# shellcheck disable=SC2016  # jq の変数（$v・$runs 等）はシェルで展開しない
CHECKS_CLASSIFY_DEFS='
    def run_bucket:
      if (.status == "queued" or .status == "in_progress" or .status == "waiting" or .status == "pending" or .status == "requested") then "w"
      else
        (.conclusion // .status) as $v
        | if ($v == "success" or $v == "neutral" or $v == "skipped") then "p"
          else "f" end
      end;
    def st_bucket:
      if .state == "success" then "p" elif .state == "pending" then "w" else "f" end;
    def classified:
      .runs as $runs | .sts as $sts
      | if (($runs | type) == "array" and ($sts | type) == "array"
          and ($runs | all(type == "object" and (.status | type) == "string" and ((.conclusion | type) == "null" or (.conclusion | type) == "string")))
          and ($sts | all(type == "object" and (.state | type) == "string"))) then
        {b: ([($runs | dedup(rkey))[] | run_bucket] + [($sts | sdedup)[] | st_bucket]),
        n: ([($runs | dedup(rkey))[] | .name] + [($sts | sdedup)[] | .context])}
      else error("shape") end;
'

# checks_classify RUNS_JSON STATUSES_JSON
#   RUNS_JSON      check-run オブジェクトの配列（各要素が status を文字列で持つ。conclusion は null か文字列）
#   STATUSES_JSON  commit status オブジェクトの配列（各要素が state を文字列で持つ）
#   標準出力: 「合格 未完了 不合格」（空白区切りの 3 整数。重複は最新だけを数えた件数）。形が違う入力は何も出力せず return 1（件数を 0 に畳まない）。
checks_classify() {
  printf '{"runs":%s,"sts":%s}' "${1:-null}" "${2:-null}" | jq -r "${CHECKS_JQ_DEFS}${CHECKS_CLASSIFY_DEFS}"'
    classified.b as $b
    | "\($b | map(select(. == "p")) | length) \($b | map(select(. == "w")) | length) \($b | map(select(. == "f")) | length)"' 2>/dev/null || return 1
}

# 不合格の名前に許す形（jq の test に渡す正規表現）。両端は \A / \z で固定する（Oniguruma の $ は末尾の改行の前でも一致し、末尾に改行を足した名前が通る）
CHECKS_SAFE_NAME_RE='\A[A-Za-z0-9][A-Za-z0-9 ._:/()+,=@#\[\]-]{0,99}\z'

# checks_failed_names RUNS_JSON STATUSES_JSON
#   checks_classify と同じ入力と分類で、不合格の check-run の name と commit status の context を集める。
#   標準出力: {"failed":<不合格の件数>,"names":[<安全な形の名前。重複なし・昇順・20 件まで>],"unsafe":<names に入らなかった不合格の件数>} の 1 行。
#   形が違う入力は何も出力せず return 1
checks_failed_names() {
  printf '{"runs":%s,"sts":%s}' "${1:-null}" "${2:-null}" | jq -c --arg re "${CHECKS_SAFE_NAME_RE}" "${CHECKS_JQ_DEFS}${CHECKS_CLASSIFY_DEFS}"'
    classified as $c
    | [range(0; $c.b | length) | select($c.b[.] == "f") | $c.n[.]] as $f
    | ([$f[] | select(type == "string" and test($re))] | unique | .[0:20]) as $ok
    | {failed: ($f | length), names: $ok, unsafe: ([$f[] | select(. as $x | any($ok[]; . == $x) | not)] | length)}' 2>/dev/null || return 1
}
