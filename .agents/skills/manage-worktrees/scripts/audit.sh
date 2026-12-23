#!/usr/bin/env bash
# audit.sh: main 以外の全 worktree の棚卸し用の事実を、読み取りだけで TSV か JSON に集める。
# 使い方: audit.sh [--json] [--fetch] [--no-gh]（--fetch は origin を 1 回 fetch する。既定は何も更新しない）
# - マージ判定（origin/HEAD への祖先判定と PR の状態）と分類（wip / open-pr / safe / review）も出す。
#   PR の照会は gh pr list の読み取りだけ。--no-gh で止めるとブランチのある行の PR 列は不明になり safe は出ない（detached は PR 照会の対象外で pr=- のまま）
# - 通信（fetch・gh）は WT_AUDIT_TIMEOUT 秒（既定 60）で打ち切る
# - 不明な値は TSV で ?・JSON で null。「なし」と区別する。bash 3.2 と 5 の両方で動く
# - 終了コード: 0 成功（項目単位の不明も 0） / 1 前提の欠落・git の失敗 / 2 使い方の誤り
# 詳細: references/audit.md
# 参考: cursor/plugins pstack worktree-audit.sh（commit 6e5454d・MIT。表示は references/third-party-notices.md）
set -euo pipefail
export LC_ALL=C
unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE

die() { echo "エラー: $*" >&2; exit 1; }
usage() { echo "使い方: audit.sh [--json] [--fetch] [--no-gh]" >&2; exit 2; }
warn() { echo "警告: $1: $2 を調べられなかった" >&2; }

json=0; fetch=0; nogh=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --json) json=1; shift ;;
    --fetch) fetch=1; shift ;;
    --no-gh) nogh=1; shift ;;
    *) usage ;;
  esac
done

NOW="${WT_AUDIT_NOW:-}"
if [[ -n "${WT_AUDIT_NOW+x}" && ! "${NOW}" =~ ^[0-9]+$ ]]; then echo "エラー: WT_AUDIT_NOW は数字（epoch 秒）だけ" >&2; exit 2; fi

LIMIT="${WT_AUDIT_TIMEOUT-60}"
if [[ ! "${LIMIT}" =~ ^[1-9][0-9]{0,3}$ ]]; then echo "エラー: WT_AUDIT_TIMEOUT は 1 から 9999 の整数（秒）だけ" >&2; exit 2; fi

for c in git jq du find stat date mktemp; do command -v "${c}" >/dev/null 2>&1 || die "${c} が無い"; done

SELF_DIR="$(cd -P -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
# shellcheck source=lib/audit-classify.sh
. "${SELF_DIR}/lib/audit-classify.sh" || die "lib/audit-classify.sh を読み込めない"
# shellcheck source=lib/worktree-guard.sh
. "${SELF_DIR}/lib/worktree-guard.sh" || die "lib/worktree-guard.sh を読み込めない"

# main worktree のルートを実体のパスで返す（worktree.sh の main_root と同じ契約）。
main_root() {
  local rec first="" bare=0
  wg_cwd_check || die "カレントの worktree の .git と管理領域（commondir）が一致しない。git を呼ばずに止める"
  wg_worktree_list "${WG_TOP:-.}" || die "main worktree を解決できない（git worktree list に失敗した。git 2.36 以上が必要）"
  for rec in ${WG_LIST[@]+"${WG_LIST[@]}"}; do
    [[ -n "${rec}" ]] || break
    [[ -n "${first}" ]] || first="${rec}"
    [[ "${rec}" != bare ]] || bare=1
  done
  [[ "${first}" == "worktree "* ]] || die "main worktree を解決できない"
  [[ "${bare}" -eq 0 ]] || die "bare リポジトリは対象外"
  (cd -P -- "${first#worktree }" && pwd -P) || die "main worktree のパスへ移れない"
}

# ディレクトリの実体パスを返す。空・存在しないときは return 1（cd "" は成功してしまうため空を先に弾く）。
real_dir() { [[ -n "$1" ]] || return 1; (cd -P -- "$1" 2>/dev/null && pwd -P); }

