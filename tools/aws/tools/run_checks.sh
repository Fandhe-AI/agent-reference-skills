#!/bin/bash
# 生成物 1 つに全検査を新規実行し、結果を <checks dir> に書く（2026-12-02）。markdownlint は npx（ネットワーク）なので別に実行する。
# 使い方: bash run_checks.sh <gen dir> <checks dir（新規）> <stub dir（新規）> <gen dir>.models <base dir（比較の基準、例 $S/base13）> <prev gen>
set -u
G="$1"; C="$2"; ST="$3"; M="$4"; BASE="$5"; PREV="$6"
A="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$C"
: > "$C/exits.txt"
python3 -I "$A/tools/make_stub_skills.py" "$G" "$ST" --skip-dirs OUT > "$C/stub.txt" 2>&1
python3 -I "$A/tools/check_skills.py" "$ST" 'aws-*' --expect-prefix 'AWS (Amazon Web Services) の' --iam-no-example "$A/iam-no-example.txt" \
  --models "$M" --license-draft "$A/LICENSE.draft.md" --prev-license-draft "$A/LICENSE.draft.prev.md" --prev2-license-draft "$A/LICENSE.draft.prev2.md" --fence-audit "$M" "$A/data/iam-twins" --self-test-request-lines --self-test-type-defs --self-test-dup-actions --self-test-notes-dup --self-test-availability --self-test-deprecation --botocore-handlers "$A/data/botocore-1.45.8-handlers.py.txt" --self-test-botocore-handlers --iam-notes "$A/data/iam_notes.tsv" --self-test-iam-notes > "$C/check_skills.txt" 2>&1
echo "check_skills exit $?" >> "$C/exits.txt"
python3 -I "$A/tools/pin_pages_selftest.py" > "$C/pin_pages_selftest.txt" 2>&1
echo "pin_pages_selftest exit $?" >> "$C/exits.txt"
python3 -I "$A/tools/check_op_actions.py" "$G" "$A/data/sar_full.md" "$M" --self-test > "$C/check_op_actions.txt" 2>&1
echo "check_op_actions exit $?" >> "$C/exits.txt"
python3 -I "$A/tools/check_doc_tokens.py" "$G" "$M" --self-test > "$C/check_doc_tokens.txt" 2>&1
echo "check_doc_tokens exit $?" >> "$C/exits.txt"
python3 -I "$A/tools/check_errata.py" "$G" "$M" --self-test > "$C/check_errata.txt" 2>&1
echo "check_errata exit $?" >> "$C/exits.txt"
python3 -I "$A/tools/fence_audit.py" "$G" --models "$M" --twins "$A/data/iam-twins" > "$C/fence_audit.txt" 2>&1
echo "fence_audit exit $?" >> "$C/exits.txt"
python3 -I "$A/tools/verify_twin_snippets.py" "$G" "$A/data/iam-twins" > "$C/verify_twin.txt" 2>&1
echo "verify_twin exit $?" >> "$C/exits.txt"
python3 -I "$A/tools/sum_np_notes.py" "$G" > "$C/sum_np.txt" 2>&1
echo "sum_np exit $?" >> "$C/exits.txt"
python3 -I "$A/tools/check_json_leak.py" "$A/data/sar" "$A/data/sar_full.md" "$M" "$G" > "$C/json_leak.txt" 2>&1
echo "json_leak exit $?" >> "$C/exits.txt"
rcs=0; n=0
for sk in $(ls "$G" | grep -v '\.'); do
  n=$((n+1))
  python3 -I "$A/tools/check_operations.py" skill "$M" "$A/data/sar_full.md" "$G" "$sk" --np "$A/data/not_published.tsv"; r=$?
  echo "rc $sk $r"; [ "$r" -eq 0 ] || rcs=1
done > "$C/check_operations.txt" 2>&1
[ "$n" -gt 0 ] || rcs=1  # 対象のスキルが 1 つも無い
echo "check_operations (all skills) exit $rcs" >> "$C/exits.txt"
python3 -I "$A/tools/compare_op_actions.py" "$BASE" "$G" --examples 12 > "$C/compare_base.txt" 2>&1
echo "compare base exit $?" >> "$C/exits.txt"
python3 -I "$A/tools/compare_op_actions.py" "$PREV" "$G" --examples 12 > "$C/compare_prev.txt" 2>&1
echo "compare prev exit $?" >> "$C/exits.txt"
E="$C/empty"; mkdir -p "$E"
# diff の終了コードは 1（差がある = 検査する中身がある）だけを正常とする。生成物が無い・読めないときに、空の入力を「検出なし」にしない
(cd "$(dirname "$G")" || exit 2
 diff -ruN "$E" "$(basename "$G")" | python3 -I "$A/tools/secret_gate.py"; ps=("${PIPESTATUS[@]}")
 [ "${ps[0]}" -eq 1 ] || { echo "diff exit ${ps[0]}: nothing scanned or read error"; exit 2; }
 exit "${ps[1]}") > "$C/secret_gate_stdin.txt" 2>&1; r=$?
# 終了コード 1 は「要確認あり」のほか、構文エラーなどの異常終了でも出る。件数の行が無いか、REVIEW の行の有無と合わなければ 2 にする
rv=0; grep -qE '^ *REVIEW ' "$C/secret_gate_stdin.txt" && rv=1
{ [ "$r" -eq "$rv" ] && grep -qE '^secret-pattern hits [0-9]+ .* review [0-9]+$' "$C/secret_gate_stdin.txt"; } || r=2
echo "secret_gate stdin exit $r" >> "$C/exits.txt"
python3 -I "$A/tools/gen_iam.py" --self-test-successor > "$C/gen_iam_selftest.txt" 2>&1
echo "gen_iam self-test exit $?" >> "$C/exits.txt"
echo DONE >> "$C/exits.txt"
