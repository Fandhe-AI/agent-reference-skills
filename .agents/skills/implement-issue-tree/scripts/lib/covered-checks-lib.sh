#!/usr/bin/env bash
# covered-checks-lib.sh — 集約 gate が代表する context の宣言（args.coveredChecks）の受理条件と除外の判定だけを持つ純関数（source 専用）
#
# merge-gate.sh（G0 の client-only 判定と checks 段）と observe-pr.sh（checks --until settled・failed-checks）が共有する。
# - 契約: exit せず、gh・ネットワーク・ファイルに触れない。結果は標準出力に 1 行。想定外の形は何も出さず非ゼロ return（呼び出し側が判定不能として fail-closed に倒す）
# - 入力の JSON は標準入力で渡す（Linux は 1 引数 128 KiB が上限で、大きな check-run の配列を --argjson で渡すと E2BIG になる）
# - 宣言の形と除外の条件: references/args-reference.md の coveredChecks の節。受理条件はホストの parseCoveredChecks と同じ（merge-gate-covered-parity.test.mjs が固定する）
# - 互換: macOS（bash 3.2）と Linux。jq 1.5 以降の構文だけを使う。文字列の位置の計算（index・slice）は jq の版でバイトと文字が変わるため使わず、正規表現で切り出す
# 単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象。読み込み済み変数でのガードは置かない（環境から継承した変数で偽の関数が使われるのを防ぐ）。

# jq の共通定義。
#   cov_ctx_ok   required context の形（1〜255 文字・制御文字と U+2028/2029 は不可・前後に JS の空白類は不可。--external の context と同じ）
#   cov_ns       gate の context の最後の " / " より前（名前空間）。" / " を含まない context には使わない
#   cov_prefix   末尾が " / *" の前方一致の covers から " / *" を外した接頭辞
#   cov_pat_ok   covers 1 件の形: 完全一致か末尾 " / *" の前方一致だけ。どちらも「名前空間 + " / "」で始まり、その後に 1 文字以上ある
#   cov_match    入力の名前が covers 1 件に一致するか（前方一致は「接頭辞 + " / "」で始まる名前）
#   cov_pin_ok   pinPaths 1 件の形: repo 相対のパス（英数字と . _ - の成分を / で区切る・255 文字以内・. と .. の成分なし）
# shellcheck disable=SC2016  # jq の変数（$n・$pat 等）はシェルで展開しない
COV_JQ_DEFS='
  def cov_ws: "[\\t\u000b\\f    -     　﻿]";
  def cov_ctx_ok: type == "string" and length >= 1 and length <= 255
    and (test("[\\p{Cc}  ]") | not)
    and (test("\\A" + cov_ws + "|" + cov_ws + "\\z") | not);
  def cov_ns: capture("\\A(?<n>.*) / ").n;
  def cov_prefix: capture("\\A(?<p>.*) / \\*\\z").p;
  def cov_pat_ok($n):
    if test("\\*") then
      test(" / \\*\\z") and (cov_prefix | (test("\\*") | not) and startswith($n + " / ") and . != $n + " / ")
    else startswith($n + " / ") and . != $n + " / " end;
  def cov_match($pat):
    if ($pat | test(" / \\*\\z")) then startswith(($pat | cov_prefix) + " / ") else . == $pat end;
  def cov_pin_ok: type == "string" and length <= 255 and test("\\A[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*\\z")
    and (split("/") | all(.[]; . != "." and . != ".."));
'

# cov_json1 VALUE TYPES
#   VALUE がちょうど 1 個の JSON 値で、型が TYPES（空白区切り。例 "array null"）のどれかなら jq -c で出し直す。それ以外は何も出さず非ゼロ。
#   各関数は引数をこれで正規化してから printf で 1 つの JSON に組む（'[…],"runs":[…]' のような値で別のキーを後勝ちで上書きさせない）
cov_json1() {
  printf '%s' "${1:-null}" | jq -cs --arg t "$2" '($t | split(" ")) as $ts
    | if length == 1 and ((.[0] | type) as $x | any($ts[]; . == $x)) then .[0] else error("shape") end' 2>/dev/null
}

