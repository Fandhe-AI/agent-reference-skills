#!/usr/bin/env bash
# tree-dest.sh — CLAUDE.md の構造ツリーの詳細を書く先（docs 側か CLAUDE.md か）を決め、CLAUDE.md のバイト数を測る
#
# 呼び出し元: update-docs の references/tree-details.md（SKILL.md Step 3・Step 5。更新対象が claude のときだけ）。
# 役割: 読み取り専用。CLAUDE.md に `<!-- update-docs:tree-details <パス> [<dir> ...] -->` の宣言があればそれだけを使い（declared）、
#       無ければ docs/repo-structure/（split）・docs/repo-structure-details.md（details）の「ある方」を返す（両方なら split）。
#       --base では変更のあったトップレベルのディレクトリごとに書く先を返す。宣言・書く先が危ない（リポジトリの外・リンク・
#       AGENTS.md や CLAUDE.md と同じファイル等）ときは書かせずに止める。宣言の書き方と検証は references/tree-details.md。
# 使い方: tree-dest.sh --root <リポジトリのルート> [--base <40 桁の小文字 16 進>]（--base のときルートは git のトップと一致すること）
# stdout（この順。エラー時は最終行だけ）:
#   UPDATE_DOCS_TREE_FILE <ルート相対パス>   詳細を書く既存ファイル（declared は宣言の順、split は *.md を名前順）
#   UPDATE_DOCS_TREE_MAP <dir> <CLAUDE.md|ルート相対パス|skip|ask>   --base のとき、変更のあったトップレベルのディレクトリごと
#   UPDATE_DOCS_CLAUDE_BYTES <n>   CLAUDE.md のバイト数（20000 を超えると stderr に警告。終了コードは変えない）
#   UPDATE_DOCS_TREE_DEST <claude|details|split|declared|error-usage|error-root|error-no-claude|error-symlink|error-name|error-declared|error-git|error-list|error-command>
# 終了コード: 0 判定できた / 1 使い方の誤り / 2 ルートか CLAUDE.md が無い / 3 書き込み先・宣言が危ない / 4 外部コマンドの失敗
# 単体実行専用（source しない）。bash 3.2 と BSD/GNU の POSIX ツールだけで動く。
set -Eeuo pipefail

LIMIT=20000
DETAILS_REL="docs/repo-structure-details.md"
SPLIT_REL="docs/repo-structure"

fail() {
  # $1 終了コード $2 語彙 $3 メッセージ
  echo "エラー: $3" >&2
  echo "UPDATE_DOCS_TREE_DEST $2"
  exit "$1"
}

