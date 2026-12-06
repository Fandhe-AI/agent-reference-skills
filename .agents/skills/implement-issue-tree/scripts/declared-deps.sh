#!/usr/bin/env bash
# declared-deps.sh — イシュー本文の依存宣言（Depends on #N 等）を機械抽出する
# 使い方（通常は run-verified.sh 経由。ホストがコマンドを組み立て、依存抽出エージェントが 1 回実行する）:
#   bash declared-deps.sh --numbers N,N,… [--repo OWNER/REPO] [--table JSON] --input-sha256 HEX
#   bash declared-deps.sh --rate-limit
#   bash declared-deps.sh --print-filter [--table JSON]
# 役割: gh api + jq のコマンドをプロンプトで転記するとバックスラッシュが半減する（`\\b` が `\b` になり判定が黙って壊れる）ため、フィルタ本体を lib/declared-deps-lib.sh に置きハッシュで固定する
# --numbers: 全イシューの本文を GraphQL のエイリアスで 1 回（`gh api graphql`・読み取りの query だけ）に読み、取得できなければ `gh api repos/<repo>/issues/<N>`（REST の core 枠）で 1 件ずつ読み直し、整数だけに正規化した 1 行 JSON {"number": N, "deps": [...], "sig": S} を出す。
#   sig は number と deps から計算した検査値（ホストが同じ式で再計算して照合する）。成功した行だけを出し、失敗したイシューは行を出さず標準エラーへ `FAILED #N`（空の宣言と取り違えない。欠落はホストの全件照合が検出して再試行する）。
#   本文（非信頼データ）は出力しない。--repo を省くと gh が現在のリポジトリを使う。--table は兄弟のタスク ID の表（ホストの siblingTaskTableFor。省くと表なし）
# --input-sha256（必須）: sha256("declared-deps\n" + numbers + "\n" + repo + "\n" + table)（repo と table は省けば空文字・末尾改行なし）。受け取った引数から計算し直し、不一致なら
#   gh を呼ぶ前に標準エラーへ INPUT_MISMATCH を出して exit 2（転記で --table・--repo・番号が落ちると、sig はつじつまが合ったまま兄弟の依存が解決されない・別リポジトリの同じ番号を読む。期待値は出力しない = 転記し直しで通せない）
# --rate-limit: gh api rate_limit の core 枠と graphql 枠のうち残量の少ない方を {"remaining":…,"resetAt":"…","waitSeconds":…} で出す（待機はホストが行う）。--print-filter: jq フィルタをそのまま出す（ネットワークを使わない。確認とテスト用）
# 終了コード: 0 完了（--numbers は一部が FAILED でも 0。判定はホストの全件照合）/ 2 使い方の誤り・INPUT_MISMATCH / 3 gh が無い・入力のハッシュを計算できない。--rate-limit は gh の終了コードをそのまま返す
# 自衛: gh api の GET と GraphQL の query だけ。書き込み・マージ・設定変更は含まない。ファイルを作らない。互換: macOS（bash 3.2）と Linux

set -u
unset POSIXLY_CORRECT
LC_ALL=C
export LC_ALL

script_dir=$(cd "$(dirname "$0")" && pwd -P) || exit 3
# shellcheck source=lib/signed-output.sh
. "${script_dir}/lib/signed-output.sh" || exit 3
# shellcheck source=lib/declared-deps-lib.sh
. "${script_dir}/lib/declared-deps-lib.sh" || exit 3

usage() {
  echo "使い方: declared-deps.sh --numbers N,N,… [--repo OWNER/REPO] [--table JSON] --input-sha256 HEX | --rate-limit | --print-filter [--table JSON]" >&2
  [ $# -eq 0 ] || echo "declared-deps: $1" >&2
  exit 2
}

numbers=""
repo=""
table=""
input_sha=""
have_repo=0
have_table=0
have_sha=0
mode=""
set_mode() {
  [ -z "${mode}" ] || usage "モードは 1 つだけ（--numbers / --rate-limit / --print-filter）"
  mode=$1
}
while [ $# -gt 0 ]; do
  case "$1" in
    --numbers | --repo | --table | --input-sha256)
      [ $# -ge 2 ] || usage "$1 に値が無い"
      case "$1" in
        --numbers)
          [ -z "${numbers}" ] || usage "--numbers は 1 回だけ"
          numbers=$2
          set_mode fetch
          ;;
        --repo)
          [ "${have_repo}" -eq 0 ] || usage "--repo は 1 回だけ"
          repo=$2
          have_repo=1
          ;;
        --table)
          [ "${have_table}" -eq 0 ] || usage "--table は 1 回だけ"
          table=$2
          have_table=1
          ;;
        --input-sha256)
          [ "${have_sha}" -eq 0 ] || usage "--input-sha256 は 1 回だけ"
          input_sha=$2
          have_sha=1
          ;;
      esac
      shift 2
      ;;
    --rate-limit)
      set_mode rate-limit
      shift
      ;;
    --print-filter)
      set_mode print-filter
      shift
      ;;
    *) usage "未知の引数: $1" ;;
  esac
