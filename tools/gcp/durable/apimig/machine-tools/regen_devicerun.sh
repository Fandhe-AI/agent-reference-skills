#!/bin/bash
# gcp-devops の gcloud device-run だけを生成する（regen_apimig.sh と同じ後処理）。使い方: regen_devicerun.sh <out root> <raw snapshot dir>（既存なら止まる。削除しない）
set -uo pipefail
R=<REPO_ROOT>
G=$R/_/tools/gcp; D=$G/durable
SS=<SCRATCH>
OUT="$1"; RAW="$2"; LG="${LOG:-$OUT}"; SK=gcp-devops
H=$D/apimig/help; P=$D/apimig/prevhelp
export GCP_HELP_DATE=2026-11-30 GCP_PREVHELP_DATE=2026-11-30 GCP_PREVHELP=$P
[ -e "$OUT/$SK" ] && { echo "exists: $OUT/$SK" >&2; exit 1; }
[ -e "$RAW" ] && { echo "exists: $RAW" >&2; exit 1; }
mkdir -p "$OUT" "$P" "$LG"; cd "$R" || exit 1
HELP="$H" python3 -I $G/gen_machine.py "$SK" "$OUT" --only gcloud --groups device-run > "$LG/$SK.gen.log" 2>&1 || { echo gen failed; tail "$LG/$SK.gen.log"; exit 1; }
F=(); while IFS= read -r f; do F+=("$f"); done < <(find "$OUT/$SK/references/gcloud" -name '*.md' ! -name README.md | sort)
python3 -I $G/add_preview_examples.py "$P" "${F[@]}" > "$LG/$SK.ape.log" 2>&1 || { echo ape failed; tail "$LG/$SK.ape.log"; exit 1; }
mkdir -p "$RAW/$SK"; cp -Rp "$OUT/$SK/references" "$RAW/$SK/"
python3 -I $G/add_runnable.py "${F[@]}" > "$LG/$SK.ar.log" 2>&1 || { echo ar failed; tail "$LG/$SK.ar.log"; exit 1; }
python3 -I $G/add_options_table.py "$P" "${F[@]}" > "$LG/$SK.aot1.log" 2>&1 || { echo aot failed; exit 1; }
python3 -I $G/add_options_table.py "$P" "${F[@]}" > "$LG/$SK.aot2.log" 2>&1 || { echo aot2 failed; exit 1; }
python3 -I $G/gcloud_readme_counts.py $SS/gcp/sdk593r7/google-cloud-sdk/lib/surface "$OUT/$SK/references/gcloud" > "$LG/$SK.rc.log" 2>&1 || { echo rc failed; exit 1; }
echo "$SK pages=${#F[@]} ape=$(tail -1 $LG/$SK.ape.log) ar=$(tail -1 $LG/$SK.ar.log) aot=$(tail -1 $LG/$SK.aot1.log)/$(tail -1 $LG/$SK.aot2.log) rc=$(tail -1 $LG/$SK.rc.log) missing=$(grep -c MISSING $LG/$SK.ape.log)"
