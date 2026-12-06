#!/usr/bin/env bash
# fetch-tree.sh — イシューツリー（ルート配下の全子孫）を取得する読み取り専用スクリプト
# 使い方（通常は run-verified.sh 経由。ホストがコマンドを組み立てる）:
#   bash fetch-tree.sh --nonce <nonce> --root <親イシュー番号> [--repo <owner/repo>]   取得（既定）
#   bash fetch-tree.sh --nonce <nonce> --page <P> --dir <封筒の dir>                  P ページ目（1 以上）の行と、そのページの封筒を出す
#   bash fetch-tree.sh --release --dir <封筒の dir>                                    一時ディレクトリを片づける
# 役割: 幅優先の取得（sub_issues のページ送り・closed ノードの貫通・siblingIndex の付与・件数の自己点検）を決定的にする。主経路は GraphQL の階層ごとの一括取得（子を持つ親を最大 20 個ずつエイリアスで並べて 1 回で読む）、GraphQL が失敗・形の崩れのときは途中結果を捨てて REST の幅優先で最初から取り直す（REST の失敗は exit 5）。件数の不一致・番号の重複（exit 6）は取得経路によらずそのまま止める。エージェントは標準出力を nodes へ書き写し封筒の値を転記するだけで、ホストが同じ定義で計算し直して照合する。1 ページ（20000 バイト）に収まらないツリーは全行を一時ファイルへ書き、取得モードは封筒だけを出す（行は --page で 1 ページごとに別のエージェントが読み、ページの封筒で照合してから連結する）
# 出力（取得モード。成功時のみ・失敗時は何も出さない）: TSV 行 number TAB parent TAB siblingIndex TAB state TAB subIssuesTotal TAB title TAB optinTests（発見順。ルートは parent 0・siblingIndex 0。title は制御文字を半角スペースへ置換した表示形。
#   optinTests は本文の optin-tests 宣言を正規化した compact JSON〔open ノードだけ・無ければ `[]`。抽出と上限は lib/fetch-tree-lib.sh の FT_JQ_OPTIN〕）に続けて封筒。ページ数 2 以上は封筒 1 行だけ
# 封筒 payload: {count, dir, inputSha256, nodesSha256, optinSha256, pages, repo, structSha256, taskIdSha256, tsvSha256}（キー昇順。ページ数 1 は dir・tsvSha256 を含まない）。各ダイジェストの定義は lib/fetch-tree-lib.sh
#   （inputSha256 = sha256("fetch-tree\n" + root + "\n" + repo)・nodesSha256 = ft_nodes_digest・optinSha256 = ft_optin_digest〔不一致は取り直しののち停止〕・structSha256 = ft_struct_digest・taskIdSha256 = ft_task_id_digest）。repo は --repo の値、無ければルートの repository_url の末尾 2 成分（ホストは args.repo が無いとき repo-scan.sh をこの値で束縛する）。tsvSha256 は tree.tsv 全体の SHA-256
# --page モードの出力: 指定ページの TSV 行 + そのページだけの封筒 1 行（payload は {count, inputSha256 = sha256("fetch-tree-page\n" + tsvSha256 + "\n" + P), nodesSha256, optinSha256, page, structSha256, taskIdSha256}。ダイジェストはそのページの行だけに対する値）
# 終了コード: 0 成功 / 2 使い方の誤り・--page の範囲外 / 3 封筒を作れない（sha256sum / shasum か jq が無い）/ 4 一時ディレクトリ・ファイルの作成・読み出し・--dir の検証の失敗（tree.tsv 以外の項目の混入は件数だけを出して区別し、--release でも片づけず残す）/
#   5 gh の失敗・応答が想定外の形（gh は HTTP エラー本文も標準出力へ出すため終了コードで判定する）/ 6 不完全（子の件数が subIssuesTotal と一致しない・番号の重複）/ 7 ページ数が MAX_PAGES を超える（親の分け方の案内を標準エラーへ出す）。標準エラーは固定語彙と番号だけ（title など外部由来の文字列は出さない）
# 副作用: gh api の GET と GraphQL の query（読み取り）のみ。失敗時に gh が標準出力へ出す生の応答（本文を含み得る）は変数で受けて捨て、どこにも出さない。ページ数 2 以上のときだけ TMPDIR（無ければ /tmp）に専用ディレクトリ iit-tree.XXXXXX を 1 つ作り（umask 077）、全行を tree.tsv に書く。削除は --release だけで tree.tsv の rm -f と rmdir しか行わない（再帰削除を持たない）。--dir は名前・所有者・シンボリックリンクでないこと・中身を検証してから使う
# 限界: 約 4,500 ノード相当（MAX_PAGES = 30）を超えるツリーは exit 7。Phase の親など直下の子を親にして分けて実行する。互換: macOS（bash 3.2）と Linux

