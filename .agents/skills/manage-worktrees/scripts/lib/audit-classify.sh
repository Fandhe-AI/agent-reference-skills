# shellcheck shell=bash
# audit-classify.sh: audit.sh の判定だけの純関数（source 専用）。
# - 契約: exit しない。git・gh・ネットワークを呼ばない。何も出力しない。結果は WA_* 変数と return 値で返す
# - set -e / -u・trap は置かない。bash 3.2 互換（mapfile・連想配列を使わない）
# - 不明（?）は陽性にも safe の根拠にもしない（fail-closed）。詳細: references/audit.md

# wa_github_repo URL: github.com の origin URL から owner/repo を WA_REPO へ。合わなければ空で return 1。
wa_github_repo() {
  WA_REPO=""
  local u="$1" re='^(https://github\.com/|git@github\.com:|ssh://git@github\.com/)([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)$' o r
  [[ "${u}" =~ ${re} ]] || return 1
  o="${BASH_REMATCH[2]}"; r="${BASH_REMATCH[3]}"
  r="${r%.git}"
  case "${o}" in .|..) return 1 ;; esac
  case "${r}" in ""|.|..) return 1 ;; esac
  # shellcheck disable=SC2034  # source 元が読む結果変数
  WA_REPO="${o}/${r}"
}

# wa_pr_summary HEAD BASE_NAME ROWS: ROWS は 1 行 1 PR の「number state oid baseRefName」（cross-repo は除外済み）。
# WA_PR は open:N・merged:N・closed:N・none、形式不正なら ?（return 1）。WA_PR_MATCH は MERGED が HEAD・base と一致するか。
wa_pr_summary() {
  WA_PR="?"; WA_PR_MATCH=no
  local head="$1" base="$2" rows="$3" line num st oid bn extra
  local open="" mm="" mo="" cl="" any=0
  if [[ -z "${rows}" ]]; then WA_PR=none; return 0; fi
  while IFS= read -r line; do
    [[ -n "${line}" ]] || continue
    num=""; st=""; oid=""; bn=""; extra=""
    read -r num st oid bn extra <<<"${line}"
    [[ "${num}" =~ ^[0-9]{1,9}$ && -n "${bn}" && -z "${extra}" ]] || return 1
    [[ "${oid}" =~ ^[0-9a-f]{40}([0-9a-f]{24})?$ ]] || return 1
    num=$((10#${num})); any=1
    case "${st}" in
      OPEN) if [[ -z "${open}" || "${num}" -lt "${open}" ]]; then open="${num}"; fi ;;
      MERGED)
        if [[ "${oid}" == "${head}" && -n "${base}" && "${bn}" == "${base}" ]]; then
          if [[ -z "${mm}" || "${num}" -lt "${mm}" ]]; then mm="${num}"; fi
        elif [[ -z "${mo}" || "${num}" -lt "${mo}" ]]; then mo="${num}"; fi ;;
      CLOSED) if [[ -z "${cl}" || "${num}" -lt "${cl}" ]]; then cl="${num}"; fi ;;
      *) return 1 ;;
    esac
  done <<<"${rows}"
  [[ "${any}" -eq 1 ]] || { WA_PR=none; return 0; }
  # shellcheck disable=SC2034  # source 元が読む結果変数
  if [[ -n "${open}" ]]; then WA_PR="open:${open}"
  elif [[ -n "${mm}" ]]; then WA_PR="merged:${mm}"; WA_PR_MATCH=yes
  elif [[ -n "${mo}" ]]; then WA_PR="merged:${mo}"
  else WA_PR="closed:${cl}"; fi
  return 0
}

# wa_merged ANCESTOR(yes|no|?) PR PR_MATCH(yes|no): WA_MERGED は ancestor・pr・no・?。
wa_merged() {
  local anc="$1" pr="$2" match="$3"
  # shellcheck disable=SC2034  # source 元が読む結果変数
  if [[ "${anc}" == yes ]]; then WA_MERGED=ancestor
  elif [[ "${pr}" != "?" && "${pr}" != "-" && "${match}" == yes ]]; then WA_MERGED="pr"
  elif [[ "${anc}" == no && "${pr}" != "?" ]]; then WA_MERGED=no
  else WA_MERGED="?"; fi
}

# wa_classify DIRTY UNTR IGN LOCKED PRUNABLE PR MERGED HIDDEN: WA_CLASS は wip・open-pr・safe・review（先に当たった順）。
# HIDDEN は assume-unchanged・skip-worktree の追跡ファイルの有無（yes|no|?。省略は ?）。その変更は status に出ないので no のときだけ safe にする。
wa_classify() {
  local dirty="$1" untr="$2" ign="$3" lck="$4" prn="$5" pr="$6" mg="$7" hid="${8:-?}"
  if [[ "${dirty}" =~ ^[1-9][0-9]*$ || "${untr}" == yes || "${ign}" == yes ]]; then WA_CLASS=wip; return 0; fi
  case "${pr}" in open:*) WA_CLASS="open-pr"; return 0 ;; esac
  WA_CLASS=review
  [[ "${dirty}" == 0 && "${untr}" == no && "${ign}" == no && "${lck}" == no && "${prn}" == no && "${hid}" == no ]] || return 0
  case "${pr}" in none|merged:*|closed:*|-) ;; *) return 0 ;; esac
  # shellcheck disable=SC2034  # source 元が読む結果変数
  case "${mg}" in ancestor|pr) WA_CLASS=safe ;; esac
  return 0
}
