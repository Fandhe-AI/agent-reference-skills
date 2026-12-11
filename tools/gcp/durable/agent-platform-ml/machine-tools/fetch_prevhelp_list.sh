#!/bin/bash
# 使い方: fetch_prevhelp_list.sh <cmds.txt> <cache dir>  一覧の alpha / beta コマンドの `gcloud <cmd> --help` を保存する（API は呼ばない）。
# GA が同じスキルの別ページにあるため minex（add_runnable.py）が EXAMPLES を見つけられない beta コマンドの分（main 判断 2026-11-28、選択肢 b）
set -uo pipefail
SS=<SCRATCH>
export HOME=$SS/apml/home CLOUDSDK_CONFIG=$SS/apml/cfg CLOUDSDK_CORE_DISABLE_PROMPTS=1 CLOUDSDK_COMPONENT_MANAGER_DISABLE_UPDATE_CHECK=1 CLOUDSDK_CORE_DISABLE_USAGE_REPORTING=true CLOUDSDK_SURVEY_DISABLE_PROMPTS=1 CLOUDSDK_PYTHON=$SS/gcp/sdk/venv2/bin/python CLOUDSDK_PYTHON_SITEPACKAGES=1
GC=$SS/gcp/sdk593r7/google-cloud-sdk/bin/gcloud
L="$1"; C="$2"; mkdir -p "$C"; n=0; bad=0
while read -r line; do
  [ -z "$line" ] && continue
  case "$line" in alpha\ *|beta\ *) ;; *) echo "SKIP(not preview) $line"; continue;; esac
  case "$line" in "alpha auth"*|"beta auth"*|"alpha init"*|"beta init"*|"alpha config"*|"beta config"*) echo "SKIP $line"; continue;; esac
  f="$C/$(echo "$line" | tr ' ' '_').txt"; [ -e "$f" ] && { echo "EXISTS $f"; continue; }
  /opt/homebrew/bin/timeout 120 $GC $line --help > "$f.part" 2>/dev/null < /dev/null; rc=$?
  if [ $rc -eq 0 ] && [ -s "$f.part" ]; then mv "$f.part" "$f"; n=$((n+1)); else echo "FAIL $line rc=$rc"; bad=$((bad+1)); fi
done < "$L"
echo "fetched=$n bad=$bad total=$(ls "$C" | grep -c '\.txt$')"
