#!/usr/bin/env bash
# measure-rate-limit.sh — GitHub API の残量（REST core・GraphQL）を読む読み取り専用スクリプト
#
# 使い方（通常は run-verified.sh 経由。ホストがコマンドを組み立てる）:
#   bash measure-rate-limit.sh --nonce <nonce>
#
# 役割: 並行ランが同じトークンの API 上限を分け合うため、ホスト（implement-issue-tree.src.js の
#       rateGate / measureApiRate）が新規着手・monitoring 再開の前と開始・終了時に残量を読む。
#       `gh api rate_limit` の GET 1 回だけを行う（このエンドポイントは core 枠を消費しない）。
# 出力: 標準出力に 1 行の封筒（lib/signed-output.sh）。payload は平坦で、キーは昇順:
#       {"coreLimit":N,"coreRemaining":N,"coreReset":N,"coreResetAt":"<ISO>","coreUsed":N,"coreWait":N,
#        "err":N,"graphqlLimit":N,...,"graphqlWait":N,"inputSha256":"<64 桁 16 進>"}
#       - *Reset    窓がリセットされる時刻（epoch 秒）。*ResetAt は同じ時刻の ISO 8601（UTC・Z 付き）
#       - *Wait     リセットまでの待ち秒（現在時刻との差。0 未満は 0）
#       - *Used     窓内で使われた回数（rate_limit の used。トークンを共有する全呼び出しの合計）
#       - inputSha256 固定文字列 "measure-rate-limit" の SHA-256（ホストが再計算して照合する）
#       - err       0 = 測定成功、1 = 測定失敗（gh の失敗・欠損・形の崩れ）。失敗時は数値を 0、ResetAt を
#                   空文字にする。ホストは err が 0 のときだけ値を採用する（残量 0 の実測と区別できる）
# 検証: 数値は数字だけ・15 桁以内のときだけ採用する（10 進として扱う）。ResetAt は
#       YYYY-MM-DDTHH:MM:SSZ の形だけ採用する。
# 信頼: 封筒は転記ミスの検出であり、マージ・push・削除の可否には使わない（新規着手の保留と使用量の
#       推定にだけ使う。references/script-trust-model.md）。
# 終了コード:
#   0  封筒を出力した（測定の成否は payload.err で判断する）
#   2  使い方の誤り（--nonce が無い・形式不正・未知の引数）。封筒は出力しない
#   3  封筒を作れなかった（sha256sum / shasum が無い等）。封筒は出力しない
# 互換: macOS（BSD userland・bash 3.2）と Linux（GNU）。
# 副作用: なし（読み取り専用の API 1 回。一時ファイルも作らない）。

set -u
LC_ALL=C
export LC_ALL

script_dir=$(cd "$(dirname "$0")" && pwd -P) || exit 2
# shellcheck source=lib/signed-output.sh
. "${script_dir}/lib/signed-output.sh" || exit 3

usage() {
  echo "使い方: measure-rate-limit.sh --nonce NONCE" >&2
  exit 2
}

nonce=""
while [ $# -gt 0 ]; do
  case "$1" in
    --nonce)
      [ $# -ge 2 ] || usage
      nonce=$2
      shift 2
      ;;
    *) usage ;;
  esac
done
so_valid_nonce "${nonce}" || usage

input_sha=$(printf '%s' 'measure-rate-limit' | so_sha256) || {
  echo "measure-rate-limit: 入力のハッシュを計算できなかった（sha256sum / shasum が無い等）" >&2
  exit 3
}

# 単一引用符・バックスラッシュを含まない jq。core・graphql の順に 6 値ずつを 1 行の TSV で出す。
RL_JQ='.resources as $r | [$r.core, $r.graphql] | map(.limit, .remaining, .reset, (.reset | todate), .used, ([.reset - now, 0] | max | ceil)) | @tsv'

# 数値は数字だけ・15 桁以内。10 進へ直す（先頭ゼロを 8 進と読まない）
rl_num() {
  case "$1" in
    '' | *[!0-9]*) return 1 ;;
  esac
  [ "${#1}" -le 15 ] || return 1
  printf '%d' "$((10#$1))"
}

rl_at() {
  case "$1" in
    [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]T[0-9][0-9]:[0-9][0-9]:[0-9][0-9]Z) printf '%s' "$1" ;;
    *) return 1 ;;
  esac
}

err=1
cl=0 cr=0 crs=0 cat='' cu=0 cw=0 gl=0 gr=0 grs=0 gat='' gu=0 gw=0
# 1 行ちょうど・12 列ちょうどのときだけ採用する（改行を含む出力・列の過不足は失敗）
if out=$(gh api rate_limit --jq "${RL_JQ}" 2>/dev/null); then
  case "${out}" in
    '' | *'
'*) ;;
    *)
      tab=$(printf '\t')
      IFS=${tab} read -r c1 c2 c3 c4 c5 c6 g1 g2 g3 g4 g5 g6 extra <<RL_EOF
${out}
RL_EOF
      if [ -n "${g6}" ] && [ -z "${extra:-}" ] \
        && t_cl=$(rl_num "${c1}") && t_cr=$(rl_num "${c2}") && t_crs=$(rl_num "${c3}") && t_cat=$(rl_at "${c4}") && t_cu=$(rl_num "${c5}") && t_cw=$(rl_num "${c6}") \
        && t_gl=$(rl_num "${g1}") && t_gr=$(rl_num "${g2}") && t_grs=$(rl_num "${g3}") && t_gat=$(rl_at "${g4}") && t_gu=$(rl_num "${g5}") && t_gw=$(rl_num "${g6}"); then
        cl=${t_cl} cr=${t_cr} crs=${t_crs} cat=${t_cat} cu=${t_cu} cw=${t_cw}
        gl=${t_gl} gr=${t_gr} grs=${t_grs} gat=${t_gat} gu=${t_gu} gw=${t_gw}
        err=0
      fi
      ;;
  esac
fi

payload=$(printf '{"coreLimit":%d,"coreRemaining":%d,"coreReset":%d,"coreResetAt":"%s","coreUsed":%d,"coreWait":%d,"err":%d,"graphqlLimit":%d,"graphqlRemaining":%d,"graphqlReset":%d,"graphqlResetAt":"%s","graphqlUsed":%d,"graphqlWait":%d,"inputSha256":"%s"}' \
  "${cl}" "${cr}" "${crs}" "${cat}" "${cu}" "${cw}" "${err}" "${gl}" "${gr}" "${grs}" "${gat}" "${gu}" "${gw}" "${input_sha}")

so_emit "${nonce}" "${payload}" || {
  echo "measure-rate-limit: 出力封筒を作れなかった（sha256sum / shasum が無い等）" >&2
  exit 3
}
