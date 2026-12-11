#!/bin/bash
# 使い方: narrow_run.sh <skill> <out root>  main の skills/<skill>/references/gcloud を写して narrow モードの add_runnable だけを当てる（skills/ は読むだけ）
set -uo pipefail
R=<REPO_ROOT>; G=${GEN:-$R/_/tools/gcp}
SK="$1"; OUT="$2"; W=$OUT/$SK
[ -e "$W" ] && { echo "exists $W"; exit 1; }
mkdir -p "$W" && cp -R "$R/skills/$SK/references/gcloud" "$W/gcloud"
F=(); while IFS= read -r f; do F+=("$f"); done < <(find "$W/gcloud" -name '*.md' ! -name README.md | sort)
cd <SCRATCH>/dp
GCP_REFLECT_NARROW=1 python3 -I $G/add_runnable.py "${F[@]}" > "$W.ar.log" 2>&1 || { tail -3 "$W.ar.log"; exit 1; }
echo "$SK narrow pages=${#F[@]} $(tail -1 $W.ar.log)"
