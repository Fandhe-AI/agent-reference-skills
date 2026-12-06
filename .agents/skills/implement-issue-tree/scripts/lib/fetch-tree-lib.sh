#!/usr/bin/env bash
# fetch-tree-lib.sh — fetch-tree.sh の判定・ダイジェストだけを持つ関数（source 専用）
#
# ツリー取得の出力（ノードごとの TSV 行）から検査値を作る定義。ホスト（implement-issue-tree.src.js の treeRowDigestLine / treeNodesDigest）は
# 同じ定義を JavaScript で計算し直して照合する。定義を変えるときは両方と tests/fetch-tree-unit.test.mjs の表を同時に直す。
# 役割: GraphQL 一括取得のクエリ組み立て・応答の正規化 jq・バッチの切り出し（ft_gql_* / ft_batch_size）・structSha256（構造 5 欄だけ）・title の表示形（制御文字を半角スペースへ）・行ダイジェスト・nodesSha256・入力の束縛 inputSha256・
#       第 7 欄 optinTests（opt-in テスト宣言）の抽出・正規化の jq 定義と optinSha256・ページ分割（ft_page_*。大きなツリーの TSV を 1 回の出力に収まる単位に分ける）
# - 契約: exit せず、git・gh・ネットワークを呼ばない。結果は stdout と return 値。set -e / set -u / trap / exit は置かない。signed-output.sh（so_sha256）を先に source する
# - 互換: macOS（bash 3.2）と Linux。連想配列・mapfile・GNU 専用フラグを使わない
# 単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象。読み込み済み変数でのガードは置かない（環境から継承した変数で偽の関数が使われるのを防ぐ）。

# title の表示形を作る jq の定義。制御文字（U+0000〜U+001F・U+007F）を半角スペース 1 つに置換する。
# TSV の列区切り（タブ）と行区切り（改行）を title が壊さないための正規化で、NUL を正規表現に書かないよう
# explode / implode で行う。fetch-tree.sh の jq フィルタもこの定義を埋め込んで使う（実装を 1 つにする）。
FT_JQ_DISP='def disp: explode | map(if . < 32 or . == 127 then 32 else . end) | implode;'

# $1 の title を表示形にして stdout へ（改行を付けない）。
ft_title_display() {
  printf '%s' "$1" | jq -Rrj -s "${FT_JQ_DISP} disp"
}

