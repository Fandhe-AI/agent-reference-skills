#!/usr/bin/env bash
# trim-verify.sh <TARGET>... [--base BASE] / <TARGET> [BASE]: 整理の差分がコメントだけであることを検証する（読み取り専用）。
# - TARGET: リポジトリルート相対のパス（複数可）。BASE: 作業前のコミット（既定 HEAD。形式と存在を確かめる）
# - 引数: --base があれば位置引数はすべて TARGET。無ければ 1 個は TARGET、2 個は旧形式の `TARGET BASE`、3 個以上は誤り
# - 見ること: TARGET 外・未追跡・追加削除改名がないこと、コメントと空行を除いたコードが BASE と一致すること、
#   変更ファイルの構文（py・sh・bash・js・mjs・cjs・rb・php）、削除行のディレクティブ・doctest・保護語
# - 要目視に数えるもの: ソース以外の変更・構文検査の未実行・全行コメントのファイル・複数行文字列の疑い・削除行のセキュリティ語
#   （行は `ファイル:行: 検出語` で列挙し、本文は出さない）・Ruby の % リテラル・
#   .jsx/.tsx で JSX らしい行があるファイルの // 行の変更・C 系の行末 \ の // 行・
#   __doc__・typer・click・clap の印があるファイルの doc の変更
# - 終了コード: 0 OK / 1 NG / 2 使い方の誤り・検査失敗 / 3 NG なし・要目視あり（OK とは言わない）。優先は 2 > 1 > 3 > 0
# 限界: 照合は行頭記法による近似で、構文解析ではない。OK でも全差分を目視する。保証しないこと: references/trim-mode.md の一覧
set -u
SELF="${BASH_SOURCE[0]}"; case "${SELF}" in */*) SELF="${SELF%/*}" ;; *) SELF="." ;; esac
HERE="$(cd "${SELF}" && pwd)" || { echo "エラー: スクリプトの場所を解決できない" >&2; exit 2; }
AWK="${HERE}/comment-scan.awk"
# shellcheck source=trim-lib.sh
source "${HERE}/trim-lib.sh" || { echo "エラー: trim-lib.sh を読めない" >&2; exit 2; }

USAGE="使い方: trim-verify.sh <TARGET>... [--base BASE]（旧形式: <TARGET> [BASE]）"
TARGETS=(); nt=0; BASE="HEAD"; have_base=0
while [ "$#" -gt 0 ]; do
  if [ "$1" = "--base" ]; then
    { [ "${have_base}" -eq 0 ] && [ "$#" -ge 2 ]; } || { echo "${USAGE}" >&2; exit 2; }
    BASE="$2"; have_base=1; shift 2
  else
    TARGETS[nt]="$1"; nt=$((nt + 1)); shift
  fi
done
if [ "${have_base}" -eq 0 ]; then
  [ "${nt}" -le 2 ] || { echo "${USAGE}。TARGET を複数渡すときは --base を付ける" >&2; exit 2; }
  if [ "${nt}" -eq 2 ]; then BASE="${TARGETS[1]}"; TARGETS=("${TARGETS[0]}"); nt=1; fi
fi
[ "${nt}" -ge 1 ] || { echo "${USAGE}" >&2; exit 2; }
for t in "${TARGETS[@]}"; do trim_validate_target "${t}" || exit 2; done
trim_validate_base "${BASE}" || exit 2
[ -r "${AWK}" ] || { echo "エラー: ${AWK} が読めない" >&2; exit 2; }
trim_awk_selftest "${AWK}" || { echo "エラー: 補助 awk の自己テストに失敗。停止する" >&2; exit 2; }
top="$(git rev-parse --show-toplevel)" || { echo "エラー: git リポジトリ内で実行する" >&2; exit 2; }
cd "${top}" || exit 2
sha="$(git rev-parse --verify --quiet "${BASE}^{commit}")" || { echo "エラー: BASE がコミットとして解決できない: ${BASE}" >&2; exit 2; }
tmp="$(mktemp -d "${TMPDIR:-/tmp}/trim-verify.XXXXXX")" || exit 2
trap 'rm -rf -- "${tmp}"' EXIT

ng=0; fail=0; rev=0; okc=0
note_ng() { echo "NG: $*"; ng=$((ng + 1)); }
note_rev() { echo "要目視: $*"; rev=$((rev + 1)); }
note_fail() { echo "検査失敗: $*" >&2; fail=$((fail + 1)); }

# 第 1 引数: 出力ファイル（"状態 TAB パス" の行）、第 2 引数: 1 なら除外対象のパスを落とす。残りは pathspec。
# 追跡済みの変更は BASE と作業ツリーの比較（BASE..HEAD のコミット済みの変更も含む）、未追跡は ls-files で拾う。
change_list() {
  local out="$1" filter="$2" meta omode nmode st p; shift 2
  git diff --raw -z --no-renames --no-ext-diff "${sha}" -- "$@" > "${tmp}/ch.raw" || return 1
  : > "${out}"
  while IFS= read -r -d '' meta && IFS= read -r -d '' p; do
    if [ "${filter}" = 1 ] && trim_is_excluded "${p}"; then continue; fi
    read -r omode nmode _ _ st <<< "${meta#:}"
    if [ "${st}" = "M" ] && [ "${omode}" != "${nmode}" ]; then st="MODE"; fi
    printf '%s\t%s\n' "${st}" "${p}" >> "${out}"
  done < "${tmp}/ch.raw"
  git ls-files --others --exclude-standard -z -- "$@" > "${tmp}/un.raw" || return 1
  while IFS= read -r -d '' p; do
    if [ "${filter}" = 1 ] && trim_is_excluded "${p}"; then continue; fi
    printf '??\t%s\n' "${p}" >> "${out}"
  done < "${tmp}/un.raw"
}
change_list "${tmp}/all" 0 || { echo "検査失敗: git diff か git ls-files が異常終了" >&2; exit 2; }
change_list "${tmp}/in" 1 "${TARGETS[@]}" || { echo "検査失敗: git diff か git ls-files（TARGET 内）が異常終了" >&2; exit 2; }
LC_ALL=C sort "${tmp}/all" > "${tmp}/all.s" && LC_ALL=C sort "${tmp}/in" > "${tmp}/in.s" \
  && LC_ALL=C comm -23 "${tmp}/all.s" "${tmp}/in.s" > "${tmp}/out" || { echo "検査失敗: 状態の比較が異常終了" >&2; exit 2; }
while IFS="$(printf '\t')" read -r xy p; do note_ng "TARGET 外か除外対象の変更・未追跡: ${p}"; done < "${tmp}/out"

mods=(); nm=0
while IFS="$(printf '\t')" read -r xy p; do
  case "${xy}" in
    M) mods[nm]="${p}"; nm=$((nm + 1)) ;;
    MODE) note_ng "ファイルモードが変わっている（実行ビット等）: ${p}" ;;
    *) note_ng "追加・削除・型変更・未追跡がある (${xy}): ${p}" ;;
  esac
done < "${tmp}/in"
if [ "${nm}" -eq 0 ]; then
  [ "${ng}" -eq 0 ] || { echo "検証 NG"; exit 1; }
  echo "検査失敗: 差分が無い。検証対象なし" >&2; exit 2
fi

# 構文検査。0 通過 / 1 失敗（検査器の終了コードは 1 に丸める）/ 8 対象外の拡張子 / 9 検査器なし
syntax() {
  local tool
  case "$1" in
    py) tool=python3 ;; sh|bash) tool="${BASH}" ;; js|mjs|cjs) tool=node ;; rb) tool=ruby ;; php) tool=php ;;
    *) return 8 ;;
  esac
  command -v "${tool}" >/dev/null 2>&1 || return 9
  case "$1" in
    py) python3 -c 'import ast,sys; ast.parse(open(sys.argv[1],"rb").read())' "$2" ;;
    sh|bash) "${BASH}" -n "$2" ;;
    js|mjs|cjs) node --check "$2" ;;
    rb) ruby -c "$2" ;;
    php) php -l "$2" ;;
  esac >/dev/null 2>&1 && return 0
  return 1
}
# 要目視にする疑い（awk が追わないもの）。0 疑いあり（理由は hint_why）/ 1 なし / 2 以上 検査失敗
# 全言語で awk の hint（引用符の内側で終わる行・追えないヒアドキュメント・Ruby の % リテラル・C 系の行末 \ の //）を見て、
# 言語別の文法のパターンも足す。hint の 1:行,… は BASE の物理行で、読めない形は行番号なしの文面にする（要目視なのは同じ）。
hint_why=""
multiline_hint() {
  local h r l at="" re='^1:([0-9]+(,[0-9]+)*)(;([0-9]+))?$'
  hint_why=""
  h="$(LC_ALL=C awk -v mode=hint -v name="x.$1" -f "${AWK}" "$2")" || return 2
  case "${h}" in *pct*) hint_why="${hint_why}Ruby の % リテラルの疑い（行をまたぐ文字列。中のコメント風の行の変更を差分で確かめる）。" ;; esac
  case "${h}" in *bs*) hint_why="${hint_why}行末が \\ の // コメントの疑い（次の行を巻き込む。消すと次の行が有効になる）。" ;; esac
  case "${h}" in
    1*|*$'\n'1*)
      while IFS= read -r l; do
        if [[ "${l}" =~ ${re} ]]; then
          at="（BASE の行: ${BASH_REMATCH[1]}"
          [ -z "${BASH_REMATCH[4]:-}" ] || at="${at} ほか ${BASH_REMATCH[4]} 行"
          at="${at}）"
        fi
      done <<< "${h}"
      hint_why="${hint_why}複数行文字列・ヒアドキュメントの疑い${at}。コメント風の行の変更を差分で確かめる。" ;;
  esac
  [ -z "${hint_why}" ] || return 0
  r=0
  case "$1" in
    rb|php) grep -qE '<<[-~]?["'"'"']?[A-Za-z_]' "$2" || r=$? ;;
    java|kt|swift|cs) grep -qF '"""' "$2" || r=$? ;;
    rs) grep -qE '(^|[^A-Za-z0-9_])r#*"' "$2" || r=$? ;;
    *) return 1 ;;
  esac
  [ "${r}" -eq 0 ] && hint_why="複数行文字列・ヒアドキュメントの疑い。コメント風の行の変更を差分で確かめる。"
  return "${r}"
}
# .jsx/.tsx: JSX らしい行（<Tag・<>・</>）があるのに // 行を変更したか。JSX のテキストの // はコメントではない。0 疑いあり / 1 なし / 2 以上 失敗
jsx_hint() {
  local d rc=0
  grep -qE '(^|[^A-Za-z0-9_])(<[A-Za-z]|<>|</>)' "$2" || rc=$?
  [ "${rc}" -le 1 ] || return 2
  [ "${rc}" -eq 0 ] || return 1
  d="$(git diff -U0 --no-color --no-ext-diff "${sha}" -- "$1")" || return 2
  rc=0; printf '%s\n' "${d}" | grep -qE '^[-+][[:space:]]*//' || rc=$?
  [ "${rc}" -le 1 ] || return 2
  return "${rc}"
}

