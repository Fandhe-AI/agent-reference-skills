#!/bin/bash
# gen_all.sh の出力を写し、各スキルの gcloud ページに add_preview_examples → add_runnable → add_options_table ×2 → gcloud_readme_counts を当てる。
# 使い方: post_all.sh <gen 出力> <out root>（out が既存なら止まる。削除しない）
set -uo pipefail
R=<REPO_ROOT>; G=$R/_/tools/gcp
W=<SCRATCH>/gcp-left/regen
SRC="$1"; OUT="$2"; LG="$OUT.log"; P=$W/prevhelp-all
SURF=$W/../../gcp/sdk593r8/google-cloud-sdk/lib/surface
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 1; }
mkdir -p "$OUT" "$LG"; cp -Rp "$SRC/." "$OUT/"; cd "$R" || exit 1
export GCP_PREVHELP=$P
run() { # $1=tag $2=help date $3=prevhelp date, rest = files
  local T="$1" HD="$2" PD="$3"; shift 3
  [ $# -gt 0 ] || return 0
  GCP_HELP_DATE=$HD GCP_PREVHELP_DATE=$PD python3 -I $G/add_preview_examples.py "$P" "$@" > "$LG/$T.ape.log" 2>&1 || { echo "$T ape failed"; return 1; }
  GCP_HELP_DATE=$HD GCP_PREVHELP_DATE=$PD python3 -I $G/add_runnable.py "$@" > "$LG/$T.ar.log" 2>&1 || { echo "$T ar failed"; return 1; }
  GCP_HELP_DATE=$HD GCP_PREVHELP_DATE=$PD python3 -I $G/add_options_table.py "$P" "$@" > "$LG/$T.aot1.log" 2>&1 || { echo "$T aot failed"; return 1; }
  GCP_HELP_DATE=$HD GCP_PREVHELP_DATE=$PD python3 -I $G/add_options_table.py "$P" "$@" > "$LG/$T.aot2.log" 2>&1 || { echo "$T aot2 failed"; return 1; }
  echo "$T pages=$# ape=$(tail -1 $LG/$T.ape.log) ar=$(tail -1 $LG/$T.ar.log) aot=$(tail -1 $LG/$T.aot1.log)/$(tail -1 $LG/$T.aot2.log) missing=$(grep -c MISSING $LG/$T.ape.log)"
}
while IFS=$'\t' read -r SK HD PD; do
  GD=gcloud; [ "$SK" = gcp-cli ] && GD=commands
  D="$OUT/$SK/references/$GD"; [ -d "$D" ] || { echo "$SK no gcloud pages"; continue; }
  F=(); FD=()
  while IFS= read -r f; do case "$f" in */device-run/*) FD+=("$f");; *) F+=("$f");; esac; done < <(find "$D" -name '*.md' ! -name README.md | sort)
  run "$SK" "$HD" "$PD" "${F[@]}"
  [ ${#FD[@]} -gt 0 ] && run "$SK-dr" 2026-11-30 2026-11-30 "${FD[@]}"
  python3 -I $G/gcloud_readme_counts.py "$SURF" "$D" > "$LG/$SK.rc.log" 2>&1 || echo "$SK rc failed"
done < $W/bin/skills.tsv
echo done