# cov_valid DECL AGG_JSON
#   DECL      宣言 [{gate: {app, context}, covers: [...], pinPaths?: [...]}, …] の JSON 文字列
#   AGG_JSON  --aggregate-checks の宣言（[{name, path, sha}]。無ければ []）。gate がその name と同じなら受理しない
#   成立 = 0、不成立・JSON でない = 非ゼロ。何も出力しない
cov_valid() {
  local d a
  d=$(cov_json1 "$1" array) || return 1
  a=$(cov_json1 "${2:-[]}" array) || return 1
  printf '{"decl":%s,"agg":%s}' "${d}" "${a}" | jq -e "${COV_JQ_DEFS}"'
    .agg as $agg | .decl
    | type == "array" and length <= 5
      and all(.[];
        type == "object" and ((keys | sort) == ["covers", "gate"] or (keys | sort) == ["covers", "gate", "pinPaths"])
        and ((has("pinPaths") | not) or ((.pinPaths | type) == "array" and (.pinPaths | length) >= 1 and (.pinPaths | length) <= 10
          and all(.pinPaths[]; cov_pin_ok) and ((.pinPaths | unique | length) == (.pinPaths | length))))
        and (.gate | type) == "object" and (.gate | keys | sort) == ["app", "context"]
        and (.gate.app | type) == "string" and (.gate.app | test("\\A[a-z0-9][a-z0-9-]{0,38}\\z"))
        and (.gate.context | cov_ctx_ok) and (.gate.context | test(" / "))
        and (.covers | type) == "array" and (.covers | length) >= 1 and (.covers | length) <= 20
        and ((.gate.context | cov_ns) as $n | all(.covers[]; cov_ctx_ok and cov_pat_ok($n)))
        and ((.covers | unique | length) == (.covers | length)))
      and ([.[].gate.context] | unique | length) == length
      and ([.[].gate.context] as $g | all(.[].covers[]; . as $c | all($g[]; cov_match($c) | not)))
      and ([.[].gate.context] | all(.[]; . as $x | ($agg | type) == "array" and (any($agg[]; .name == $x) | not)))' >/dev/null 2>&1
}

# cov_gate_suites RSC RUNS DECL
#   RSC   required の [{context, integration_id}]。null は助言的な観測（observe-pr.sh）で、required の束縛を見ず App を slug で照合する
#   RUNS  check-run の平坦な配列（id・name・status・conclusion・app {id, slug}・check_suite {id}）
#   DECL  [{gate: {app, context, id}, covers}]。RSC が配列のとき gate.id は App ID（数値必須）
#   標準出力: 成立した gate の [{covers, app, id, suites}]。成立 = 同名の check-run を (check_suite.id, app.id) ごとの最新 attempt に畳み、
#   1 件以上で全件がその App の completed / success、RSC が配列なら required に {context, integration_id: id} がある、成立した suite が 1〜10 件。
#   同名の check-run の id が数値でない・成立した suite の id が数値でない・形の崩れは非ゼロ（判定不能）
cov_gate_suites() {
  local r u d
  r=$(cov_json1 "$1" 'array null') || return 1
  u=$(cov_json1 "$2" array) || return 1
  d=$(cov_json1 "$3" array) || return 1
  printf '{"rsc":%s,"runs":%s,"decl":%s}' "${r}" "${u}" "${d}" | jq -c "${COV_JQ_DEFS}"'
    if ((.rsc == null or (.rsc | type) == "array") and (.runs | type) == "array" and all(.runs[]; type == "object")
        and (.decl | type) == "array" and all(.decl[]; type == "object" and (.gate | type) == "object" and (.gate.context | type) == "string"
          and (.gate.app | type) == "string" and (.covers | type) == "array")) then . else error("shape") end
    | .rsc as $rsc | .runs as $runs
    | [ .decl[] as $d
        | (if $rsc == null then null elif ($d.gate.id | type) == "number" then $d.gate.id else error("id") end) as $g
        | [$runs[] | select(.name == $d.gate.context)] as $named
        | (if all($named[]; (.id | type) == "number") then . else error("id") end)
        | ($named | group_by([.check_suite.id, .app.id]) | map(max_by(.id))) as $latest
        | select(($latest | length) >= 1
            and all($latest[]; (if $g == null then .app.slug == $d.gate.app else .app.id == $g end)
              and .status == "completed" and .conclusion == "success")
            and ($rsc == null or any($rsc[]; .context == $d.gate.context and .integration_id == $g)))
        | ([$latest[] | .check_suite.id | if type == "number" then floor else error("suite") end] | unique) as $s
        | select(($s | length) >= 1 and ($s | length) <= 10)
        | {covers: $d.covers, app: $d.gate.app, id: $g, suites: $s} ]' 2>/dev/null || return 1
}

