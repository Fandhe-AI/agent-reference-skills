#!/bin/bash
# 使い方: pcrun.sh <in.jsonl> <out.jsonl>（同梱 gcloud 593.0.0 のパーサーのみ。HOME / CLOUDSDK_CONFIG は scratch の空ディレクトリ）
S=<SCRATCH>
mkdir -p $S/apimig/m/pchome $S/apimig/m/pccfg
env HOME=$S/apimig/m/pchome CLOUDSDK_CONFIG=$S/apimig/m/pccfg CLOUDSDK_CORE_DISABLE_PROMPTS=1 CLOUDSDK_COMPONENT_MANAGER_DISABLE_UPDATE_CHECK=1 CLOUDSDK_CORE_DISABLE_USAGE_REPORTING=true \
  /opt/homebrew/bin/timeout 1800 $S/gcp/sdk/venv2/bin/python -I $S/rv/tools/reflect_pcheck.py $S/gcp/sdk593r7/google-cloud-sdk/lib "$1" "$2" > "$2.log" 2>&1
echo "pcheck rc=$?"
