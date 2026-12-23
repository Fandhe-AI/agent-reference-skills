# shellcheck shell=bash
# worktree-guard.sh: worktree.sh と audit.sh が、対象 worktree の中で git を呼ぶ前に行う照合（source 専用）。
# - 信頼境界: 対象 worktree・その管理エントリ（<共通>/worktrees/<id>/）・submodule は信頼しない。共通の config は信頼する
# - 契約: exit しない。ファイルの読み取りだけで判定し、確かめられなければ return 1
#   （例外: wg_unseen_loss は git と find を呼ぶ。wg_target_check を通った対象にだけ使う。wg_worktree_list は git を呼ぶ）
# - 前提: 呼び出し元が LC_ALL=C にしている。bash 3.2 互換。set・trap は置かない
# 詳細: references/scripts.md

# 対象に使う git。index を書き戻さず fsmonitor を呼ばない。stat の比較を緩める config で変更を見落とさない。
WG_GIT=(git --no-optional-locks -c core.fsmonitor=false -c core.trustctime=true -c core.checkStat=default)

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
# WG_CASE は status に -c で渡す設定。大文字小文字を区別する場所で core.ignorecase=true だと未追跡ファイルが隠れるため打ち消す。区別しない場所では空。
wg_target_check() {
  WG_ADMIN=""; WG_CASE=""
  local b
  [[ -d "$1" && ! -L "$1" ]] || return 1
  wg_gitfile_dir "$1" && wg_entry_check "${WG_GITDIR}" "$2" || return 1
  b=""
  if wg_read_line "${WG_ADMIN}/gitdir" && [[ "${WG_LINE}" == ?*/.git ]]; then b="${WG_LINE%/.git}"; fi
  [[ -z "${b}" || "${b}" == /* ]] || b="${WG_ADMIN}/${b}"
  if [[ -n "${b}" && "${b}" -ef "$1" && ! -e "${WG_ADMIN}/config.worktree" && ! -L "${WG_ADMIN}/config.worktree" ]]; then
    # shellcheck disable=SC2034  # source 元が読む結果変数
    [[ "$1/.GIT" -ef "$1/.git" ]] || WG_CASE="core.ignorecase=false"
    return 0
  fi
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
  # shellcheck disable=SC2034  # source 元が読む結果変数
  WG_TOP="${d:-/}"
}

# wg_worktree_list DIR: `git worktree list --porcelain -z` の項目を配列 WG_LIST へ。git が失敗すれば return 1。
# process substitution は終了コードを伝えないので、成功したときだけ付く終端の印（git は出さない項目）で確かめる。
wg_worktree_list() {
  local rec
  WG_LIST=()
  while IFS= read -r -d '' rec; do
    if [[ "${rec}" == "wg-end" ]]; then return 0; fi
    WG_LIST+=("${rec}")
  done < <(git -C "$1" worktree list --porcelain -z 2>/dev/null && printf 'wg-end\0')
  return 1
}

# wg_empty_dir DIR: symlink でない実ディレクトリで、空だと確かめられたときだけ return 0。
wg_empty_dir() {
  local e
  [[ -d "$1" && ! -L "$1" && -r "$1" && -x "$1" ]] || return 1
  for e in "$1"/* "$1"/.[!.]* "$1"/..?*; do
    [[ ! -e "${e}" && ! -L "${e}" ]] || return 1
  done
}

# wg_scan_index PATH ADMIN LIST: LIST は `ls-files -v -s -z` の改行を \001、NUL を改行に置き換えた文字列。中へは降りない。
# - WG_HIDDEN: assume-unchanged・skip-worktree の件数（通常 H・unmerged M 以外のタグ）
# - WG_SUBS: 初期化済み submodule の件数（gitlink の先に .git がある・ADMIN/modules がある・パスに改行があり確かめられない）
# - WG_SUB_CONTENT: .git は無いが、空の実ディレクトリだと確かめられない gitlink の件数（中のファイルは親の status に出ない）
# - WG_SUB_CHANGED: 作業ツリーから無くなった gitlink の件数
wg_scan_index() {
  local l r p
  WG_HIDDEN=0; WG_SUBS=0; WG_SUB_CONTENT=0; WG_SUB_CHANGED=0
  if [[ -e "$2/modules" || -L "$2/modules" ]]; then WG_SUBS=1; fi
  while IFS= read -r l; do
    [[ -n "${l}" ]] || continue
    case "${l}" in "H "*|"M "*) ;; *) WG_HIDDEN=$((WG_HIDDEN + 1)) ;; esac
    r="${l#? }"
    [[ "${r}" == "160000 "* ]] || continue
    p="$1/${r#*$'\t'}"
    if [[ "${p}" == *$'\001'* || -e "${p}/.git" || -L "${p}/.git" ]]; then WG_SUBS=$((WG_SUBS + 1))
    elif [[ ! -e "${p}" && ! -L "${p}" ]]; then
      [[ "${l}" != "H "* ]] || WG_SUB_CHANGED=$((WG_SUB_CHANGED + 1))
    elif ! wg_empty_dir "${p}"; then WG_SUB_CONTENT=$((WG_SUB_CONTENT + 1)); fi
  done <<<"$3"
}

# wg_scan_gitlinks RAW: `diff-index --cached --raw --no-renames` の出力から、gitlink の追加・削除・付け替えを WG_SUB_CHANGED に足す。
# status --ignore-submodules=all に出ないものだけを数える（型の変更 T と unmerged U は status が数える）。
wg_scan_gitlinks() {
  local om nm st _
  while read -r om nm _ _ st; do
    case "${om#:} ${nm}" in *160000*) ;; *) continue ;; esac
    case "${st}" in [ADM]*) WG_SUB_CHANGED=$((WG_SUB_CHANGED + 1)) ;; esac
  done <<<"$1"
}

# wg_unseen_loss PATH ADMIN: status に出ないまま git worktree remove で失われるものを、1 行 1 件の理由で WG_UNSEEN へ（無ければ空）。
# - 前提: wg_target_check を通った対象。検査しないものは references/scripts.md の「検査しないもの」
wg_unseen_loss() {
  local n out rc=0 ops=""
  WG_UNSEEN=""
  for n in rebase-merge rebase-apply sequencer MERGE_HEAD MERGE_AUTOSTASH CHERRY_PICK_HEAD REVERT_HEAD BISECT_LOG BISECT_START NOTES_MERGE_PARTIAL; do
    if [[ -e "$2/${n}" || -L "$2/${n}" ]]; then ops="${ops} ${n}"; fi
  done
  # ref をファイルに置かない形式（reftable）では、この 2 つは git にしか見えない。
  if [[ -z "${ops}" ]]; then
    for n in CHERRY_PICK_HEAD REVERT_HEAD; do
      if "${WG_GIT[@]}" -C "$1" rev-parse --verify -q "${n}" >/dev/null 2>&1; then ops="${ops} ${n}"; fi
    done
  fi
  [[ -z "${ops}" ]] || WG_UNSEEN="${WG_UNSEEN}進行中の操作がある（${ops# }）"$'\n'
  # 固有の ref は、ブランチ・リモート・タグから辿れるコミットだけを指していれば失うものが無い。コミット以外は確かめず残す。
  if ! out="$("${WG_GIT[@]}" -C "$1" for-each-ref --format='%(objecttype)' refs/worktree refs/bisect refs/rewritten 2>/dev/null)"; then
    WG_UNSEEN="${WG_UNSEEN}worktree 固有の ref を検査できない（検査不能）"$'\n'
  elif [[ -n "${out}" ]]; then
    if [[ "${out//commit/}" =~ [^[:space:]] ]] \
      || ! out="$("${WG_GIT[@]}" -C "$1" rev-list --max-count=1 --glob=refs/worktree --glob=refs/bisect --glob=refs/rewritten --not --branches --remotes --tags 2>/dev/null)" \
      || [[ -n "${out}" ]]; then
      WG_UNSEEN="${WG_UNSEEN}worktree 固有の ref（refs/worktree など）だけが指すものがある、または確かめられない"$'\n'
    fi
  fi
  # 追跡ファイルのあるディレクトリに置かれた .git と、読めないディレクトリの中身は、status に出ない。
  out="$(find "$1" -mindepth 2 -iname .git -print -quit 2>/dev/null)" || rc=$?
  if [[ -n "${out}" ]]; then WG_UNSEEN="${WG_UNSEEN}入れ子の .git がある"$'\n'
  elif [[ "${rc}" -ne 0 ]]; then WG_UNSEEN="${WG_UNSEEN}読めないディレクトリがある（検査不能）"$'\n'; fi
}
