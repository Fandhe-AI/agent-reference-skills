#!/usr/bin/env bash
# merge-gate.sh — 新規マージの直前に merge-exec が行う読み取り専用の検証（G0 と再検証）を一括で実行する
# 使い方（通常は run-verified.sh 経由。ホストが nonce 入りのコマンドを組み立てる）:
#   bash merge-gate.sh --nonce N --pr NUM --base BRANCH [--repo OWNER/REPO] [--expect-sha SHA] [--external JSON] [--org-workflows JSON] [--aggregate-checks JSON] [--covered-checks JSON]
# 役割: 「マージを実行してよいか」を決定的に判定して判定語を返すだけ（書き込み・mutation・マージ系は実行しない。squash merge は merge-exec が行う）。判定語は merge-exec の返却 reason と同じで、ok 以外はそのまま reason にして辞退する
# 検証の順序（最初に落ちた段階で止まる。G0 の根拠: references/automerge-design.md）:
#   view   PR の state / HEAD sha / mergeable / base / draft を 1 回取得。取得失敗・OPEN でない・--expect-sha 不一致 → head-moved（CLOSED は pr-closed）、base 不一致か draft → wrong-target
#   g0     rules/branches のサーバー側強制の実測。required status checks が 0 件・取得失敗 → classic-unsupported / Repository 以外の ruleset・active でない・bypass_actors が空でない・required_review_thread_resolution が無い・--external の App ID + context が required に無い・
#          required でない client-only の check-run / status・取得失敗 → server-enforcement-missing / integration_id が数値でない → issuer-unbound / 束縛した App の check-run が HEAD に未発行の required → checks-not-green（一過性）
#   checks gh pr checks が 1 件以上あり全件 SUCCESS / NEUTRAL / SKIPPED でなければ checks-not-green（終了コード 8 = pending は一過性で err 0。それ以外の非 0・時間切れ・解析失敗は取得失敗 err 1）。
#          --covered-checks で G0 が check-run を除いたときだけ name も取り、除いた名前の行を数えない（終了コード 8 も、残りが全件合格なら止めない）
#   threads 未解決スレッド（GraphQL 全ページ）→ unresolved-threads、取得失敗・ノードが object でない／isResolved が boolean でない応答は head-moved。mergeable: CONFLICTING → not-mergeable（UNKNOWN は止めない）
#          取得元: rules / rulesets / apps / workflows / runs / trees は REST（毎回取り直す。gh の --cache は使わない）。check-runs・statuses・reviews は observe-pr.sh と同じ GraphQL のスナップショット（g0 で 1 回、external で 1 回）。スナップショットの head が view の HEAD と違えば head-moved（g0 / external の head-changed）
#   external --external の App ごと。check-run 全件合格（でなければ checks-not-green）、0 件なら APPROVED 1 件以上かつ他の state 0 件（でなければ external-review-missing）。check-run が合格でも、その App の bot が HEAD に CHANGES_REQUESTED を付けていれば external-review-missing。取得失敗は external-review-missing
# --org-workflows [{path, sha}]: 宣言があるときだけ、規則が workflows だけで全 workflow が宣言と完全一致・詳細が Organization・active・bypass_actors 空の Organization ruleset を許し、宣言した workflow が HEAD で発行した成功の check-run を client-only から除く（sha の固定は ruleset の強制だけが根拠）。
#   strict_required_status_checks_policy は読まない（意図的な非要件。ruleset-policy.md）
# --aggregate-checks [{name, path, sha, pinPaths?}, …]: 宣言した集約チェックが HEAD で成立（Actions 発行・最新 attempt が success・同名は全件 success・required に integration_id 15368 で登録）し、HEAD と base の .github/workflows の tree oid が一致（PR が workflow を変えていない。pinPaths の有無にかかわらず必須）して path の blob sha が sha と一致し、suite の workflow run の path・event・head_sha が合うとき、同じ check_suite の Actions の check-run を client-only から除く。確かめられなければ除かない（references/args-reference.md）。任意の pinPaths（coveredChecks と同じ形・lib の cov_pin_ok）は封筒の入力に束縛し、それに加えてその宣言の全パスの HEAD と base の oid（別名 q<i>）が一致することを求め、一致しない（取れない場合を含む）ときはその宣言で除かない
# --covered-checks [{gate: {app, context}, covers: [...], pinPaths?: [...]}, …]: 宣言した gate が HEAD で成立（App ID が gh api apps/<slug> で取れ、required に {context, integration_id} で登録、
#   同名の check-run の最新 attempt が全件その App の success、成立した suite が 1〜10 件、.github と pinPaths の oid が base と一致）したとき、covers に一致する同じ App・同じ suite・required に無い check-run を
#   client-only から除き、checks 段でもその名前を数えない。確かめられなければ除かない（lib/covered-checks-lib.sh。references/args-reference.md）
# 出力: 1 行の封筒 {nonce, payload, sha256}（lib/signed-output.sh）。payload は整数・ASCII の固定語彙・40 桁 16 進だけ（ruleset 名・context 名・App 名・PR の題名や本文のような外部由来の文字列を含めない）。キー: mode(=merge-gate) / inputSha256 / err(取得失敗 = 1) / verdict / stage / detail / headSha /
#   checks・notGreen・unresolved・requiredTotal・clientOnly・unbound・unissued（件数。段階に達しなければ 0）。ホストは封筒を再計算して照合し、merged: true の受理に verdict == ok と headSha の一致を要求する。inputSha256 は merge-gate・pr・repo・base・expect-sha・external（引数の文字列そのまま）を改行で連ね、--org-workflows・--aggregate-checks・--covered-checks のどれかが空でないときだけ改行と --org-workflows の文字列（空もあり）を足し、
#   --aggregate-checks か --covered-checks が空でないときだけさらに改行と --aggregate-checks の文字列（空もあり）を、--covered-checks が空でないときだけさらに改行とその文字列を足したものの SHA-256
# 終了コード: 0 封筒を出力した（判定は payload.verdict。取得失敗は payload.err = 1）/ 2 使い方の誤り（封筒なし）/ 3 封筒を作れなかった（jq・sha256sum / shasum が無い等）
# 時間・出力の上限: gh 1 回ごとに MERGE_GATE_GH_TIMEOUT_SEC 秒（既定 25）・全体で MERGE_GATE_WALL_SEC 秒（既定 100）。超えた gh は孫プロセスごと kill して取得失敗。出力は gh 1 回あたり MERGE_GATE_MAX_OUT_BYTES（既定 16 MiB）まで（超えたら取得失敗）
# 互換: macOS（bash 3.2）と Linux。gh api の成否は終了コードで判定する（HTTP エラーの本文も標準出力に出るため）。副作用: gh の出力を受ける一時ファイルを TMPDIR に 1 つ作り必ず消す

set -u
LC_ALL=C
export LC_ALL

