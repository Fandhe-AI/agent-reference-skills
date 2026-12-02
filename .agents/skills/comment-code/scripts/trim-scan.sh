#!/usr/bin/env bash
# trim-scan.sh <TARGET>: 整理モードの候補を列挙する（読み取り専用）。
# - TARGET: リポジトリルート相対のパスかディレクトリ。追跡済みのソースだけを見る（vendor 等は除く）
# - 出力: 目安超えの塊（ファイル:開始-終了: 種別 行数）・番号が 2 つ以上ある塊・経緯語の件数（上位 30 ファイル）
# - 終了コード: 0 列挙できた / 2 使い方の誤り・検査失敗（補助 awk の自己テスト失敗・git や awk の異常終了を含む）
# 出力は候補であり、判定は目視で行う。保護する行の定義は comment-scan.awk の PROT にある。
set -u
SELF="${BASH_SOURCE[0]}"; case "${SELF}" in */*) SELF="${SELF%/*}" ;; *) SELF="." ;; esac
HERE="$(cd "${SELF}" && pwd)" || { echo "エラー: スクリプトの場所を解決できない" >&2; exit 2; }
AWK="${HERE}/comment-scan.awk"
# shellcheck source=trim-lib.sh
source "${HERE}/trim-lib.sh" || { echo "エラー: trim-lib.sh を読めない" >&2; exit 2; }

[ "$#" -eq 1 ] || { echo "使い方: trim-scan.sh <TARGET>" >&2; exit 2; }
TARGET="$1"
trim_validate_target "${TARGET}" || exit 2
[ -r "${AWK}" ] || { echo "エラー: ${AWK} が読めない" >&2; exit 2; }
trim_awk_selftest "${AWK}" || { echo "エラー: 補助 awk の自己テストに失敗。停止する" >&2; exit 2; }

top="$(git rev-parse --show-toplevel)" || { echo "エラー: git リポジトリ内で実行する" >&2; exit 2; }
cd "${top}" || exit 2
tmp="$(mktemp -d "${TMPDIR:-/tmp}/trim-scan.XXXXXX")" || exit 2
trap 'rm -rf -- "${tmp}"' EXIT

trim_list_files "${tmp}/list" "${TARGET}" || { echo "エラー: git ls-files か grep が失敗（検出なしとは扱わない）" >&2; exit 2; }
# awk は `名前=値` の形の引数を変数代入と読み、ファイルを黙って飛ばす（`--` では防げない）。必ず `./` を前置して渡す。
files=(); n=0
while IFS= read -r -d '' f; do
  if [[ "${f}" =~ \.(${TRIM_EXT})$ ]]; then files[n]="./${f}"; n=$((n + 1)); fi
done < "${tmp}/list"
[ "${n}" -gt 0 ] || { echo "エラー: 対象のソースが 0 件。TARGET を確かめる" >&2; exit 2; }

echo "対象 ${n} ファイル"
echo "== 目安超えの塊・番号の羅列"
LC_ALL=C awk -v mode=scan -f "${AWK}" -- "${files[@]}" > "${tmp}/scan" || { echo "エラー: awk（scan）が失敗" >&2; exit 2; }
cat "${tmp}/scan"
echo "== 経緯語を含むコメント行（ファイル別の件数）"
LC_ALL=C awk -v mode=words -f "${AWK}" -- "${files[@]}" > "${tmp}/words" || { echo "エラー: awk（words）が失敗" >&2; exit 2; }
sort -rn "${tmp}/words" > "${tmp}/sorted" || { echo "エラー: sort が失敗" >&2; exit 2; }
head -n 30 "${tmp}/sorted"
exit 0