# 制御文字を空白に置き換える（端末エスケープの注入を防ぐ）。
sanitize() { printf '%s' "$1" | tr '[:cntrl:]' ' '; }

# stat と date の系統を別々に判定する（gnubin で混ざる環境に備える）。
STAT_FLAVOR=none
if stat -c %Y / >/dev/null 2>&1; then STAT_FLAVOR=gnu
elif stat -f %m / >/dev/null 2>&1; then STAT_FLAVOR=bsd; fi
DATE_FLAVOR=none
if [[ "$(date -u -d @0 +%Y 2>/dev/null)" == 1970 ]]; then DATE_FLAVOR=gnu
elif [[ "$(date -u -r 0 +%Y 2>/dev/null)" == 1970 ]]; then DATE_FLAVOR=bsd; fi

file_mtime() {
  local v
  case "${STAT_FLAVOR}" in
    gnu) v="$(stat -c %Y -- "$1" 2>/dev/null)" || return 1 ;;
    bsd) v="$(stat -f %m -- "$1" 2>/dev/null)" || return 1 ;;
    *) return 1 ;;
  esac
  [[ "${v}" =~ ^[0-9]+$ ]] || return 1
  printf '%s' "${v}"
}

epoch_iso() {
  case "${DATE_FLAVOR}" in
    gnu) date -u -d "@$1" +%Y-%m-%dT%H:%M:%SZ 2>/dev/null ;;
    bsd) date -u -r "$1" +%Y-%m-%dT%H:%M:%SZ 2>/dev/null ;;
    *) return 1 ;;
  esac
}

# プロセスグループを TERM で止め、1 秒ほどで残っていれば KILL する。
stop_group() {
  local i=0
  kill -TERM -- "-$1" 2>/dev/null || return 0
  kill -CONT -- "-$1" 2>/dev/null || :
  while [[ "${i}" -lt 10 ]] && kill -0 -- "-$1" 2>/dev/null; do sleep 0.1; i=$((i + 1)); done
  kill -KILL -- "-$1" 2>/dev/null || :
}

# run_limited OUT CMD...: CMD を期限つきで動かし、stdout を OUT へ書いて CMD の終了コードを返す。期限を超えたら子孫ごと止めて LATE=1・return 1。
# - timeout コマンドに頼らず、set -m で CMD と見張りを別々のプロセスグループにする。stderr を外すのは、set -m に端末を触らせないため
# - INT・TERM・HUP の後始末は EXIT の trap に任せる。ここで trap すると、fork 直後の見張りが止める合図を取りこぼし、期限まで待つことがある
JOB=""; WATCH=""; LATE=0
run_limited() {
  local out="$1" rc=0; shift
  LATE=0
  {
    set -m
    "$@" >"${out}" </dev/null &
    JOB=$!
    # 期限が来た後は TERM を無視して後始末を終える。見張りが 0 で終わることが期限超過の印になる。
    (sleep "${LIMIT}"; trap '' TERM; stop_group "${JOB}") >/dev/null </dev/null &
    WATCH=$!
    set +m
    wait "${JOB}" || rc=$?
    kill -TERM -- "-${WATCH}" || :
    if wait "${WATCH}"; then LATE=1; rc=1; fi
  } 2>/dev/null
  JOB=""; WATCH=""
  return "${rc}"
}

cleanup() {
  trap '' INT TERM HUP
  [[ -z "${JOB}" ]] || stop_group "${JOB}"
  [[ -z "${WATCH}" ]] || kill -TERM -- "-${WATCH}" 2>/dev/null || :
  rm -f -- "${STATUS_TMP}"
}

root="$(main_root)"

STATUS_TMP="$(mktemp)" || die "一時ファイルを作れない"
trap cleanup EXIT