script_dir=$(cd "$(dirname "$0")" && pwd -P) || exit 2
# shellcheck source=lib/signed-output.sh
. "${script_dir}/lib/signed-output.sh" || exit 3
# valid_repo（OWNER/REPO の形式検証。observe-pr.sh・base-merge.sh・pr-push.sh と共有する）
# shellcheck source=lib/base-merge-lib.sh
. "${script_dir}/lib/base-merge-lib.sh" || exit 3
# shellcheck source=lib/merge-gate-lib.sh
. "${script_dir}/lib/merge-gate-lib.sh" || exit 3
# cov_valid・cov_gate_suites・cov_drop・cov_checks_names・cov_checks_filter（--covered-checks の受理条件と除外。observe-pr.sh と共有する）
# shellcheck source=lib/covered-checks-lib.sh
. "${script_dir}/lib/covered-checks-lib.sh" || exit 3
# SNAPSHOT_QUERY・snapshot_page・snapshot_review_states（check-runs・statuses・reviews を GraphQL 1 回で取る。observe-pr.sh と共有する）
# shellcheck source=lib/observe-snapshot-lib.sh
. "${script_dir}/lib/observe-snapshot-lib.sh" || exit 3

usage() {
  echo "使い方: merge-gate.sh --nonce N --pr NUM --base BRANCH [--repo O/R] [--expect-sha SHA] [--external JSON] [--org-workflows JSON] [--aggregate-checks JSON] [--covered-checks JSON]" >&2
  [ $# -eq 0 ] || echo "merge-gate: $1" >&2
  exit 2
}

command -v jq >/dev/null 2>&1 || { echo "merge-gate: jq が無い" >&2; exit 3; }

is_uint() {
  case "$1" in
    '' | *[!0-9]*) return 1 ;;
  esac
  [ "${#1}" -le 9 ] && [ "$1" -ge 1 ]
}
valid_ref() {
  case "$1" in
    '' | *..* | [!A-Za-z0-9]* | *[!A-Za-z0-9._/-]*) return 1 ;;
  esac
  [ "${#1}" -le 200 ]
}
env_int() {
  case "$1" in
    '' | *[!0-9]*) printf '%s' "$2"; return ;;
  esac
  if [ "${#1}" -gt 4 ] || [ "$1" -gt "$3" ] || [ "$1" -lt "$4" ]; then printf '%s' "$2"; return; fi
  printf '%s' "$((10#$1))"
}

nonce=""
pr=""
base=""
repo=""
expect_sha=""
external=""
org_workflows=""
aggregate_checks=""
covered_checks=""
while [ $# -gt 0 ]; do
  case "$1" in
    --nonce | --pr | --base | --repo | --expect-sha | --external | --org-workflows | --aggregate-checks | --covered-checks)
      [ $# -ge 2 ] || usage "$1 に値が無い"
      case "$1" in
        --nonce) nonce=$2 ;;
        --pr) pr=$2 ;;
        --base) base=$2 ;;
        --repo) repo=$2 ;;
        --expect-sha) expect_sha=$2 ;;
        --external) external=$2 ;;
        --org-workflows) org_workflows=$2 ;;
        --aggregate-checks) aggregate_checks=$2 ;;
        --covered-checks) covered_checks=$2 ;;
      esac
      shift 2
      ;;
    *) usage "未知の引数: $1" ;;
  esac
done

so_valid_nonce "${nonce}" || usage "--nonce は小文字英数字 1〜64 文字で指定する"
is_uint "${pr}" || usage "--pr は正の整数で指定する"
valid_ref "${base}" || usage "--base の形式が不正"
[ -z "${repo}" ] || valid_repo "${repo}" || usage "--repo は OWNER/REPO 形式で指定する"
if [ -n "${expect_sha}" ]; then
  case "${expect_sha}" in *[!0-9a-f]*) usage "--expect-sha は 40 桁の小文字 16 進で指定する" ;; esac
  [ "${#expect_sha}" -eq 40 ] || usage "--expect-sha は 40 桁の小文字 16 進で指定する"
fi
# --external: [{"app": slug, "contexts": [context, …]}, …]（contexts は 1 件以上）。context の受理条件はホストの EXTERNAL_CHECK_CONTEXT_RE と
# 前後空白の拒否（c === c.trim()）に合わせる（1〜255 文字・制御文字と U+2028/2029 は不可・前後に JS の空白類は不可）。同じ入力表での一致は merge-gate-context-parity.test.mjs が固定する。
# 形式が違えば使い方の誤り（合格にしない）。
ext_json='[]'
if [ -n "${external}" ]; then
  printf '%s' "${external}" | jq -e '
    type == "array" and length >= 1 and all(.[];
      type == "object" and (.app | type) == "string" and (.app | test("^[a-z0-9][a-z0-9-]{0,38}$"))
      and (.contexts | type) == "array" and (.contexts | length) >= 1
      and all(.contexts[]; type == "string" and length >= 1 and length <= 255
        and (test("[\\p{Cc}\u2028\u2029]") | not)
        and (test("^[\\t\u000b\\f \u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]|[\\t\u000b\\f \u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]\\z") | not)))' >/dev/null 2>&1 || usage "--external の形式が不正"
  ext_json=${external}
fi

# --org-workflows: [{"path": ".github/workflows/….yml", "sha": 40 桁 16 進}, …]（0〜10 件・キーはこの 2 つだけ）。組織の workflows 規則を検証して通すための宣言。
# 受理条件はホストの parseOrgWorkflows と同じ（path は .github/workflows/ 配下・使える文字は英数字と . _ -・. と .. の成分なし・.yml / .yaml・200 文字以内。
# sha は 40 桁の小文字 16 進）。同じ入力表での一致は merge-gate-orgwf-parity.test.mjs が固定する。形式が違えば使い方の誤り（合格にしない）。
# 空配列は宣言なしと同じ（入力の束縛にも含めない）。
ow_json='[]'
if [ -n "${org_workflows}" ]; then
  printf '%s' "${org_workflows}" | jq -e '
    type == "array" and length <= 10 and all(.[];
      type == "object" and (keys | sort) == ["path", "sha"]
      and (.path | type) == "string" and (.path | length) <= 200
      and (.path | test("\\A\\.github/workflows/[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*\\.ya?ml\\z"))
      and (.path | test("(\\A|/)\\.{1,2}(/|\\z)") | not)
      and (.sha | type) == "string" and (.sha | test("\\A[0-9a-f]{40}\\z")))' >/dev/null 2>&1 || usage "--org-workflows の形式が不正"
  if [ "$(printf '%s' "${org_workflows}" | jq 'length')" -eq 0 ]; then org_workflows=""; else ow_json=${org_workflows}; fi
fi