srcs=(); ns=0
for f in "${mods[@]}"; do
  if [[ ! "${f}" =~ \.(${TRIM_EXT})$ ]]; then note_rev "${f}（ソース以外。差分を目視で確かめる）"; continue; fi
  ext="${BASH_REMATCH[1]}"; srcs[ns]="${f}"; ns=$((ns + 1))
  base="${tmp}/base.${ext}"; wf="./${f}"
  git show "${sha}:${f}" > "${base}" 2>/dev/null || { note_fail "git show が失敗: ${f}"; continue; }
  LC_ALL=C awk -v mode=strip -v name="${f}" -f "${AWK}" "${base}" > "${tmp}/sb" || { note_fail "awk が失敗: ${f}"; continue; }
  LC_ALL=C awk -v mode=strip -v name="${f}" -f "${AWK}" -- "${wf}" > "${tmp}/sn" || { note_fail "awk が失敗: ${f}"; continue; }
  cmp -s "${tmp}/sb" "${tmp}/sn"; rc=$?
  if [ "${rc}" -gt 1 ]; then note_fail "cmp が失敗: ${f}"; continue; fi
  if [ "${rc}" -eq 1 ]; then note_ng "コード行に差分がある: ${f}"; continue; fi
  if [ ! -s "${tmp}/sb" ]; then note_rev "${f}（コード行が 0 行。全行コメントのファイルか。差分を目視で確かめる）"; continue; fi
  syntax "${ext}" "${wf}"; rn=$?
  if [ "${rn}" -eq 1 ]; then
    syntax "${ext}" "${base}"; rb=$?
    if [ "${rb}" -eq 0 ]; then note_ng "変更後に構文エラーになる（変更前は通る）: ${f}"; continue; fi
    note_rev "${f}（構文検査が変更前でも失敗。検査不能）"; continue
  elif [ "${rn}" -eq 9 ]; then note_rev "${f}（構文検査を未実行。検査器が無い）"; continue
  fi
  LC_ALL=C awk -v mode=rtdoc -v name="${f}" -f "${AWK}" "${base}" > "${tmp}/rb" || { note_fail "awk（rtdoc）が失敗: ${f}"; continue; }
  LC_ALL=C awk -v mode=rtdoc -v name="${f}" -f "${AWK}" -- "${wf}" > "${tmp}/rn" || { note_fail "awk（rtdoc）が失敗: ${f}"; continue; }
  cmp -s "${tmp}/rb" "${tmp}/rn"; rc=$?
  if [ "${rc}" -gt 1 ]; then note_fail "cmp が失敗（rtdoc）: ${f}"; continue; fi
  if [ "${rc}" -eq 1 ]; then note_rev "${f}（実行時に読まれる doc の変更。__doc__・typer・click・clap の印があるファイル。help・usage の出力が変わらないか確かめる）"; continue; fi
  multiline_hint "${ext}" "${base}"; rc=$?
  if [ "${rc}" -eq 0 ]; then note_rev "${f}（${hint_why}）"; continue
  elif [ "${rc}" -gt 1 ]; then note_fail "grep か awk が失敗: ${f}"; continue
  fi
  case "${ext}" in
    jsx|tsx)
      jsx_hint "${f}" "${base}"; rc=$?
      if [ "${rc}" -eq 0 ]; then note_rev "${f}（JSX らしい行があるファイルで // 行を変更している。JSX のテキストの // はコメントではない。差分で確かめる）"; continue
      elif [ "${rc}" -gt 1 ]; then note_fail "grep か git diff が失敗（JSX 判定）: ${f}"; continue
      fi ;;
  esac
  echo "OK: ${f}"; okc=$((okc + 1))