if [[ "${fetch}" -eq 1 ]]; then
  if git -C "${root}" remote get-url origin >/dev/null 2>&1; then
    if ! run_limited /dev/null env GIT_TERMINAL_PROMPT=0 git -C "${root}" fetch --quiet --no-tags --no-write-fetch-head origin; then
      if [[ "${LATE}" -eq 1 ]]; then echo "警告: origin の fetch が ${LIMIT} 秒以内に終わらないため打ち切った。既存の ref で続行する" >&2
      else echo "警告: origin の fetch に失敗した。既存の ref で続行する" >&2; fi
    fi
  else
    echo "警告: origin が無いため fetch しない" >&2
  fi
fi

[[ -n "${NOW}" ]] || NOW="$(date +%s)"

d_wt="${root}/_/worktrees"; d_meta="${root}/_/worktrees/.meta"; d_cl="${root}/.claude/worktrees"
GIT_RO=("${WG_GIT[@]}")
ROOT_COMMON="$("${GIT_RO[@]}" -C "${root}" rev-parse --path-format=absolute --git-common-dir 2>/dev/null)" || ROOT_COMMON=""
ROOT_COMMON="$(real_dir "${ROOT_COMMON}")" || ROOT_COMMON=""

# 判定の基準 ref（origin/HEAD）・PR 照会の可否を 1 回だけ解決する。解決できなければ BASE_REF は空・GH_REPO_ARG は空。
BASE_REF=""; BASE_NAME=""; GH_REPO_ARG=""
if sym="$("${GIT_RO[@]}" -C "${root}" symbolic-ref -q refs/remotes/origin/HEAD 2>/dev/null)" && [[ "${sym}" == refs/remotes/origin/?* ]] \
  && "${GIT_RO[@]}" -C "${root}" rev-parse --verify -q "${sym}^{commit}" >/dev/null 2>&1; then
  BASE_REF="${sym}"; BASE_NAME="${sym#refs/remotes/origin/}"
fi
if [[ "${nogh}" -eq 0 ]]; then
  if ! command -v gh >/dev/null 2>&1; then echo "警告: gh が無いため PR を照会しない" >&2
  elif ourl="$("${GIT_RO[@]}" -C "${root}" remote get-url origin 2>/dev/null)" && wa_github_repo "${ourl}"; then GH_REPO_ARG="github.com/${WA_REPO}"
  else echo "警告: origin が github.com の URL ではないため PR を照会しない" >&2; fi
fi

# ブランチの PR を読み取りで照会し、cross-repo を除いた「number state oid base」の行を PR_ROWS へ。失敗・空の出力は return 1。
# 期限を超えたら GH_REPO_ARG を空にし、残りの行では照会しない（行数の分だけ待たない）。
query_prs() {
  if ! run_limited "${STATUS_TMP}" env GH_PROMPT_DISABLED=1 GH_NO_UPDATE_NOTIFIER=1 gh pr list -R "${GH_REPO_ARG}" --state all --head="$1" --limit 100 \
    --json number,state,headRefOid,baseRefName,isCrossRepository; then
    if [[ "${LATE}" -eq 1 ]]; then
      GH_REPO_ARG=""
      echo "警告: PR の照会が ${LIMIT} 秒以内に終わらないため打ち切った。残りの行も照会せず不明にする" >&2
    fi
    return 1
  fi
  [[ -s "${STATUS_TMP}" ]] || return 1
  PR_ROWS="$(jq -r 'if type != "array" then error("not array") else .[] |
    if type != "object" then "bad" elif .isCrossRepository == true then empty elif .isCrossRepository == false
    then "\(.number) \(.state) \(.headRefOid) \(.baseRefName)" else "bad" end end' "${STATUS_TMP}" 2>/dev/null)" || return 1
}

