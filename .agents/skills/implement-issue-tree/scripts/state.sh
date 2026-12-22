#!/usr/bin/env bash
# state.sh — 状態ファイル（_/issue-trees/<親>.json）の書き込みを決定的に行う
# 使い方（通常は run-verified.sh 経由。ホストがコマンドを組み立て、state 書込みエージェントが 1 回実行する）:
#   bash state.sh --file _/issue-trees/N.json merge            （標準入力: [{"numbers":[…],"patch":{…},"log":{…}?}…]）
#   bash state.sh --file _/issue-trees/N.json init             （標準入力: [{"number":N,"type":"implement|verify-close"}…]、または {"entries":[…],"contract":{…}}）
#   bash state.sh --file _/issue-trees/N.json hw-max --bytes B --version V
#   bash state.sh --file _/issue-trees/N.json hw-set --bytes B --version V
#   bash state.sh --nonce NONCE --file _/issue-trees/N.json verify [--page P]   （読み取り専用。標準入力なし）
# 役割: 状態ファイルを jq で書き換える手順（mktemp → jq → mv）を固定のコマンド列にする。patch の自由文はプログラム文字列に入れず --slurpfile で渡し、入力の形を検証し、書き換え前にファイルが変わっていないか確かめる（lib/state-lib.sh の st_rewrite）。worktree・branch の削除と読み込みはしない。
#   init だけは、ファイルが無ければ空の状態を作ってから書く（st_create。読込側が作り損ねてもラン中の書き込みが no-file にならない）。merge / hw-max / hw-set はファイルを作らない。
#   verify は唯一の読み取りモードで、書き込みのモードと経路を共有しない（引数の検証のあと、trap・日時・一時ファイル・書き換えの準備より前に lib/state-verify-lib.sh の sv_run へ分岐して終わる）
# 出力: 標準出力の最後の 1 行が `STATE_RESULT {"ok":true}` または `STATE_RESULT {"ok":false,"reason":"…"}`（reason は固定語彙: invalid-input / no-file / rewrite-failed / changed-concurrently / no-temp。patch の内容は出さない）。書き込みの失敗を含め結果を出せたら exit 0。
#   verify だけは STATE_RESULT を出さず封筒 {nonce, payload, sha256} を 1 行で出す（lib/state-verify-lib.sh。outcome = ok / nofile / error。壊れた・読めないファイルは nofile にせず error）
# 終了コード: 0 結果の行（verify は封筒）を出力した / 2 使い方の誤り（結果の行なし）/ 3 jq が無い・verify の封筒を作れない
# 判断ログ: merge の log（許可キー・固定語彙・整数だけ）と init の contract は、書き換え成功後に _/issue-trees/N.log.jsonl へ 1 行 1 件で追記する（書き込み専用。ホストは読まない。不正な log・contract と追記の失敗は捨て、STATE_RESULT に影響させない）
# 自衛: 書き込み先は _/issue-trees/<正の整数>.json と、その隣の .log.jsonl（symlink・非通常ファイルへは追記しない）。一時ファイルはその隣（<file>.XXXXXX・<file>.snap.XXXXXX・<file>.in.XXXXXX）に作り、TMPDIR を使わない。rm は自分が作った一時ファイルだけ。互換: macOS（bash 3.2）と Linux

set -u
unset POSIXLY_CORRECT
LC_ALL=C
export LC_ALL

command -v jq >/dev/null 2>&1 || { echo "state: jq が無い" >&2; exit 3; }
script_dir=$(cd "$(dirname "$0")" && pwd -P) || exit 3
# shellcheck source=lib/state-lib.sh
. "${script_dir}/lib/state-lib.sh" || exit 3

usage() {
  echo "使い方: state.sh --file _/issue-trees/N.json (merge|init|hw-max --bytes B --version V|hw-set --bytes B --version V|verify --nonce NONCE [--page P])" >&2
  [ $# -eq 0 ] || echo "state: $1" >&2
  exit 2
}
result() {
  if [ "$1" = ok ]; then
    printf 'STATE_RESULT {"ok":true}\n'
  else
    printf 'STATE_RESULT {"ok":false,"reason":"%s"}\n' "$1"
  fi
  exit 0
}

file=""
mode=""
bytes=""
version=""
nonce=""
page=""
while [ $# -gt 0 ]; do
  case "$1" in
    --file | --bytes | --version | --nonce | --page)
      [ $# -ge 2 ] || usage "$1 に値が無い"
      case "$1" in
        --file) file=$2 ;;
        --bytes) bytes=$2 ;;
        --version) version=$2 ;;
        --nonce) nonce=$2 ;;
        --page) page=$2 ;;
      esac
      shift 2
      ;;
    merge | init | hw-max | hw-set | verify)
      [ -z "${mode}" ] || usage "モードは 1 つだけ"
      mode=$1
      shift
      ;;
    *) usage "未知の引数: $1" ;;
  esac