set -u
LC_ALL=C
export LC_ALL

script_dir=$(cd "$(dirname "$0")" && pwd -P) || exit 2
# shellcheck source=lib/signed-output.sh
. "${script_dir}/lib/signed-output.sh" || exit 3
# shellcheck source=lib/base-merge-lib.sh
. "${script_dir}/lib/base-merge-lib.sh" || exit 3
# shellcheck source=lib/fetch-tree-lib.sh
. "${script_dir}/lib/fetch-tree-lib.sh" || exit 3

# Bash ツールの 1 回の出力の上限（超えると中央が欠けて静かに壊れる）。1 ページ目の出力（行 + ディレクトリ行 + 封筒）はこの内に収める。
MAX_TSV_BYTES=24000
# 1 ページに詰める TSV 行のバイト数。封筒（約 400 バイト）とディレクトリ行の余裕を MAX_TSV_BYTES から引いた値。
PAGE_BYTES=20000
# ページ数の上限（約 600KB・約 4,500 ノード相当）。1 回の StructuredOutput へ写せる現実的な限界の目安（経験則）。
MAX_PAGES=30

usage() {
  echo "使い方: fetch-tree.sh --nonce NONCE --root N [--repo OWNER/REPO] | --nonce NONCE --page P --dir DIR | --release --dir DIR" >&2
  exit 2
}

# --dir の検証失敗の診断（標準エラー・固定語彙と件数だけ）。$1 = 失敗時の扱いの注記（空可）。tree.tsv 以外の項目の混入は別の文言にする。
ft_dir_fail() {
  local prob
  prob=$(ft_page_dir_problem "${dir}")
  case "${prob}" in
    extra:*) echo "fetch-tree: --dir に tree.tsv 以外の項目が ${prob#extra:} 件ある（${1:-読まない}。ページ用ディレクトリへ書き込んでいないか確認する）" >&2 ;;
    *) echo "fetch-tree: --dir の検証に失敗${1:+（$1）}" >&2 ;;
  esac
}

nonce=""
root=""
repo=""
page=""
dir=""
release=0
while [ $# -gt 0 ]; do
  case "$1" in
    --nonce) [ $# -ge 2 ] || usage; nonce=$2; shift 2 ;;
    --root) [ $# -ge 2 ] || usage; root=$2; shift 2 ;;
    --repo) [ $# -ge 2 ] || usage; repo=$2; shift 2 ;;
    --page) [ $# -ge 2 ] || usage; page=$2; shift 2 ;;
    --dir) [ $# -ge 2 ] || usage; dir=$2; shift 2 ;;
    --release) release=1; shift ;;
    *) usage ;;
  esac
done