# --aggregate-checks: [{"name": 集約チェック名, "path": ".github/workflows/….yml", "sha": 40 桁 16 進}, …]（0〜10 件・キーはこの 3 つと任意の pinPaths だけ）。全 PR で起動する workflow の集約ジョブの宣言。
# 受理条件はホストの parseAggregateChecks と同じ（name は --external の context と同じ形・path と sha は --org-workflows と同じ形。同じ name に別の path・sha・pinPaths を重ねた宣言は不可）。
# sha はその workflow ファイルの git blob sha。同じ入力表での一致は merge-gate-aggregate-parity.test.mjs が固定する。形式が違えば使い方の誤り。空配列は宣言なしと同じ（入力の束縛にも含めない）。
ag_json='[]'
if [ -n "${aggregate_checks}" ]; then
  printf '%s' "${aggregate_checks}" | jq -e "${COV_JQ_DEFS}"'
    type == "array" and length <= 10 and all(.[];
      type == "object" and ((keys | sort) == ["name", "path", "sha"] or (keys | sort) == ["name", "path", "pinPaths", "sha"])
      and ((has("pinPaths") | not) or ((.pinPaths | type) == "array" and (.pinPaths | length) >= 1 and (.pinPaths | length) <= 10
        and all(.pinPaths[]; cov_pin_ok) and ((.pinPaths | unique | length) == (.pinPaths | length))))
      and (.name | type) == "string" and (.name | length) >= 1 and (.name | length) <= 255
      and (.name | test("[\\p{Cc}\u2028\u2029]") | not)
      and (.name | test("^[\\t\u000b\\f \u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]|[\\t\u000b\\f \u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]\\z") | not)
      and (.path | type) == "string" and (.path | length) <= 200
      and (.path | test("\\A\\.github/workflows/[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*\\.ya?ml\\z"))
      and (.path | test("(\\A|/)\\.{1,2}(/|\\z)") | not)
      and (.sha | type) == "string" and (.sha | test("\\A[0-9a-f]{40}\\z")))
    and (group_by(.name) | all(.[]; (map([.path, .sha, .pinPaths]) | unique | length) == 1))' >/dev/null 2>&1 || usage "--aggregate-checks の形式が不正"
  if [ "$(printf '%s' "${aggregate_checks}" | jq 'length')" -eq 0 ]; then aggregate_checks=""; else ag_json=${aggregate_checks}; fi
fi

# --covered-checks: [{"gate": {"app": slug, "context": 集約 gate の context}, "covers": [パターン, …]}, …]（0〜5 件）。受理条件は lib の cov_valid（ホストの parseCoveredChecks と同じ。
# merge-gate-covered-parity.test.mjs が固定する）。gate が --aggregate-checks の name と同じ宣言も受けない。形式が違えば使い方の誤り。空配列は宣言なしと同じ（入力の束縛にも含めない）
cov_json='[]'
if [ -n "${covered_checks}" ]; then
  cov_valid "${covered_checks}" "${ag_json}" || usage "--covered-checks の形式が不正"
  if [ "$(printf '%s' "${covered_checks}" | jq 'length')" -eq 0 ]; then covered_checks=""; else cov_json=${covered_checks}; fi
fi

