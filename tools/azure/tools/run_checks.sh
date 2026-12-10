#!/bin/bash
# 生成物の検査を全部回す（markdownlint は npx のため sandbox 外で実行すること）。結果は OUT-checks/ に保存。
# 使い方: run_checks.sh OUT（どれか 1 つでも失敗したら終了コード 1。秘密情報ゲートも fail-closed）
set -uo pipefail
OUT="$(cd "$1" && pwd)" || exit 2; Z=/Users/nancy/fandhe/agent-skills/agent-reference-skills/_/tools/azure
S=/private/tmp/claude-501/-Users-nancy-fandhe-agent-skills-agent-reference-skills/740f948b-85e0-476a-8ffa-f11b2e9ffd31/scratchpad/azure; C="${OUT%/}-checks"; mkdir -p "$C"
cd "$OUT" || exit 2
fail=0
SK=$(ls -d azure-* | tr '\n' ' ')
# 手で確かめた許可（data/check_allow.tsv）と生成器が理由付きで出した許可（check_allow_generated.tsv）を合わせる
{ cat "$Z/data/check_allow.tsv"; for g in "$OUT"/check_allow_generated.tsv; do [ -f "$g" ] && tail -n +2 "$g"; done; true; } > "$C/allow.tsv"
python3 -I "$Z/tools/check_skills.py" "$OUT" 'azure-*' --old-names "$OUT/old_names_by_skill.tsv" --require-license \
  --doc-tiers "$Z/data/services.tsv" --allow "$C/allow.tsv" \
  --specs "$S/specs/specification" --rest-ops "$Z/data/rest_ops.tsv" --az-commands "$Z/data/az_commands.tsv" > "$C/check_skills.txt"; r=$?; fail=$((fail+(r!=0))); echo "check_skills exit=$r" | tee -a "$C/summary.txt"
: > "$C/coverage.txt"; cov=0
for s in $SK; do [ "$s" = azure-services-index ] && continue
  for m in rest az rbac; do d=$m; [ $m = az ] && d=cli
    if [ -d "$s/references/$d" ]; then python3 -I "$Z/tools/check_coverage.py" $m "$Z/data" "$Z/data/assign_kind.tsv" "$OUT" "$s" >> "$C/coverage.txt"; r=$?; [ $r -ne 0 ] && cov=$((cov+1)); fi
  done
done
fail=$((fail+(cov!=0))); echo "check_coverage runs $(grep -c missing= "$C/coverage.txt") failing $cov" | tee -a "$C/summary.txt"
python3 -I "$Z/tools/check_coverage.py" assign "$Z/data" "$Z/data/assign_kind.tsv" > "$C/assign.txt"; r=$?; fail=$((fail+(r!=0))); echo "check_coverage assign exit=$r" | tee -a "$C/summary.txt"
python3 -I "$Z/tools/check_gen_counts.py" "$OUT" "$Z/data" > "$C/counts.txt"; r=$?; fail=$((fail+(r!=0))); echo "check_gen_counts exit=$r" | tee -a "$C/summary.txt"
python3 -I "$Z/tools/check_placeholders.py" "$OUT" > "$C/placeholders.txt"; r=$?; fail=$((fail+(r!=0))); echo "check_placeholders exit=$r" | tee -a "$C/summary.txt"
python3 -I "$Z/tools/check_links.py" "$OUT" > "$C/links.txt"; r=$?; fail=$((fail+(r!=0))); echo "check_links exit=$r" | tee -a "$C/summary.txt"
python3 -I "$Z/tools/secret_feed.py" "$OUT" | python3 -I "$Z/tools/secret_gate.py" > "$C/secret_gate.txt"; ps=("${PIPESTATUS[@]}"); r=$(( ps[0]!=0 ? ps[0] : ps[1] )); fail=$((fail+(r!=0))); echo "secret_gate exit=$r (feed=${ps[0]} gate=${ps[1]})" | tee -a "$C/summary.txt"
npx -y markdownlint-cli2 --config "$Z/tools/markdownlint.jsonc" "azure-*/**/*.md" > "$C/markdownlint.txt" 2>&1; r=$?; fail=$((fail+(r!=0))); echo "markdownlint exit=$r" | tee -a "$C/summary.txt"
echo "failed checks: $fail" | tee -a "$C/summary.txt"
[ "$fail" -eq 0 ] || exit 1