# worktree の status を 3 列（追跡の変更件数・未追跡・無視）に分けて S_* へ入れる。submodule は見ない（probe_index で調べる）。
probe_status() {
  S_DIRTY="?"; S_UNTR="?"; S_IGN="?"
  "${GIT_RO[@]}" -C "$1" ${WG_CASE:+-c "${WG_CASE}"} status --porcelain=v2 -z --untracked-files=all --ignored=traditional --ignore-submodules=all >"${STATUS_TMP}" 2>/dev/null || return 1
  local rec skip=0 d=0 u=no i=no
  while IFS= read -r -d '' rec; do
    if [[ "${skip}" -eq 1 ]]; then skip=0; continue; fi
    case "${rec}" in
      "1 "*|"u "*) d=$((d + 1)) ;;
      "2 "*) d=$((d + 1)); skip=1 ;;
      "? "*) u=yes ;;
      "! "*) i=yes ;;
    esac
  done <"${STATUS_TMP}"
  S_DIRTY="${d}"; S_UNTR="${u}"; S_IGN="${i}"
}

# index から assume-unchanged・skip-worktree の有無を S_HIDDEN（yes|no）へ、submodule の状態を WG_SUBS・WG_SUB_CHANGED へ。失敗は return 1。
probe_index() {
  local out raw
  S_HIDDEN="?"
  out="$("${GIT_RO[@]}" -C "$1" ls-files -v -s -z 2>/dev/null | tr '\n\0' '\001\n')" || return 1
  wg_scan_index "$1" "$2" "${out}"
  if [[ "${WG_HIDDEN}" -eq 0 ]]; then S_HIDDEN=no; else S_HIDDEN=yes; fi
  raw="$("${GIT_RO[@]}" -C "$1" diff-index --cached --raw --no-renames --no-ext-diff --ignore-submodules=none HEAD -- 2>/dev/null)" || return 1
  wg_scan_gitlinks "${raw}"
}

ROWS=""