wall=$(env_int "${MERGE_GATE_WALL_SEC:-}" 100 100 1)
gh_timeout=$(env_int "${MERGE_GATE_GH_TIMEOUT_SEC:-}" 25 60 1)
max_out=16777216
case "${MERGE_GATE_MAX_OUT_BYTES:-}" in
  '' | *[!0-9]*) ;;
  *) if [ "${#MERGE_GATE_MAX_OUT_BYTES}" -le 9 ] && [ "$((10#${MERGE_GATE_MAX_OUT_BYTES}))" -ge 1000 ]; then max_out=$((10#${MERGE_GATE_MAX_OUT_BYTES})); fi ;;
esac

nl='
'
input_text="merge-gate${nl}${pr}${nl}${repo}${nl}${base}${nl}${expect_sha}${nl}${external}"
# 任意の末尾欄は位置を固定する（後ろの欄があるときは前の欄を空でも置き、一部だけの入力と区別する）
if [ -n "${org_workflows}" ] || [ -n "${aggregate_checks}" ] || [ -n "${covered_checks}" ]; then input_text="${input_text}${nl}${org_workflows}"; fi
if [ -n "${aggregate_checks}" ] || [ -n "${covered_checks}" ]; then input_text="${input_text}${nl}${aggregate_checks}"; fi
[ -z "${covered_checks}" ] || input_text="${input_text}${nl}${covered_checks}"
input_sha=$(printf '%s' "${input_text}" | so_sha256) || {
  echo "merge-gate: 入力のハッシュを計算できなかった（sha256sum / shasum が無い等）" >&2
  exit 3
}

if [ -n "${repo}" ]; then
  repo_path="repos/${repo}"
  gql_owner=${repo%%/*}
  gql_name=${repo#*/}
else
  repo_path='repos/{owner}/{repo}'
  gql_owner='{owner}'
  gql_name='{repo}'
fi

# ---- gh の薄いラッパー（observe-pr.sh の run_timed と同じ手法。成否は終了コードで判定し、標準出力を OUT へ入れる）----
# gh を自分のプロセスグループのバックグラウンドで走らせ、別のウォッチャーが時間切れでグループごと kill する。時間切れ・非 0 終了・
# 出力なし・出力サイズ超過はすべて失敗（return 1）。
DEADLINE=$(( $(date +%s) + wall ))
CUR_PID=""
CUR_WPID=""
CUR_TMP=""
kill_group() {
  [ -z "$1" ] || kill -KILL -- "-$1" 2>/dev/null
  return 0
}
cleanup() {
  kill_group "${CUR_PID}"
  kill_group "${CUR_WPID}"
  [ -z "${CUR_TMP}" ] || rm -f "${CUR_TMP}"
  CUR_PID=""
  CUR_WPID=""
  CUR_TMP=""
}
trap cleanup EXIT
trap 'cleanup; exit 143' TERM INT HUP

OUT=""
# RC: 直近の run_timed の終了コード（失敗の種類の判別用）。accept_rc: 0 のほかに出力を OUT へ取り込む終了コード（既定は無し = 255。
# gh pr checks が pending で返す 8 だけ checks 段階で指定する。取り込んでも run_timed の戻り値は 0 のときだけ成功）
RC=0
accept_rc=255
run_timed() {
  local limit=$1 now rem pid wpid rc=1 size
  shift
  now=$(date +%s)
  rem=$((DEADLINE - now))
  [ "${rem}" -gt 0 ] || { echo "merge-gate: 壁時計上限に達したため gh を呼ばない" >&2; return 1; }
  [ "${limit}" -le "${rem}" ] || limit=${rem}
  CUR_TMP=$(mktemp "${TMPDIR:-/tmp}/merge-gate.XXXXXX") || { CUR_TMP=""; return 1; }
  {
    set -m
    (set -o pipefail; "$@" 2>/dev/null </dev/null | head -c $((max_out + 1)) >"${CUR_TMP}") &
    pid=$!
    (sleep "${limit}"; kill -KILL -- "-${pid}" || kill -KILL "${pid}") >/dev/null 2>&1 &
    wpid=$!
    set +m
  } 2>/dev/null
  CUR_PID=${pid}
  CUR_WPID=${wpid}
  { wait "${pid}"; rc=$?; } 2>/dev/null
  kill_group "${wpid}"
  { wait "${wpid}"; } 2>/dev/null
  CUR_PID=""
  CUR_WPID=""
  if [ "${rc}" -eq 0 ] || [ "${rc}" -eq "${accept_rc}" ]; then
    size=$(wc -c <"${CUR_TMP}")
    if [ $((size + 0)) -gt "${max_out}" ]; then
      echo "merge-gate: gh の出力が上限 ${max_out} バイトを超えた" >&2
      rc=1
    else
      OUT=$(cat "${CUR_TMP}")
      [ -n "${OUT}" ] || rc=1
    fi
  elif [ "${rc}" -eq 137 ]; then
    echo "merge-gate: gh が ${limit} 秒の時間制限を超えたため kill した（取得失敗）" >&2
  else
    echo "merge-gate: gh が終了コード ${rc} で失敗した（141 は出力サイズ上限の超過による SIGPIPE）" >&2
  fi
  rm -f "${CUR_TMP}"
  CUR_TMP=""
  RC=${rc}
  [ "${rc}" -eq 0 ]
}
gh_api() {
  run_timed "${gh_timeout}" gh api "$@"
}

# ---- 判定の確定と封筒の出力 ----
verdict=ok
stage=view
detail=ok
err=0
HEAD=""
N_CHECKS=0; N_NOTGREEN=0; N_UNRESOLVED=0; N_REQTOTAL=0; N_CLIENTONLY=0; N_UNBOUND=0; N_UNISSUED=0

# stop VERDICT STAGE DETAIL [ERR]: 判定を確定して封筒を出し、終了する
stop() {
  verdict=$1
  stage=$2
  detail=$3
  err=${4:-0}
  emit
  exit 0
}
emit() {
  local payload
  payload=$(jq -cnS --arg is "${input_sha}" --arg v "${verdict}" --arg s "${stage}" --arg d "${detail}" --arg hs "${HEAD}" \
    --argjson e "${err}" --argjson ck "${N_CHECKS}" --argjson ng "${N_NOTGREEN}" --argjson ur "${N_UNRESOLVED}" \
    --argjson rt "${N_REQTOTAL}" --argjson co "${N_CLIENTONLY}" --argjson ub "${N_UNBOUND}" --argjson ui "${N_UNISSUED}" \
    '{mode: "merge-gate", inputSha256: $is, err: $e, verdict: $v, stage: $s, detail: $d, headSha: $hs,
      checks: $ck, notGreen: $ng, unresolved: $ur, requiredTotal: $rt, clientOnly: $co, unbound: $ub, unissued: $ui}') \
    || { echo "merge-gate: payload を組み立てられなかった" >&2; exit 3; }
  so_emit "${nonce}" "${payload}" || {
    echo "merge-gate: 出力封筒を作れなかった（sha256sum / shasum が無い等）" >&2
    exit 3
  }
}

# gate_snapshot WITH_CHECKS WITH_REVIEWS: PrObserveSnapshot（observe-pr.sh と同じ問い合わせ）で check-runs・statuses・reviews を取る。
# 結果は SNAP_HEAD（スナップショットの head）・SNAP_RUNS・SNAP_STS・SNAP_REVIEWS（REST 形に写した配列。重複は畳まない）。
# 失敗（取得・形の崩れ・errors・ページ数超過・ページ間の head の変化）は return 1。呼び出し側が SNAP_HEAD と view の HEAD の一致を検査する
SNAP_HEAD=""; SNAP_RUNS='[]'; SNAP_STS='[]'; SNAP_REVIEWS='[]'
gate_snapshot() {
  local wc=$1 wr=$2 cc="" rc="" pages=0 page head0="" row
  SNAP_HEAD=""; SNAP_RUNS='[]'; SNAP_STS='[]'; SNAP_REVIEWS='[]'
  while :; do
    pages=$((pages + 1))
    [ "${pages}" -le 50 ] || return 1
    set -- -f query="${SNAPSHOT_QUERY}" -F owner="${gql_owner}" -F name="${gql_name}" -F number="${pr}" \
      -F withChecks="$([ "${wc}" -eq 1 ] && echo true || echo false)" -F withReviews="$([ "${wr}" -eq 1 ] && echo true || echo false)" -F withThreads=false
    [ -z "${cc}" ] || set -- "$@" -F cc="${cc}"
    [ -z "${rc}" ] || set -- "$@" -F rc="${rc}"
    gh_api graphql "$@" || return 1
    page=$(printf '%s' "${OUT}" | snapshot_page "" "" "${wc}" "${wr}" 0) || return 1
    row=$(printf '%s' "${page}" | jq -r '.head') || return 1
    if [ "${pages}" -eq 1 ]; then
      SNAP_HEAD=${row}
      head0=${row}
    else
      [ "${row}" = "${head0}" ] || return 1
    fi
    SNAP_RUNS=$(printf '%s\n%s\n' "${SNAP_RUNS}" "$(printf '%s' "${page}" | jq -c '.runs')" | jq -sc 'add') || return 1
    SNAP_STS=$(printf '%s\n%s\n' "${SNAP_STS}" "$(printf '%s' "${page}" | jq -c '.sts')" | jq -sc 'add') || return 1
    SNAP_REVIEWS=$(printf '%s\n%s\n' "${SNAP_REVIEWS}" "$(printf '%s' "${page}" | jq -c '.reviews')" | jq -sc 'add') || return 1
    cc=$(printf '%s' "${page}" | jq -r '.next.c // empty'); rc=$(printf '%s' "${page}" | jq -r '.next.r // empty')
    [ -n "${cc}${rc}" ] || break
    [ -n "${cc}" ] && wc=1 || wc=0
    [ -n "${rc}" ] && wr=1 || wr=0
  done
  return 0
}

# ---- view: PR の状態を 1 回取得する ----
stage=view
if [ -n "${repo}" ]; then
  run_timed "${gh_timeout}" gh pr view "${pr}" -R "${repo}" --json state,headRefOid,mergeable,baseRefName,isDraft || stop head-moved view view-fetch 1
else
  run_timed "${gh_timeout}" gh pr view "${pr}" --json state,headRefOid,mergeable,baseRefName,isDraft || stop head-moved view view-fetch 1
fi
row=$(printf '%s' "${OUT}" | jq -r --arg bs "${base}" '
  if (type == "object" and (.state | type) == "string" and (.headRefOid | type) == "string") then
    [ .state, .headRefOid, (.mergeable // "UNKNOWN"), (if .baseRefName == $bs then "1" else "0" end), (if .isDraft == false then "0" else "1" end) ] | join(" ")
  else empty end' 2>/dev/null) || stop head-moved view view-format 1
# shellcheck disable=SC2086
set -- ${row}
[ $# -eq 5 ] || stop head-moved view view-format 1
v_state=$1; v_head=$2; v_mergeable=$3; v_base_ok=$4; v_draft=$5
case "${v_head}" in '' | *[!0-9a-f]*) stop head-moved view view-format 1 ;; esac
[ "${#v_head}" -eq 40 ] || stop head-moved view view-format 1
HEAD=${v_head}
case "${v_state}" in
  OPEN) ;;
  CLOSED) stop pr-closed view state ;;
  *) stop head-moved view state ;;
esac
[ -z "${expect_sha}" ] || [ "${expect_sha}" = "${HEAD}" ] || stop head-moved view expect-sha
[ "${v_base_ok}" = 1 ] || stop wrong-target view base
[ "${v_draft}" = 0 ] || stop wrong-target view draft

# ---- g0: ベースブランチのサーバー側強制 ----
stage=g0
enc=$(jq -rn --arg b "${base}" '$b | @uri') || stop classic-unsupported g0 rules-fetch 1
gh_api --paginate "${repo_path}/rules/branches/${enc}" || stop classic-unsupported g0 rules-fetch 1
rules=$(printf '%s' "${OUT}" | jq -sc '[.[][]]' 2>/dev/null) || stop classic-unsupported g0 rules-fetch 1
cls=$(mg_rules_class "${rules}" "${ow_json}") || stop classic-unsupported g0 rules-fetch 1
case "${cls}" in
  ok) ;;
  none) stop classic-unsupported g0 no-required-checks ;;
  *) stop server-enforcement-missing g0 source ;;
