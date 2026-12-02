#!/usr/bin/env bash
# base-merge-lib.sh — base-merge.sh と pr-push.sh の入力検証と remote URL の照合（source 専用）
#
# 内容: is_uint・valid_repo・lower・url_allowed・check_remote_urls・routing_check_remotes と ALLOWED_REMOTE_HOST
# - 契約: exit せず、結果は return 値。set -e / set -u / trap / exit は置かない。URL 取得以外でネットワークを呼ばない
# - テスト: tests/base-merge-unit.test.mjs の表と tests/base-merge.test.mjs の代表ケースを同時に直す
# - 互換: macOS（bash 3.2）と Linux。paste・bc・mapfile・GNU 専用フラグを使わない
# 単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象（ここを変えると全スクリプトのハッシュが変わる）。
# 読み込み済み変数でのガードは置かない（環境から継承した変数で定義が飛ばされ、export -f した偽の関数が使われるのを防ぐ）。

# shellcheck disable=SC2034  # RM_FAILED（routing_check_remotes が設定する）は source 元のスクリプトが読む

# 許可するリモートのホスト（GitHub.com 固定）。owner/repo だけの比較は、同名の別ホストへの push を許してしまう。
ALLOWED_REMOTE_HOST='github.com'

# 正の整数（先頭ゼロは拒否: 012 を 12 と読み替えない。gh の応答との文字列比較が偶然止めるのに頼らない）
is_uint() {
  case "$1" in
    '' | *[!0-9]* | 0*) return 1 ;;
  esac
  [ "${#1}" -le 9 ]
}
# OWNER/REPO の形式（ホストの REPO_SLUG_RE と同じ厳格さ）。owner は英数字とハイフン・先頭末尾ハイフン不可・1〜39 文字、
# repo は先頭がハイフン以外の英数字 . _ で . と .. だけは不可・1〜100 文字
valid_repo() {
  local owner name
  case "$1" in
    */*/* | */ | /* | '') return 1 ;;
  esac
  case "$1" in */*) ;; *) return 1 ;; esac
  owner=${1%%/*}
  name=${1#*/}
  case "${owner}" in
    '' | -* | *- | *[!A-Za-z0-9-]*) return 1 ;;
  esac
  [ "${#owner}" -le 39 ] || return 1
  case "${name}" in
    '' | . | .. | [!A-Za-z0-9._]* | *[!A-Za-z0-9._-]*) return 1 ;;
  esac
  [ "${#name}" -le 100 ]
}
lower() {
  printf '%s' "$1" | tr '[:upper:]' '[:lower:]'
}

# remote の URL を照合する。fetch URL・push 先 URL の全行が許可ホストの期待 owner/repo に一致しなければならない
# （先頭 1 件だけだと pushurl・pushInsteadOf・複数 url で push だけが別リポジトリへ届く。隔離 worktree は本体の .git/config を共有する）。
# - 許す形: https://[userinfo@]github.com[:443]/<owner>/<repo>[.git]・ssh://git@github.com[:22]/…・git@github.com:<owner>/<repo>[.git]
# - host は authority の最後の @ より後ろ（https://github.com@evil.example/… の host は evil.example）。@ が 2 つ以上は拒否
# - `.git` は小文字だけ除去する（`.GIT` は別名になり得る）。owner/repo の比較は大文字小文字を区別しない
# - URL はトークンを含み得るので出力しない。$1 = URL、$2 = 期待 owner/repo（小文字化済み）。0 = 許可、1 = 不許可
url_allowed() {
  local u=$1 want_slug=$2 scheme rest hostport host port path
  case "${u}" in
    '' | *[!A-Za-z0-9._~:/@%+-]*) return 1 ;;
  esac
  u=${u%/}
  u=${u%.git}
  case "${u}" in
    ssh://git@*)
      rest=${u#ssh://git@}
      case "${rest}" in */*) ;; *) return 1 ;; esac
      hostport=${rest%%/*}
      path=${rest#*/}
      case "${hostport}" in *@*) return 1 ;; esac
      scheme=ssh
      ;;
    git@*:*)
      rest=${u#git@}
      hostport=${rest%%:*}
      path=${rest#*:}
      scheme=scp
      ;;
    https://*)
      rest=${u#https://}
      case "${rest}" in */*) ;; *) return 1 ;; esac
      hostport=${rest%%/*}
      case "${hostport}" in *@*@*) return 1 ;; esac
      hostport=${hostport##*@}
      path=${rest#*/}
      scheme=https
      ;;
    *) return 1 ;;
  esac
  case "${hostport}" in
    *:*) host=${hostport%%:*}; port=${hostport#*:} ;;
    *) host=${hostport}; port="" ;;
  esac
  # 標準ポートだけ許す（https の 443、ssh:// の 22）。scp 形式にポートは無い
  case "${scheme}:${port}" in
    ssh: | ssh:22 | https: | https:443 | scp:) ;;
    *) return 1 ;;
  esac
  host=$(lower "${host}")
  path=$(lower "${path}")
  [ "${host}" = "${ALLOWED_REMOTE_HOST}" ] && [ -n "${path}" ] && [ "${path}" = "${want_slug}" ]
}

# 1 種別（fetch / push）の URL 全行を url_allowed で照合する（base-merge.sh と pr-push.sh の routing ガードが共有）。URL は出力しない。
# $1 = ラベル、$2 = 期待 owner/repo（小文字化済み）、残り = git remote get-url への追加オプション。0 = 全行許可 / 1 = 外れた行あり / 2 = 取得できない
check_remote_urls() {
  local label=$1 want_slug=$2 out line n=0
  shift 2
  out=$(git remote get-url "$@" origin 2>/dev/null) || return 2
  [ -n "${out}" ] || return 2
  while IFS= read -r line; do
    n=$((n + 1))
    url_allowed "${line}" "${want_slug}" || { echo "routing: ${label} URL の ${n} 行目が許可ホスト・期待リポジトリと一致しない" >&2; return 1; }
  done <<EOF
${out}
EOF
  return 0
}

# fetch URL（--all）と push 先 URL（--push --all）の両方を照合する。$1 = 期待 owner/repo。戻り値は check_remote_urls と同じ。外れた種別を RM_FAILED に入れる
RM_FAILED=""
routing_check_remotes() {
  local want_slug=$1 spec rc
  RM_FAILED=""
  for spec in "fetch:--all" "push:--push --all"; do
    rc=0
    # shellcheck disable=SC2086  # ${spec#*:} は意図した単語分割（--push --all）
    check_remote_urls "${spec%%:*}" "${want_slug}" ${spec#*:} || rc=$?
    if [ "${rc}" -ne 0 ]; then
      RM_FAILED=${spec%%:*}
      return "${rc}"
    fi
  done
  return 0
}
