# shellcheck shell=bash disable=SC2034
# worktree-guard.sh: worktree.sh と audit.sh が、対象 worktree の中で git を呼ぶ前に行う照合（source 専用）。
# - 信頼境界: 対象 worktree・その管理エントリ（<共通>/worktrees/<id>/）・submodule は信頼しない。共通の config は信頼する
# - 契約: exit しない。git・外部コマンドを呼ばず、ファイルの読み取りだけで判定する。確かめられなければ return 1
# - 前提: 呼び出し元が LC_ALL=C にしている。bash 3.2 互換。set・trap は置かない
# 詳細: references/scripts.md

# wg_read_line FILE: 制御文字を含まない 1 行だけ（末尾の改行は任意・4096 バイト以下）の通常ファイルを WG_LINE へ。
# read が NUL の手前で終わったときも return 1（git は NUL の手前までを使うので、読み飛ばすと別のパスに見える）。
wg_read_line() {
  local buf=""
  WG_LINE=""
  [[ -f "$1" && ! -L "$1" && -r "$1" ]] || return 1
  if IFS= read -r -d '' -n 4097 buf <"$1"; then return 1; fi
  buf="${buf%$'\n'}"
  [[ -n "${buf}" && ! "${buf}" =~ [[:cntrl:]] ]] || return 1
  WG_LINE="${buf}"
}

