#!/usr/bin/env bash
# worktree.sh: main worktree 直下の _/worktrees/<slug> に git worktree を作り、一覧し、安全ゲート付きで消す。
# 使い方: worktree.sh create --slug S --purpose T [--issue R] [--branch B] [--base REF] [--tool N]
#         worktree.sh list [--json]
#         worktree.sh remove (--slug S | --path P) [--dry-run]
# - 前提: git と jq（remove は find も）が使える。bash 3.2 と 5 の両方で動く
# - 終了コード: 0 成功 / 1 拒否・停止 / 2 使い方の誤り / 3 _/ が git に無視されていない（提案のみ・何も書かない）
#   / 4 remove が保持した（安全ゲートに当たった。何も消さない）
# 詳細: references/scripts.md
set -euo pipefail
export LC_ALL=C
unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE

die() { echo "エラー: $*" >&2; exit 1; }
usage() { echo "使い方: worktree.sh create --slug S --purpose T [--issue R] [--branch B] [--base REF] [--tool N] | list [--json] | remove (--slug S | --path P) [--dry-run]" >&2; exit 2; }

command -v git >/dev/null 2>&1 || die "git が無い"
command -v jq >/dev/null 2>&1 || die "jq が無い"

SELF_DIR="$(cd -P -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
# shellcheck source=lib/worktree-guard.sh
. "${SELF_DIR}/lib/worktree-guard.sh" || die "lib/worktree-guard.sh を読み込めない"

# main worktree のルート（porcelain -z の先頭エントリ）を実体のパスで返す。-z は NUL 区切りでパスを引用しない。
main_root() {
  local rec first="" n=0 bare=0
  wg_cwd_check || die "カレントの worktree の .git と管理領域（commondir）が一致しない。git を呼ばずに止める"
  while IFS= read -r -d '' rec; do
    if [[ "${n}" -eq 0 ]]; then first="${rec}"; fi
    n=$((n + 1))
    [[ -n "${rec}" ]] || break
    [[ "${rec}" != bare ]] || bare=1
  done < <(git -C "${WG_TOP:-.}" worktree list --porcelain -z 2>/dev/null)
  case "${first}" in
    "worktree "*) ;;
    *) die "main worktree を解決できない（git 2.36 以上が必要）" ;;
  esac
  [[ "${bare}" -eq 0 ]] || die "bare リポジトリは対象外"
  (cd -P -- "${first#worktree }" && pwd -P) || die "main worktree のパスへ移れない"
}

# 登録済み worktree に完全一致のパスがあるかを返す（porcelain -z で比較する）。
is_registered() {
  local rec
  while IFS= read -r -d '' rec; do
    [[ "${rec}" != "worktree $2" ]] || return 0
  done < <(git -C "$1" worktree list --porcelain -z 2>/dev/null)
  return 1
}

# 制御文字を空白に置き換える。
sanitize() { printf '%s' "$1" | tr '[:cntrl:]' ' '; }

# ディレクトリが symlink でも通常ディレクトリ以外でもないことを確かめる（無ければ通す）。
check_plain_dir() {
  if [[ -L "$1" ]]; then die "$1 は symlink のため拒否する"; fi
  if [[ -e "$1" && ! -d "$1" ]]; then die "$1 はディレクトリでない"; fi
}