done

if [ "${ns}" -gt 0 ]; then
  git diff -U0 --no-color --no-ext-diff --src-prefix=a/ --dst-prefix=b/ "${sha}" -- "${srcs[@]}" > "${tmp}/diff" || note_fail "git diff が失敗"
  out="$(LC_ALL=C awk -v mode=del -f "${AWK}" "${tmp}/diff")" || note_fail "awk（del）が失敗"
  counts="${out%%$'\n'*}"; secs=""
  case "${out}" in *$'\n'*) secs="${out#*$'\n'}" ;; esac
  np="${counts#PROT=}"; np="${np%% *}"; nsec="${counts##*SEC=}"
  [[ "${np}" =~ ^[0-9]+$ && "${nsec}" =~ ^[0-9]+$ ]] || { note_fail "削除行の集計を読めない"; np=0; nsec=0; }
  [ "${np}" -eq 0 ] || note_ng "ディレクティブ・doctest・保護語を含む行を ${np} 行削除している。git diff で確かめる"
  if [ "${nsec}" -gt 0 ]; then
    note_rev "セキュリティ語を含む削除行が ${nsec} 行ある。git diff -U0 で、前提を消していないか確かめる（本文は出さない）"
    printf '%s\n' "${secs}"
  fi
fi

echo "集計: OK ${okc} 件・NG ${ng} 件・要目視 ${rev} 件・検査失敗 ${fail} 件"
if [ "${fail}" -gt 0 ]; then echo "検証 検査失敗（OK とは言えない）"; exit 2
elif [ "${ng}" -gt 0 ]; then echo "検証 NG"; exit 1
elif [ "${rev}" -gt 0 ]; then echo "検証 NG なし・要目視 ${rev} 件（OK とは言えない）"; exit 3
fi
echo "検証 OK: ソースにコメント以外の変更なし"
exit 0
