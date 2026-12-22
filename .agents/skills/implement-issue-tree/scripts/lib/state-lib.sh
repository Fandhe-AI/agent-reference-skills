#!/usr/bin/env bash
# state-lib.sh — state.sh の入力検証と状態ファイルの書き換え（source 専用）
#
# 判定と書き換えの部品を本体から切り出した（本体は先頭から実行され exit するので、テストが 1 回の bash 起動で表の全ケースを渡せるように）。
# 内容:
#   st_valid_file     状態ファイルのパスが _/issue-trees/<正の整数>.json の形か（ここ以外へは書かない）
#   st_uint           0 以上の整数か（先頭ゼロ不可・15 桁以内 = JS の安全な整数の範囲）
#   st_valid_groups   merge の入力 [{"numbers":[…],"patch":{…}}…] の形。st_valid_entries は init の入力 [{"number":N,"type":"implement"|"verify-close"}…] の形
#   st_rewrite        状態ファイルを jq で書き換える（スナップショットから計算 → 書き込み直前に変更なしを確認 → mv。変更を検知したらやり直し、3 回で諦める）
#   st_create         状態ファイルが無ければ空の状態 {"parent":N,"items":{}} を作る。あれば何もしない
#   st_log_path / st_log_merge / st_log_init  判断ログ <N>.log.jsonl への追記（書き換えが成功した後だけ。許可キー・固定語彙・整数の行だけを書き、失敗は呼び出し元へ影響させない）
#   ST_MERGE_JQ / ST_INIT_JQ / ST_HW_MAX_JQ / ST_HW_SET_JQ  書き換えの jq プログラム。ST_LOG_LINES_JQ / ST_LOG_RUN_START_JQ / ST_CONTRACT_DEF はログと契約の検証・整形（固定。外部入力は --slurpfile / --argjson で渡す）
# - 契約: 外部入力（patch の自由文を含む）は jq のプログラム文字列に埋め込まない。書き換えは同じディレクトリの一時ファイルへ出力してから mv する（部分書き込みを残さない）。
#   スナップショットも状態ファイルと同じディレクトリ（<file>.snap.XXXXXX）に作り、TMPDIR（tmpfs のことがある）を使わない。
#   .items がオブジェクトでないファイルは書き換えない。st_rewrite の戻り値: 0 成功 / 1 入力の形・jq の失敗 / 2 ファイルが無い / 3 一時ファイルを作れない / 4 変更の検知が 3 回続いた。exit しない
# - 限界: 『変更なしの確認』から mv までの間（数ミリ秒）の書き込みは検知しない。確認は別ランが同じ状態ファイルを書いた場合を検出するもの（アドバイザリで排他ロックではない。同一ランの書き込みはホストが直列化する）
# - 互換: macOS（bash 3.2）と Linux。paste・bc・mapfile・GNU 専用フラグを使わない
# 単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象。読み込み済み変数でのガードは置かない（環境から継承した変数で偽の関数が使われるのを防ぐ）。