# cov_drop RSC RUNS GATES
#   GATES は cov_gate_suites の結果。RSC が null なら required の名前による除外の制限をしない（助言的な観測）
#   標準出力: {runs: 除いた残りの check-run, dropped: 除いた名前（重複なし・昇順）, ids: 除いた check-run の id（数値。重複なし・昇順）}。
#   除くのは、name が成立した gate の covers に一致し、App が gate と同じ（id があれば app.id、無ければ slug）、check_suite.id が成立した suite にあり、
#   required の context に無い check-run だけ。commit status は入力に来ないので除かない。形の崩れは非ゼロ
cov_drop() {
  local r u g
  r=$(cov_json1 "$1" 'array null') || return 1
  u=$(cov_json1 "$2" array) || return 1
  g=$(cov_json1 "$3" array) || return 1
  printf '{"rsc":%s,"runs":%s,"gates":%s}' "${r}" "${u}" "${g}" | jq -c "${COV_JQ_DEFS}"'
    if ((.rsc == null or (.rsc | type) == "array") and (.runs | type) == "array" and all(.runs[]; type == "object")
        and (.gates | type) == "array") then . else error("shape") end
    | ([(.rsc // [])[] | .context]) as $req | .gates as $gates
    | [ .runs[] | . as $r
        | {r: $r, d: (($r.name | type) == "string" and ($r.check_suite.id | type) == "number"
            and ($r.name as $n | any($req[]; . == $n) | not)
            and any($gates[]; . as $gt
              | (if ($gt.id | type) == "number" then $r.app.id == $gt.id else $r.app.slug == $gt.app end)
              and any($gt.suites[]; . == $r.check_suite.id)
              and any($gt.covers[]; . as $c | $r.name | cov_match($c))))} ] as $m
    | {runs: [$m[] | select(.d | not) | .r], dropped: ([$m[] | select(.d) | .r.name] | unique),
        ids: ([$m[] | select(.d) | .r.id | if type == "number" then floor else error("id") end] | unique)}' 2>/dev/null || return 1
}

# cov_checks_names DROPPED KEPT_ALL STATUSES
#   DROPPED   cov_drop の dropped（G0 で除いた名前）
#   KEPT_ALL  除外前の全 check-run（集約・組織の除外の前）に cov_drop を当てた残りの runs
#   STATUSES  commit status の配列（{context, …}）
#   標準出力: DROPPED のうち、KEPT_ALL にも STATUSES にも同じ名前が無いもの。checks 段は行を名前でしか区別できないので、
#   除いていない同名の check-run・status がある名前は外さず、従来どおり判定させる（fail-closed）。形の崩れは非ゼロ
cov_checks_names() {
  local d k s
  d=$(cov_json1 "$1" array) || return 1
  k=$(cov_json1 "$2" array) || return 1
  s=$(cov_json1 "$3" array) || return 1
  printf '{"dropped":%s,"kept":%s,"sts":%s}' "${d}" "${k}" "${s}" | jq -c '
    if (all(.dropped[]; type == "string") and all(.kept[]; type == "object") and all(.sts[]; type == "object")) then . else error("shape") end
    | ([.kept[].name] + [.sts[].context]) as $left
    | [.dropped[] | select(. as $n | any($left[]; . == $n) | not)]' 2>/dev/null || return 1
}

# cov_checks_confirm NAMES IDS RUNS STATUSES
#   NAMES     cov_checks_names で絞った名前
#   IDS       G0 で除いた check-run の id（cov_drop の ids）
#   RUNS / STATUSES  checks 段の gh pr checks の後に取り直した check-run と commit status（REST 形）
#   標準出力: NAMES のうち、RUNS にその名前の check-run が 1 つ以上あって全部 IDS にあり、STATUSES に同じ context が無い名前（checks 段で外してよい名前）。形の崩れは非ゼロ
cov_checks_confirm() {
  local n i u s
  n=$(cov_json1 "$1" array) || return 1
  i=$(cov_json1 "$2" array) || return 1
  u=$(cov_json1 "$3" array) || return 1
  s=$(cov_json1 "$4" array) || return 1
  printf '{"names":%s,"ids":%s,"runs":%s,"sts":%s}' "${n}" "${i}" "${u}" "${s}" | jq -c '
    if (all(.names[]; type == "string") and all(.ids[]; type == "number") and all(.runs[]; type == "object") and all(.sts[]; type == "object")) then . else error("shape") end
    | .ids as $ids | .runs as $runs | ([.sts[].context]) as $sc
    | [.names[] | . as $n
        | [$runs[] | select(.name == $n)] as $same
        | select(($same | length) >= 1
            and all($same[]; (.id | type) == "number" and ((.id | floor) as $i | any($ids[]; . == $i))))
        | select(any($sc[]; . == $n) | not)]' 2>/dev/null || return 1
}

# cov_checks_filter ROWS DROPPED
#   ROWS     gh pr checks --json name,state の [{name, state}]
#   DROPPED  cov_checks_confirm で確かめた名前（G0 で除いた check-run とだけ対応する名前。covers のパターンを当て直さない = required の context は残る）
#   標準出力: DROPPED に無い行の state の配列（mg_checks_counts の入力）。形の崩れは非ゼロ
cov_checks_filter() {
  local w d
  w=$(cov_json1 "$1" array) || return 1
  d=$(cov_json1 "$2" array) || return 1
  printf '{"rows":%s,"dropped":%s}' "${w}" "${d}" | jq -c '
    if ((.rows | type) == "array" and all(.rows[]; type == "object" and (.name | type) == "string" and (.state | type) == "string")
        and (.dropped | type) == "array") then . else error("shape") end
    | .dropped as $d | [.rows[] | select(.name as $n | any($d[]; . == $n) | not) | .state]' 2>/dev/null || return 1
}
