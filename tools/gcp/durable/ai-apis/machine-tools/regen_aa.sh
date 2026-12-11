#!/bin/bash
# gcp-ai-apis 系 4 スキルの機械生成（regen_skill3.sh と同じ後処理の順。IAM を先に揃えるため、4 スキルの gen_machine.py を先に全部走らせてから後処理する）。
# 使い方: regen_aa.sh <out root>（既存の <out root>/<skill> があれば止まる。削除しない）
set -uo pipefail
R=<REPO_ROOT>
G=$R/_/tools/gcp; D=$G/durable
SS=<SCRATCH>
OUT="$1"; H=$D/ai-apis/help; P=$D/ai-apis/prevhelp
export GCP_HELP_DATE=2026-11-28 GCP_PREVHELP_DATE=2026-11-28 GCP_PREVHELP=$P
SKS="gcp-ai-apis gcp-dialogflow gcp-media-apis gcp-sdp-fraud-defense"
for SK in $SKS; do [ -e "$OUT/$SK" ] && { echo "exists: $OUT/$SK" >&2; exit 1; }; done
mkdir -p "$OUT"; cd "$R" || exit 1
for SK in $SKS; do
  HELP="$H" python3 -I $G/gen_machine.py "$SK" "$OUT" > "$OUT/$SK.gen.log" 2>&1 || { echo "$SK gen failed"; tail "$OUT/$SK.gen.log"; exit 1; }
done
for SK in $SKS; do
  F=(); while IFS= read -r f; do F+=("$f"); done < <(find "$OUT/$SK/references/gcloud" -name '*.md' ! -name README.md | sort)
  python3 -I $G/add_preview_examples.py "$P" "${F[@]}" > "$OUT/$SK.ape.log" 2>&1 || { echo ape failed; tail "$OUT/$SK.ape.log"; exit 1; }
  python3 -I $G/add_runnable.py "${F[@]}" > "$OUT/$SK.ar.log" 2>&1 || { echo ar failed; tail "$OUT/$SK.ar.log"; exit 1; }
  python3 -I $G/add_options_table.py "$P" "${F[@]}" > "$OUT/$SK.aot1.log" 2>&1 || { echo aot failed; exit 1; }
  python3 -I $G/add_options_table.py "$P" "${F[@]}" > "$OUT/$SK.aot2.log" 2>&1 || { echo aot2 failed; exit 1; }
  python3 -I $G/gcloud_readme_counts.py $SS/gcp/sdk593r7/google-cloud-sdk/lib/surface "$OUT/$SK/references/gcloud" > "$OUT/$SK.rc.log" 2>&1 || { echo rc failed; exit 1; }
  echo "$SK pages=${#F[@]} ape=$(tail -1 $OUT/$SK.ape.log) ar=$(tail -1 $OUT/$SK.ar.log) aot=$(tail -1 $OUT/$SK.aot1.log)/$(tail -1 $OUT/$SK.aot2.log) rc=$(tail -1 $OUT/$SK.rc.log) missing=$(grep -c MISSING $OUT/$SK.ape.log)"
done