esac
ow_eff='[]'
ids=$(mg_rule_ids "${rules}") || stop server-enforcement-missing g0 source
[ -n "${ids}" ] || stop server-enforcement-missing g0 source
for id in ${ids}; do
  gh_api "${repo_path}/rulesets/${id}" || stop server-enforcement-missing g0 ruleset-fetch 1
  mg_ruleset_ok "${OUT}" || stop server-enforcement-missing g0 bypass
  # Organization の ruleset は、実効規則に加えて詳細の中身も宣言と照合する（宣言なしなら mg_rules_class が先に source で止めている）
  is_org=$(mg_rule_is_org "${rules}" "${id}") || stop server-enforcement-missing g0 source
  [ "${is_org}" = 0 ] || mg_org_ruleset_ok "${OUT}" "${ow_json}" || stop server-enforcement-missing g0 source
  # 除外判定へ渡す集合は、実効規則と詳細の双方で確認できた workflow だけ（宣言全体ではない。組織規則が無ければ空のまま）
  if [ "${is_org}" = 1 ]; then
    meas=$(mg_org_measured "${rules}" "${id}" "${OUT}") || stop server-enforcement-missing g0 source
    ow_eff=$(jq -nc --argjson a "${ow_eff}" --argjson b "${meas}" '$a + $b | unique') || stop server-enforcement-missing g0 source
  fi
done
enforced=$(mg_thread_enforced "${rules}") || stop server-enforcement-missing g0 thread-resolution
[ "${enforced}" = 1 ] || stop server-enforcement-missing g0 thread-resolution
rsc=$(mg_rsc "${rules}") || stop server-enforcement-missing g0 rules-fetch 1
N_REQTOTAL=$(printf '%s' "${rsc}" | jq 'length') || stop server-enforcement-missing g0 rules-fetch 1
[ "${N_REQTOTAL}" -ge 1 ] 2>/dev/null || stop classic-unsupported g0 no-required-checks

# 外部チェック App は slug ごとに App ID を取得し、宣言 context との組が required にあることを確認する
n_ext=$(printf '%s' "${ext_json}" | jq 'length') || stop server-enforcement-missing g0 external-binding 1
i=0
while [ "${i}" -lt "${n_ext}" ]; do
  slug=$(printf '%s' "${ext_json}" | jq -r --argjson i "${i}" '.[$i].app')
  gh_api "apps/${slug}" || stop server-enforcement-missing g0 external-binding 1
  appid=$(printf '%s' "${OUT}" | jq -er '.id | numbers | floor | tostring' 2>/dev/null) || stop server-enforcement-missing g0 external-binding 1
  case "${appid}" in '' | *[!0-9]*) stop server-enforcement-missing g0 external-binding 1 ;; esac
  j=0
  n_ctx=$(printf '%s' "${ext_json}" | jq --argjson i "${i}" '.[$i].contexts | length')
  while [ "${j}" -lt "${n_ctx}" ]; do
    ctx=$(printf '%s' "${ext_json}" | jq -r --argjson i "${i}" --argjson j "${j}" '.[$i].contexts[$j]')
    cnt=$(mg_external_bound_count "${rsc}" "${appid}" "${ctx}") || stop server-enforcement-missing g0 external-binding 1
    [ "${cnt}" -ge 1 ] 2>/dev/null || stop server-enforcement-missing g0 external-binding
    j=$((j + 1))
  done
  i=$((i + 1))
done

# client-only チェックの不在: HEAD 上の check-run 名・commit status の context がすべて required に含まれること。
# check-runs と statuses は GraphQL のスナップショット 1 回（100 件を超える接続だけ追いページ）から取り、head は view の HEAD に固定する
gate_snapshot 1 0 || stop server-enforcement-missing g0 client-only-fetch 1
[ "${SNAP_HEAD}" = "${HEAD}" ] || stop head-moved g0 head-changed
cr_names=$(printf '%s' "${SNAP_RUNS}" | jq -c '[.[].name]' 2>/dev/null) || stop server-enforcement-missing g0 client-only-fetch 1
# 宣言（--aggregate-checks と組織の workflows 規則）に当たる check-run を client-only から check-run 単位で除く（宣言なしなら何もしない）
if [ "${ow_eff}" != '[]' ] || [ "${ag_json}" != '[]' ] || [ "${cov_json}" != '[]' ]; then
  # check-run は判定に要る項目だけへ射影する
  runs_flat=$(printf '%s' "${SNAP_RUNS}" | jq -c '[.[] | {id, name, status, conclusion, app: {id: .app.id, slug: .app.slug}, check_suite: {id: .check_suite.id}}]' 2>/dev/null) || stop server-enforcement-missing g0 client-only-fetch 1
  runs_all=${runs_flat}