ROOT="" BASE=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --root)
      [[ $# -ge 2 ]] || fail 1 error-usage "--root に値がない"
      ROOT="$2"
      shift 2
      ;;
    --base)
      [[ $# -ge 2 ]] || fail 1 error-usage "--base に値がない"
      BASE="$2"
      shift 2
      ;;
    *) fail 1 error-usage "未知の引数: $1（使い方: --root <リポジトリのルート> [--base <コミット>]）" ;;
  esac
done
[[ -n "${ROOT}" ]] || fail 1 error-usage "--root は必須"
if [[ -n "${BASE}" && ! "${BASE}" =~ ^[0-9a-f]{40}$ ]]; then
  fail 1 error-usage "--base は 40 桁の小文字 16 進だけを受け付ける"
fi
[[ -d "${ROOT}" ]] || fail 2 error-root "--root がディレクトリではない"
# 個別に確かめていないコマンドが失敗しても語彙を出さずに終わらない（set -E で関数の中も同じ）。コマンド置換の
# 中では黙って抜け、置換を受けた側（|| fail か、この trap）が語彙を出す。
on_err() {
  if (( BASH_SUBSHELL > 0 )); then exit 4; fi
  fail 4 error-command "想定外のコマンドの失敗（$1 行目付近）。書く先を決められないため止める"
}
trap 'on_err "${LINENO}"' ERR

# 一時ファイルは 1 つのディレクトリに置き、終了時にまとめて消す。
TMPD=""
cleanup() { if [[ -n "${TMPD}" ]]; then rm -rf -- "${TMPD}"; fi; }
trap cleanup EXIT
make_tmpd() {
  [[ -n "${TMPD}" ]] && return 0
  TMPD=$(mktemp -d "${TMPDIR:-/tmp}/tree-dest.XXXXXX") || fail 4 error-list "一時ディレクトリを作れない"
}
ROOT_PHYS=$(cd -P -- "${ROOT}" && pwd -P) || fail 2 error-root "--root の物理パスを解決できない"

# --base の差分はリポジトリのトップからのパスで出るため、--root がトップでなければディレクトリの対応がずれる。
if [[ -n "${BASE}" ]]; then
  git_top=$(git -C "${ROOT}" rev-parse --show-toplevel 2>/dev/null) \
    || fail 4 error-git "--root で git rev-parse --show-toplevel が失敗した（git の作業ツリーではない）"
  git_top_phys=$(cd -P -- "${git_top}" 2>/dev/null && pwd -P) \
    || fail 4 error-git "git のトップの物理パスを解決できない"
  [[ "${git_top_phys}" == "${ROOT_PHYS}" ]] \
    || fail 2 error-root "--root がリポジトリのルート（git rev-parse --show-toplevel）ではない。差分のディレクトリがずれるため止める"
fi

# symlink を最後まで辿った物理パスを出す。辿れない（壊れている・ループ・通常ファイルでない）ときは非 0。
# select-target.sh の resolve_final と同じ手順（スキルは個別に配布されるため source せず複製する）。
resolve_final() {
  local p="$1" n=0 link dir base
  while [[ -L "${p}" ]]; do
    n=$((n + 1))
    [[ "${n}" -le 40 ]] || return 1
    link=$(readlink -- "${p}") || return 1
    case "${link}" in
      /*) p="${link}" ;;
      *) p="$(dirname -- "${p}")/${link}" ;;
    esac
  done
  [[ -f "${p}" ]] || return 1
  dir=$(cd -P -- "$(dirname -- "${p}")" 2>/dev/null && pwd -P) || return 1
  base=$(basename -- "${p}")
  printf '%s/%s\n' "${dir%/}" "${base}"
}

# 書き込み先の通常ファイルが、物理パスでルートの配下にあることを確かめる。
check_inside() {
  # $1 ルート相対パス
  local real
  real=$(resolve_final "${ROOT}/$1") \
    || fail 3 error-symlink "$1 を通常ファイルへ辿れない（壊れたリンク・ループ・ディレクトリ）。書き込みを避けて止める"
  case "${real}" in
    "${ROOT_PHYS%/}"/*) ;;
    *) fail 3 error-symlink "$1 の実体がリポジトリの外にある。外のファイルを書き換えないため止める" ;;
  esac
}

# docs 側の書き込み先を確かめる。check_inside に加え、AGENTS.md・CLAUDE.md と同じファイル（symlink・ハードリンク）を拒む。
# 直接編集が AGENTS.md の専用区間の外や CLAUDE.md を書き換えないため。
check_doc() {
  # $1 ルート相対パス
  local name
  check_inside "$1"
  for name in AGENTS.md CLAUDE.md; do
    if [[ -e "${ROOT}/${name}" && "${ROOT}/$1" -ef "${ROOT}/${name}" ]]; then
      fail 3 error-symlink "$1 が ${name} と同じファイル（リンク）。docs 側の編集で ${name} を書き換えないため止める"
    fi
  done
}

[[ -e "${ROOT}/CLAUDE.md" || -L "${ROOT}/CLAUDE.md" ]] || fail 2 error-no-claude "CLAUDE.md が無い（更新対象が claude のときだけ使う）"
check_inside CLAUDE.md
if [[ -f "${ROOT}/AGENTS.md" && "${ROOT}/CLAUDE.md" -ef "${ROOT}/AGENTS.md" ]]; then
  fail 3 error-symlink "CLAUDE.md と AGENTS.md が同じファイル。select-target.sh の結果（agents・error-hardlink）に従う"
fi

[[ -r "${ROOT}/CLAUDE.md" ]] || fail 2 error-no-claude "CLAUDE.md を読めない"

# CLAUDE.md の宣言を読む。コードフェンスの中の行は読まない。宣言らしい行（`<!--` で始まり印を含む）が形に
# 合わなければ止める（読み落として自動判定へ流さない）。値は許可した文字だけで、エラー文に値そのものは出さない。
DECL_PATHS=() DECL_DIRS=()
declare_fail() { fail 3 error-declared "CLAUDE.md の ${1} 行目の宣言: $2"; }
check_declared() {
  # $1 行番号 $2 ルート相対パス（文字の許可は済み）。リンクを辿らない通常ファイルで、指示ファイル・既出の宣言と別のもの
  local n="$1" p="$2" rest seg cur i name
  rest="${p}" cur="${ROOT}"
  # .git・.agents・.codex は大文字小文字を問わない（区別しないファイルシステムでは同じ場所を指す）
  while :; do
    seg="${rest%%/*}"
    case "${seg}" in
      .|..) declare_fail "${n}" "パスに . / .. の成分がある" ;;
      .[Gg][Ii][Tt]) declare_fail "${n}" ".git の中は書く先にできない（大文字小文字を問わない）" ;;
    esac
    cur="${cur}/${seg}"
    [[ ! -L "${cur}" ]] || declare_fail "${n}" "パスの途中か先がシンボリックリンク。リンクは辿らない"
    [[ "${rest}" == */* ]] || break
    rest="${rest#*/}"
  done
  case "${p%%/*}" in
    .[Aa][Gg][Ee][Nn][Tt][Ss]|.[Cc][Oo][Dd][Ee][Xx]) declare_fail "${n}" ".agents・.codex の中は書く先にできない（大文字小文字を問わない）" ;;
  esac
  case "${p##*/}" in
    *.md) ;;
    *) declare_fail "${n}" "パスが .md で終わらない" ;;
  esac
  case "${p##*/}" in
    [Cc][Ll][Aa][Uu][Dd][Ee].[Mm][Dd]|[Aa][Gg][Ee][Nn][Tt][Ss].[Mm][Dd])
      declare_fail "${n}" "指示ファイル（CLAUDE.md・AGENTS.md）は書く先にできない" ;;
  esac
  [[ -f "${cur}" ]] || declare_fail "${n}" "パスが存在しないか通常ファイルではない"
  for name in AGENTS.md CLAUDE.md; do
    if [[ -e "${ROOT}/${name}" && "${cur}" -ef "${ROOT}/${name}" ]]; then
      declare_fail "${n}" "${name} と同じファイル（ハードリンク等）"
    fi
  done
  for (( i = 0; i < ${#DECL_PATHS[@]}; i++ )); do
    if [[ "${DECL_PATHS[$i]}" == "${p}" || "${cur}" -ef "${ROOT}/${DECL_PATHS[$i]}" ]]; then
      declare_fail "${n}" "同じファイルの宣言が 2 つある"
    fi
  done
}
read_declared() {
  local line lineno=0 fence="" m body rest tok p dirs
  # CommonMark: バッククォートのフェンスの情報文字列はバッククォートを含まない（含めば行頭のインラインコード）。チルダは問わない
  # shellcheck disable=SC2016 # 展開しない正規表現の字面
  local re_fence_bt='^ {0,3}(`{3,})[^`]*$'
  local re_fence_tl='^ {0,3}(~{3,})'
  local re_close='^ {0,3}(`{3,}|~{3,})[[:space:]]*$'
  local re_decl='^<!-- update-docs:tree-details (.+) -->$'
  local re_path='^[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*$'
  local re_dir='^[A-Za-z0-9._-]+$'
  while IFS= read -r line || [[ -n "${line}" ]]; do
    lineno=$((lineno + 1))
    line="${line%$'\r'}"
    if [[ -n "${fence}" ]]; then
      if [[ "${line}" =~ ${re_close} ]]; then
        m="${BASH_REMATCH[1]}"
        if [[ "${m:0:1}" == "${fence:0:1}" && ${#m} -ge ${#fence} ]]; then fence=""; fi
      fi
      continue
    fi
    if [[ "${line}" =~ ${re_fence_bt} || "${line}" =~ ${re_fence_tl} ]]; then
      fence="${BASH_REMATCH[1]}"
      continue
    fi
    case "${line}" in
      *update-docs:tree-details*) ;;
      *) continue ;;
    esac
    case "${line#"${line%%[![:space:]]*}"}" in
      '<!--'*) ;;
      *) continue ;;
    esac
    [[ "${line}" =~ ${re_decl} ]] \
      || declare_fail "${lineno}" "形が違う（行頭から <!-- update-docs:tree-details <パス> [<ディレクトリ> ...] --> の 1 行。区切りは半角空白 1 つ）"
    body="${BASH_REMATCH[1]}" p="" dirs=""
    rest="${body}"
    while :; do
      tok="${rest%% *}"
      [[ -n "${tok}" ]] || declare_fail "${lineno}" "空白が続いている"
      if [[ -z "${p}" ]]; then
        [[ "${tok}" =~ ${re_path} ]] \
          || declare_fail "${lineno}" "パスに使えない文字（英数字と . _ - / 以外・制御文字）があるか、絶対パス・空の成分がある"
        p="${tok}"
      else
        [[ "${tok}" =~ ${re_dir} && "${tok}" != . && "${tok}" != .. ]] \
          || declare_fail "${lineno}" "ディレクトリ名はトップレベルの 1 成分（英数字と . _ -）だけ"
        dirs="${dirs} ${tok}"
      fi
      [[ "${rest}" == *" "* ]] || break
      rest="${rest#* }"
    done
    check_declared "${lineno}" "${p}"
    DECL_PATHS+=("${p}")
    if [[ -n "${dirs}" ]]; then DECL_DIRS+=("${dirs} "); else DECL_DIRS+=(""); fi
  done <"${ROOT}/CLAUDE.md"
}
read_declared

# 移動先の判定。ディレクトリはリンクでもよいが、物理パスがルートの配下のディレクトリであること
# （壊れたリンク・ファイルへのリンクは details や claude へ流さずに止める）。
DEST=claude
FILES=()
if [[ ${#DECL_PATHS[@]} -gt 0 ]]; then
  DEST=declared
  FILES=("${DECL_PATHS[@]}")
  if [[ -e "${ROOT}/${SPLIT_REL}" || -L "${ROOT}/${SPLIT_REL}" || -e "${ROOT}/${DETAILS_REL}" || -L "${ROOT}/${DETAILS_REL}" ]]; then
    echo "警告: CLAUDE.md に宣言があるため、${SPLIT_REL}/・${DETAILS_REL} の自動判定は使わない（宣言していないファイルは書き換えない）" >&2
  fi
elif [[ -d "${ROOT}/${SPLIT_REL}" || -L "${ROOT}/${SPLIT_REL}" ]]; then
  [[ -d "${ROOT}/${SPLIT_REL}" ]] \
    || fail 3 error-symlink "${SPLIT_REL} がディレクトリへ辿れないリンク（壊れたリンク・ループ・ファイルへのリンク）。書き込みを避けて止める"
  split_phys=$(cd -P -- "${ROOT}/${SPLIT_REL}" 2>/dev/null && pwd -P) || fail 3 error-symlink "${SPLIT_REL} の物理パスを解決できない"
  case "${split_phys}" in
    "${ROOT_PHYS%/}"/*) ;;
    *) fail 3 error-symlink "${SPLIT_REL} の実体がリポジトリの外にある。外のファイルを書き換えないため止める" ;;
  esac
  DEST=split
  if [[ -e "${ROOT}/${DETAILS_REL}" || -L "${ROOT}/${DETAILS_REL}" ]]; then
    echo "警告: ${SPLIT_REL}/ と ${DETAILS_REL} の両方がある。${SPLIT_REL}/ を優先し、${DETAILS_REL} は書き換えない" >&2
  fi
  # find と sort の失敗を握りつぶさないため、プロセス置換を使わず段ごとに終了コードを確かめる
  make_tmpd
  find "${ROOT}/${SPLIT_REL}/" -mindepth 1 -maxdepth 1 -name '*.md' ! -type d -print0 >"${TMPD}/found" \
    || fail 4 error-list "${SPLIT_REL}/ の列挙（find）が失敗した。書く先を決められないため止める"
  LC_ALL=C sort -z <"${TMPD}/found" >"${TMPD}/sorted" \
    || fail 4 error-list "${SPLIT_REL}/ の整列（sort -z）が失敗した。書く先を決められないため止める"
  while IFS= read -r -d '' f; do
    name="${f##*/}"
    case "${name}" in
      *$'\n'*) fail 3 error-name "${SPLIT_REL}/ に改行を含む名前のファイルがある。書き込み先として扱えないため止める" ;;
    esac
    check_doc "${SPLIT_REL}/${name}"
    FILES+=("${SPLIT_REL}/${name}")
  done <"${TMPD}/sorted"
elif [[ -e "${ROOT}/${DETAILS_REL}" || -L "${ROOT}/${DETAILS_REL}" ]]; then
  check_doc "${DETAILS_REL}"
  DEST=details
  FILES=("${DETAILS_REL}")
fi

# 変更のあったトップレベルのディレクトリごとの書く先。管理区間（.claude・.agents・.codex・.opencode）は
# CLAUDE.md に残し、split で同名のファイルもあればそれも返す。split で対応するファイルが無いものは、
# BASE に既にあったディレクトリなら skip（詳細を持たない）、新しいディレクトリなら ask（人に判断を求める）。
MAPS=()
has_file() {
  local f
  for f in ${FILES[@]+"${FILES[@]}"}; do [[ "${f}" == "$1" ]] && return 0; done
  return 1
}
# declared: $1 を名指しした宣言のファイルを MAPS へ足す（宣言の順）。$2 が 1 なら、名指しが無いとき
# ディレクトリを書いていない宣言（全体の受け皿）を足す。1 件でも足せば DECL_HIT=1。
DECL_HIT=0
add_declared() {
  local i
  DECL_HIT=0
  for (( i = 0; i < ${#DECL_PATHS[@]}; i++ )); do
    case "${DECL_DIRS[$i]}" in
      *" $1 "*) MAPS+=("$1 ${DECL_PATHS[$i]}"); DECL_HIT=1 ;;
    esac
  done
  if [[ "${DECL_HIT}" -eq 0 && "$2" -eq 1 ]]; then
    for (( i = 0; i < ${#DECL_PATHS[@]}; i++ )); do
      if [[ -z "${DECL_DIRS[$i]}" ]]; then MAPS+=("$1 ${DECL_PATHS[$i]}"); DECL_HIT=1; fi
    done
  fi
  return 0
}
if [[ -n "${BASE}" && "${DEST}" != claude ]]; then
  make_tmpd
  TMP="${TMPD}/diff"
  # --no-renames: 移動を削除と追加に分け、移動元と移動先の両方のディレクトリを対象にする
  git -C "${ROOT}" diff --no-renames --name-only -z "${BASE}..HEAD" >"${TMP}" \
    || fail 4 error-git "git diff ${BASE}..HEAD が失敗した（BASE_COMMIT を確かめる）"
  TOPS=() unsafe=0
  while IFS= read -r -d '' p; do
    [[ "${p}" == */* ]] || continue
    top="${p%%/*}"
    if [[ ! "${top}" =~ ^[A-Za-z0-9._-]+$ || "${top}" == . || "${top}" == .. ]]; then
      unsafe=$((unsafe + 1))
      continue
    fi
    TOPS+=("${top}")
  done <"${TMP}"
  # TOPS は英数字と . _ - だけなので、未引用の展開で割っても名前は崩れない
  sorted_tops=$(printf '%s\n' ${TOPS[@]+"${TOPS[@]}"} | LC_ALL=C sort -u) \
    || fail 4 error-list "変更のあったディレクトリの整列（sort）が失敗した。書く先を決められないため止める"
  for top in ${sorted_tops}; do
    case "${top}" in
      .claude|.agents|.codex|.opencode)
        MAPS+=("${top} CLAUDE.md")
        if [[ "${DEST}" == declared ]]; then
          add_declared "${top}" 0
        elif has_file "${SPLIT_REL}/${top}.md"; then
          MAPS+=("${top} ${SPLIT_REL}/${top}.md")
        fi
        ;;
      *)
        if [[ "${DEST}" == declared ]]; then
          add_declared "${top}" 1
          if [[ "${DECL_HIT}" -eq 0 ]]; then
            if git -C "${ROOT}" cat-file -e "${BASE}:${top}" 2>/dev/null; then
              MAPS+=("${top} skip")
            else
              MAPS+=("${top} ask")
            fi
          fi
        elif [[ "${DEST}" == details ]]; then
          MAPS+=("${top} ${DETAILS_REL}")
        elif has_file "${SPLIT_REL}/${top}.md"; then
          MAPS+=("${top} ${SPLIT_REL}/${top}.md")
        elif git -C "${ROOT}" cat-file -e "${BASE}:${top}" 2>/dev/null; then
          MAPS+=("${top} skip")
        else
          MAPS+=("${top} ask")
        fi
        ;;
    esac
  done
  if (( unsafe > 0 )); then
    echo "警告: 名前に英数字と . _ - 以外を含むトップレベルのディレクトリの変更が ${unsafe} 件ある。書く先を決めずに人へ確認する" >&2
  fi
fi

BYTES=$(wc -c <"${ROOT}/CLAUDE.md" | tr -d ' \t') \
  || fail 4 error-command "CLAUDE.md のバイト数（wc -c）を数えられない"
[[ "${BYTES}" =~ ^[0-9]+$ ]] || fail 4 error-command "wc -c の出力が数ではない"
if (( BYTES > LIMIT )); then
  echo "警告: CLAUDE.md が ${BYTES} バイトで ${LIMIT} バイトを超えた（超過 $((BYTES - LIMIT)) バイト）。超えた分は docs へ移すことを勧める" >&2
fi

for f in ${FILES[@]+"${FILES[@]}"}; do echo "UPDATE_DOCS_TREE_FILE ${f}"; done
for m in ${MAPS[@]+"${MAPS[@]}"}; do echo "UPDATE_DOCS_TREE_MAP ${m}"; done
echo "UPDATE_DOCS_CLAUDE_BYTES ${BYTES}"
echo "UPDATE_DOCS_TREE_DEST ${DEST}"
