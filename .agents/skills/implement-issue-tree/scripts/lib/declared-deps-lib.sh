#!/usr/bin/env bash
# declared-deps-lib.sh — declared-deps.sh の jq フィルタと入力検証だけを持つ定義（source 専用）
#
# 役割: 1) イシュー本文から依存宣言を抽出する jq フィルタ（dd_filter）、2) gh api rate_limit の jq（DD_RATE_LIMIT_JQ・core と graphql の 2 軸）と GraphQL 一括取得のクエリ・包み（dd_gql_query・dd_gql_jq）、
#       3) 番号の並び・リポジトリ・兄弟のタスク ID の表の検証関数
# - スクリプトに置く理由: プロンプトで転記するとバックスラッシュが半減し（`\\b` が `\b` になる）、判定が黙って壊れる。run-verified.sh のハッシュで内容を固定する
# - エスケープ: フィルタは引用符つきヒアドキュメント（<<'JQ'）で置く。書いたバックスラッシュがそのまま jq（gojq）の文字列リテラルになる。基準の文字列との一致は tests/declared-deps-script.test.mjs が固定する
# - フィルタは単一引用符・バッククォート・\uXXXX を含まない（\uXXXX は実行前に文字へ戻され引用が壊れる）。変更は dd_filter の出力で確かめる
# - 兄弟のタスク ID の表は jq のリテラルとして途中に埋め込む（gh api --jq は --argjson を持たない）。dd_valid_table が許した文字だけなので引用符・バックスラッシュは入らない
# - HTML コメント `<!-- … -->`（複数行可）は抽出前に除く。中は構文として解釈せず `-->` だけを探し、行は空行として扱う。フェンス内・引用行・インラインコード内の `<!--` は開始にしない。閉じないコメントは末尾まで除く（error にするとツリー全体が止まるため）
# - 文字位置は split と文字単位のスライスで求める（index / indices はバイト単位と文字単位が jq の版で食い違い得る）
# - 契約: exit せず、git・gh・ネットワークを呼ばない。結果は stdout と return 値。set -e / set -u / trap / exit は置かない
# - 互換: macOS（bash 3.2）と Linux。連想配列・mapfile・GNU 専用フラグを使わない。bash 3.2 は $( ) 内のヒアドキュメントを誤読するので read -d '' で読む
# 単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象。読み込み済み変数でのガードは置かない（環境から継承した変数で偽の関数が使われるのを防ぐ）。