done
[ -n "${mode}" ] || usage "モードが無い"
# 入力の束縛に使う表は、渡された値そのまま（省いたときは空文字。表なしの既定値を渡したことにしない）
table_arg=""
if [ "${have_table}" -eq 1 ]; then table_arg=${table}; else table=${DD_EMPTY_TABLE}; fi

case "${mode}" in
  rate-limit)
    [ "${have_repo}" -eq 0 ] && [ "${have_table}" -eq 0 ] && [ "${have_sha}" -eq 0 ] || usage "--rate-limit は他の引数を取らない"
    ;;
  print-filter)
    [ "${have_repo}" -eq 0 ] && [ "${have_sha}" -eq 0 ] || usage "--print-filter は --repo・--input-sha256 を取らない"
    dd_valid_table "${table}" || usage "--table が表の形式（{\"f\":{…},\"n\":{…}}）でない"
    printf '%s\n' "$(dd_filter "${table}")"
    exit 0
    ;;
  fetch)
    dd_valid_numbers "${numbers}" || usage "--numbers は正の整数のカンマ区切り（重複なし・1〜${DD_NUMBERS_MAX} 個）で指定する"
    # --repo '' は省略と同じ扱いにしない（空のまま gh が現在のリポジトリへ倒れるのを防ぐ）
    if [ "${have_repo}" -eq 1 ]; then dd_valid_repo "${repo}" || usage "--repo は OWNER/REPO の形で指定する"; fi
    dd_valid_table "${table}" || usage "--table が表の形式（{\"f\":{…},\"n\":{…}}）でない"
    ;;
esac

command -v gh >/dev/null 2>&1 || { echo "declared-deps: gh が無い" >&2; exit 3; }

if [ "${mode}" = rate-limit ]; then
  gh api rate_limit --jq "${DD_RATE_LIMIT_JQ}"
  exit $?
fi

# 入力の束縛: 検証済みの引数から期待値を計算し直し、起動行の --input-sha256 と一致しなければ gh を呼ばずに終わる。期待値は出力しない。
expected=$(dd_input_sha "${numbers}" "${repo}" "${table_arg}") || { echo "declared-deps: 入力のハッシュを計算できない（sha256sum / shasum が無い等）" >&2; exit 3; }
if [ "${have_sha}" -ne 1 ] || [ "${input_sha}" != "${expected}" ]; then
  echo "declared-deps: INPUT_MISMATCH（起動行の --numbers・--repo・--table・--input-sha256 が束縛と合わない。転記ミス。gh は呼んでいない）" >&2
  exit 2
fi

filter=$(dd_filter "${table}")
if [ "${have_repo}" -eq 1 ]; then repo_path=${repo}; else repo_path='{owner}/{repo}'; fi

# 主経路: 全番号の本文を GraphQL 1 回（エイリアス）で読む。評価は gh の --jq（gojq）の中で行う（システムの jq とは正規表現エンジンが違うため、1 件ずつの経路と同じ評価器にする）。
# 失敗・形の崩れ・行数の不一致は、標準出力（本文を含み得る）を捨てて 1 件ずつの経路へ倒れる。成功したときだけ全件の行を出す
expected_lines=$(printf '%s' "${numbers}" | tr ',' '\n' | grep -c '')
gq=$(dd_gql_query "${numbers}")
gjq=$(dd_gql_jq "${numbers}" "${table}")
gql_out=""
if [ "${have_repo}" -eq 1 ]; then
  gql_out=$(gh api graphql -f query="${gq}" -f owner="${repo%%/*}" -f name="${repo#*/}" --jq "${gjq}" 2>/dev/null </dev/null) && gql_rc=0 || gql_rc=1
else
  gql_out=$(gh api graphql -f query="${gq}" -F owner='{owner}' -F name='{repo}' --jq "${gjq}" 2>/dev/null </dev/null) && gql_rc=0 || gql_rc=1
fi
# 行数は空でない行だけを数える（空の出力は printf で 1 行になり、番号が 1 件のとき expected_lines と一致して空行を出して終わってしまう）。1 件ごとの行は JSON なので空行にならない
if [ "${gql_rc}" -eq 0 ] && [ "$(printf '%s\n' "${gql_out}" | grep -c '.')" -eq "${expected_lines}" ]; then
  printf '%s\n' "${gql_out}"
  exit 0
fi
gql_out=""
echo "declared-deps: GraphQL で取得できなかったため 1 件ずつ REST で取り直す" >&2

oldifs=${IFS}
IFS=,
# shellcheck disable=SC2086  # dd_valid_numbers が数字とカンマだけと確かめた値の意図した単語分割
set -- ${numbers}
IFS=${oldifs}
for n in "$@"; do
  # 成功したイシューの行だけを標準出力へ出す。失敗した分は行を出さず FAILED を標準エラーへ出す
  out=$(gh api "repos/${repo_path}/issues/${n}" --jq "${filter}") && printf '%s\n' "${out}" || echo "FAILED #${n}" >&2
done
exit 0
