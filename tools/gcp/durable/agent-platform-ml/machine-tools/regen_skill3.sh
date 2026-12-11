#!/bin/bash
# 使い方: GEN=<生成器ディレクトリ> RUNCWD=<作業ディレクトリ> regen_skill3.sh <skill> <help dir> <prevhelp dir> <out root>
# regen_skill2.sh の写し。cwd を固定せず RUNCWD（既定 $R）で走らせ、help / prevhelp の日付は環境変数で渡す（GCP_HELP_DATE 等）。
set -uo pipefail
R=<REPO_ROOT>
G=${GEN:-$R/_/tools/gcp}
SS=<SCRATCH>
SK="$1"; H="$2"; P="$3"; OUT="$4"
[ -e "$OUT/$SK" ] && { echo "exists: $OUT/$SK" >&2; exit 1; }
mkdir -p "$OUT"; cd "${RUNCWD:-$R}" || exit 1
HELP="$H" python3 -I $G/gen_machine.py "$SK" "$OUT" > "$OUT/$SK.gen.log" 2>&1 || { echo gen failed; tail "$OUT/$SK.gen.log"; exit 1; }
F=(); while IFS= read -r f; do F+=("$f"); done < <(find "$OUT/$SK/references/gcloud" -name '*.md' ! -name README.md | sort)
python3 -I $G/add_preview_examples.py "$P" "${F[@]}" > "$OUT/$SK.ape.log" 2>&1 || { echo ape failed; tail "$OUT/$SK.ape.log"; exit 1; }
python3 -I $G/add_runnable.py "${F[@]}" > "$OUT/$SK.ar.log" 2>&1 || { echo ar failed; tail "$OUT/$SK.ar.log"; exit 1; }
python3 -I $G/add_options_table.py "$P" "${F[@]}" > "$OUT/$SK.aot1.log" 2>&1 || { echo aot failed; exit 1; }
python3 -I $G/add_options_table.py "$P" "${F[@]}" > "$OUT/$SK.aot2.log" 2>&1 || { echo aot2 failed; exit 1; }
python3 -I $G/gcloud_readme_counts.py $SS/gcp/sdk593r7/google-cloud-sdk/lib/surface "$OUT/$SK/references/gcloud" > "$OUT/$SK.rc.log" 2>&1 || { echo rc failed; exit 1; }
echo "$SK pages=${#F[@]} ape=$(tail -1 $OUT/$SK.ape.log) ar=$(tail -1 $OUT/$SK.ar.log) aot=$(tail -1 $OUT/$SK.aot1.log)/$(tail -1 $OUT/$SK.aot2.log) missing=$(grep -c MISSING $OUT/$SK.ape.log)"