# 第 7 欄 optinTests（opt-in テスト宣言）の抽出・正規化の jq 定義（fetch-tree.sh の jq フィルタが埋め込んで使う。宣言の仕様: references/optin-tests.md）。
# - 抽出: open ノードの本文の `<!-- optin-tests: <値> -->`（コードフェンス内も拾う）。値は前後の ASCII 空白・タブを除いた文字列。closed と宣言なしは `[]`
# - 前後の空白は正規表現ではなく optin_trim（explode した配列の線形走査）が落とす。`[ \t]*` を値の前後に置くと Oniguruma のバックトラックが爆発し、`sub("[ \t]+$"; "")` も二次時間になり得る
# - 正規化: タブは空白 1 つ。許可文字 [A-Za-z0-9 _./:=@+,-] に無い文字は 1 文字ずつ `?`（許可形式に一致せず必ず invalid = blocked。出力は ASCII の印字可能文字だけで JSON のエスケープが出ず、jq と JS が同じバイト列になる）
# - 上限（fail-closed。黙って切り詰めて valid にしない）: 1 値 300 文字超は先頭 299 文字 + `?`、20 件超は先頭 19 件 + `?`、1 ノードの値の合計 1,000 文字超は配列全体を `["?"]`
# - 閉じない宣言: 開始 `<!--[ \t]*optin-tests:` の後ろの同じ行に `-->` が無ければ値を出さず `["?"]`（書き損じで記録ゲートを静かに外さない）。split / explode だけの線形処理（optin_open）で、scan の前に判定して二次時間を避ける
FT_JQ_OPTIN='def optin_norm: explode | map(if . == 9 then 32 elif (. >= 48 and . <= 57) or (. >= 65 and . <= 90) or (. >= 97 and . <= 122) or . == 32 or . == 95 or . == 46 or . == 47 or . == 58 or . == 61 or . == 64 or . == 43 or . == 44 or . == 45 then . else 63 end) | implode;
def optin_trim: explode as $c | ($c | length) as $n | (first(range(0; $n) | select($c[.] != 32 and $c[.] != 9)) // $n) as $s | (first(range($n - 1; $s - 1; -1) | select($c[.] != 32 and $c[.] != 9)) // ($s - 1)) as $e | $c[$s:$e + 1] | implode;
def optin_cap: if length > 300 then .[:299] + "?" else . end;
def optin_head: explode as $c | ($c | length) as $n | (first(range(0; $n) | select($c[.] != 32 and $c[.] != 9)) // $n) as $s | $c[$s:$s + 12] == [111,112,116,105,110,45,116,101,115,116,115,58];
def optin_open: split("\n") | any(.[]; ((split("-->") | last) // "") | split("<!--") | .[1:] | any(.[]; optin_head));
def optin_total: if (map(length) | add // 0) > 1000 then ["?"] else . end;
def optin_list: if .state != "open" then [] elif (.body // "") | optin_open then ["?"] else [(.body // "") | scan("<!--[ \t]*optin-tests:([^\n]*?)-->") | .[0] | optin_trim | optin_norm | optin_cap] | if length > 20 then .[:19] + ["?"] else . end | optin_total end;'

# state は open / closed のみ。
ft_valid_state() {
  case "$1" in
    open | closed) return 0 ;;
  esac
  return 1
}

# 0 以上の整数（先頭ゼロは拒否。9 桁以内）。
ft_is_count() {
  case "$1" in
    '' | *[!0-9]*) return 1 ;;
    0) return 0 ;;
    0*) return 1 ;;
  esac
  [ "${#1}" -le 9 ]
}

# 取得した子の件数がそのノードの subIssuesTotal と一致するか。$1 = 期待、$2 = 実際。
ft_count_ok() {
  ft_is_count "$1" && ft_is_count "$2" && [ "$1" = "$2" ]
}

# GraphQL の一括取得（fetch-tree.sh の主経路）。親ごとのエイリアス p0・p1… に subIssues を並べ、1 回の問い合わせで複数の親の子を読む。
# - 1 回の問い合わせの上限: 親 FT_GQL_ALIASES 個・子の見込み合計 FT_GQL_NODES 件（本文を含むので応答の大きさを抑える。1 親は subIssues の 1 ページ 100 件まで）
# - クエリに直に埋めるのは検査済みの正の整数（親の番号）だけ。owner・name・ページ送りのカーソルは GraphQL 変数で渡す
FT_GQL_ALIASES=20
FT_GQL_NODES=100
FT_GQL_SUBS_FIELDS='pageInfo{hasNextPage endCursor}nodes{number state title body subIssuesSummary{total}}'

# $1 = root（ルートの属性とリポジトリ名つき・p0 の 1 件）/ children（$2 の番号を p0.. に並べる）/ cont（$2 の 1 件の続きのページ。変数 $c0）。stdout へクエリ文字列。
ft_gql_query() {
  local kind=$1 nums=${2-} n i=0 head body='' sel
  head='query($owner:String!,$name:String!'
  [ "${kind}" != cont ] || head="${head},\$c0:String!"
  head="${head}){repository(owner:\$owner,name:\$name){"
  case "${kind}" in
    root)
      is_uint "${nums}" || return 1
      body="p0:issue(number:${nums}){number state title body subIssuesSummary{total} repository{nameWithOwner} subIssues(first:100){${FT_GQL_SUBS_FIELDS}}}"
      ;;
    cont)
      is_uint "${nums}" || return 1
      body="p0:issue(number:${nums}){subIssues(first:100,after:\$c0){${FT_GQL_SUBS_FIELDS}}}"
      ;;
    children)
      sel="subIssues(first:100){${FT_GQL_SUBS_FIELDS}}"
      for n in ${nums}; do
        is_uint "${n}" || return 1
        body="${body}p${i}:issue(number:${n}){${sel}} "
        i=$((i + 1))
      done
      [ "${i}" -ge 1 ] || return 1
      ;;
    *) return 1 ;;
  esac
  printf '%s%s}}' "${head}" "${body}"
}

