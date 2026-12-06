#!/usr/bin/env bash
# preview-tree.sh — 親イシューの配下を post-order DFS で実行順序プレビューする（実装は行わない）
#
# 使い方:
#   ./preview-tree.sh <親イシュー番号>
#
# 役割: ツリーの取得は同じディレクトリの fetch-tree.sh（GraphQL の一括取得・REST の予備・件数の自己点検・循環と重複の検出）に任せ、
#       その TSV から子が先・親が後の順序と種別（子を持つ = verify-close、持たない = implement）を表示する。取得に失敗したら fetch-tree.sh の終了コードで止まり、表は出さない
# 前提: gh CLI が認証済み・jq・awk があること。カレントディレクトリがリポジトリ内であること
# 副作用: gh の読み取りだけ。ツリーが大きいとき fetch-tree.sh が作る一時ディレクトリは終了時に必ず片づける
# 互換: macOS（bash 3.2）と Linux

set -euo pipefail

PARENT="${1:-}"
if [ -z "${PARENT}" ]; then
  echo "使い方: $0 <親イシュー番号>" >&2
  exit 1
fi

case "${PARENT}" in
  0* | *[!0-9]*)
    echo "エラー: イシュー番号は正の整数で指定してください（例: $0 42）" >&2
    exit 1
    ;;
esac

if ! command -v gh >/dev/null 2>&1; then
  echo "エラー: gh CLI がインストールされていません" >&2
  exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
  echo "エラー: jq がインストールされていません" >&2
  exit 1
fi

if ! gh auth status >/dev/null 2>&1; then
  echo "エラー: gh CLI が認証されていません。gh auth login を実行してください" >&2
  exit 1
fi

script_dir=$(cd "$(dirname "$0")" && pwd -P)
nonce="pv$$$(date +%s)"
page_dir=""

cleanup() {
  if [ -n "${page_dir}" ]; then bash "${script_dir}/fetch-tree.sh" --release --dir "${page_dir}" >/dev/null 2>&1 || true; fi
}
trap cleanup EXIT

echo "=== 実行順序プレビュー（post-order DFS）: #${PARENT} ==="
echo ""
echo "ツリーを取得中..."

rc=0
out=$(bash "${script_dir}/fetch-tree.sh" --nonce "${nonce}" --root "${PARENT}") || rc=$?
if [ "${rc}" -ne 0 ]; then
  echo "エラー: ツリーの取得に失敗しました（fetch-tree.sh の終了コード ${rc}。詳細は上の標準エラー）" >&2
  exit "${rc}"
fi

# 最終行は封筒。ページ数が 1 なら直前までが TSV、2 以上なら封筒だけを出すので --page で 1 ページずつ読む
envelope=$(printf '%s\n' "${out}" | tail -n 1)
pages=$(printf '%s' "${envelope}" | jq -r '.payload.pages')
case "${pages}" in
  '' | *[!0-9]*) echo "エラー: 封筒の形が想定外です" >&2; exit 1 ;;
esac
if [ "${pages}" -le 1 ]; then
  tsv=$(printf '%s\n' "${out}" | sed '$d')
else
  page_dir=$(printf '%s' "${envelope}" | jq -r '.payload.dir')
  tsv=""
  p=1
  while [ "${p}" -le "${pages}" ]; do
    rc=0
    chunk=$(bash "${script_dir}/fetch-tree.sh" --nonce "${nonce}" --page "${p}" --dir "${page_dir}") || rc=$?
    if [ "${rc}" -ne 0 ]; then
      echo "エラー: ツリーの ${p} ページ目の読み出しに失敗しました（終了コード ${rc}）" >&2
      exit "${rc}"
    fi
    tsv="${tsv}${tsv:+
}$(printf '%s\n' "${chunk}" | sed '$d')"
    p=$((p + 1))
  done
fi

echo ""
printf "%-5s %-8s %-12s %s\n" "順序" "番号" "種別" "タイトル [状態]"
echo "------------------------------------------------------------"

# 行: number TAB parent TAB siblingIndex TAB state TAB subIssuesTotal TAB title TAB optinTests。行は発見順で、同じ親の子は siblingIndex 順に並ぶ
printf '%s\n' "${tsv}" | awk -F '\t' '
function visit(n,    i) {
  for (i = 1; i <= nchild[n]; i++) visit(child[n, i])
  order++
  printf "%-5d %-8s %-12s %s\n", order, "#" n, (nchild[n] > 0 ? "verify-close" : "implement"), "[" state[n] "] " title[n]
}
{
  num = $1; par = $2
  state[num] = $4; title[num] = $6
  if (par == 0) root = num
  else { nchild[par]++; child[par, nchild[par]] = num }
}
END {
  visit(root)
  print ""
  print "合計 " order " 件"
}
'
echo "（このスクリプトは表示のみ行います。実装は implement-issue-tree workflow を使用してください）"