audit_one() {
  local p="$1" head="$2" br="$3" det="$4" lck="$5" prn="$6"
  local loc=other slug="" meta=no brs size="?" last="?" age="?" hc="?" remote="?" yn_l=no yn_p=no
  local dirty="?" untr="?" ign="?" hidden="?" hc_ep="" last_ep="" v idx anc="?" pr="?" pmatch=no

  if [[ "${p}" == "${d_wt}/"* && "${p#"${d_wt}/"}" != */* ]]; then
    loc="_/worktrees"; slug="${p#"${d_wt}/"}"
    local mp="${d_meta}/${slug}.json" mpath
    if [[ -d "${d_meta}" && ! -x "${d_meta}" ]]; then meta="?"; warn "${p}" "メタ情報"
    elif [[ -e "${mp}" || -L "${mp}" ]]; then
      if mpath="$(jq -r 'select(type=="object") | (.path // "" | tostring)' "${mp}" 2>/dev/null)" && [[ "${mpath}" == "${p}" ]]; then meta=yes; else meta=invalid; fi
    fi
  elif [[ "${p}" == "${d_cl}/"* && "${p#"${d_cl}/"}" != */* ]]; then
    loc=".claude/worktrees"
  fi
  if [[ "${det}" -eq 1 || -z "${br}" ]]; then brs="(detached)"; else brs="${br}"; fi
  [[ "${lck}" -eq 0 ]] || yn_l=yes
  [[ "${prn}" -eq 0 ]] || yn_p=yes

  if [[ ! "${head}" =~ ^[0-9a-f]{40}([0-9a-f]{24})?$ ]]; then head="?"; fi
  if [[ "${head}" != "?" ]]; then
    if v="$("${GIT_RO[@]}" -C "${root}" show -s --format=%ct "${head}^{commit}" 2>/dev/null)" && [[ "${v}" =~ ^[0-9]+$ ]]; then
      hc_ep="${v}"; hc="$(epoch_iso "${hc_ep}")" || hc="?"
    else warn "${p}" "HEAD のコミット時刻"; fi
    if [[ "${det}" -eq 1 || -z "${br}" ]]; then remote=detached
    else
      local rc=0
      git -C "${root}" show-ref --verify --quiet "refs/remotes/origin/${br}" >/dev/null 2>&1 || rc=$?
      if [[ "${rc}" -eq 1 ]]; then remote=no-remote
      elif [[ "${rc}" -ne 0 ]]; then warn "${p}" "remote"
      elif v="$(git -C "${root}" rev-list --count "refs/remotes/origin/${br}..${head}" -- 2>/dev/null)" && [[ "${v}" =~ ^[0-9]+$ ]]; then
        if [[ "${v}" -eq 0 ]]; then remote=pushed; else remote="ahead:${v}"; fi
      else warn "${p}" "remote"; fi
    fi
  fi

  if [[ "${head}" != "?" ]]; then
    if [[ -n "${BASE_REF}" ]]; then
      local arc=0
      "${GIT_RO[@]}" -C "${root}" merge-base --is-ancestor "${head}" "${BASE_REF}" >/dev/null 2>&1 || arc=$?
      case "${arc}" in 0) anc=yes ;; 1) anc=no ;; esac
    fi
    if [[ "${det}" -eq 1 || -z "${br}" ]]; then pr="-"
    elif [[ -n "${GH_REPO_ARG}" ]]; then
      if query_prs "${br}" && wa_pr_summary "${head}" "${BASE_NAME}" "${PR_ROWS}"; then pr="${WA_PR}"; pmatch="${WA_PR_MATCH}"
      else pr="?"; pmatch=no; warn "${p}" "PR"; fi
    fi
  fi
  wa_merged "${anc}" "${pr}" "${pmatch}"

  if [[ -d "${p}" ]]; then
    if v="$(du -sk -- "${p}" 2>/dev/null)"; then v="${v%%[[:space:]]*}"; if [[ "${v}" =~ ^[0-9]+$ ]]; then size="${v}"; fi; fi
    [[ "${size}" != "?" ]] || warn "${p}" "サイズ"
    # .git・管理領域・commondir をファイルの読み取りだけで照合し、通ったときだけ中で git を呼ぶ。
    # トップレベルと HEAD も登録内容と一致するときだけ git の値を使う。
    local top="" own=0 live=""
    if wg_target_check "${p}" "${ROOT_COMMON}" \
      && top="$("${GIT_RO[@]}" -C "${p}" rev-parse --show-toplevel 2>/dev/null)" && [[ -n "${top}" && "${top}" -ef "${p}" ]]; then
      if [[ "${head}" == "?" ]]; then own=1
      elif live="$("${GIT_RO[@]}" -C "${p}" rev-parse --verify -q HEAD 2>/dev/null)" && [[ "${live}" == "${head}" ]]; then own=1; fi
    fi
    if [[ "${own}" -eq 1 ]]; then
      if probe_status "${p}"; then dirty="${S_DIRTY}"; untr="${S_UNTR}"; ign="${S_IGN}"
      else warn "${p}" "status（変更・未追跡・無視）"; fi
      if probe_index "${p}" "${WG_ADMIN}"; then
        hidden="${S_HIDDEN}"
        [[ "${dirty}" == "?" ]] || dirty=$((dirty + WG_SUB_CHANGED))
        # submodule のパスの中は調べないので、空だと確かめられなければ、ほかに変更が無くても clean と言わない。
        if [[ "${WG_SUBS}" -gt 0 || "${WG_SUB_CONTENT}" -gt 0 ]]; then
          [[ "${dirty}" != 0 ]] || dirty="?"
          warn "${p}" "submodule のパスの中（初期化済み、または空だと確かめられない）"
        fi
      else
        [[ "${dirty}" != 0 ]] || dirty="?"
        warn "${p}" "assume-unchanged・skip-worktree・submodule"
      fi
      idx="${WG_ADMIN}/index"
      if [[ -f "${idx}" ]]; then
        if last_ep="$(file_mtime "${idx}")"; then :; else last_ep=""; warn "${p}" "index の更新時刻"; fi
      fi
      # 最終更新は own のときだけ確定する（不一致なら HEAD 時刻へも落とさず不明のまま）。
      [[ -n "${last_ep}" ]] || last_ep="${hc_ep}"
      if [[ -n "${last_ep}" ]]; then
        last="$(epoch_iso "${last_ep}")" || last="?"
        if [[ "${NOW}" -ge "${last_ep}" ]]; then age=$(((NOW - last_ep) / 86400)); else age=0; fi
      fi
    else
      warn "${p}" "status（git 管理領域がこの worktree と一致しない）"
    fi
  else
    warn "${p}" "サイズ"; warn "${p}" "status（変更・未追跡・無視）"; warn "${p}" "最終更新"
  fi

  wa_classify "${dirty}" "${untr}" "${ign}" "${yn_l}" "${yn_p}" "${pr}" "${WA_MERGED}" "${hidden}"
  if [[ "${WA_CLASS}" == safe ]]; then
    wg_unseen_loss "${p}" "${WG_ADMIN}"
    if [[ -n "${WG_UNSEEN}" ]]; then
      WA_CLASS=review
      while IFS= read -r v; do [[ -z "${v}" ]] || echo "警告: ${p}: ${v}" >&2; done <<<"${WG_UNSEEN}"
    fi
  fi

  ROWS="${ROWS}$(sanitize "${p}")"$'\t'"${loc}"$'\t'"$(sanitize "${brs}")"$'\t'"${head}"$'\t'"${size}"$'\t'"${last}"$'\t'"${age}"$'\t'"${hc}"$'\t'"${dirty}"$'\t'"${untr}"$'\t'"${ign}"$'\t'"${yn_l}"$'\t'"${yn_p}"$'\t'"${meta}"$'\t'"$(sanitize "${slug}")"$'\t'"$(sanitize "${remote}")"$'\t'"$(sanitize "${WA_MERGED}")"$'\t'"$(sanitize "${pr}")"$'\t'"${WA_CLASS}"$'\t'"${hidden}"$'\n'
}