# GraphQL の応答を、親ごとの 1 行へ正規化する jq（引数 $nums = 親の番号の配列、$root = ルートの問い合わせか）。
# 行: 親番号 TAB hasNextPage TAB "c" + endCursor TAB リポジトリ名（root 以外は -）TAB 親自身の REST 形（root 以外は -）TAB 子の REST 形の配列（compact JSON）
# 子と親自身は REST の応答と同じ形 {number, state, title, body, sub_issues_summary:{total}} に写し、JQ_ROW（fetch-tree.sh）をそのまま使う。
# state は OPEN → open・CLOSED → closed だけを写し、ほかは error（小文字も通さない）。errors・data の欠落・null ノード・型の崩れは jq の error（= 呼び出し側は REST へ倒れる）
FT_JQ_GQL='def gstate: if . == "OPEN" then "open" elif . == "CLOSED" then "closed" else error("bad-state") end;
def gitem: if type == "object" and has("body") and (.subIssuesSummary | type) == "object" then {number, state: (.state | gstate), title, body, sub_issues_summary: {total: .subIssuesSummary.total}} else error("bad-node") end;
if (.errors // null) != null then error("errors") else . end
| .data.repository as $r | if ($r | type) != "object" then error("no-repo") else . end
| range(0; $nums | length) as $i | $r["p" + ($i | tostring)] as $p
| if ($p | type) != "object" or ($p.subIssues | type) != "object" or ($p.subIssues.nodes | type) != "array" or ($p.subIssues.pageInfo | type) != "object" or ($p.subIssues.pageInfo.hasNextPage | type) != "boolean" or ($p.subIssues.pageInfo.endCursor | type) != "string" and $p.subIssues.pageInfo.endCursor != null then error("bad-parent") else . end
| [($nums[$i] | tostring), ($p.subIssues.pageInfo.hasNextPage | tostring), "c" + ($p.subIssues.pageInfo.endCursor // ""), (if $root then ($p.repository.nameWithOwner | if type == "string" then . else error("bad-repo") end) else "-" end), (if $root then ($p | gitem | tojson) else "-" end), ([$p.subIssues.nodes[] | gitem] | tojson)] | join("\t")'

# カーソルの形（GraphQL の endCursor は base64 風。許可文字と長さで縛る）。
ft_gql_cursor_ok() {
  case "$1" in
    '' | *[!A-Za-z0-9+/=_-]*) return 1 ;;
  esac
  [ "${#1}" -le 200 ]
}

# $1 = 待ち行列（空白区切りの番号）、$2 = " 番号:総数 " の表。先頭から何個の親を 1 回の問い合わせへ入れるかを stdout へ（最低 1 個）。
ft_batch_size() {
  local n e w k=0 nodes=0
  for n in $1; do
    e=${2#*" ${n}:"}
    e=${e%% *}
    ft_is_count "${e}" || e=100
    w=${e}
    [ "${w}" -le 100 ] || w=100
    if [ "${k}" -ge 1 ] && { [ "${k}" -ge "${FT_GQL_ALIASES}" ] || [ $((nodes + w)) -gt "${FT_GQL_NODES}" ]; }; then break; fi
    k=$((k + 1))
    nodes=$((nodes + w))
  done
  printf '%s' "${k}"
}

# 行ダイジェストの行テキスト: number TAB parent TAB siblingIndex TAB state TAB subIssuesTotal TAB sha256hex(title)。
# $1..$5 = 各欄、$6 = title の表示形。stdout へ（改行なし）。sha256 を計算できなければ非ゼロ。
ft_row_digest_line() {
  local tsha tab
  tab=$(printf '\t')
  tsha=$(printf '%s' "$6" | so_sha256) || return 1
  printf '%s%s%s%s%s%s%s%s%s%s%s' "$1" "${tab}" "$2" "${tab}" "$3" "${tab}" "$4" "${tab}" "$5" "${tab}" "${tsha}"
}

# 標準入力の TSV（number TAB parent TAB siblingIndex TAB state TAB subIssuesTotal TAB title [TAB optinTests]）の nodesSha256 を stdout へ。
# 行ダイジェストの行を number の昇順（数値）に並べ、改行で連結（末尾改行なし）して SHA-256 を取る。並び順は検査対象にしない。第 7 欄 optinTests は
# この値に入れない（ft_optin_digest が別に束縛する）。欄の分割はタブを US（0x1f）へ変えてから行う: タブは IFS の空白文字で連続が 1 つに畳まれ、
# 空の title が詰められて 7 欄の分割がずれるため（title は表示形で制御文字を含まないので US は現れない）。
ft_nodes_digest() {
  local tab us num parent sib state total title optin lines line sorted tsv_us
  tab=$(printf '\t')
  us=$(printf '\037')
  lines=""
  tsv_us=$(tr '\t' '\037') || return 1
  while IFS="${us}" read -r num parent sib state total title optin || [ -n "${num}" ]; do
    [ -n "${num}" ] || continue
    line=$(ft_row_digest_line "${num}" "${parent}" "${sib}" "${state}" "${total}" "${title}") || return 1
    lines="${lines}${line}
"
  done <<<"${tsv_us}"
  [ -n "${lines}" ] || return 1
  sorted=$(printf '%s' "${lines}" | LC_ALL=C sort -t "${tab}" -k1,1n) || return 1
  printf '%s' "${sorted}" | so_sha256
}

# 標準入力の TSV の structSha256を stdout へ。title を除く 5 欄（number / parent / siblingIndex / state /
# subIssuesTotal）だけの行を number の昇順（数値）に並べ、改行で連結（末尾改行なし）して SHA-256 を取る。
# title の書き写し誤りと構造の誤りを分けて扱うための検査値（ホストの treeStructDigest と同じ定義）。
ft_struct_digest() {
  local tab us num parent sib state total title optin lines sorted tsv_us
  tab=$(printf '\t')
  us=$(printf '\037')
  lines=""
  tsv_us=$(tr '\t' '\037') || return 1
  while IFS="${us}" read -r num parent sib state total title optin || [ -n "${num}" ]; do
    [ -n "${num}" ] || continue
    lines="${lines}${num}${tab}${parent}${tab}${sib}${tab}${state}${tab}${total}
"
  done <<<"${tsv_us}"
  [ -n "${lines}" ] || return 1
  sorted=$(printf '%s' "${lines}" | LC_ALL=C sort -t "${tab}" -k1,1n) || return 1
  printf '%s' "${sorted}" | so_sha256
}

# 標準入力の TSV の optinSha256 を stdout へ。各行の「number TAB 第 7 欄（optinTests の compact JSON）」を number の昇順（数値）に並べ、
# 改行で連結（末尾改行なし）して SHA-256 を取る（ホストの treeOptinDigest と同じ定義。JS 側は `${number}\t${JSON.stringify(optinTests)}`）。
# 第 7 欄は FT_JQ_OPTIN が作る ASCII の JSON なので、このまま比較できる。本文由来の値を束縛する検査値で、title の不一致のように許容しない。
ft_optin_digest() {
  local tab us num parent sib state total title optin lines sorted tsv_us
  tab=$(printf '\t')
  us=$(printf '\037')
  lines=""
  tsv_us=$(tr '\t' '\037') || return 1
  while IFS="${us}" read -r num parent sib state total title optin || [ -n "${num}" ]; do
    [ -n "${num}" ] || continue
    lines="${lines}${num}${tab}${optin}
"
  done <<<"${tsv_us}"
  [ -n "${lines}" ] || return 1
  sorted=$(printf '%s' "${lines}" | LC_ALL=C sort -t "${tab}" -k1,1n) || return 1
  printf '%s' "${sorted}" | so_sha256
}

# タスク ID の抽出。ホストの TITLE_TASK_ID_RE（implement-issue-tree.src.js）と同じ定義の Oniguruma 版。
# タイトル先頭の `type(scope)!: ` と `[` / `【` の後ろのタスク ID（例: TASK-97-6）。依存の解決（兄弟のタスク ID 表）に使われる値で、
# title のダイジェスト不一致を許容する場合でも、ここは別に検査して書き写し誤りを許さない。定義を変えるときはホストと表を同時に直す。
# 空白は \s に頼らず明示した集合にする（Oniguruma の \s は U+0085 を含み U+FEFF を含まず、JS は逆。ホストの空白集合と一致させる）。
FT_TASK_ID_RE='^[ \t\n\r\f\v\x{00A0}\x{1680}\x{2000}-\x{200A}\x{2028}\x{2029}\x{202F}\x{205F}\x{3000}\x{FEFF}]*(?:[a-z]+(?:\([^()\n]{0,64}\))?!?:[ \t\n\r\f\v\x{00A0}\x{1680}\x{2000}-\x{200A}\x{2028}\x{2029}\x{202F}\x{205F}\x{3000}\x{FEFF}]*)?[\[【]?(?<id>[A-Z][A-Z0-9]{0,19}(?:-[0-9]{1,6}){1,4})(?=$|[ \t\n\r\f\v\x{00A0}\x{1680}\x{2000}-\x{200A}\x{2028}\x{2029}\x{202F}\x{205F}\x{3000}\x{FEFF}\]】:：])'

# 標準入力の TSV の taskIdSha256 を stdout へ。各行の「number TAB タスク ID（無ければ空）」を number の昇順（数値）に並べ、
# 改行で連結（末尾改行なし）して SHA-256 を取る。title の他の部分の書き写し誤りは見ず、依存解決に効く ID だけを束縛する。
ft_task_id_digest() {
  local lines
  lines=$(jq -Rrs --arg re "${FT_TASK_ID_RE}" '
    split("\n") | map(select(length > 0) | split("\t"))
    | map({n: (.[0] | tonumber), id: (((.[5] // "") | capture($re) | .id) // "")})
    | sort_by(.n) | map("\(.n)\t\(.id)") | join("\n")') || return 1
  [ -n "${lines}" ] || return 1
  printf '%s' "${lines}" | so_sha256
}

# 入力の束縛: sha256("fetch-tree\n" + root + "\n" + repo)（repo 未指定は空文字）。$1 = root、$2 = repo。
ft_input_sha() {
  printf 'fetch-tree\n%s\n%s' "$1" "$2" | so_sha256
}

# --page の封筒の入力の束縛: sha256("fetch-tree-page\n" + tree.tsv 全体の SHA-256 + "\n" + ページ番号)。
# $1 = tsvSha256、$2 = ページ番号。ホストの treePageInputSha256 と同じ定義。
ft_page_input_sha() {
  printf 'fetch-tree-page\n%s\n%s' "$1" "$2" | so_sha256
}

_ft_posint() {
  case "$1" in
    '' | *[!0-9]* | 0*) return 1 ;;
  esac
  [ "${#1}" -le 9 ]
}

# ページ分割の詰め方（ft_page_count と ft_page_slice で共通）: 標準入力の TSV 行を貪欲に詰める。
# 1 行のバイト数は「行の長さ + 改行 1」。次の行を足すとページ上限を超えるなら次のページへ回す。
# 1 行だけでページ上限を超える場合は、その行だけで 1 ページにする。LC_ALL=C の awk でバイト数を数える
# （BSD awk / GNU awk / mawk で動く書き方だけを使う）。$1 = ページ上限（バイト）、$2 = 出力するページ（0 なら総数を出す）。
_ft_paginate() {
  LC_ALL=C awk -v pb="$1" -v want="$2" '
    { cost = length($0) + 1
      if (cur > 0 && cur + cost > pb) { page++; cur = 0 }
      if (page == 0) page = 1
      cur += cost
      if (want > 0 && page == want) print $0 }
    END { if (want == 0) { if (page == 0) exit 1; print page } }'
}

# 標準入力の TSV 行をページ上限 $1 バイトで詰めたときのページ数を stdout へ。空入力は非 0。
ft_page_count() {
  _ft_posint "$1" || return 2
  _ft_paginate "$1" 0
}

# 同じ詰め方で $2 番目（1 始まり）のページの行だけを stdout へ。範囲外（行が 1 つも無い）は非 0。
ft_page_slice() {
  local out
  _ft_posint "$1" && _ft_posint "$2" || return 2
  out=$(_ft_paginate "$1" "$2"; echo x) || return 1
  [ "${out}" != "x" ] || return 1
  printf '%s' "${out%x}"
}

# ページ用ディレクトリの名前の形だけを検査する（ファイルシステムは見ない）。絶対パス・許可文字集合 [A-Za-z0-9._/-]
# （_ は macOS の TMPDIR に現れる）・basename が iit-tree. で始まる。
ft_page_dir_name_ok() {
  case "$1" in
    /*) ;;
    *) return 1 ;;
  esac
  case "$1" in
    *[!A-Za-z0-9._/-]*) return 1 ;;
    */../* | */.. | */./* | */.) return 1 ;;
  esac
  case "${1##*/}" in
    iit-tree.?*) return 0 ;;
  esac
  return 1
}

# --page / --release に渡された --dir の検証。名前の形に加え、ディレクトリで、シンボリックリンクでなく、
# 自分の所有で、中身が tree.tsv のみ（空も可）であること。パスの写し間違いで他のディレクトリを読み・消さないための防御。
ft_is_page_dir() {
  local ls_out
  ft_page_dir_name_ok "$1" || return 1
  [ -d "$1" ] && [ ! -L "$1" ] && [ -O "$1" ] || return 1
  ls_out=$(ls -A "$1" 2>/dev/null) || return 1
  case "${ls_out}" in
    '' | tree.tsv) return 0 ;;
  esac
  return 1
}

# --dir が検証に落ちた理由を固定語彙 1 語で stdout へ返す（通るときは空）。ft_is_page_dir と同じ条件を同じ順で見る（許可条件は緩めない）。
#   name = 名前の形が不正 / type = ディレクトリでない・シンボリックリンク・他所有 / extra:N = tree.tsv 以外の項目が N 件ある（作業ファイルの混入の診断）。
# 出力は件数だけ。項目の名前と中身は未信頼の値なので出さない。件数は find の 1 項目 1 文字（改行入りの名前でも 1 件）で数える。
ft_page_dir_problem() {
  local n
  ft_page_dir_name_ok "$1" || { printf 'name'; return 0; }
  { [ -d "$1" ] && [ ! -L "$1" ] && [ -O "$1" ]; } || { printf 'type'; return 0; }
  n=$(find "$1" -mindepth 1 -maxdepth 1 ! -name tree.tsv -exec printf x \; 2>/dev/null | wc -c | tr -d ' ') || n=0
  case "${n}" in
    '' | 0) return 0 ;;
  esac
  printf 'extra:%s' "${n}"
}
