#!/usr/bin/env bash
# wait-pr-merge.sh — PR 1 件がマージされるか閉じられるまで待つ（ランの後に、呼び出し側のセッションがバックグラウンドで実行する）
# 使い方: wait-pr-merge.sh --repo OWNER/REPO --pr N --base BRANCH [--max-sec S]（S は 60〜82800。既定 43200）
# - 出力: stdout は最後の 1 行だけ `result=<merged|closed|timeout|error|wrong-base> pr=<N>`（merged には ` sha=<40 桁>`）
# - 終了コード: 0 merged / 2 使い方の誤り・依存コマンドの不足（結果行なし）/ 3 closed / 4 timeout / 5 取得失敗が 10 回続いた / 6 base の不一致
# - イベントは起床の合図だけで、判定は読み直した PR で行う。PR の題名・本文・ブランチ名は出さない
# - 副作用: gh event listen の購読 1 件（lib/observe-event-lib.sh）。リポジトリと PR には書かない
# - 環境変数（テスト用。範囲外は既定値）: WAIT_PR_MERGE_RELOAD_SEC / _POLL_SEC / _WAKE_SEC / _GH_TIMEOUT_SEC
# - 互換: macOS（bash 3.2）と Linux。テスト: tests/wait-pr-merge.test.mjs

set -u
LC_ALL=C
export LC_ALL

script_dir=$(cd "$(dirname "$0")" && pwd -P) || exit 2
# shellcheck source=lib/base-merge-lib.sh
. "${script_dir}/lib/base-merge-lib.sh" || exit 2
# shellcheck source=lib/observe-event-lib.sh
. "${script_dir}/lib/observe-event-lib.sh" || exit 2

FAIL_MAX=10

usage() {
  echo "使い方: wait-pr-merge.sh --repo OWNER/REPO --pr N --base BRANCH [--max-sec S（60〜82800）]" >&2
  echo "wait-pr-merge: $1" >&2
  exit 2
}
# $1 = 値、$2 = 既定、$3 = 最大。1〜最大の整数でなければ既定
env_sec() {
  if is_uint "$1" && [ "$1" -le "$3" ]; then printf '%s' "$1"; else printf '%s' "$2"; fi
}

repo="" pr="" base="" max_sec=43200
while [ $# -gt 0 ]; do
  case "$1" in
    --repo | --pr | --base | --max-sec) [ $# -ge 2 ] || usage "$1 の値が無い" ;;
    *) usage "未知の引数" ;;
  esac
  case "$1" in
    --repo) repo=$2 ;;
    --pr) pr=$2 ;;
    --base) base=$2 ;;
    --max-sec) max_sec=$2 ;;
  esac
  shift 2
done
valid_repo "${repo}" || usage "--repo の形式が不正"
is_uint "${pr}" || usage "--pr は正の整数"
case "${base}" in
  '' | *..* | [!A-Za-z0-9]* | *[!A-Za-z0-9._/-]*) usage "--base の形式が不正" ;;
esac
is_uint "${max_sec}" && [ "${max_sec}" -ge 60 ] && [ "${max_sec}" -le 82800 ] || usage "--max-sec は 60〜82800 の整数"
command -v gh >/dev/null 2>&1 || usage "gh が無い"

reload_sec=$(env_sec "${WAIT_PR_MERGE_RELOAD_SEC:-}" 600 600)
poll_sec=$(env_sec "${WAIT_PR_MERGE_POLL_SEC:-}" 60 60)
wake_sec=$(env_sec "${WAIT_PR_MERGE_WAKE_SEC:-}" 25 25)
gh_timeout=$(env_sec "${WAIT_PR_MERGE_GH_TIMEOUT_SEC:-}" 25 60)

GH_PID=""
WATCH_PID=""
GH_TMP=""
kill_group() {
  [ -z "$1" ] || kill -KILL -- "-$1" 2>/dev/null || kill -KILL "$1" 2>/dev/null
  return 0
}
cleanup() {
  event_stop
  kill_group "${GH_PID}"
  kill_group "${WATCH_PID}"
  [ -z "${GH_TMP}" ] || rm -f "${GH_TMP}"
  GH_PID=""
  WATCH_PID=""
  GH_TMP=""
}
trap cleanup EXIT
trap 'cleanup; exit 143' TERM INT HUP