# --page / --release。取得モードの引数（--root / --repo）とは混在させない。
if [ -n "${page}" ] || [ "${release}" = "1" ]; then
  if [ -n "${root}" ] || [ -n "${repo}" ]; then usage; fi
  if [ -n "${page}" ] && [ "${release}" = "1" ]; then usage; fi
  [ -n "${dir}" ] || usage
  ft_page_dir_name_ok "${dir}" || { echo "fetch-tree: --dir の形が不正" >&2; exit 4; }
  if [ "${release}" = "1" ]; then
    [ -z "${nonce}" ] || usage
    # 既に無ければ何もしない（失敗経路からの呼び出しでも安全にする）
    if [ ! -e "${dir}" ] && [ ! -L "${dir}" ]; then exit 0; fi
    ft_is_page_dir "${dir}" || { ft_dir_fail "片づけない"; exit 4; }
    rm -f "${dir}/tree.tsv" && rmdir "${dir}" || { echo "fetch-tree: 片づけに失敗" >&2; exit 4; }
    exit 0
  fi
  so_valid_nonce "${nonce}" || usage
  is_uint "${page}" && [ "${page}" -ge 1 ] || usage
  command -v jq >/dev/null 2>&1 || { echo "fetch-tree: jq が無い" >&2; exit 3; }
  if ! ft_is_page_dir "${dir}"; then ft_dir_fail ""; exit 4; fi
  [ -f "${dir}/tree.tsv" ] || { echo "fetch-tree: --dir の検証に失敗" >&2; exit 4; }
  tsv_sha=$(so_sha256 <"${dir}/tree.tsv") || { echo "fetch-tree: tree.tsv のハッシュを計算できなかった" >&2; exit 3; }
  page_out=$(ft_page_slice "${PAGE_BYTES}" "${page}" <"${dir}/tree.tsv"; echo x) || true
  page_out=${page_out%x}
  [ -n "${page_out}" ] || { echo "fetch-tree: ページが範囲外（${page}）" >&2; exit 2; }
  p_count=$(printf '%s' "${page_out}" | grep -c '')
  p_nodes=$(printf '%s' "${page_out}" | ft_nodes_digest) || { echo "fetch-tree: ノードのダイジェストを作れなかった" >&2; exit 3; }
  p_struct=$(printf '%s' "${page_out}" | ft_struct_digest) || { echo "fetch-tree: 構造のダイジェストを作れなかった" >&2; exit 3; }
  p_task=$(printf '%s' "${page_out}" | ft_task_id_digest) || { echo "fetch-tree: タスク ID のダイジェストを作れなかった" >&2; exit 3; }
  p_optin=$(printf '%s' "${page_out}" | ft_optin_digest) || { echo "fetch-tree: opt-in 宣言のダイジェストを作れなかった" >&2; exit 3; }
  p_input=$(ft_page_input_sha "${tsv_sha}" "${page}") || { echo "fetch-tree: 入力のハッシュを計算できなかった" >&2; exit 3; }
  p_env=$(so_emit "${nonce}" "$(printf '{"count":%d,"inputSha256":"%s","nodesSha256":"%s","optinSha256":"%s","page":%d,"structSha256":"%s","taskIdSha256":"%s"}' "${p_count}" "${p_input}" "${p_nodes}" "${p_optin}" "${page}" "${p_struct}" "${p_task}")") \
    || { echo "fetch-tree: 出力封筒を作れなかった" >&2; exit 3; }
  p_total=$(printf '%s%s\n' "${page_out}" "${p_env}" | wc -c | tr -d ' ')
  [ "${p_total}" -le "${MAX_TSV_BYTES}" ] || { echo "fetch-tree: 出力が大きすぎる（${p_total} バイト > ${MAX_TSV_BYTES}）" >&2; exit 7; }
  printf '%s%s\n' "${page_out}" "${p_env}"
  exit 0
fi

[ -z "${dir}" ] || usage
so_valid_nonce "${nonce}" || usage
is_uint "${root}" || usage
if [ -n "${repo}" ]; then valid_repo "${repo}" || usage; fi

command -v jq >/dev/null 2>&1 || { echo "fetch-tree: jq が無い" >&2; exit 3; }
input_sha=$(ft_input_sha "${root}" "${repo}") || { echo "fetch-tree: 入力のハッシュを計算できなかった（sha256sum / shasum が無い等）" >&2; exit 3; }

if [ -n "${repo}" ]; then base="repos/${repo}"; else base='repos/{owner}/{repo}'; fi
nl='
'