# wg_gitfile_dir TOP: TOP/.git（通常ファイル・gitdir: の 1 行）が指すディレクトリを WG_GITDIR へ。
wg_gitfile_dir() {
  WG_GITDIR=""
  wg_read_line "$1/.git" || return 1
  [[ "${WG_LINE}" == "gitdir: "?* ]] || return 1
  local g="${WG_LINE#gitdir: }"
  [[ "${g}" == /* ]] || g="$1/${g}"
  [[ -d "${g}" ]] || return 1
  WG_GITDIR="${g}"
}

# wg_entry_check GITDIR COMMON: GITDIR が COMMON/worktrees/<id>（途中に symlink なし）そのもので、
# commondir が COMMON を指すことを確かめ、COMMON/worktrees/<id> を WG_ADMIN へ。
wg_entry_check() {
  WG_ADMIN=""
  local id e c
  id="$(cd -P -- "$1" 2>/dev/null && pwd -P)" || return 1
  id="${id##*/}"
  [[ -n "${id}" && -n "$2" ]] || return 1
  e="$2/worktrees/${id}"
  [[ ! -L "$2/worktrees" && ! -L "${e}" && -d "${e}" && "${e}" -ef "$1" ]] || return 1
  wg_read_line "${e}/commondir" || return 1
  c="${WG_LINE}"
  [[ "${c}" == /* ]] || c="${e}/${c}"
  [[ -d "${c}" && "${c}" -ef "$2" ]] || return 1
  WG_ADMIN="${e}"
}

# wg_target_check PATH COMMON: PATH が COMMON に登録された worktree で、worktree 単位の config を持たないことを確かめる。
# return 0 のときだけ PATH の中で git を呼んでよい。管理領域は WG_ADMIN に入る。
wg_target_check() {
  WG_ADMIN=""
  local b
  [[ -d "$1" && ! -L "$1" ]] || return 1
  wg_gitfile_dir "$1" && wg_entry_check "${WG_GITDIR}" "$2" || return 1
  b=""
  if wg_read_line "${WG_ADMIN}/gitdir" && [[ "${WG_LINE}" == ?*/.git ]]; then b="${WG_LINE%/.git}"; fi
  [[ -z "${b}" || "${b}" == /* ]] || b="${WG_ADMIN}/${b}"
  if [[ -n "${b}" && "${b}" -ef "$1" && ! -e "${WG_ADMIN}/config.worktree" && ! -L "${WG_ADMIN}/config.worktree" ]]; then return 0; fi
  WG_ADMIN=""
  return 1
}

# wg_cwd_check: 最初の git を呼ぶ起点（カレントから上で最初に .git を持つディレクトリ）を WG_TOP へ。無ければ空。
# 起点が linked worktree なら管理エントリの位置と commondir を確かめる。それ以外は利用者が選んだリポジトリとして信頼する。
wg_cwd_check() {
  local d c
  WG_TOP=""
  d="$(pwd -P)" || return 1
  while [[ ! -e "${d}/.git" && ! -L "${d}/.git" ]]; do
    [[ -n "${d}" && "${d}" != / ]] || return 0
    d="${d%/*}"
  done
  if [[ ! -d "${d}/.git" ]]; then
    wg_gitfile_dir "${d}" || return 1
    if [[ -e "${WG_GITDIR}/commondir" || -L "${WG_GITDIR}/commondir" ]]; then
      wg_read_line "${WG_GITDIR}/commondir" || return 1
      c="${WG_LINE}"
      [[ "${c}" == /* ]] || c="${WG_GITDIR}/${c}"
      wg_entry_check "${WG_GITDIR}" "${c}" || return 1
    fi
  fi
  WG_TOP="${d:-/}"
}

# wg_no_admin_links COMMON: COMMON/worktrees 自体と全エントリに symlink が無いと確かめられたときだけ return 0。
# git worktree prune は、エントリが symlink だとリンク先の中身を消す。
wg_no_admin_links() {
  local d="$1/worktrees" e
  [[ -n "$1" && -d "$1" && ! -L "${d}" ]] || return 1
  [[ -e "${d}" ]] || return 0
  [[ -d "${d}" && -r "${d}" && -x "${d}" ]] || return 1
  for e in "${d}"/* "${d}"/.[!.]* "${d}"/..?*; do
    [[ ! -L "${e}" ]] || return 1
  done
}

# wg_scan_index PATH ADMIN LIST: LIST は `ls-files -v -s -z` の改行を \001、NUL を改行に置き換えた文字列。中へは降りない。
# - WG_HIDDEN: assume-unchanged・skip-worktree の件数（通常 H・unmerged M 以外のタグ）
# - WG_SUBS: 初期化済み submodule の件数（gitlink の先に .git がある・ADMIN/modules がある・パスに改行があり確かめられない）
# - WG_SUB_CHANGED: 作業ツリーから無くなった gitlink の件数
wg_scan_index() {
  local l r p
  WG_HIDDEN=0; WG_SUBS=0; WG_SUB_CHANGED=0
  if [[ -e "$2/modules" || -L "$2/modules" ]]; then WG_SUBS=1; fi
  while IFS= read -r l; do
    [[ -n "${l}" ]] || continue
    case "${l}" in "H "*|"M "*) ;; *) WG_HIDDEN=$((WG_HIDDEN + 1)) ;; esac
    r="${l#? }"
    [[ "${r}" == "160000 "* ]] || continue
    p="$1/${r#*$'\t'}"
    if [[ "${p}" == *$'\001'* || -e "${p}/.git" || -L "${p}/.git" ]]; then WG_SUBS=$((WG_SUBS + 1))
    elif [[ "${l}" == "H "* && ! -e "${p}" && ! -L "${p}" ]]; then WG_SUB_CHANGED=$((WG_SUB_CHANGED + 1)); fi
  done <<<"$3"
}

# wg_scan_gitlinks RAW: `diff-index --cached --raw --no-renames` の出力から、gitlink の追加・削除・付け替えを WG_SUB_CHANGED に足す。
# status --ignore-submodules=all に出ないものだけを数える（型の変更 T と unmerged U は status が数える）。
wg_scan_gitlinks() {
  local om nm os ns st
  while read -r om nm os ns st; do
    case "${om#:} ${nm}" in *160000*) ;; *) continue ;; esac
    case "${st}" in [ADM]*) WG_SUB_CHANGED=$((WG_SUB_CHANGED + 1)) ;; esac
  done <<<"$1"
}