fi
# HEAD と base の .github/workflows の tree oid と直下の blob を読む GraphQL（集約と gate の宣言で共有し、1 回だけ呼ぶ）
# shellcheck disable=SC2016  # GraphQL の $変数は gh に渡す文字列であり、シェルで展開しない
AGG_TREES_VARS='$owner:String!,$name:String!,$head:String!,$base:String!'
# shellcheck disable=SC2016
AGG_TREES_SEL='head:object(expression:$head){oid ... on Tree{entries{name type oid}}} base:object(expression:$base){oid ... on Tree{entries{name type oid}}}'
# shellcheck disable=SC2016
AGG_TREES_REPO='repository(owner:$owner,name:$name)'
AGG_TREES_QUERY="query AggWorkflowTrees(${AGG_TREES_VARS}){${AGG_TREES_REPO}{${AGG_TREES_SEL}}}"
wf_trees=""
# gate の宣言（--covered-checks）があるときは、同じ問い合わせに .github（別名 gh・gb）と pinPaths の各パス（p<i>h・p<i>b）の
# HEAD と base の oid を足す。集約の宣言の pinPaths は別名 q<i>h・q<i>b で足し、gate の別名とは共有しない。
# パスは cov_valid が受けた形（英数字と . _ - を / で区切る）だけで、式の値は -f の変数で渡す
cov_pins='[]'
[ "${cov_json}" = '[]' ] || cov_pins=$(printf '%s' "${cov_json}" | jq -c '[.[].pinPaths // [] | .[]] | unique') || stop server-enforcement-missing g0 client-only-fetch 1
ag_pins='[]'
[ "${ag_json}" = '[]' ] || ag_pins=$(printf '%s' "${ag_json}" | jq -c '[.[].pinPaths // [] | .[]] | unique') || stop server-enforcement-missing g0 client-only-fetch 1
# AggWorkflowTrees を 1 回だけ取って wf_trees に置く（2 回目以降は取らない）。取得失敗・想定外のパスは return 1
fetch_wf_trees() {
  local q="${AGG_TREES_QUERY}" vars="" sel="" i=0 j=0 p
  [ -z "${wf_trees}" ] || return 0
  set --
  if [ "${cov_json}" != '[]' ]; then
    # shellcheck disable=SC2016
    vars=',$gh:String!,$gb:String!'
    # shellcheck disable=SC2016
    sel=' gh:object(expression:$gh){oid} gb:object(expression:$gb){oid}'
    set -- -f gh="${HEAD}:.github" -f gb="refs/heads/${base}:.github"
    for p in $(printf '%s' "${cov_pins}" | jq -r '.[]'); do
      case "${p}" in '' | /* | *[!A-Za-z0-9._/-]*) return 1 ;; esac
      vars="${vars},\$p${i}h:String!,\$p${i}b:String!"
      sel="${sel} p${i}h:object(expression:\$p${i}h){oid} p${i}b:object(expression:\$p${i}b){oid}"
      set -- "$@" -f "p${i}h=${HEAD}:${p}" -f "p${i}b=refs/heads/${base}:${p}"
      i=$((i + 1))
    done
  fi
  if [ "${ag_pins}" != '[]' ]; then
    for p in $(printf '%s' "${ag_pins}" | jq -r '.[]'); do
      case "${p}" in '' | /* | *[!A-Za-z0-9._/-]*) return 1 ;; esac
      vars="${vars},\$q${j}h:String!,\$q${j}b:String!"
      sel="${sel} q${j}h:object(expression:\$q${j}h){oid} q${j}b:object(expression:\$q${j}b){oid}"
      set -- "$@" -f "q${j}h=${HEAD}:${p}" -f "q${j}b=refs/heads/${base}:${p}"
      j=$((j + 1))
    done
  fi
  if [ "${cov_json}" != '[]' ] || [ "${ag_pins}" != '[]' ]; then
    q="query AggWorkflowTrees(${AGG_TREES_VARS}${vars}){${AGG_TREES_REPO}{${AGG_TREES_SEL}${sel}}}"
  fi
  gh_api graphql -f query="${q}" -F owner="${gql_owner}" -F name="${gql_name}" -f head="${HEAD}:.github/workflows" -f base="refs/heads/${base}:.github/workflows" "$@" || return 1
  wf_trees=${OUT}
}
# 集約チェック: 宣言と実測が一致した集約と同じ check_suite の Actions の check-run を除く（宣言なしなら何もしない）。確かめられないものは除かず、client-only として止まる。
# 実測: (1) check-run の条件（集約が Actions の success で required に束縛）、(2) HEAD と base の .github/workflows の tree oid が一致し、宣言した path の blob sha が宣言の sha と一致（pinPaths ありの宣言は tree oid に加えて全 pinPaths の oid〔別名 q<i>〕の一致も見る）、(3) その suite の workflow run の path・event・head_sha
if [ "${ag_json}" != '[]' ]; then
  ag_cands=$(mg_agg_cands "${rsc}" "${runs_flat}" "${ag_json}") || stop server-enforcement-missing g0 client-only-fetch 1
  if [ "$(printf '%s' "${ag_cands}" | jq 'length')" -ge 1 ]; then
    fetch_wf_trees || stop server-enforcement-missing g0 client-only-fetch 1
    ag_pin_arg=""
    if [ "${ag_pins}" != '[]' ]; then
      ag_pin_arg=${ag_pins}
      ag_pin_n=$(printf '%s' "${ag_pins}" | jq 'length') || stop server-enforcement-missing g0 client-only-fetch 1
      mg_agg_pin_keys "${wf_trees}" "${ag_pin_n}" || stop server-enforcement-missing g0 client-only-fetch 1
    fi
    ag_cands=$(mg_agg_pinned "${ag_cands}" "${wf_trees}" "${ag_pin_arg}") || stop server-enforcement-missing g0 client-only-fetch 1
    ag_sids=$(printf '%s' "${ag_cands}" | jq -c '[.[].suites[]] | unique') || stop server-enforcement-missing g0 client-only-fetch 1
    n_ag=$(printf '%s' "${ag_sids}" | jq 'length') || stop server-enforcement-missing g0 client-only-fetch 1
    # 候補が多いときは照会しない（壁時計の上限を守る）。除かないので client-only として止まる
    if [ "${n_ag}" -ge 1 ] && [ "${n_ag}" -le 10 ]; then
      ag_rows='{}'
      for sid in $(printf '%s' "${ag_sids}" | jq -r '.[]'); do
        case "${sid}" in '' | *[!0-9]*) stop server-enforcement-missing g0 client-only-fetch 1 ;; esac
        gh_api "${repo_path}/actions/runs?check_suite_id=${sid}" || stop server-enforcement-missing g0 client-only-fetch 1
        row=$(mg_agg_run_row "${OUT}") || stop server-enforcement-missing g0 client-only-fetch 1
        ag_rows=$(printf '%s' "${ag_rows}" | jq -c --arg k "${sid}" --argjson v "${row}" '. + {($k): $v}') || stop server-enforcement-missing g0 client-only-fetch 1
      done
      ag_ok=$(mg_agg_verified "${ag_cands}" "${ag_rows}" "${HEAD}") || stop server-enforcement-missing g0 client-only-fetch 1
      runs_flat=$(mg_agg_drop "${runs_flat}" "${ag_ok}") || stop server-enforcement-missing g0 client-only-fetch 1
      cr_names=$(printf '%s' "${runs_flat}" | jq -c '[.[].name]' 2>/dev/null) || stop server-enforcement-missing g0 client-only-fetch 1
    fi
  fi
fi
# 集約 gate が代表する context: 宣言した gate が成立したら、covers に一致する同じ App・同じ suite・required に無い check-run を除く（宣言なしなら何も照会しない）。
# gate の成立は除外前の全 check-run で見る。App ID は slug ごとに 1 回だけ引く。確かめられない gate は成立させず、除かないので client-only として止まる
cov_dropped='[]'
cov_ids='[]'
if [ "${cov_json}" != '[]' ]; then
  cov_decl='[]'
  for slug in $(printf '%s' "${cov_json}" | jq -r '[.[].gate.app] | unique | .[]'); do
    gh_api "apps/${slug}" || stop server-enforcement-missing g0 client-only-fetch 1
    appid=$(printf '%s' "${OUT}" | jq -er '.id | numbers | floor | tostring' 2>/dev/null) || stop server-enforcement-missing g0 client-only-fetch 1
    case "${appid}" in '' | *[!0-9]*) stop server-enforcement-missing g0 client-only-fetch 1 ;; esac
    cov_decl=$(jq -nc --argjson d "${cov_decl}" --argjson c "${cov_json}" --arg s "${slug}" --argjson id "${appid}" \
      '$d + [$c[] | select(.gate.app == $s) | {gate: {app: .gate.app, context: .gate.context, id: $id}, covers}]') || stop server-enforcement-missing g0 client-only-fetch 1
  done
  cov_gates=$(cov_gate_suites "${rsc}" "${runs_all}" "${cov_decl}") || stop server-enforcement-missing g0 client-only-fetch 1
  # gate の判定（workflow・composite action・スクリプト）が依存するファイルを PR が変えていたら（.github 全体と pinPaths の oid が base と違う・取れない）除外を一切しない
  if [ "$(printf '%s' "${cov_gates}" | jq 'length')" -ge 1 ]; then
    fetch_wf_trees || stop server-enforcement-missing g0 client-only-fetch 1
    wf_same=$(mg_cov_pinned "${wf_trees}" "$(printf '%s' "${cov_pins}" | jq 'length')") || stop server-enforcement-missing g0 client-only-fetch 1
    [ "${wf_same}" = 1 ] || cov_gates='[]'
  fi
  cov_res=$(cov_drop "${rsc}" "${runs_flat}" "${cov_gates}") || stop server-enforcement-missing g0 client-only-fetch 1
  runs_flat=$(printf '%s' "${cov_res}" | jq -c '.runs') || stop server-enforcement-missing g0 client-only-fetch 1
  cov_dropped=$(printf '%s' "${cov_res}" | jq -c '.dropped') || stop server-enforcement-missing g0 client-only-fetch 1
  # checks 段で外す名前は、除外前の全 check-run と status に除いていない同名が残らないものだけ（集約で除いた失敗の同名を隠さない）
  cov_all=$(cov_drop "${rsc}" "${runs_all}" "${cov_gates}") || stop server-enforcement-missing g0 client-only-fetch 1
  cov_kept_all=$(printf '%s' "${cov_all}" | jq -c '.runs') || stop server-enforcement-missing g0 client-only-fetch 1
  cov_ids=$(printf '%s' "${cov_all}" | jq -c '.ids') || stop server-enforcement-missing g0 client-only-fetch 1
  cov_dropped=$(cov_checks_names "${cov_dropped}" "${cov_kept_all}" "${SNAP_STS}") || stop server-enforcement-missing g0 client-only-fetch 1
  cr_names=$(printf '%s' "${runs_flat}" | jq -c '[.[].name]' 2>/dev/null) || stop server-enforcement-missing g0 client-only-fetch 1
fi
# 宣言した組織の workflow が発行した成功 check-run を同様に除く（宣言なしなら何も照会しない）。候補 suite は集約・gate で除いた後の check-run から数える
if [ "${ow_eff}" != '[]' ]; then
  suites=$(mg_orgwf_suites "${rsc}" "${runs_flat}") || stop server-enforcement-missing g0 client-only-fetch 1
  n_suites=$(printf '%s' "${suites}" | jq 'length') || stop server-enforcement-missing g0 client-only-fetch 1
  # 候補が多いときは照会しない（壁時計の上限を守る）。除かないので client-only として止まる
  if [ "${n_suites}" -ge 1 ] && [ "${n_suites}" -le 10 ]; then
    # リポジトリ自身の workflow の path（同じ path の通常の workflow の実行を組織規則の実行と取り違えないため。見分けられない path は除外しない）
    gh_api --paginate "${repo_path}/actions/workflows" || stop server-enforcement-missing g0 client-only-fetch 1
    local_wf=$(printf '%s' "${OUT}" | jq -sc '[.[].workflows[].path | strings]' 2>/dev/null) || stop server-enforcement-missing g0 client-only-fetch 1
    # 上の一覧は既定ブランチ側の登録で、PR が HEAD で足した workflow は載らない。HEAD の .github/workflows 直下も加える。
    # GitHub Actions が読むのは直下の *.yml / *.yaml だけなので、再帰取得（大規模リポで切り詰め・16 MiB 超になり除外が効かなくなる）は使わず、
    # 非再帰のツリーをルート → .github → workflows の 3 段で下りる。段が無い（ディレクトリが無い）のは空集合、取得失敗・切り詰め・形の崩れは判定不能
    head_wf='[]'
    gh_api "${repo_path}/git/trees/${HEAD}" || stop server-enforcement-missing g0 client-only-fetch 1
    sub_sha=$(mg_tree_child "${OUT}" .github 2>/dev/null) || stop server-enforcement-missing g0 client-only-fetch 1
    if [ -n "${sub_sha}" ]; then
      gh_api "${repo_path}/git/trees/${sub_sha}" || stop server-enforcement-missing g0 client-only-fetch 1
      sub_sha=$(mg_tree_child "${OUT}" workflows 2>/dev/null) || stop server-enforcement-missing g0 client-only-fetch 1
    fi
    if [ -n "${sub_sha}" ]; then
      gh_api "${repo_path}/git/trees/${sub_sha}" || stop server-enforcement-missing g0 client-only-fetch 1
      head_wf=$(mg_tree_workflow_paths "${OUT}" 2>/dev/null) || stop server-enforcement-missing g0 client-only-fetch 1
    fi
    local_wf=$(jq -nc --argjson a "${local_wf}" --argjson b "${head_wf}" '$a + $b | unique') || stop server-enforcement-missing g0 client-only-fetch 1
    verified='[]'
    for sid in $(printf '%s' "${suites}" | jq -r '.[]'); do
      case "${sid}" in '' | *[!0-9]*) stop server-enforcement-missing g0 client-only-fetch 1 ;; esac
      gh_api "${repo_path}/actions/runs?check_suite_id=${sid}" || stop server-enforcement-missing g0 client-only-fetch 1
      okrun=$(mg_orgwf_run_ok "${OUT}" "${ow_eff}" "${HEAD}" "${local_wf}") || stop server-enforcement-missing g0 client-only-fetch 1
      [ "${okrun}" != 1 ] || verified=$(printf '%s' "${verified}" | jq -c --argjson s "${sid}" '. + [$s]') || stop server-enforcement-missing g0 client-only-fetch 1
    done
    cr_names=$(mg_cr_names_kept "${runs_flat}" "${verified}") || stop server-enforcement-missing g0 client-only-fetch 1
  fi
fi
st_ctx=$(printf '%s' "${SNAP_STS}" | jq -c '[.[].context]' 2>/dev/null) || stop server-enforcement-missing g0 client-only-fetch 1
N_CLIENTONLY=$(mg_client_only_count "${rsc}" "${cr_names}" "${st_ctx}") || stop server-enforcement-missing g0 client-only-fetch 1
[ "${N_CLIENTONLY}" = 0 ] || stop server-enforcement-missing g0 client-only

# 発行元束縛: integration_id が数値でない required check（偽装可能）→ issuer-unbound、未発行（一過性）→ checks-not-green
N_UNBOUND=$(mg_unbound_count "${rsc}") || stop issuer-unbound g0 rsc-format 1
[ "${N_UNBOUND}" = 0 ] || stop issuer-unbound g0 unbound
runs=$(printf '%s' "${SNAP_RUNS}" | jq -c '[.[] | {n: .name, a: .app.id}]' 2>/dev/null) || stop issuer-unbound g0 rsc-format 1
N_UNISSUED=$(mg_unissued_count "${rsc}" "${runs}") || stop issuer-unbound g0 rsc-format 1
[ "${N_UNISSUED}" = 0 ] || stop checks-not-green g0 unissued

# ---- checks: gh pr checks の state（チェック名は G0 で gate の covers を除いたときだけ取り、除いた名前の照合にだけ使う）----
# gh pr checks は pending のチェックがあると終了コード 8 を返す（一過性）。8 は出力を解析して判定し、解析できれば解析結果（pending は
# checks-not-green・err 0）、できなければ取得失敗（err 1）。8 以外の非 0 終了・時間切れ・出力なしは取得失敗（err 1）。どれも合格に倒さない
stage=checks
ck_cov=0
[ "${cov_dropped}" = '[]' ] || ck_cov=1
if [ "${ck_cov}" = 1 ]; then ck_fields=name,state; ck_jq='[.[] | {name, state}]'; else ck_fields=state; ck_jq='[.[].state]'; fi
accept_rc=8
if [ -n "${repo}" ]; then
  run_timed "${gh_timeout}" gh pr checks "${pr}" -R "${repo}" --json "${ck_fields}" --jq "${ck_jq}" && ck_ok=1 || ck_ok=0
else
  run_timed "${gh_timeout}" gh pr checks "${pr}" --json "${ck_fields}" --jq "${ck_jq}" && ck_ok=1 || ck_ok=0
fi
accept_rc=255
if [ "${ck_ok}" = 0 ] && [ "${RC}" -ne 8 ]; then stop checks-not-green checks checks-fetch 1; fi
ck_states=${OUT}
# G0 で除いた名前の行だけを外す（covers を当て直さない。required の context は G0 が除いていないので残る）。行は名前しか持たないので、
# gh pr checks の後に check-run と status を取り直し、その名前の check-run が全部 G0 で除いたもの（id で照合）で、同名の status も無い名前に限る。
# check-run と status は消えないので、後から取った集合は gh pr checks が見た行を含む（G0 の後に別 suite・別 App で増えた同名の行は外さない）
if [ "${ck_cov}" = 1 ]; then
  ck_rows=${OUT}
  gate_snapshot 1 0 || stop checks-not-green checks checks-fetch 1
  [ "${SNAP_HEAD}" = "${HEAD}" ] || stop head-moved checks head-changed
  ck_names=$(cov_checks_confirm "${cov_dropped}" "${cov_ids}" "${SNAP_RUNS}" "${SNAP_STS}") || stop checks-not-green checks checks-fetch 1
  ck_states=$(cov_checks_filter "${ck_rows}" "${ck_names}") || stop checks-not-green checks checks-fetch 1
fi
counts=$(mg_checks_counts "${ck_states}") || stop checks-not-green checks checks-fetch 1
# shellcheck disable=SC2086
set -- ${counts}
[ $# -eq 2 ] || stop checks-not-green checks checks-fetch 1
N_CHECKS=$1
N_NOTGREEN=$2
[ "${N_CHECKS}" -ge 1 ] || stop checks-not-green checks checks-total-zero
[ "${N_NOTGREEN}" -eq 0 ] || stop checks-not-green checks checks-not-green
# 終了コード 8 は（上の解析結果で止まらなかった場合も） pending の存在を意味する。出力が全件 green に読めても合格にしない（pending を一過性として止める）。
# 除いた名前の行を外したときは、残りが全件合格なら pending は除いた名前にしか無い（G0 で除いた gate の covers）ので止めない
[ "${ck_ok}" = 1 ] || [ "${ck_cov}" = 1 ] || stop checks-not-green checks checks-pending

# ---- threads: 未解決のレビュースレッド（コメント本文は取得しない）----
stage=threads
# shellcheck disable=SC2016  # GraphQL の $変数は gh に渡す文字列であり、シェルで展開しない
THREADS_QUERY='query($owner:String!,$name:String!,$number:Int!,$cursor:String){repository(owner:$owner,name:$name){pullRequest(number:$number){reviewThreads(first:100,after:$cursor){nodes{isResolved}pageInfo{hasNextPage endCursor}}}}}'
cursor=""
pages=0
while :; do
  pages=$((pages + 1))
  [ "${pages}" -le 50 ] || stop head-moved threads threads-fetch 1
  if [ -z "${cursor}" ]; then
    gh_api graphql -f query="${THREADS_QUERY}" -F owner="${gql_owner}" -F name="${gql_name}" -F number="${pr}" || stop head-moved threads threads-fetch 1
  else
    gh_api graphql -f query="${THREADS_QUERY}" -F owner="${gql_owner}" -F name="${gql_name}" -F number="${pr}" -F cursor="${cursor}" || stop head-moved threads threads-fetch 1
  fi
  page=$(printf '%s' "${OUT}" | jq -ec '.data.repository.pullRequest.reviewThreads | select((.nodes | type) == "array" and all(.nodes[]; type == "object" and (.isResolved | type) == "boolean") and (.pageInfo.hasNextPage | type) == "boolean")' 2>/dev/null) || stop head-moved threads threads-fetch 1
  n=$(printf '%s' "${page}" | jq -r '[.nodes[] | select(.isResolved == false)] | length') || stop head-moved threads threads-fetch 1
  case "${n}" in '' | *[!0-9]*) stop head-moved threads threads-fetch 1 ;; esac
  N_UNRESOLVED=$((N_UNRESOLVED + n))
  [ "$(printf '%s' "${page}" | jq -r '.pageInfo.hasNextPage')" = true ] || break
  cursor=$(printf '%s' "${page}" | jq -r '.pageInfo.endCursor // empty')
  [ -n "${cursor}" ] || stop head-moved threads threads-fetch 1
done
[ "${N_UNRESOLVED}" -eq 0 ] || stop unresolved-threads threads unresolved

# ---- mergeable ----
stage=mergeable
[ "${v_mergeable}" != CONFLICTING ] || stop not-mergeable mergeable conflicting

# ---- external: 宣言した外部チェック App が HEAD に対して合格しているか（本文・チェック名は取得しない）----
stage=external
# 外部 App が 1 件以上あるときだけ、check-runs と reviews を GraphQL のスナップショット 1 回で取り、App ごとのループで使い回す
if [ "${n_ext}" -ge 1 ]; then
  gate_snapshot 1 1 || stop external-review-missing external external-fetch 1
  [ "${SNAP_HEAD}" = "${HEAD}" ] || stop head-moved external head-changed
fi
i=0
while [ "${i}" -lt "${n_ext}" ]; do
  slug=$(printf '%s' "${ext_json}" | jq -r --argjson i "${i}" '.[$i].app')
  rv=$(printf '%s' "${SNAP_REVIEWS}" | snapshot_review_states "${slug}" "${HEAD}") || stop external-review-missing external external-fetch 1
  cr=$(printf '%s' "${SNAP_RUNS}" | jq -c --arg s "${slug}" '[.[] | select(.app.slug == $s) | (.conclusion // .status)]' 2>/dev/null) || stop external-review-missing external external-fetch 1
  ev=$(mg_external_verdict "${cr}" "${rv}") || stop external-review-missing external external-fetch 1
  case "${ev}" in
    ok) ;;
    not-green) stop checks-not-green external external-checks ;;
    *) stop external-review-missing external external-review ;;
  esac
  i=$((i + 1))
done

stop ok 'done' ok