# 1 ノードぶんの検証を jq で行い TSV 行へ。number は正の整数、state は open / closed、
# sub_issues_summary.total は 0 以上の整数でなければ jq がエラー終了する（応答の形が想定外 = exit 5）。
# 第 7 欄 optinTests は同じ応答の body から FT_JQ_OPTIN が作る（API 呼び出しは増やさない）。body は open / closed を問わず、キーがあり値が
# 文字列か null であることを要求する（キーの欠落や別の型を「宣言なし」として黙って通さない = exit 5。エラーは固定語彙で本文を含まない）。
JQ_ROW="${FT_JQ_DISP}${FT_JQ_OPTIN}"'
def okint(lo): type == "number" and . == floor and . >= lo and . < 1000000000;
def row($parent; $sib):
  if (.number | okint(1)) and (.state == "open" or .state == "closed") and (.title | type == "string")
    and has("body") and (.body | type == "string" or . == null)
    and (.sub_issues_summary | type == "object") and (.sub_issues_summary.total | okint(0))
  then [(.number | tostring), ($parent | tostring), ($sib | tostring), .state, (.sub_issues_summary.total | tostring), (.title | disp), (optin_list | tojson)] | join("\t")
  else error("bad-node") end;'

rows=""
seen=""
pending=""
totals=""
root_row=""
tree_repo=""
rest_mode=0

