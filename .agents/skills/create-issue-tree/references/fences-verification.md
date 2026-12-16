# 検証で実行するフェンス

SKILL.md の参照の行から、節ごとに読む。各節のフェンスは原文のまま実行する（値の埋め方・止める条件は SKILL.md の該当 Step に従う）。

## 検証のフェンス

```bash
# 実行時にエージェントが単一引用符の中を実際の値へ置き換える（二重引用符にしない）。GitHub へは書き込まない
SPEC_FILE='<Step 5 に渡した spec のパス>'
STATE_FILE='<Step 5 に渡した状態ファイルのパス>'
set -uo pipefail

for P in "${SPEC_FILE}" "${STATE_FILE}"; do
  [[ "${P}" =~ ^[A-Za-z0-9_./-]+$ && -f "${P}" ]] \
    || { echo "エラー: パスは英数字と _./- だけの既存のファイルにする: ${P}" >&2; exit 1; }
done

REPO=$(jq -rs '.[0].repo // empty' <"${STATE_FILE}") || { echo "エラー: 状態ファイルを読めない" >&2; exit 1; }
ROOT=$(jq -rs '.[0].root // empty' <"${STATE_FILE}") || exit 1
PHASE=$(jq -rs '.[0].phase // empty' <"${STATE_FILE}") || exit 1
PHASE_NUMBER=$(jq -rs '[.[1:][] | select(.key == "phase") | .number] | first // empty' <"${STATE_FILE}") || exit 1
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: 状態ファイルの対象リポジトリが不正: ${REPO}" >&2; exit 1; }
[[ "${ROOT}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: 状態ファイルのルートの番号が不正" >&2; exit 1; }
[[ "${PHASE}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: 状態ファイルの Phase が不正" >&2; exit 1; }
[[ "${PHASE_NUMBER}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: 状態ファイルに Phase 親の番号が無い" >&2; exit 1; }
HOST="${REPO%%/*}"
SLUG="${REPO#*/}"

DUP=$(jq -rs --argjson root "${ROOT}" '[.[1:][] | select(type == "object")] as $e
  | ($e | group_by(.number) | map(select(length > 1) | "#\(.[0].number) が複数の要素（\(map(.key) | join("・"))）に記録されている") | .[]),
    ($e[] | select(.number == $root) | "\(.key) #\(.number) がルートと同じ番号")' <"${STATE_FILE}") \
  || { echo "エラー: 状態ファイルを読めない" >&2; exit 1; }
if [[ -n "${DUP}" ]]; then
  printf '%s\n' "${DUP}" | while IFS= read -r L; do printf '不一致: %s\n' "${L}"; done
  exit 1
fi

Q='query($login:String!,$name:String!,$root:Int!,$phase:Int!){repository(owner:$login,name:$name){nameWithOwner r:issue(number:$root){subIssues(first:100){pageInfo{hasNextPage} nodes{number repository{nameWithOwner} labels(first:20){pageInfo{hasNextPage} nodes{name}}}}} p:issue(number:$phase){subIssues(first:100){pageInfo{hasNextPage} nodes{number repository{nameWithOwner} labels(first:20){pageInfo{hasNextPage} nodes{name}} subIssues(first:100){pageInfo{hasNextPage} nodes{number repository{nameWithOwner} labels(first:20){pageInfo{hasNextPage} nodes{name}}}}}}}}}'

NORM=''
if GQL=$(gh api --hostname "${HOST}" graphql -f query="${Q}" -f login="${SLUG%%/*}" -f name="${SLUG#*/}" \
    -F root="${ROOT}" -F phase="${PHASE_NUMBER}" 2>/dev/null); then
  NORM=$(printf '%s\n' "${GQL}" | jq -ce --arg slug "${SLUG}" '
    def mine: map(select(((.repository.nameWithOwner // "") | ascii_downcase) == ($slug | ascii_downcase)));
    def lab: {number, labels: [.labels.nodes[].name | ascii_downcase]};
    def full: .pageInfo.hasNextPage == false and all(.nodes[]; .labels.pageInfo.hasNextPage == false);
    (.data.repository // null) as $r
    | if (.errors // null) != null or ($r | type) != "object" or ($r.r | type) != "object" or ($r.p | type) != "object" then null
      elif ([$r.r.subIssues, $r.p.subIssues] | all(.[]; type == "object" and full))
        and all($r.p.subIssues.nodes[]; (.subIssues | type) == "object" and (.subIssues | full))
      then {root: ($r.r.subIssues.nodes | mine | map(lab)),
            phase: ($r.p.subIssues.nodes | mine | map(lab)),
            subs: ([$r.p.subIssues.nodes | mine | .[] | {key: (.number | tostring), value: (.subIssues.nodes | mine | map(lab))}] | from_entries)}
      else null end') || NORM=''
fi

subs_of() {
  local n="$1" page=1 res all='[]' cnt
  while :; do
    res=$(gh api --hostname "${HOST}" "repos/${SLUG}/issues/${n}/sub_issues?per_page=100&page=${page}") || return 1
    all=$(printf '%s\n%s\n' "${all}" "${res}" | jq -cs --arg slug "${SLUG}" '.[0] + (.[1]
      | map(select((.repository_url // "") | ascii_downcase | endswith("/repos/" + ($slug | ascii_downcase)))
        | {number, labels: [.labels[].name | ascii_downcase]}))') || return 1
    cnt=$(printf '%s\n' "${res}" | jq 'length') || return 1
    (( cnt < 100 )) && break
    page=$((page + 1))
  done
  printf '%s\n' "${all}"
}

if [[ -n "${NORM}" ]]; then
  ROOT_SUBS=$(printf '%s\n' "${NORM}" | jq -c '.root') || exit 1
  PHASE_SUBS=$(printf '%s\n' "${NORM}" | jq -c '.phase') || exit 1
else
  echo "注意: GraphQL の一括読み取りを使えない（失敗・応答の形の崩れ・1 ページに収まらない）ので REST で全ページ読む" >&2
  ROOT_SUBS=$(subs_of "${ROOT}") || { echo "エラー: ルート #${ROOT} の sub-issues を読めない" >&2; exit 1; }
  PHASE_SUBS=$(subs_of "${PHASE_NUMBER}") || { echo "エラー: Phase 親 #${PHASE_NUMBER} の sub-issues を読めない" >&2; exit 1; }
fi
printf '%s\n' "${ROOT_SUBS}" | jq -e --argjson n "${PHASE_NUMBER}" --arg pl "phase:${PHASE}" \
  'any(.[]; .number == $n and any(.labels[]; . == $pl))' >/dev/null \
  || { echo "不一致: phase #${PHASE_NUMBER}: ルート #${ROOT} の sub-issue に無いか、phase:${PHASE} ラベルが無い"; exit 1; }

ACTUAL=$(printf '%s\n' "${PHASE_SUBS}" | jq -c '{phase: .}') \
  || { echo "エラー: Phase 親 #${PHASE_NUMBER} の sub-issues を読めない" >&2; exit 1; }
COUNT=$(jq '.children | length' <"${SPEC_FILE}") || { echo "エラー: spec を読めない" >&2; exit 1; }
[[ "${COUNT}" =~ ^[0-9]+$ ]] || { echo "エラー: spec の children が不正" >&2; exit 1; }
for (( I = 0; I < COUNT; I++ )); do
  K="c${I}"
  N=$(jq -rs --arg k "${K}" '[.[1:][] | select(.key == $k) | .number] | first // empty' <"${STATE_FILE}") || exit 1
  [[ "${N}" =~ ^[1-9][0-9]*$ ]] || continue   # 番号が無い子は下の比較で不一致として出す
  SUBS=$(printf '%s\n' "${NORM}" | jq -c --arg n "${N}" '.subs[$n] // empty') || exit 1
  if [[ -z "${SUBS}" ]]; then
    SUBS=$(subs_of "${N}") || { echo "エラー: ${K} #${N} の sub-issues を読めない" >&2; exit 1; }
  fi
  ACTUAL=$(printf '%s\n%s\n' "${ACTUAL}" "${SUBS}" | jq -cs --arg k "${K}" '.[0] + {($k): .[1]}') || exit 1
done

MISMATCH=$(printf '%s\n' "${ACTUAL}" | jq -r --slurpfile spec "${SPEC_FILE}" --slurpfile st "${STATE_FILE}" \
  --arg pl "phase:${PHASE}" '
  def own: (.owner // "") | ascii_downcase | if . == "" then [] else [.] end;
  def lab($k; $e; $got):
    (if any($got.labels[]; . == $pl) then empty else "\($k) #\($got.number): \($pl) ラベルが無い" end),
    (([$got.labels[] | select(startswith("owner:"))] | sort) as $o | ($e | own) as $w
      | if $o == $w then empty else "\($k) #\($got.number): owner ラベルが \($o) で、spec は \($w)" end);
  . as $act
  | ([$st[1:][] | {(.key): .number}] | add // {}) as $m
  | ([$spec[0].children | keys[] | $m["c\(.)"] | select(. != null)]) as $want
  | ([$act.phase[].number | select(. as $x | $want | index($x))]) as $have
  | ((if $want == $have then empty else "Phase 親 #\($m.phase): 子の順序が \($have) で、spec は \($want)" end),
    ($spec[0].children | to_entries[] | "c\(.key)" as $k | .value as $c | $m[$k] as $n
  | if $n == null then "\($k): 状態ファイルに番号が無い（起票が終わっていない）"
    else
      ([$act.phase[] | select(.number == $n)] | first) as $g
      | (if $g == null then "\($k) #\($n): Phase 親 #\($m.phase) の sub-issue に無い" else lab($k; $c; $g) end),
        ([($c.subs // []) | keys[] | $m["\($k).s\(.)"]] as $want | [($act[$k] // [])[].number] as $have
          | if $want == $have then empty else "\($k) #\($n): sub-issue が \($have) で、状態ファイルは \($want)" end),
        (($c.subs // []) | to_entries[] | "\($k).s\(.key)" as $sk | .value as $sv | $m[$sk] as $sn
          | ([($act[$k] // [])[] | select(.number == $sn)] | first) as $sg
          | if $sn == null then "\($sk): 状態ファイルに番号が無い"
            elif $sg == null then "\($sk) #\($sn): \($k) #\($n) の sub-issue に無い"
            else lab($sk; $sv; $sg) end)
    end))') || { echo "エラー: 比較に失敗した" >&2; exit 1; }

if [[ -n "${MISMATCH}" ]]; then
  printf '%s\n' "${MISMATCH}" | while IFS= read -r L; do printf '不一致: %s\n' "${L}"; done
  exit 1
fi
echo "一致: Phase ${PHASE}（#${PHASE_NUMBER}）の子と sub-issue の番号・ラベルは spec・状態ファイルのとおり"
```
