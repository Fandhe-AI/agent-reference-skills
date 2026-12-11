#!/bin/bash
# 全 gcp-* の gen_machine.py だけを走らせる。使い方: gen_all.sh <out root> [gen_machine.py のパス]（既存なら止まる。削除しない）
set -uo pipefail
R=<REPO_ROOT>; G=$R/_/tools/gcp
W=<SCRATCH>/gcp-left/regen
OUT="$1"; GM="${2:-$G/gen_machine.py}"; LG="$OUT.log"
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 1; }
mkdir -p "$OUT" "$LG"; cd "$R" || exit 1
while IFS=$'\t' read -r SK HD PD; do
  GCP_HELP_DATE=$HD GCP_PREVHELP_DATE=$PD HELP=$W/help python3 -I "$GM" "$SK" "$OUT" > "$LG/$SK.gen.log" 2>&1 || { echo "$SK gen failed rc=$?"; tail -3 "$LG/$SK.gen.log"; }
done < $W/bin/skills.tsv
# gcp-devops の device-run は 2026-11-30 の help 日付で別に生成し、上書きする（main と同じ日付にするため）
GCP_HELP_DATE=2026-11-30 HELP=$W/help python3 -I "$GM" gcp-devops "$OUT/.dr" --only gcloud --groups device-run > "$LG/gcp-devops-dr.gen.log" 2>&1 || echo "dr gen failed"
cp -Rp "$OUT/.dr/gcp-devops/references/gcloud/device-run/." "$OUT/gcp-devops/references/gcloud/device-run/"
echo done