wg_worktree_list "${root}" || die "git worktree list に失敗した"
recs=(${WG_LIST[@]+"${WG_LIST[@]}"})

idx=0
p=""; head=""; br=""; det=0; lck=0; prn=0; have=0
flush() {
  [[ "${have}" -eq 1 ]] || return 0
  if [[ "${idx}" -gt 0 ]]; then audit_one "${p}" "${head}" "${br}" "${det}" "${lck}" "${prn}"; fi
  idx=$((idx + 1)); have=0
}
n=0
while [[ "${n}" -lt "${#recs[@]}" ]]; do
  line="${recs[${n}]}"; n=$((n + 1))
  case "${line}" in
    "worktree "*) flush; p="${line#worktree }"; head=""; br=""; det=0; lck=0; prn=0; have=1 ;;
    "HEAD "*) head="${line#HEAD }" ;;
    "branch "*) br="${line#branch }"; br="${br#refs/heads/}" ;;
    detached) det=1 ;;
    locked*) lck=1 ;;
    prunable*) prn=1 ;;
    "") flush ;;
  esac
done
flush

HEADER=$'path\tlocation\tbranch\thead\tsizeKB\tlastActivity\tageDays\theadCommitted\tdirty\tuntracked\tignored\tlocked\tprunable\tmeta\tslug\tremote\tmerged\tpr\tclass\thidden'
if [[ "${json}" -eq 1 ]]; then
  printf '%s' "${ROWS}" | jq -R -s '
    def s: if . == "?" then null else . end;
    def n: if . == "?" then null else tonumber end;
    def b: if . == "?" then null else . == "yes" end;
    split("\n") | map(select(length > 0) | split("\t")) | map({
      path: .[0], location: .[1], branch: .[2], head: (.[3] | s), sizeKB: (.[4] | n), lastActivity: (.[5] | s),
      ageDays: (.[6] | n), headCommitted: (.[7] | s), dirty: (.[8] | n), untracked: (.[9] | b), ignored: (.[10] | b),
      locked: (.[11] | b), prunable: (.[12] | b), meta: (.[13] | s), slug: .[14], remote: (.[15] | s), merged: (.[16] | s), pr: (.[17] | s), class: .[18], hidden: (.[19] | b) })'
else
  printf '%s\n%s' "${HEADER}" "${ROWS}"
fi