# gh を時間の上限つきで走らせ、標準出力を OUT に入れる。時間切れ・非 0 終了は return 1
OUT=""
run_timed() {
  local rc=0
  OUT=""
  GH_TMP=$(mktemp "${TMPDIR:-/tmp}/wait-pr-merge.XXXXXX") || { GH_TMP=""; return 1; }
  {
    set -m
    "$@" </dev/null >"${GH_TMP}" 2>/dev/null &
    GH_PID=$!
    (sleep "${gh_timeout}"; kill -KILL -- "-${GH_PID}" || kill -KILL "${GH_PID}") >/dev/null 2>&1 &
    WATCH_PID=$!
    set +m
  } 2>/dev/null
  { wait "${GH_PID}" || rc=$?; } 2>/dev/null
  GH_PID=""
  kill_group "${WATCH_PID}"
  { wait "${WATCH_PID}"; } 2>/dev/null
  WATCH_PID=""
  [ "${rc}" -ne 0 ] || OUT=$(cat "${GH_TMP}")
  rm -f "${GH_TMP}"
  GH_TMP=""
  [ "${rc}" -eq 0 ]
}

# PR を読み STATE / SHA / REF に入れる。取得失敗・想定外の形・マージコミットの無い MERGED は return 1
STATE="" SHA="" REF=""
read_pr() {
  local rest
  # shellcheck disable=SC2016  # jq の式
  run_timed gh pr view "${pr}" -R "${repo}" --json state,mergeCommit,baseRefName \
    --jq '"\(.state) \(.mergeCommit.oid // "-") \(.baseRefName // "")"' || return 1
  STATE=${OUT%% *}
  rest=${OUT#* }
  SHA=${rest%% *}
  REF=${rest#* }
  [ -n "${REF}" ] && [ "${OUT}" = "${STATE} ${SHA} ${REF}" ] || return 1
  case "${STATE}" in
    OPEN | CLOSED) return 0 ;;
    MERGED) ;;
    *) return 1 ;;
  esac
  [ "${REF}" = "${base}" ] || return 0
  case "${SHA}" in *[!0-9a-f]*) return 1 ;; esac
  [ "${#SHA}" -eq 40 ]
}

finish() {
  printf 'result=%s pr=%s%s\n' "$1" "${pr}" "${3:-}"
  exit "$2"
}

DEADLINE=$(($(date +%s) + max_sec))
# $1 秒を期限までの残りに切り詰める
cap() {
  local left=$((DEADLINE - $(date +%s)))
  [ "${left}" -ge 0 ] || left=0
  if [ "$1" -le "${left}" ]; then printf '%s' "$1"; else printf '%s' "${left}"; fi
}
# 1 秒ずつ眠る（長い sleep は信号の後始末をその間遅らせる）
pause() {
  local end=$(($(date +%s) + $1))
  while [ "$(date +%s)" -lt "${end}" ]; do sleep 1; done
}
# 次に読み直すまで待つ。取得失敗の後はイベントで起こさない（連続イベントで失敗の上限を使い切らない）
woke=0
fails=0
wait_next() {
  local sec=${poll_sec} rc=0
  if [ "${fails}" -eq 0 ] && [ "${woke}" -eq 1 ]; then
    sec=${wake_sec}
  elif [ "${fails}" -eq 0 ] && [ "${EVENT_STATE}" = event ]; then
    sec=${reload_sec}
  fi
  woke=0
  if [ "${fails}" -eq 0 ] && [ "${EVENT_STATE}" = event ]; then
    event_wait "$(cap "${sec}")" || rc=$?
    case "${rc}" in
      0) woke=1; return 0 ;;
      1) return 0 ;;
    esac
    sec=${poll_sec}
  fi
  pause "$(cap "${sec}")"
}

# 最初の読み取りは接続の後（接続より前の変化を落とさない）。接続できなければ poll なので戻り値は見ない
event_start "${repo}" "${pr}" "${max_sec}" 10 state
while :; do
  if read_pr; then
    fails=0
    [ "${REF}" = "${base}" ] || finish wrong-base 6
    case "${STATE}" in
      MERGED) finish merged 0 " sha=${SHA}" ;;
      CLOSED) finish closed 3 ;;
    esac
  else
    fails=$((fails + 1))
    echo "wait-pr-merge: PR の状態を確定できなかった（連続 ${fails}/${FAIL_MAX} 回）" >&2
    [ "${fails}" -lt "${FAIL_MAX}" ] || finish error 5
  fi
  [ "$(date +%s)" -lt "${DEADLINE}" ] || finish timeout 4
  wait_next
done
