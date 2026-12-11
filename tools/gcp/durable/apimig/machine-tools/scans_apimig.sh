#!/bin/bash
# apimig 版（ai-apis の scans.sh の写し。スキル・API・prevhelp を差し替え。gcloud/ が無いスキル（gcp-apigee-ops）は存在する dir だけ渡す）
# 機械生成の読み取り専用スキャン（前例 agent-platform-ml/machine-checks の scan-*.txt と同じ道具）。使い方: scans.sh <out root> <結果ディレクトリ>
set -uo pipefail
G=<REPO_ROOT>/_/tools/gcp; D=$G/durable; O="$1"; C="$2"
SS=<SCRATCH>
SK="gcp-api-management gcp-apigee gcp-apigee-ops gcp-hybrid-migration gcp-vmware-engine"
read -r -a APIS < $D/apimig/machine-checks/apis.txt
GC=(); RD=(); for s in $SK; do [ -d "$O/$s/references/gcloud" ] && GC+=("$O/$s/references/gcloud"); for x in rest rest-schemas; do [ -d "$O/$s/references/$x" ] && RD+=("$O/$s/references/$x"); done; done
python3 -I $D/bin-scratch/scan_brackets.py "${RD[@]}" > $C/scan-brackets.txt 2>&1; echo "brackets rc=$?"
for g in "${GC[@]}"; do echo "## $g"; python3 -I $D/bin-scratch/scan_enum.py "$g" $D/apimig/prevhelp; done > $C/scan-enum-gcloud.txt 2>&1; echo "enum rc=$?"
# scan_struct は PyYAML が要る。venv2 には無いため、PyYAML のある python3（pyenv 3.12）で実行する
for g in "${GC[@]}"; do echo "## $g"; python3 -I $D/bin-scratch/scan_struct.py "$g"; done > $C/scan-struct.txt 2>&1; echo "struct rc=$?"
python3 -I $D/bin/disc_enum_scan.py $G/data/discovery "${APIS[@]}" > $C/scan-enum-disc.txt 2>&1; echo "enum-disc rc=$?"
python3 -I $D/bin/disc_pattern_scan2.py $G/data/discovery "${APIS[@]}" > $C/scan-pattern.txt 2>&1; echo "pattern rc=$?"
python3 -I $D/bin/schema_fmt_scan.py $G/data/discovery "${APIS[@]}" > $C/scan-schemafmt.txt 2>&1; echo "schemafmt rc=$?"
F=(); for a in "${APIS[@]}"; do F+=("$G/data/discovery/$a.json"); done
python3 -I $D/bin/pathform_check.py "${F[@]}" > $C/scan-pathform.txt 2>&1; echo "pathform rc=$?"
for s in $SK; do grep -rnE 'corp\.google\.com|googleplex\.com|http://go/|\bb/[0-9]{6,}|(^|[^a-z.])go/[a-z]' $O/$s/references | cut -c1-260; done > $C/scan-internal.txt; echo "internal lines=$(wc -l < $C/scan-internal.txt)"
for s in $SK; do grep -rnoE 'go/aip/[0-9]+|google\.aip\.dev/[0-9]+' $O/$s/references; done | awk -F: '{print $NF}' | sed -E 's/[0-9]+$/N/' | sort | uniq -c > $C/scan-aip.txt
for s in $SK; do grep -rnoE '[A-Za-z0-9._%+-]+@google\.com' $O/$s/references; done > $C/scan-googlemail.txt; echo "googlemail=$(wc -l < $C/scan-googlemail.txt)"
for s in $SK; do grep -rln '\.md\.txt' $O/$s/references; done > $C/scan-mdtxt.txt; echo "md.txt files=$(wc -l < $C/scan-mdtxt.txt)"