cmd_create() {
  local slug="" purpose="" issue="" branch="" base="HEAD" tool="unknown" have_slug=0 have_purpose=0
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --slug|--purpose|--issue|--branch|--base|--tool)
        [[ $# -ge 2 ]] || usage
        case "$1" in
          --slug) slug="$2"; have_slug=1 ;;
          --purpose) purpose="$2"; have_purpose=1 ;;
          --issue) issue="$2" ;;
          --branch) branch="$2" ;;
          --base) base="$2" ;;
          --tool) tool="$2" ;;
        esac
        shift 2 ;;
      *) usage ;;
    esac
  done
  [[ "${have_slug}" -eq 1 && "${have_purpose}" -eq 1 ]] || usage

  [[ "${#slug}" -ge 1 && "${#slug}" -le 64 && "${slug}" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || die "slug は英小文字・数字・- だけ（64 文字以内、先頭末尾の - 不可）"
  [[ "${#purpose}" -ge 1 && "${#purpose}" -le 1500 ]] || die "purpose は 1〜500 文字（UTF-8 で 1500 バイト以内）"
  if [[ "${purpose}" =~ [[:cntrl:]] ]]; then die "purpose に制御文字は使えない"; fi
  if [[ -n "${issue}" ]]; then
    [[ "${issue}" =~ ^[0-9]+$ || "${issue}" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+#[0-9]+$ ]] || die "issue は N か owner/repo#N の形式"
  fi
  [[ "${tool}" =~ ^[A-Za-z0-9._-]{1,64}$ ]] || die "tool は [A-Za-z0-9._-]{1,64}"
  [[ -n "${branch}" ]] || branch="wt/${slug}"
  [[ "${branch}" != -* ]] || die "branch が - で始まる"
  [[ "${base}" != -* ]] || die "base が - で始まる"

  local root
  root="$(main_root)"
  git check-ref-format --branch "${branch}" >/dev/null 2>&1 || die "不正なブランチ名: ${branch}"
  local base_sha
  base_sha="$(git rev-parse --verify --quiet "${base}^{commit}")" || die "base を commit に解決できない: ${base}"
  if git -C "${root}" show-ref --verify --quiet "refs/heads/${branch}"; then die "ブランチが既にある: ${branch}"; fi

  local d_us="${root}/_" d_wt="${root}/_/worktrees" d_meta="${root}/_/worktrees/.meta"
  local path="${d_wt}/${slug}" meta="${d_meta}/${slug}.json"
  check_plain_dir "${d_us}"; check_plain_dir "${d_wt}"; check_plain_dir "${d_meta}"

  local rc=0
  git -C "${root}" check-ignore -q -- "_/worktrees/${slug}" 2>/dev/null || rc=$?
  if [[ "${rc}" -eq 1 ]]; then
    local ex
    ex="$(git -C "${root}" rev-parse --git-path info/exclude)" || die "info/exclude を解決できない"
    case "${ex}" in /*) ;; *) ex="${root}/${ex}" ;; esac
    {
      echo "_/ が git に無視されていない。何も書かずに止まる。"
      echo "提案: ${ex} に次の 1 行を追記してから再実行する。"
      echo "_/"
    } >&2
    exit 3
  elif [[ "${rc}" -ne 0 ]]; then
    die "check-ignore の検査に失敗した（終了コード ${rc}）"
  fi

  if [[ -e "${path}" || -L "${path}" ]]; then die "作成先が既にある: ${path}"; fi
  if [[ -e "${meta}" || -L "${meta}" ]]; then die "メタ情報が既にある: ${meta}"; fi
  if is_registered "${root}" "${path}"; then die "worktree として登録済み: ${path}"; fi

  mkdir -p -- "${d_meta}"
  check_plain_dir "${d_us}"; check_plain_dir "${d_wt}"; check_plain_dir "${d_meta}"
  local real
  real="$(cd -P -- "${d_wt}" && pwd -P)" || die "_/worktrees を解決できない"
  [[ "${real}" == "${d_wt}" ]] || die "_/worktrees の実体が範囲外: ${real}"

  git -C "${root}" worktree add -b "${branch}" -- "${path}" "${base_sha}" >&2 || die "git worktree add に失敗した"

  local created tmp
  created="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  tmp="$(mktemp "${d_meta}/.${slug}.json.XXXXXX")" || die "worktree は作成済み（${path}）。メタ情報の一時ファイルを作れない"
  if jq -n --arg slug "${slug}" --arg path "${path}" --arg purpose "${purpose}" --arg issue "${issue}" \
      --arg branch "${branch}" --arg base "${base}" --arg baseSha "${base_sha}" --arg createdAt "${created}" --arg tool "${tool}" \
      '{schemaVersion:1, slug:$slug, path:$path, purpose:$purpose, issue:(if $issue=="" then null else $issue end),
        branch:$branch, base:$base, baseSha:$baseSha, createdAt:$createdAt, createdBy:$tool}' >"${tmp}" \
      && mv -- "${tmp}" "${meta}"; then
    printf 'path=%s\nmeta=%s\n' "${path}" "${meta}"
  else
    rm -f -- "${tmp}"
    die "worktree は作成済み（${path}）だがメタ情報を書けなかった。worktree は消していない"
  fi
}

cmd_list() {
  local json=0
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --json) json=1; shift ;;
      *) usage ;;
    esac
  done
  local root
  root="$(main_root)"
  git -C "${root}" worktree list --porcelain -z >/dev/null || die "git worktree list に失敗した"

  local rows="" seen="" idx=0
  local p="" head="" br="" det=0 bare=0 lck=0 prn=0 have=0
  local d_wt="${root}/_/worktrees" d_meta="${root}/_/worktrees/.meta"

  flush() {
    [[ "${have}" -eq 1 ]] || return 0
    local kind flags="" slug="" purpose="" issue="" created="" by="" mp mf brs
    if [[ "${idx}" -eq 0 ]]; then kind=main; else kind=unmanaged; fi
    if [[ "${idx}" -gt 0 && "${p}" == "${d_wt}/"* && "${p#"${d_wt}/"}" != */* ]]; then
      slug="${p#"${d_wt}/"}"
      mp="${d_meta}/${slug}.json"
      seen="${seen}${slug}"$'\n'
      if [[ -f "${mp}" ]]; then
        if mf="$(jq -r 'select(type=="object") | [.path // "", (.purpose // "" | tostring), (.issue // "" | tostring), (.createdAt // "" | tostring), (.createdBy // "" | tostring)] | map(gsub("[[:cntrl:]]"; " ")) | join("\u001f")' "${mp}" 2>/dev/null)" && [[ -n "${mf}" ]]; then
          local mpath
          IFS=$'\x1f' read -r mpath purpose issue created by <<<"${mf}" || true
          if [[ "${mpath}" == "${p}" ]]; then kind=managed; else kind=invalid-meta; purpose=""; issue=""; created=""; by=""; fi
        else
          kind=invalid-meta
        fi
      fi
    fi
    [[ "${bare}" -eq 1 ]] && flags="${flags}bare,"
    [[ "${lck}" -eq 1 ]] && flags="${flags}locked,"
    [[ "${prn}" -eq 1 ]] && flags="${flags}prunable,"
    flags="${flags%,}"
    if [[ "${det}" -eq 1 || -z "${br}" ]]; then brs="(detached)"; else brs="${br}"; fi
    rows="${rows}$(sanitize "${kind}")"$'\t'"$(sanitize "${p}")"$'\t'"$(sanitize "${brs}")"$'\t'"$(sanitize "${head}")"$'\t'"${flags}"$'\t'"$(sanitize "${slug}")"$'\t'"$(sanitize "${purpose}")"$'\t'"$(sanitize "${issue}")"$'\t'"$(sanitize "${created}")"$'\t'"$(sanitize "${by}")"$'\n'
    idx=$((idx + 1))
  }

  local line
  while IFS= read -r -d '' line; do
    case "${line}" in
      "worktree "*) flush; p="${line#worktree }"; head=""; br=""; det=0; bare=0; lck=0; prn=0; have=1 ;;
      "HEAD "*) head="${line#HEAD }"; head="${head:0:12}" ;;
      "branch "*) br="${line#branch }"; br="${br#refs/heads/}" ;;
      detached) det=1 ;;
      bare) bare=1 ;;
      locked*) lck=1 ;;
      prunable*) prn=1 ;;
      "") flush; have=0 ;;
    esac
  done < <(git -C "${root}" worktree list --porcelain -z)
  flush

  if [[ -d "${d_meta}" && ! -L "${d_meta}" ]]; then
    local f s
    for f in "${d_meta}"/*.json; do
      [[ -f "${f}" ]] || continue
      s="${f##*/}"; s="${s%.json}"
      if ! grep -Fxq -- "${s}" <<<"${seen}"; then
        rows="${rows}orphan-meta"$'\t'"$(sanitize "${d_wt}/${s}")"$'\t\t\t\t'"$(sanitize "${s}")"$'\t\t\t\t\n'
      fi
    done
  fi

  if [[ "${json}" -eq 1 ]]; then
    printf '%s' "${rows}" | jq -R -s 'split("\n") | map(select(length>0) | split("\t")) | map({kind:.[0], path:.[1], branch:.[2], head:.[3], flags:.[4], slug:.[5], purpose:.[6], issue:.[7], createdAt:.[8], createdBy:.[9]})'
  else
    printf 'kind\tpath\tbranch\thead\tflags\tslug\tpurpose\tissue\tcreatedAt\tcreatedBy\n%s' "${rows}"
  fi
}