done
[ -n "${mode}" ] || usage "モードが無い"
st_valid_file "${file}" || usage "--file は _/issue-trees/N.json の形で指定する"

# 読み取りモード。書き込みの準備（trap・日時・一時ファイル）より前に分岐して終わる
if [ "${mode}" = verify ]; then
  [ -z "${bytes}${version}" ] || usage "verify では --bytes / --version を指定できない"
  [ -n "${nonce}" ] || usage "verify には --nonce が要る"
  [ -n "${page}" ] || page=0
  st_uint "${page}" || usage "--page は 0 以上の整数で指定する"
  # shellcheck source=lib/signed-output.sh
  . "${script_dir}/lib/signed-output.sh" || exit 3
  # shellcheck source=lib/state-verify-lib.sh
  . "${script_dir}/lib/state-verify-lib.sh" || exit 3
  so_valid_nonce "${nonce}" || usage "--nonce の形式が不正（小文字英数字 1〜64 文字）"
  sv_run "${file}" "${nonce}" "${page}" || { echo "state: verify の封筒を作れない（sha256sum / shasum が無い）" >&2; exit 3; }
  exit 0
fi
[ -z "${nonce}${page}" ] || usage "--nonce / --page は verify だけで指定する"

pf=""
# shellcheck disable=SC2329  # trap 経由で呼ばれる
cleanup() {
  [ -z "${pf}" ] || rm -f -- "${pf}"
  pf=""
  st_drop
}
trap cleanup EXIT
trap 'cleanup; exit 143' TERM INT HUP

ts=$(date -u +%FT%TZ)
rc=0
case "${mode}" in
  merge | init)
    body=$(cat) || usage "標準入力を読めない"
    if [ "${mode}" = merge ]; then
      st_valid_groups "${body}" || result invalid-input
      prog=${ST_MERGE_JQ}
      var=groups
    else
      st_valid_entries "${body}" || result invalid-input
      st_create "${file}" || result no-file
      prog=${ST_INIT_JQ}
      var=entries
    fi
    # 入力の一時ファイルは状態ファイルと同じディレクトリに作る（TMPDIR は tmpfs で埋まることがあり、そこでの失敗で状態を記録できなくなるため）。
    # merge はファイルを作らないので、無ければ一時ファイルを作る前に no-file で返す（ディレクトリが無いと mktemp の失敗が no-temp に化ける）
    [ -f "${file}" ] || result no-file
    pf=$(mktemp "${file}.in.XXXXXX") || result no-temp
    printf '%s\n' "${body}" >"${pf}" || result no-temp
    st_rewrite "${file}" "${prog}" --slurpfile "${var}" "${pf}" --arg ts "${ts}" || rc=$?
    # 判断ログは状態の書き換えが成功した後だけ。追記の成否は結果に影響させない
    if [ "${rc}" -eq 0 ]; then
      if [ "${mode}" = merge ]; then st_log_merge "${file}" "${pf}" "${ts}"; else st_log_init "${file}" "${pf}" "${ts}"; fi
    fi
    ;;
  hw-max | hw-set)
    st_uint "${bytes}" || usage "--bytes は 0 以上の整数で指定する"
    if [ "${mode}" = hw-max ] && [ "${bytes}" = 0 ]; then usage "hw-max の --bytes は正の整数で指定する"; fi
    st_uint "${version}" || usage "--version は 0 以上の整数で指定する"
    if [ "${mode}" = hw-max ]; then prog=${ST_HW_MAX_JQ}; else prog=${ST_HW_SET_JQ}; fi
    st_rewrite "${file}" "${prog}" --argjson hw "${bytes}" --argjson v "${version}" --arg ts "${ts}" || rc=$?
    ;;
esac
case "${rc}" in
  0) result ok ;;
  2) result no-file ;;
  3) result no-temp ;;
  4) result changed-concurrently ;;
  *) result rewrite-failed ;;
esac