# フィルタの前半（表のリテラルの直前まで）。1 行が 1 つの def で、行を半角スペースでつないだものが jq の入力になる。
IFS= read -r -d '' DD_JQ_HEAD <<'JQ' || true
{number: .number, deps: (def refs: [scan("#([0-9]+)") | .[0] | tonumber];
def run: "(#[0-9]+(?:(?:[ \t,、/]|and|および|及び)+#[0-9]+)*)";
def inline: gsub("(?i)(?:\\b(?:not|no longer|never)\\b|n\\x27t)(?:[ \t]+[A-Za-z]+)?[ \t]+(?:depends on|blocked by)[ \t]*:?[ \t]*" + run; "") | [scan("(?i)(?:depends on|blocked by)[ \t]*:?[ \t]*" + run) | .[0] | refs[]];
def neg: test("(?i)関連|参考|参照|任意|なし|不要|\\b(related|see also|optional|none|no longer|not|never|unnecessary)\\b|n\\x27t");
def fenceof: (capture("^[ ]{0,3}(?<f>\\x60{3,}|~{3,})") | .f) // null;
def codespans: . as $s | [match("\\x60+"; "g") | {o: .offset, l: .length}] as $r
| def go($i): if $i >= ($r | length) then []
else (first(range($i + 1; $r | length) | select($r[.].l == $r[$i].l)) // null) as $j
| if $j == null then go($i + 1) else [[$r[$i].o, $r[$j].o + $r[$j].l]] + go($j + 1) end end;
go(0);
def stripcode: . as $s | codespans as $c | reduce ($c | reverse[]) as $x ($s; .[:$x[0]] + ($s[$x[0]:$x[1]] | gsub("[^\n]"; "")) + .[$x[1]:]);
def maskcode: . as $s | codespans as $c | reduce ($c | reverse[]) as $x ($s; .[:$x[0]] + ($s[$x[0]:$x[1]] | gsub("[^\n]"; " ")) + .[$x[1]:]);
def uncomment($pre; $post; $from): . as $l | ($pre | length) as $n | ($pre + $l + "\n" + $post | maskcode | .[$n:$n + ($l | length)]) as $m | ($m[$from:] | split("<!--")) as $p | if ($p | length) < 2 then {t: $l, open: false}
else ($from + ($p[0] | length)) as $i | ($l[$i + 4:] | split("-->")) as $q
| if ($q | length) < 2 then {t: $l[:$i], open: true}
else ($i + 4 + ($q[0] | length) + 3) as $e | ($l[:$i] + $l[$e:]) | uncomment($pre; $post; $i) end end;
def ahead($L; $k): (first(range($k + 1; $L | length) | select($L[.] | sub("\r$"; "") | test("^[ ]{0,3}>|^[ \t]*$|^[ ]{0,3}#{1,6}([ \t]|$)|^[ \t]*(?:[-*+]|[0-9]+[.)])[ \t]|^[ ]{0,3}(?:\\x60{3,}|~{3,})"))) // ($L | length)) as $e | [$L[$k + 1:$e][] | sub("\r$"; "")] | join("\n");
def cu(pre; post): . as $l | if contains("<!--") | not then {t: $l, open: false} else uncomment(pre; post; 0) end;
def bound: test("^[ ]{0,3}#{1,6}([ \t]|$)|^[ \t]*(?:[-*+]|[0-9]+[.)])[ \t]");
def linehead: [scan("^[ \t]*(?:(?:[-*+]|[0-9]+[.)])[ \t]+)?(?:\\[[ xX]\\][ \t]+)?" + run) | .[0] | refs[]];
def idend: "(?:[^A-Za-z0-9_-]|$)";
def sibpat($id): "(?:前の?工程|前段)[ \t]*[（(][ \t]*" + $id + "[ \t]*[）),、]"
+ "|(?:^|[^A-Za-z0-9_-])" + $id + "[ \t]*[）)]?[ \t]*(?:の(?:結果|成果物|成果|実装|出力|内容)?を(?:踏まえ|前提|受け)|を(?:踏まえ|前提)|の(?:完了)?後|(?:完了|マージ)後|が(?:完了|マージ)(?:して|した|され))"
+ "|(?i:after|depends on|blocked by|builds on|requires)[ \t]+" + $id + idend;
def sibhead($id): "^[ \t]*(?:(?:[-*+]|[0-9]+[.)])[ \t]+)?(?:\\[[ xX]\\][ \t]+)?" + $id + idend;
def prevword: test("前の?工程(?:[ \t]*$|[ \t]*[^ \t（(])");
def sibrefs($me; $insec; $prev): . as $t | if ($me.s | length) == 0 or ($t | neg) then [] else
[$me.s[] | select(. as $e | $t | test(sibpat($e[0]) + (if $insec then "|" + sibhead($e[0]) else "" end))) | .[1]] as $hit
| $hit + (if $prev and $me.p > 0 and ($t | prevword) then [$me.p] else [] end) end;
def extract($t): (if .in and ($t | neg | not) then .d += ($t | linehead) else . end) | .d += ($t | inline) | .in as $insec | .me as $me | .d += ($t | sibrefs($me; $insec; true));
def flush: if (.buf | length) == 0 then . else (.buf | join("\n") | stripcode | split("\n")) as $ls | reduce $ls[] as $t (.; extract($t)) | .buf = [] end;
def classify($l): if ($l | test("^[ ]{0,3}>")) or ($l | test("^[ \t]*$")) then flush
elif ($l | test("^[ ]{0,3}#{1,6}([ \t]|$)")) then flush
| .in = ($l | stripcode | test("^[ ]{0,3}#{1,6}[ \t]*(依存|依存関係|前提|Depends on|Dependencies|Blocked by)[ \t]*:?[ \t]*$"; "i"))
| .d += ($l | stripcode | inline)
| .me as $me | .d += ($l | stripcode | sibrefs($me; false; false))
elif ($l | test("^[ \t]*(?:[-*+]|[0-9]+[.)])[ \t]")) then flush | .buf = [$l]
else .buf += [$l] end;
.number as $self |
JQ
# フィルタの後半（表のリテラルの直後から）。最後の行は sig を計算する式（{number, deps} に .sig を足す。
# 各項を法 1000000007 で丸め、jq（倍精度）・gojq・JavaScript の整数演算が一致する範囲に収める。ホストが declaredDepsChecksum で照合する）。
IFS= read -r -d '' DD_JQ_TAIL <<'JQ' || true
as $T | ($T.n[($self | tostring)] // [null, 0]) as $nn
| {s: [($T.f[$nn[0] // ""] // [])[] | select(.[1] != $self)], p: ($nn[1] // 0)} as $me |
(.body // "") | split("\n") as $L
| (reduce range(0; $L | length) as $k ({in: false, fence: null, cmt: false, buf: [], d: [], me: $me};
($L[$k] | sub("\r$"; "")) as $l | (.buf | join("\n") + "\n") as $pre
| ($l | fenceof) as $f
| if .cmt then
(if ($l | contains("-->")) then ($l | split("-->")) as $q | .cmt = false | ($l[($q[0] | length) + 3:] | cu($pre; ahead($L; $k))) as $u | classify($u.t) | .cmt = $u.open else flush end)
elif .fence != null then
(if $f != null and ($f[0:1] == .fence[0:1]) and (($f | length) >= (.fence | length)) and ($l | test("^[ ]{0,3}[\\x60~]+[ \t]*$")) then .fence = null else . end)
elif $f != null then flush | .fence = $f
elif ($l | test("^[ ]{0,3}>")) or ($l | test("^[ \t]*$")) then flush
else ($l | cu(if $l | bound then "" else $pre end; ahead($L; $k))) as $u | classify($u.t) | .cmt = $u.open
end) | flush)
| .d | map(select(. > 0)) | unique)} |
.sig = ((((.number * 7919) % 1000000007) + ([.deps | to_entries[] | (((.key + 1) * .value * 104729) % 1000000007)] | add // 0)) % 1000000007)
JQ
# 改行を半角スペースに置き換える（行末の改行 1 つは取り除く）
DD_JQ_HEAD=${DD_JQ_HEAD//$'\n'/ }
DD_JQ_HEAD=${DD_JQ_HEAD% }
DD_JQ_TAIL=${DD_JQ_TAIL//$'\n'/ }
DD_JQ_TAIL=${DD_JQ_TAIL% }

# gh api rate_limit の core 枠と graphql 枠を読む jq。残量の少ない軸を {remaining, resetAt, waitSeconds} で出す（単一引用符・バックスラッシュを含まない）。
# どちらかが 0 なら 0 の軸のうち復帰が最も遅いもの（待たせる先）、そうでなければ remaining が最小の軸（同数なら復帰の早い方）。
# shellcheck disable=SC2034  # source 元（declared-deps.sh）が使う
DD_RATE_LIMIT_JQ='.resources | [.core, .graphql] as $a | (([$a[] | select(.remaining == 0)] | sort_by(.reset) | .[-1]) // ($a | sort_by([.remaining, .reset]) | .[0])) | {remaining, resetAt: (.reset | todate), waitSeconds: ([.reset - now, 0] | max | ceil)}'

# 本文の一括取得（GraphQL のエイリアス i<N>: issue(number:N)）。$1 = dd_valid_numbers を通した番号のカンマ区切り。クエリを stdout へ（owner・name は変数で渡す）。
dd_gql_query() {
  local n body=''
  local IFS=,
  # shellcheck disable=SC2086  # 数字とカンマだけと確かめたあとの意図した単語分割
  for n in $1; do body="${body}i${n}:issue(number:${n}){number body} "; done
  printf 'query($owner:String!,$name:String!){repository(owner:$owner,name:$name){%s}}' "${body}"
}

# 一括取得の応答から、番号の並びの順に dd_filter を適用する jq（gh api --jq へ渡す。gojq で評価され、フィルタ本体は 1 件ずつの取得と同じ文字列）。
# 先に全エイリアスを検査し、errors・data の欠落・null の issue・番号の不一致・body の型の崩れが 1 件でもあれば出力を始めずに error にする（呼び出し側は 1 件ずつの取得へ倒れる）。
# $1 = 番号のカンマ区切り、$2 = 兄弟のタスク ID の表（dd_filter と同じ）。包みに単一引用符・バックスラッシュ・\uXXXX を入れない。
dd_gql_jq() {
  printf '%s%s%s %s %s' \
    'if (.errors // null) != null then error("errors") else . end | .data.repository as $dd_r | [' "$1" '] as $dd_ns | if ($dd_r | type) != "object" or ([$dd_ns[] | . as $dd_n | $dd_r["i" + ($dd_n | tostring)] | select((type == "object" and has("body") and .number == $dd_n and ((.body | type) == "string" or (.body | type) == "null")) | not)] | length) > 0 then error("bad") else . end | $dd_ns[] | . as $dd_n | $dd_r["i" + ($dd_n | tostring)] |' \
    "$(dd_filter "$2")" ''
}

# 兄弟のタスク ID の表がないときの既定
# shellcheck disable=SC2034  # source 元が使う
DD_EMPTY_TABLE='{"f":{},"n":{}}'
# 表の長さの上限（Linux の 1 引数の上限 128 KiB に収める）
DD_TABLE_MAX=120000
# 1 回に依頼できる番号の数の上限（ホストの DECLARED_DEPS_CHUNK_SIZE は 40）
DD_NUMBERS_MAX=100

# 入力の束縛: sha256("declared-deps\n" + numbers + "\n" + repo + "\n" + table)（末尾に改行なし。ホストの declaredDepsInputSha256 と同じ定義）。
# $1 = --numbers、$2 = --repo（省略は空）、$3 = --table（省略は空）。検証済みの値だけを渡す（区切りの改行が値に現れず境界が曖昧にならない）。so_sha256 は lib/signed-output.sh。
dd_input_sha() {
  printf 'declared-deps\n%s\n%s\n%s' "$1" "$2" "$3" | so_sha256
}

# $1 = 兄弟のタスク ID の表（JSON）を埋め込んだ完全なフィルタを stdout へ（改行なし）。表は dd_valid_table を通したものだけを渡すこと。
dd_filter() {
  printf '%s %s %s' "${DD_JQ_HEAD}" "$1" "${DD_JQ_TAIL}"
}

# 番号のカンマ区切り（正の整数・重複なし・1〜DD_NUMBERS_MAX 個・各 10 桁以内・先頭ゼロなし）。
dd_valid_numbers() {
  local csv=$1 n count=0 seen=","
  case "${csv}" in
    '' | *[!0-9,]* | ,* | *, | *,,*) return 1 ;;
  esac
  local IFS=,
  # shellcheck disable=SC2086  # 数字とカンマだけと確かめたあとの意図した単語分割
  set -- ${csv}
  for n in "$@"; do
    case "${n}" in
      0* | '') return 1 ;;
    esac
    [ "${#n}" -le 10 ] || return 1
    case "${seen}" in *",${n},"*) return 1 ;; esac
    seen="${seen}${n},"
    count=$((count + 1))
  done
  [ "${count}" -ge 1 ] && [ "${count}" -le "${DD_NUMBERS_MAX}" ]
}

# OWNER/REPO の形式（ホストの REPO_SLUG_RE と同じ厳格さ）。owner は英数字とハイフン・先頭末尾ハイフン不可・1〜39 文字、
# repo は先頭がハイフン以外の英数字 . _ で . と .. だけは不可・1〜100 文字
dd_valid_repo() {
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

# 兄弟のタスク ID の表（ホストの siblingTaskTableFor が作る形）: {"f":{"<親番号>":[["<ID>",<番号>],…],…},"n":{"<番号>":["<親番号>",<前の工程の番号>],…}}
# ID は英大文字で始まり英大文字・数字の並びに「-数字」が 1 つ以上続く形だけを受理する（フィルタへ埋め込める文字を限る）。空白・改行・エスケープは許さない。
dd_valid_table() {
  local t=$1 id entry list fam node re
  [ -n "${t}" ] && [ "${#t}" -le "${DD_TABLE_MAX}" ] || return 1
  id='[A-Z][A-Z0-9]*(-[0-9]+)+'
  entry='[[]"'"${id}"'",[0-9]+[]]'
  list='[[]'"${entry}"'(,'"${entry}"')*[]]'
  fam='"[0-9]+":'"${list}"
  node='"[0-9]+":[[]"[0-9]+",[0-9]+[]]'
  re='^[{]"f":[{]('"${fam}"'(,'"${fam}"')*)?[}],"n":[{]('"${node}"'(,'"${node}"')*)?[}][}]$'
  [[ ${t} =~ ${re} ]]
}