# shellcheck disable=SC2034,SC2016  # ST_*_JQ は source 元（state.sh）が読む。jq の変数（$ts 等）はシェルで展開しない
# .items["<番号>"] へ patch を浅くマージする
ST_MERGE_JQ='reduce $groups[0][] as $g (.; reduce $g.numbers[] as $n (.; .items[($n|tostring)] = ((.items[($n|tostring)] // {}) + $g.patch))) | .updatedAt = $ts'
# 契約（init のオブジェクト形の contract）の検証。オブジェクトで、JSON 化して 8192 B 以下・文字列は制御文字なしで 200 文字以下・配列は 100 要素以下・ネストは 3 段まで
ST_CONTRACT_DEF='def cdepth: if type == "object" then 1 + ([.[] | cdepth] | max // 0) elif type == "array" then 1 + ([.[] | cdepth] | max // 0) else 0 end; def cok: type == "object" and ((tojson | utf8bytelength) <= 8192) and cdepth <= 3 and ([.. | strings | select(length > 200 or (explode | any(. < 32 or . == 127)))] | length) == 0 and ([.. | arrays | select(length > 100)] | length) == 0 and ([.. | objects | keys_unsorted[] | select(length > 200 or (explode | any(. < 32 or . == 127)))] | length) == 0;'
# 存在しない項目だけを pending で追加する（既存項目は上書きしない）。入力は配列、または {"entries":[…],"contract":{…}}（検証を通った contract だけを .contract に記録する。オブジェクト形で不正なら前のランの contract を消す）
ST_INIT_JQ="${ST_CONTRACT_DEF}"'($entries[0] | if type == "object" then .contract else null end) as $c | reduce ($entries[0] | if type == "object" then .entries else . end)[] as $e (.; if .items[($e.number|tostring)] == null then .items[($e.number|tostring)] = {"type":$e.type,"status":"pending","pr":0,"branch":"","worktree":"","fixCount":0,"note":""} else . end) | (if ($c | cok) then .contract = ($c + {recordedAt: $ts}) elif ($entries[0] | type) == "object" then del(.contract) else . end) | .updatedAt = $ts'
# 判断ログの語彙（event / status / reason）。src の DECISION_CODE_SRC と同じ値（テストが照合する）
ST_LOG_CODE_RE='^[A-Za-z][A-Za-z0-9+-]{0,63}$'
# merge の group の任意の log から、numbers の各番号について 1 行を作る。許可キーは event / issue / status / pr / reason だけ。外れた log は捨てる（issue は numbers から付ける）
ST_LOG_LINES_JQ='def code: type == "string" and test($re) and (explode | all(. != 10)); $groups[0][] | select((.log | type) == "object") | .numbers as $ns | .log as $l | select((($l | keys_unsorted) - ["event","issue","status","pr","reason"]) == []) | select(($l.event | code) and ($l.status | code)) | select(($l | has("reason") | not) or ($l.reason | code)) | select(($l | has("pr") | not) or (($l.pr | type) == "number" and $l.pr >= 0 and $l.pr == ($l.pr | floor) and $l.pr < 1000000000000000)) | $ns[] as $n | {ts: $ts, event: $l.event, issue: $n, status: $l.status} + (if $l | has("pr") then {pr: $l.pr} else {} end) + (if $l | has("reason") then {reason: $l.reason} else {} end)'
# init のオブジェクト形に検証を通った contract があるときだけ run-start の 1 行を作る
ST_LOG_RUN_START_JQ="${ST_CONTRACT_DEF}"'$entries[0] | select(type == "object") | .contract | select(cok) | {ts: $ts, event: "run-start", contract: .}'
# 高水位: 版が違えば無条件で置き換え、同じ版なら大きい方へ（縮めない）
ST_HW_MAX_JQ='if ((.perWorktreeByteReserveHighWaterVersion // 0) != $v) or ((.perWorktreeByteReserveHighWater // 0) < $hw) then .perWorktreeByteReserveHighWater = $hw | .perWorktreeByteReserveHighWaterVersion = $v else . end | .updatedAt = $ts'
# 高水位: 無条件で上書き（引き下げ・旧版の無効化）
ST_HW_SET_JQ='.perWorktreeByteReserveHighWater = $hw | .perWorktreeByteReserveHighWaterVersion = $v | .updatedAt = $ts'

