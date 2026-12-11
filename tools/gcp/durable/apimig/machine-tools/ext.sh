#!/bin/bash
# 使い方: ext.sh <raw root> <post root> <outdir>
T=<REPO_ROOT>/_/tools/gcp/durable/apimig/machine-tools
SKS="${SKS:-gcp-api-management gcp-apigee gcp-apigee-ops gcp-hybrid-migration gcp-vmware-engine}"
mkdir -p "$3"; R=(); P=(); for s in $SKS; do R+=("$1/$s/references"); P+=("$2/$s/references"); done
python3 -I $T/extract_cmds.py "${R[@]}" -o "$3/raw.jsonl"; python3 -I $T/extract_cmds.py "${P[@]}" -o "$3/post.jsonl"
