#!/usr/bin/env bash
# observe-event-lib.sh — PR の check suite の完了か状態変化のイベントを gh event listen で待つ（source 専用。base-merge-lib.sh の後に読む）
# - 関数: event_pr_url / event_start / event_wait / event_stop。状態は EVENT_STATE（event = 接続済み / poll）
# - 契約: exit せず return 値。set -e / set -u / trap は置かない。listen は 1 起動 1 回で、poll から event へ戻さない
# - 呼び出し側は EXIT と TERM / INT / HUP の trap から event_stop を呼ぶ（SIGKILL では後始末できず、listen は --timeout で終わる）
# - イベントと gh の標準エラーは解釈も表示もしない（行数と接続表示の 1 行だけを見る）
# - listen は GitHub 側に購読を作る（24 時間で失効）。削除しない
# - 互換: macOS（bash 3.2）と Linux。テスト: tests/observe-event-lib.test.mjs

# shellcheck disable=SC2034  # EVENT_STATE は source 元のスクリプトが読む

# 環境から継承した値で無関係のプロセスグループを kill しないよう、必ず初期化する
EVENT_STATE=poll
EVENT_USED=0
EVENT_PID=""
EVENT_OUT=""
EVENT_ERR=""
EVENT_SEEN=0
EVENT_STARTING=0
EVENT_PREV_BG=""

# 直近のバックグラウンドの PID。bash 3.2 の set -u は未起動の $! で落ちるので、サブシェルで外して読む
event_last_bg() { (set +u; printf '%s' "$!"); }

# 9 桁までの 10 進整数（先頭 0 は 8 進数になるので通さない）。算術式へ入れる値はすべてこれを通す
event_is_int() {
  case "$1" in
    '' | 0?* | *[!0-9]*) return 1 ;;
  esac
  [ "${#1}" -le 9 ]
}

# $1 = OWNER/REPO, $2 = PR 番号。URL を出す。形式不正と github.com 以外の GH_HOST は return 1
# （GHES のリポジトリ名を github.com へ送らない）
event_pr_url() {
  [ "${GH_HOST:-${ALLOWED_REMOTE_HOST}}" = "${ALLOWED_REMOTE_HOST}" ] || return 1
  valid_repo "$1" || return 1
  event_is_int "$2" && [ "$2" != 0 ] || return 1
  printf 'https://%s/%s/pull/%s' "${ALLOWED_REMOTE_HOST}" "$1" "$2"
}

# listen をグループごと止めて一時ファイルを消し、poll にする。何度呼んでもよい
event_stop() {
  local pid=${EVENT_PID}
  # & と PID の代入の間に信号が来た場合は $! から拾う
  if [ -z "${pid}" ] && [ "${EVENT_STARTING}" -eq 1 ] && [ "$(event_last_bg)" != "${EVENT_PREV_BG}" ]; then pid=$!; fi
  if [ -n "${pid}" ]; then
    # macOS の bash は稀にグループを作れないので、その場合は PID 単独へ倒す
    { kill -KILL -- "-${pid}" || kill -KILL "${pid}"; wait "${pid}"; } 2>/dev/null
  fi
  [ -z "${EVENT_OUT}" ] || rm -f "${EVENT_OUT}"
  [ -z "${EVENT_ERR}" ] || rm -f "${EVENT_ERR}"
  EVENT_PID=""
  EVENT_OUT=""
  EVENT_ERR=""
  EVENT_STARTING=0
  EVENT_STATE=poll
  return 0
}

# $1 = OWNER/REPO, $2 = PR 番号, $3 = listen の残り秒, $4 = 接続待ちの秒（既定 10）, $5 = checks（既定）/ state
# 戻り値: 0 = event / 1 = poll（理由は区別しない）
event_start() {
  local url left=${3:-} limit=${4:-10} end type
  [ "${EVENT_USED}" -eq 0 ] || return 1
  EVENT_USED=1
  case "${5-checks}" in
    checks) type=com.github.pull_request.check_suite.status.changed.v1 ;;
    state) type=com.github.pull_request.state.changed.v1 ;;
    *) return 1 ;;
  esac
  url=$(event_pr_url "$1" "$2") || return 1
  event_is_int "${left}" && [ "${left}" != 0 ] && event_is_int "${limit}" || return 1
  EVENT_OUT=$(mktemp "${TMPDIR:-/tmp}/observe-event.XXXXXX") || { event_stop; return 1; }
  EVENT_ERR=$(mktemp "${TMPDIR:-/tmp}/observe-event.XXXXXX") || { event_stop; return 1; }
  EVENT_PREV_BG=$(event_last_bg)
  EVENT_STARTING=1
  # 自分のプロセスグループで走らせる（set -m）。起動ブロックの標準エラーは setpgid の警告を捨てる
  {
    set -m
    gh event listen --resource "${url}" --event "${type}" --follow --timeout "${left}s" </dev/null >"${EVENT_OUT}" 2>"${EVENT_ERR}" &
    EVENT_PID=$!
    set +m
  } 2>/dev/null
  EVENT_STARTING=0
  end=$(($(date +%s) + limit))
  while kill -0 "${EVENT_PID}" 2>/dev/null; do
    if grep -qx 'Listening for events\.' "${EVENT_ERR}"; then
      EVENT_STATE=event
      return 0
    fi
    [ "$(date +%s)" -lt "${end}" ] || break
    sleep 1
  done
  event_stop
  return 1
}

# $1 = 待つ秒。戻り値: 0 = 新しいイベントの行あり / 1 = 秒数が過ぎた / 2 = poll（待たずに返る）
# 0 の直後に listen が終わっていた場合は EVENT_STATE が poll になる。秒が不正なら listen を止めて 2
event_wait() {
  local end n alive
  [ "${EVENT_STATE}" = event ] || return 2
  event_is_int "${1:-}" || { event_stop; return 2; }
  end=$(($(date +%s) + $1))
  while :; do
    # 生存を先に見る（後だと終了直前の行を落とす）
    alive=1
    kill -0 "${EVENT_PID}" 2>/dev/null || alive=0
    n=$(wc -l <"${EVENT_OUT}") || n=${EVENT_SEEN}
    n=$((n + 0))
    [ "${alive}" -eq 1 ] || event_stop
    if [ "${n}" -gt "${EVENT_SEEN}" ]; then
      EVENT_SEEN=${n}
      return 0
    fi
    [ "${alive}" -eq 1 ] || return 2
    [ "$(date +%s)" -lt "${end}" ] || return 1
    sleep 1
  done
}