# 親 $1 の子（REST 形の配列を並べた応答 $2）を 1 件ずつ検証して rows / seen / totals / pending へ足す。
# 戻り値: 0 成功 / 5 応答が想定外の形（rest_mode=1 のときだけ標準エラーへ）/ 6 件数の不一致・番号の重複（標準エラーへ）
ft_take_kids() {
  local n=$1 resp=$2 expected kids actual=0 line cnum ctot
  expected=${totals#*" ${n}:"}
  expected=${expected%% *}
  kids=$(printf '%s' "${resp}" | jq -s -r --argjson p "${n}" "${JQ_ROW}"'
    (add // []) as $a | if ($a | type) != "array" then error("not-array") else . end
    | range(0; $a | length) as $i | $a[$i] | row($p; $i)' 2>/dev/null) \
    || { [ "${rest_mode}" = 0 ] || echo "fetch-tree: sub_issues の応答が想定外の形（#${n}）" >&2; return 5; }
  if [ -n "${kids}" ]; then
    while IFS= read -r line; do
      actual=$((actual + 1))
      cnum=$(printf '%s' "${line}" | cut -f1)
      ctot=$(printf '%s' "${line}" | cut -f5)
      case "${seen}" in
        *" ${cnum} "*) echo "fetch-tree: 番号の重複（#${cnum}、親 #${n}）" >&2; return 6 ;;
      esac
      seen="${seen}${cnum} "
      totals="${totals}${cnum}:${ctot} "
      [ "${ctot}" = "0" ] || pending="${pending:+${pending} }${cnum}"
      rows="${rows}${nl}${line}"
    done <<EOF_KIDS
${kids}
EOF_KIDS
  fi
  ft_count_ok "${expected}" "${actual}" || { echo "fetch-tree: 子の件数が subIssuesTotal と不一致（#${n} 期待 ${expected} 実際 ${actual}）" >&2; return 6; }
  return 0
}

# ルートの行を作って状態を初期化する。$1 = ルートの REST 形の JSON。失敗は 1。
ft_start_root() {
  root_row=$(printf '%s' "$1" | jq -r --argjson r "${root}" "${JQ_ROW}"' if .number == $r then row(0; 0) else error("root-mismatch") end' 2>/dev/null) || return 1
  rows="${root_row}"
  seen=" ${root} "
  pending=""
  local rtotal
  rtotal=$(printf '%s' "${root_row}" | cut -f5)
  [ "${rtotal}" = "0" ] || pending="${root}"
  totals=" ${root}:${rtotal} "
}

# gh api graphql（読み取りの query だけ）。$1 = クエリ、$2 = カーソル（任意・変数 c0）。応答は標準出力へ。失敗時の標準出力は呼び出し側が変数で受けて捨てる（本文を含み得る）。
ft_gql() {
  local q=$1 c=${2-}
  if [ -n "${repo}" ]; then
    if [ -n "${c}" ]; then gh api graphql -f query="${q}" -f owner="${repo%%/*}" -f name="${repo#*/}" -f c0="${c}" 2>/dev/null </dev/null
    else gh api graphql -f query="${q}" -f owner="${repo%%/*}" -f name="${repo#*/}" 2>/dev/null </dev/null; fi
  else
    if [ -n "${c}" ]; then gh api graphql -f query="${q}" -F owner='{owner}' -F name='{repo}' -f c0="${c}" 2>/dev/null </dev/null
    else gh api graphql -f query="${q}" -F owner='{owner}' -F name='{repo}' 2>/dev/null </dev/null; fi
  fi
}

# 親 1 件の子を全ページ読む。$1 = 親番号、$2 = 1 ページ目の hasNextPage、$3 = そのカーソル（先頭の c を除いた値）、$4 = 1 ページ目の子。結果の子の配列の連結を gql_kids へ。失敗は 1。
ft_gql_more() {
  local n=$1 more=$2 cur=$3 resp line gp ghn gcur gr gs gi guard=0
  gql_kids=$4
  while [ "${more}" = "true" ]; do
    guard=$((guard + 1))
    [ "${guard}" -le 50 ] && ft_gql_cursor_ok "${cur}" || return 1
    resp=$(ft_gql "$(ft_gql_query cont "${n}")" "${cur}") || return 1
    line=$(printf '%s' "${resp}" | jq -r --argjson nums "[${n}]" --argjson root false "${FT_JQ_GQL}" 2>/dev/null) || return 1
    IFS=$'\t' read -r gp ghn gcur gr gs gi <<EOF_L
${line}
EOF_L
    [ "${gp}" = "${n}" ] && [ "${gr}" = "-" ] && [ "${gs}" = "-" ] && [ -n "${gi}" ] || return 1
    gql_kids="${gql_kids}${nl}${gi}"
    gcur=${gcur#c}
    [ "${gcur}" != "${cur}" ] || return 1
    more=${ghn}
    cur=${gcur}
  done
}

# 主経路: GraphQL の階層ごとの一括取得。戻り値: 0 成功 / 1 取得できない・応答が想定外（REST で取り直す。途中の結果は呼び出し側が捨てる）。件数の不一致・番号の重複は exit 6
# 親の処理順（待ち行列の先頭から・子は親ごとに全ページ → 連結）は、1 親ずつ順に取る REST 経路と同じ行順・同じ siblingIndex になる
ft_walk_gql() {
  local resp line gp ghn gcur grepo gself gi batch rest n k i nums rc
  resp=$(ft_gql "$(ft_gql_query root "${root}")") || return 1
  line=$(printf '%s' "${resp}" | jq -r --argjson nums "[${root}]" --argjson root true "${FT_JQ_GQL}" 2>/dev/null) || return 1
  IFS=$'\t' read -r gp ghn gcur grepo gself gi <<EOF_L
${line}
EOF_L
  [ "${gp}" = "${root}" ] && [ -n "${gi}" ] && [ "${gself}" != "-" ] || return 1
  ft_start_root "${gself}" || return 1
  if [ -n "${repo}" ]; then tree_repo=${repo}; else tree_repo=${grepo}; valid_repo "${tree_repo}" || return 1; fi
  ft_gql_more "${root}" "${ghn}" "${gcur#c}" "${gi}" || return 1
  if [ "${pending}" = "${root}" ]; then
    pending=""
    ft_take_kids "${root}" "${gql_kids}"; rc=$?
    [ "${rc}" != 6 ] || exit 6
    [ "${rc}" = 0 ] || return 1
  fi
  while [ -n "${pending}" ]; do
    k=$(ft_batch_size "${pending}" "${totals}")
    batch=""
    rest=${pending}
    i=0
    while [ "${i}" -lt "${k}" ]; do
      n=${rest%% *}
      if [ "${rest}" = "${n}" ]; then rest=""; else rest=${rest#* }; fi
      batch="${batch:+${batch} }${n}"
      i=$((i + 1))
    done
    pending=${rest}
    resp=$(ft_gql "$(ft_gql_query children "${batch}")") || return 1
    nums="[$(printf '%s' "${batch}" | tr ' ' ',')]"
    line=$(printf '%s' "${resp}" | jq -r --argjson nums "${nums}" --argjson root false "${FT_JQ_GQL}" 2>/dev/null) || return 1
    resp=""
    rest=${batch}
    while IFS=$'\t' read -r gp ghn gcur grepo gself gi; do
      n=${rest%% *}
      if [ "${rest}" = "${n}" ]; then rest=""; else rest=${rest#* }; fi
      [ "${gp}" = "${n}" ] && [ "${grepo}" = "-" ] && [ -n "${gi}" ] || return 1
      ft_gql_more "${n}" "${ghn}" "${gcur#c}" "${gi}" || return 1
      ft_take_kids "${n}" "${gql_kids}"; rc=$?
      [ "${rc}" != 6 ] || exit 6
      [ "${rc}" = 0 ] || return 1
    done <<EOF_B
${line}
EOF_B
    [ -z "${rest}" ] || return 1
  done
  return 0
}

# 予備経路: REST の幅優先（gh の失敗・応答の形の崩れは exit 5）。主経路が使えないとき最初から取り直す。
ft_walk_rest() {
  local root_json n resp rc
  rest_mode=1
  root_json=$(gh api "${base}/issues/${root}" 2>/dev/null) || { echo "fetch-tree: gh 失敗（ルート #${root}）" >&2; exit 5; }
  ft_start_root "${root_json}" || { echo "fetch-tree: ルートの応答が想定外の形（#${root}）" >&2; exit 5; }
  # ツリーのリポジトリ。--repo があればその値、無ければルートの repository_url（…/repos/OWNER/REPO）の末尾 2 成分。
  # 取れない・形が違うときは応答が想定外として止める（空のまま出して、ホストが別のリポジトリを走査する経路を作らない）
  if [ -n "${repo}" ]; then
    tree_repo=${repo}
  else
    tree_repo=$(printf '%s' "${root_json}" | jq -r '.repository_url | if type == "string" then split("/") | .[-2:] | join("/") else error("bad-url") end' 2>/dev/null) \
      && valid_repo "${tree_repo}" || { echo "fetch-tree: ルートの repository_url が想定外の形（#${root}）" >&2; exit 5; }
  fi
  while [ -n "${pending}" ]; do
    n=${pending%% *}
    if [ "${pending}" = "${n}" ]; then pending=""; else pending=${pending#* }; fi
    resp=$(gh api --paginate "${base}/issues/${n}/sub_issues?per_page=100" 2>/dev/null) \
      || { echo "fetch-tree: gh 失敗（sub_issues #${n}）" >&2; exit 5; }
    ft_take_kids "${n}" "${resp}"; rc=$?
    [ "${rc}" = 0 ] || exit "${rc}"
  done
}

if ! ft_walk_gql; then
  echo "fetch-tree: GraphQL で取得できなかったため REST で取り直す" >&2
  rows=""
  ft_walk_rest
fi

count=$(printf '%s\n' "${rows}" | grep -c '')

nodes_sha=$(printf '%s\n' "${rows}" | ft_nodes_digest) || { echo "fetch-tree: ノードのダイジェストを作れなかった" >&2; exit 3; }
struct_sha=$(printf '%s\n' "${rows}" | ft_struct_digest) || { echo "fetch-tree: 構造のダイジェストを作れなかった" >&2; exit 3; }
task_sha=$(printf '%s\n' "${rows}" | ft_task_id_digest) || { echo "fetch-tree: タスク ID のダイジェストを作れなかった" >&2; exit 3; }
optin_sha=$(printf '%s\n' "${rows}" | ft_optin_digest) || { echo "fetch-tree: opt-in 宣言のダイジェストを作れなかった" >&2; exit 3; }
pages=$(printf '%s\n' "${rows}" | ft_page_count "${PAGE_BYTES}") || { echo "fetch-tree: ページ数を数えられなかった" >&2; exit 4; }
[ "${pages}" -le "${MAX_PAGES}" ] || { echo "fetch-tree: ツリーが大きすぎる（${pages} ページ > 上限 ${MAX_PAGES}・${count} ノード）。取り直しても解消しない。親を直下の子（Phase の親など）に分けて実行する" >&2; exit 7; }
out_dir=""
# tree.tsv 全体（各行 + 改行）の SHA-256。--page の封筒の入力の束縛に使う
tsv_sha=$(printf '%s\n' "${rows}" | so_sha256) || { echo "fetch-tree: tsv のハッシュを計算できなかった" >&2; exit 3; }
if [ "${pages}" != "1" ]; then
  # 全行を専用の一時ディレクトリへ書く。ハッシュを求めた後に作るので、ここまでの失敗では何も残らない。
  tmp_base=${TMPDIR:-/tmp}
  tmp_base=${tmp_base%/}
  out_dir=$(umask 077 && mktemp -d "${tmp_base}/iit-tree.XXXXXX" 2>/dev/null) || { echo "fetch-tree: 一時ディレクトリを作れなかった" >&2; exit 4; }
  if ! ft_page_dir_name_ok "${out_dir}"; then
    rmdir "${out_dir}" 2>/dev/null
    echo "fetch-tree: 一時ディレクトリのパスが許可文字集合外" >&2
    exit 4
  fi
  if ! (umask 077 && printf '%s\n' "${rows}" >"${out_dir}/tree.tsv"); then
    rm -f "${out_dir}/tree.tsv"
    rmdir "${out_dir}" 2>/dev/null
    echo "fetch-tree: 一時ファイルを書けなかった" >&2
    exit 4
  fi
fi
# 1 ページのときは dir（空文字）・tsvSha256 を payload に入れない（ページ経路でしか使わず、空文字の欄は転記で落ちて署名の再計算が毎回合わなくなる。ホストの TREE_SCHEMA でも任意）
if [ "${pages}" = "1" ]; then
  payload=$(printf '{"count":%d,"inputSha256":"%s","nodesSha256":"%s","optinSha256":"%s","pages":%d,"repo":"%s","structSha256":"%s","taskIdSha256":"%s"}' "${count}" "${input_sha}" "${nodes_sha}" "${optin_sha}" "${pages}" "${tree_repo}" "${struct_sha}" "${task_sha}")
else
  payload=$(printf '{"count":%d,"dir":"%s","inputSha256":"%s","nodesSha256":"%s","optinSha256":"%s","pages":%d,"repo":"%s","structSha256":"%s","taskIdSha256":"%s","tsvSha256":"%s"}' "${count}" "${out_dir}" "${input_sha}" "${nodes_sha}" "${optin_sha}" "${pages}" "${tree_repo}" "${struct_sha}" "${task_sha}" "${tsv_sha}")
fi
envelope=$(so_emit "${nonce}" "${payload}") \
  || { [ -z "${out_dir}" ] || { rm -f "${out_dir}/tree.tsv"; rmdir "${out_dir}" 2>/dev/null; }; echo "fetch-tree: 出力封筒を作れなかった（sha256sum / shasum が無い等）" >&2; exit 3; }

if [ "${pages}" = "1" ]; then
  out=$(printf '%s\n%s\n' "${rows}" "${envelope}")
else
  out=${envelope}
fi
# 上限は封筒を含む最終出力全体のバイト数で判定する（上限付近で封筒が切れて静かに壊れないため）。
out_bytes=$(printf '%s\n' "${out}" | wc -c | tr -d ' ')
if [ "${out_bytes}" -gt "${MAX_TSV_BYTES}" ]; then
  if [ -n "${out_dir}" ]; then rm -f "${out_dir}/tree.tsv"; rmdir "${out_dir}" 2>/dev/null; fi
  echo "fetch-tree: 出力が大きすぎる（${out_bytes} バイト > ${MAX_TSV_BYTES}）" >&2
  exit 7
fi
printf '%s\n' "${out}"