st_valid_file() {
  local n
  case "$1" in
    _/issue-trees/*.json) ;;
    *) return 1 ;;
  esac
  n=${1#_/issue-trees/}
  n=${n%.json}
  case "${n}" in
    '' | *[!0-9]* | 0*) return 1 ;;
  esac
  return 0
}

st_uint() {
  case "$1" in
    '' | *[!0-9]*) return 1 ;;
    0) return 0 ;;
    0*) return 1 ;;
  esac
  [ "${#1}" -le 15 ]
}

# $1 = JSON 文字列。jq -s -e で『ちょうど 1 個の値』であることと形を確かめる（番号は 1 以上の整数。patch はオブジェクト。
# 複数の値が続く入力は、最後の値だけが検査され先頭の値が書かれる食い違いを避けるため拒否する）
st_valid_groups() {
  printf '%s' "$1" | jq -s -e 'length == 1 and (.[0] | type == "array" and length >= 1 and length <= 1000 and all(.[]; type == "object" and (.numbers | type == "array" and length >= 1 and all(.[]; type == "number" and . >= 1 and . == floor)) and (.patch | type == "object")))' >/dev/null 2>&1
}
# 配列形、またはオブジェクト形 {"entries":[…],"contract":任意}（contract の採否は ST_INIT_JQ が決める。不正でも init 本体は通す）
st_valid_entries() {
  printf '%s' "$1" | jq -s -e 'def ok: type == "array" and length >= 1 and all(.[]; type == "object" and (.number | type == "number" and . >= 1 and . == floor) and (.type == "implement" or .type == "verify-close")); length == 1 and (.[0] | if type == "object" then (.entries | ok) else ok end)' >/dev/null 2>&1
}

# 一時ファイルのパスは ST_SNAP / ST_TMP に持つ（呼び出し元の trap が、シグナルで中断されても消せるようにするため）
ST_SNAP=""
ST_TMP=""
ST_LOGTMP=""
st_drop() {
  [ -z "${ST_SNAP}" ] || rm -f -- "${ST_SNAP}"
  [ -z "${ST_TMP}" ] || rm -f -- "${ST_TMP}"
  [ -z "${ST_LOGTMP}" ] || rm -f -- "${ST_LOGTMP}"
  ST_SNAP=""
  ST_TMP=""
  ST_LOGTMP=""
}

# $1 = 状態ファイル（st_valid_file 済み）。無ければ同じディレクトリの一時ファイルへ書いてから ln で置く（ln は既存の
# ファイルを上書きしないため、確認と作成の間に別ランが作ったファイルを空の状態で潰さない）。戻り値: 0 ファイルがある / 1 作れない。
# 読込側（ホストの state:load）が作り損ねても、ラン開始直後の init で作られるようにするための保険。
st_create() {
  local f=$1 n
  [ -f "${f}" ] && return 0
  n=${f#_/issue-trees/}
  n=${n%.json}
  mkdir -p -- "${f%/*}" || return 1
  ST_TMP=$(mktemp "${f}.XXXXXX") || { ST_TMP=""; return 1; }
  printf '{"parent":%s,"items":{}}\n' "${n}" >"${ST_TMP}" || { st_drop; return 1; }
  ln -- "${ST_TMP}" "${f}" 2>/dev/null
  st_drop
  [ -f "${f}" ]
}

# $1 = 状態ファイル、$2 = jq プログラム、以降 = jq の追加オプション（--slurpfile / --argjson / --arg ts）
st_rewrite() {
  local f=$1 prog=$2 try=0
  shift 2
  while [ "${try}" -lt 3 ]; do
    try=$((try + 1))
    [ -f "${f}" ] || return 2
    ST_SNAP=$(mktemp "${f}.snap.XXXXXX") || { ST_SNAP=""; return 3; }
    cp -- "${f}" "${ST_SNAP}" || { st_drop; return 3; }
    ST_TMP=$(mktemp "${f}.XXXXXX") || { ST_TMP=""; st_drop; return 3; }
    if ! jq -e '.items | type == "object"' "${ST_SNAP}" >/dev/null 2>&1 \
      || ! jq "$@" "${prog}" "${ST_SNAP}" >"${ST_TMP}" 2>/dev/null \
      || ! jq -e '.items | type == "object"' "${ST_TMP}" >/dev/null 2>&1; then
      st_drop
      return 1
    fi
    if cmp -s -- "${ST_SNAP}" "${f}"; then
      rm -f -- "${ST_SNAP}"
      ST_SNAP=""
      if mv -f -- "${ST_TMP}" "${f}"; then
        ST_TMP=""
        return 0
      fi
      st_drop
      return 1
    fi
    st_drop
  done
  return 4
}

# 判断ログのパス（_/issue-trees/N.json → _/issue-trees/N.log.jsonl。入力から受け取らず --file から導く）
st_log_path() {
  printf '%s.log.jsonl' "${1%.json}"
}

# $1 = 状態ファイル、$2 = 入力の一時ファイル、$3 = ts、$4 = jq プログラム、$5 = 変数名（groups / entries）。
# 行を同じディレクトリの一時ファイルへ作ってから追記する。ログのパスが symlink・存在する通常ファイル以外・追記できないときは、警告だけ出して 0 を返す（状態の書き込みの結果に影響させない）
st_log_append() {
  local f=$1 in=$2 ts=$3 prog=$4 var=$5 log
  log=$(st_log_path "${f}")
  if [ -L "${log}" ] || { [ -e "${log}" ] && [ ! -f "${log}" ]; }; then
    echo "state: 判断ログのパスが symlink か通常ファイルでないため追記しない" >&2
    return 0
  fi
  ST_LOGTMP=$(mktemp "${log}.XXXXXX") || { ST_LOGTMP=""; return 0; }
  if jq -nc --slurpfile "${var}" "${in}" --arg ts "${ts}" --arg re "${ST_LOG_CODE_RE}" "${prog}" >"${ST_LOGTMP}" 2>/dev/null && [ -s "${ST_LOGTMP}" ]; then
    cat -- "${ST_LOGTMP}" >>"${log}" 2>/dev/null || echo "state: 判断ログへ追記できない" >&2
  fi
  rm -f -- "${ST_LOGTMP}"
  ST_LOGTMP=""
  return 0
}
st_log_merge() {
  st_log_append "$1" "$2" "$3" "${ST_LOG_LINES_JQ}" groups
}
st_log_init() {
  st_log_append "$1" "$2" "$3" "${ST_LOG_RUN_START_JQ}" entries
}