# 証拠で消してよいと確かめられた worktree だけを消す。--force も再帰 rm も使わず、git が拒めば残す。
# - 保持（exit 4）: lock・実体なし・未コミット・未追跡・無視ファイル・submodule・進行中の操作・固有の ref・検査不能・辿れない detached・cwd が対象内
# - ブランチは消さない。未 push は通知のみ。prune は 1 件消したときだけ（全体に効く）
cmd_remove() {
  local slug="" tpath="" dry=0
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --slug) [[ $# -ge 2 ]] || usage; slug="$2"; shift 2 ;;
      --path) [[ $# -ge 2 ]] || usage; tpath="$2"; shift 2 ;;
      --dry-run) dry=1; shift ;;
      *) usage ;;
    esac
  done
  if [[ -n "${slug}" && -n "${tpath}" ]]; then usage; fi
  if [[ -z "${slug}" && -z "${tpath}" ]]; then usage; fi
  command -v find >/dev/null 2>&1 || die "find が無い"

  local root
  root="$(main_root)"
  local d_us="${root}/_" d_wt="${root}/_/worktrees" d_meta="${root}/_/worktrees/.meta" path
  if [[ -n "${slug}" ]]; then
    [[ "${#slug}" -le 64 && "${slug}" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || die "slug は英小文字・数字・- だけ（64 文字以内、先頭末尾の - 不可）"
    path="${d_wt}/${slug}"
  else
    case "${tpath}" in /*) ;; *) die "path は絶対パスだけ" ;; esac
    if [[ "${tpath}" =~ [[:cntrl:]] ]]; then die "path に制御文字は使えない"; fi
    case "${tpath}" in */./*|*/../*|*/.|*/..) die "path に . や .. の成分は使えない" ;; esac
    while [[ "${tpath}" == ?*/ ]]; do tpath="${tpath%/}"; done
    [[ ! -L "${tpath}" ]] || die "${tpath} は symlink のため拒否する"
    if [[ -d "${tpath}" ]]; then path="$(cd -P -- "${tpath}" && pwd -P)" || die "path を解決できない"; else path="${tpath}"; fi
    [[ "${path}" == "${root}/"* ]] || die "main worktree のルートの外は扱わない: ${path}"
  fi
  check_plain_dir "${d_us}"; check_plain_dir "${d_wt}"
  [[ ! -L "${path}" ]] || die "${path} は symlink のため拒否する"

  git -C "${root}" worktree list --porcelain -z >/dev/null || die "git worktree list に失敗した"
  local found=0 foundidx=0 idx=0 risky=0 t_head="" t_br="" t_det=0 t_lck=0 t_prn=0 t_bare=0
  local p="" head="" br="" det=0 bare=0 lck=0 prn=0 have=0 line
  rm_flush() {
    [[ "${have}" -eq 1 ]] || return 0
    if [[ "${p}" == "${path}" ]]; then
      found=1; foundidx="${idx}"; t_head="${head}"; t_br="${br}"; t_det="${det}"; t_lck="${lck}"; t_prn="${prn}"; t_bare="${bare}"
    elif [[ "${prn}" -eq 1 && ( "${det}" -eq 1 || -z "${br}" || "${head}" =~ ^0+$ ) ]]; then
      risky=1
    fi
    idx=$((idx + 1))
  }
  while IFS= read -r -d '' line; do
    case "${line}" in
      "worktree "*) rm_flush; p="${line#worktree }"; head=""; br=""; det=0; bare=0; lck=0; prn=0; have=1 ;;
      "HEAD "*) head="${line#HEAD }" ;;
      "branch "*) br="${line#branch }"; br="${br#refs/heads/}" ;;
      detached) det=1 ;;
      bare) bare=1 ;;
      locked*) lck=1 ;;
      prunable*) prn=1 ;;
      "") rm_flush; have=0 ;;
    esac
  done < <(git -C "${root}" worktree list --porcelain -z)
  rm_flush
  [[ "${found}" -eq 1 ]] || die "worktree として登録されていない: ${path}"
  [[ "${foundidx}" -ne 0 ]] || die "main worktree は消せない"
  [[ "${t_bare}" -eq 0 ]] || die "bare は対象外"

  local common
  common="$(cd -P -- "${root}" && cd -P -- "$(git rev-parse --git-common-dir)" && pwd -P)" || common=""

  local reasons=""
  add_reason() { reasons="${reasons}$1"$'\n'; }
  local cur
  cur="$(pwd -P)" || cur=""
  if [[ "${cur}" == "${path}" || "${cur}" == "${path}/"* ]]; then add_reason "カレントディレクトリが対象の中にある"; fi
  if [[ "${t_lck}" -eq 1 ]]; then add_reason "lock されている"; fi
  if [[ "${t_prn}" -eq 1 || ! -d "${path}" ]]; then
    add_reason "実体が無い（git worktree prune の対象。中を検査できない）"
  else
    if ! wg_target_check "${path}" "${common}"; then
      add_reason ".git の構成を検証できない（検査不能）"
    else
      local top out rc=0 nm=0 nu=0 ni=0 base raw skip=0
      top="$("${WG_GIT[@]}" -C "${path}" rev-parse --show-toplevel 2>/dev/null)" || top=""
      if [[ -z "${top}" || "$(cd -P -- "${top}" 2>/dev/null && pwd -P)" != "${path}" ]]; then
        add_reason "git のトップレベルが対象と一致しない（検査不能）"
      else
        # submodule の中へは降りない。gitlink の変更と初期化済みの submodule は index から調べる。
        if out="$("${WG_GIT[@]}" -C "${path}" ls-files -v -s -z 2>/dev/null | tr '\n\0' '\001\n')"; then
          wg_scan_index "${path}" "${WG_ADMIN}" "${out}"
          [[ "${WG_HIDDEN}" -eq 0 ]] || add_reason "assume-unchanged / skip-worktree のファイルがある（${WG_HIDDEN} 件。変更を検査できない）"
          [[ "${WG_SUBS}" -eq 0 ]] || add_reason "初期化済みの submodule を含む"
          [[ "${WG_SUB_CONTENT}" -eq 0 ]] || add_reason "submodule のパスに中身がある、または空だと確かめられない（${WG_SUB_CONTENT} 件。status に出ない）"
          base="${t_head}"
          if [[ "${base}" =~ ^0+$ ]]; then base="$(git -C "${root}" hash-object -t tree /dev/null 2>/dev/null)" || base=""; fi
          if [[ -n "${base}" ]] && raw="$("${WG_GIT[@]}" -C "${path}" diff-index --cached --raw --no-renames --no-ext-diff --ignore-submodules=none "${base}" -- 2>/dev/null)"; then
            wg_scan_gitlinks "${raw}"
            nm="${WG_SUB_CHANGED}"
          else
            add_reason "submodule を検査できない（検査不能）"
          fi
        else
          add_reason "git ls-files に失敗した（検査不能）"
        fi
        # NUL を改行に、名前の中の改行を \001 に置き換え、1 行 1 項目で読む。R・C の次の項目は旧パス。
        out="$("${WG_GIT[@]}" -C "${path}" ${WG_CASE:+-c "${WG_CASE}"} status --porcelain=v1 -z --untracked-files=all --ignored=matching --ignore-submodules=all 2>/dev/null | tr '\n\0' '\001\n')" || rc=$?
        if [[ "${rc}" -ne 0 ]]; then
          add_reason "git status に失敗した（検査不能）"
        else
          while IFS= read -r line; do
            if [[ "${skip}" -eq 1 ]]; then skip=0; continue; fi
            [[ -n "${line}" ]] || continue
            case "${line:0:2}" in
              *[RC]*) nm=$((nm + 1)); skip=1 ;;
              '!!') ni=$((ni + 1)) ;;
              '??') nu=$((nu + 1)) ;;
              *) nm=$((nm + 1)) ;;
            esac
          done <<<"${out}"
        fi
        [[ "${nm}" -eq 0 ]] || add_reason "未コミットの変更がある（${nm} 件）"
        [[ "${nu}" -eq 0 ]] || add_reason "未追跡ファイルがある（${nu} 件）"
        [[ "${ni}" -eq 0 ]] || add_reason "無視ファイルがある（${ni} 件）"
        wg_unseen_loss "${path}" "${WG_ADMIN}"
        reasons="${reasons}${WG_UNSEEN}"
        if [[ "${t_det}" -eq 1 ]]; then
          local refs
          if refs="$(git -C "${root}" for-each-ref --count=1 --contains "${t_head}" refs/heads refs/remotes refs/tags 2>/dev/null)"; then
            [[ -n "${refs}" ]] || add_reason "detached の HEAD がどのブランチ・リモート・タグからも辿れない"
          else
            add_reason "detached の HEAD の到達性を検査できない（検査不能）"
          fi
        fi
      fi
    fi
  fi

  local branch="${t_br}" unpushed="unknown" n
  if [[ "${t_det}" -eq 1 || -z "${branch}" ]]; then branch="(detached)"; fi
  if [[ -n "${t_head}" && ! "${t_head}" =~ ^0+$ ]]; then
    if [[ -n "$(git -C "${root}" for-each-ref --count=1 refs/remotes 2>/dev/null)" ]] \
        && n="$(git -C "${root}" rev-list --count "${t_head}" --not --remotes 2>/dev/null)" && [[ "${n}" =~ ^[0-9]+$ ]]; then
      unpushed="${n}"
      [[ "${n}" -eq 0 ]] || echo "通知: ブランチ ${branch} に未 push のコミットが ${n} 件ある（ブランチは残す）" >&2
    fi
  fi

  if [[ -n "${reasons}" ]]; then
    while IFS= read -r line; do [[ -z "${line}" ]] || echo "保持: ${line}" >&2; done <<<"${reasons}"
    exit 4
  fi

  local mslug="" meta="none"
  if [[ "${path}" == "${d_wt}/"* && "${path#"${d_wt}/"}" != */* ]]; then
    mslug="${path#"${d_wt}/"}"
    [[ "${mslug}" != .meta ]] || die ".meta は対象にできない"
    check_plain_dir "${d_meta}"
    if [[ -f "${d_meta}/${mslug}.json" && ! -L "${d_meta}/${mslug}.json" ]]; then meta="${d_meta}/${mslug}.json"; fi
  fi
  if [[ "${dry}" -eq 1 ]]; then
    printf 'would-remove=%s\nbranch=%s\nunpushed=%s\nmeta=%s\n' "${path}" "${branch}" "${unpushed}" "${meta}"
    return 0
  fi

  # WG_GIT で呼ぶ: git が中で走らせる status に、対象の中のフックを動かさせない（index を書き戻さなければ post-index-change も走らない）。
  local err
  err="$("${WG_GIT[@]}" -C "${root}" worktree remove -- "${path}" 2>&1)" || {
    echo "保持: git worktree remove が拒否した: $(sanitize "${err}")" >&2
    exit 4
  }
  if [[ -e "${path}" || -L "${path}" ]] || is_registered "${root}" "${path}"; then
    die "削除後も worktree が残っている: ${path}"
  fi

  local prune="skipped"
  if ! wg_no_admin_links "${common}"; then
    echo "警告: 管理領域（worktrees）に symlink がある、または検査できないため prune をスキップした" >&2
  elif [[ "${risky}" -eq 0 ]]; then
    if git -C "${root}" worktree prune; then prune="done"; else echo "警告: git worktree prune に失敗した" >&2; prune="failed"; fi
  else
    echo "警告: コミットの唯一の参照かもしれない実体なしの登録があるため prune をスキップした" >&2
  fi

  local meta_removed="none"
  if [[ "${meta}" != none ]]; then
    if jq -e --arg p "${path}" 'type=="object" and .path == $p' "${meta}" >/dev/null 2>&1; then
      rm -f -- "${meta}" && meta_removed="${meta}"
    else
      echo "警告: メタ情報の path が一致しない（または読めない）ため残した: ${meta}" >&2
    fi
  fi
  printf 'removed=%s\nbranch=%s\nunpushed=%s\nmeta-removed=%s\nprune=%s\n' "${path}" "${branch}" "${unpushed}" "${meta_removed}" "${prune}"
}

[[ $# -ge 1 ]] || usage
sub="$1"; shift
case "${sub}" in
  create) cmd_create "$@" ;;
  list) cmd_list "$@" ;;
  remove) cmd_remove "$@" ;;
  *) usage ;;
esac
