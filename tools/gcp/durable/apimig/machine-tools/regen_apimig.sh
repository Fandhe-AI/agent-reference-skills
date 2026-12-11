#!/bin/bash
# apimig 5 スキルの機械生成（regen_aa.sh の写し。IAM を先に揃えるため、5 スキルの gen_machine.py を先に全部走らせてから後処理する）。
# 使い方: regen_apimig.sh <out root> [raw snapshot dir]（既存の <out root>/<skill> があれば止まる。削除しない）
# raw snapshot dir を渡すと、gen_machine.py + add_preview_examples.py の直後（add_runnable.py の前）の references を写す（パース検査の verbatim 判定用）
set -uo pipefail
R=<REPO_ROOT>
G=$R/_/tools/gcp; D=$G/durable
SS=<SCRATCH>
OUT="$1"; RAW="${2:-}"; LG="${LOG:-$OUT}";  # ログの置き場（既定は OUT。$G/out に出すときは LOG=<別の場所> を渡す。初回は $G/out 直下に 49 件の .log を書いてしまった）
 H=$D/apimig/help; P=$D/apimig/prevhelp
export GCP_HELP_DATE=2026-11-30 GCP_PREVHELP_DATE=2026-11-30 GCP_PREVHELP=$P
SKS="${SKS:-gcp-api-management gcp-apigee gcp-apigee-ops gcp-hybrid-migration gcp-vmware-engine}"
for SK in $SKS; do [ -e "$OUT/$SK" ] && { echo "exists: $OUT/$SK" >&2; exit 1; }; done
[ -n "$RAW" ] && [ -e "$RAW" ] && { echo "exists: $RAW" >&2; exit 1; }
mkdir -p "$OUT" "$P" "$LG"; cd "$R" || exit 1
for SK in $SKS; do
  HELP="$H" python3 -I $G/gen_machine.py "$SK" "$OUT" > "$LG/$SK.gen.log" 2>&1 || { echo "$SK gen failed"; tail "$LG/$SK.gen.log"; exit 1; }
done
for SK in $SKS; do
  F=(); [ -d "$OUT/$SK/references/gcloud" ] && while IFS= read -r f; do F+=("$f"); done < <(find "$OUT/$SK/references/gcloud" -name '*.md' ! -name README.md | sort)
  if [ ${#F[@]} -gt 0 ]; then
    python3 -I $G/add_preview_examples.py "$P" "${F[@]}" > "$LG/$SK.ape.log" 2>&1 || { echo ape failed; tail "$LG/$SK.ape.log"; exit 1; }
  fi
  if [ -n "$RAW" ]; then mkdir -p "$RAW/$SK"; cp -Rp "$OUT/$SK/references" "$RAW/$SK/"; fi
  if [ ${#F[@]} -gt 0 ]; then
    python3 -I $G/add_runnable.py "${F[@]}" > "$LG/$SK.ar.log" 2>&1 || { echo ar failed; tail "$LG/$SK.ar.log"; exit 1; }
    python3 -I $G/add_options_table.py "$P" "${F[@]}" > "$LG/$SK.aot1.log" 2>&1 || { echo aot failed; exit 1; }
    python3 -I $G/add_options_table.py "$P" "${F[@]}" > "$LG/$SK.aot2.log" 2>&1 || { echo aot2 failed; exit 1; }
    python3 -I $G/gcloud_readme_counts.py $SS/gcp/sdk593r7/google-cloud-sdk/lib/surface "$OUT/$SK/references/gcloud" > "$LG/$SK.rc.log" 2>&1 || { echo rc failed; exit 1; }
    echo "$SK pages=${#F[@]} ape=$(tail -1 $LG/$SK.ape.log) ar=$(tail -1 $LG/$SK.ar.log) aot=$(tail -1 $LG/$SK.aot1.log)/$(tail -1 $LG/$SK.aot2.log) rc=$(tail -1 $LG/$SK.rc.log) missing=$(grep -c MISSING $LG/$SK.ape.log)"
  else
    echo "$SK no gcloud pages"
  fi
done
