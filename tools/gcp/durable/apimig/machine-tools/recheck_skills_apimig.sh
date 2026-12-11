#!/bin/bash
# apimig 版（ai-apis の recheck_skills_aa.sh の写し。スキル・API・prevhelp を差し替え。gcloud/ が無いスキル（gcp-apigee-ops）は存在する dir だけ渡す）
# check_gcp_skills（out のみ・手書き + out）と check_gcp_coverage を out/ に対して再実行する。使い方: recheck_skills_aa.sh <scratch の作業名> <結果ディレクトリ>（既存なら止まる）
set -uo pipefail
G=<REPO_ROOT>/_/tools/gcp
M=<SCRATCH>/apimig/m
W="$M/$1"; C="$2"; SKS=(gcp-api-management gcp-apigee gcp-apigee-ops gcp-hybrid-migration gcp-vmware-engine)
[ -e "$W" ] && { echo "exists: $W"; exit 1; }
mkdir -p "$W/a" "$W/b" "$C"
for s in "${SKS[@]}"; do
  for t in a b; do mkdir -p "$W/$t/$s"; printf -- '---\nname: %s\ndescription: >\n  Google Cloud (GCP) の stub for the machine-generated check.\nuser-invocable: false\n---\n\n# stub\n' "$s" > "$W/$t/$s/SKILL.md"; done
  cp -Rp "$G/out/$s/references" "$W/a/$s/"
  mkdir -p "$W/b/$s/references"; cp -Rp "$G/hand/$s/references/." "$W/b/$s/references/"; cp -Rp "$G/out/$s/references/." "$W/b/$s/references/"
done
cd "$G"
{ echo "## out only"; python3 -I check_gcp_skills.py "$W/a" 'gcp-*' --expect-prefix 'Google Cloud (GCP)' | tail -3
  echo "## hand+out"; python3 -I check_gcp_skills.py "$W/b" 'gcp-*' --expect-prefix 'Google Cloud (GCP)' | tail -3; } > "$C/check_gcp_skills.txt" 2>&1
for s in "${SKS[@]}"; do echo "== $s"; python3 -I check_gcp_coverage.py skill "$G/data" "$G/out" "$s"; echo "rc=$?"; done > "$C/coverage.txt" 2>&1
cat "$C/check_gcp_skills.txt"; grep -c "missing=0" "$C/coverage.txt"; grep "rc=" "$C/coverage.txt" | sort | uniq -c
