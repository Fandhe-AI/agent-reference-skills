#!/bin/bash
# 表エントリ追加後の out/ に対する再検査（パース検査・check_gcp_skills / coverage・depcheck・scans）。出力は machine-checks/r2/ と scratch の pc2 / cgs3 / cgs4（既存なら止まる）
set -uo pipefail
R=<REPO_ROOT>; G=$R/_/tools/gcp; D=$G/durable
S=<SCRATCH>; M=$S/aiapis/m
C=$D/ai-apis/machine-checks/r2; SKS="gcp-ai-apis gcp-dialogflow gcp-media-apis gcp-sdp-fraud-defense"
for x in $M/pc2 $M/cgs3 $M/cgs4 $C; do [ -e "$x" ] && { echo "exists: $x"; exit 1; }; done
mkdir -p $C $M/pc2/home $M/pc2/cfg $M/cgs3 $M/cgs4
cd $M/pc2; : > post.jsonl
for s in $SKS; do
  python3 -I $S/rv/tools/reflect_extract.py $G/add_runnable.py $M/empty $G/out/$s/references $M/pc2/post-$s.jsonl
  python3 -I -c "
import json
with open('post.jsonl','a') as fo:
  for l in open('post-$s.jsonl'):
    j=json.loads(l); j['page']='$s/'+j['page']; fo.write(json.dumps(j)+'\n')"
done
cat post.jsonl $M/pc/ctl.jsonl > post+ctl.jsonl
env HOME=$M/pc2/home CLOUDSDK_CONFIG=$M/pc2/cfg CLOUDSDK_CORE_DISABLE_PROMPTS=1 CLOUDSDK_COMPONENT_MANAGER_DISABLE_UPDATE_CHECK=1 CLOUDSDK_CORE_DISABLE_USAGE_REPORTING=true \
  /opt/homebrew/bin/timeout 1800 $S/gcp/sdk/venv2/bin/python -I $S/rv/tools/reflect_pcheck.py $S/gcp/sdk593r7/google-cloud-sdk/lib post+ctl.jsonl post+ctl.res.jsonl > post+ctl.log 2>&1
echo "pcheck rc=$?"
python3 -I $D/data-pipelines/machine-tools/pc_classify.py $G/data/cmds.txt $M/pc/raw.res.jsonl post+ctl.res.jsonl > $C/classify.txt 2>&1
grep CONTROL post+ctl.res.jsonl | python3 -I -c "
import sys,json
for l in sys.stdin: j=json.loads(l); print(j['kind'],j['res'],j['cmd'])" > $C/controls.txt
for s in $SKS; do
  for t in cgs3 cgs4; do mkdir -p $M/$t/$s; printf -- '---\nname: %s\ndescription: >\n  Google Cloud (GCP) の stub for the machine-generated check.\nuser-invocable: false\n---\n\n# stub\n' $s > $M/$t/$s/SKILL.md; done
  cp -Rp $G/out/$s/references $M/cgs3/$s/; mkdir -p $M/cgs4/$s/references; cp -Rp $G/hand/$s/references/. $M/cgs4/$s/references/; cp -Rp $G/out/$s/references/. $M/cgs4/$s/references/
done
cd $G
{ echo "## out only"; python3 -I check_gcp_skills.py $M/cgs3 'gcp-*' --expect-prefix 'Google Cloud (GCP)' | tail -5; echo "## hand+out"; python3 -I check_gcp_skills.py $M/cgs4 'gcp-*' --expect-prefix 'Google Cloud (GCP)' | tail -5; } > $C/check_gcp_skills.txt 2>&1
for s in $SKS; do echo "== $s"; python3 -I check_gcp_coverage.py skill $G/data $G/out $s; echo rc=$?; done > $C/coverage.txt 2>&1
for s in $SKS; do echo "## out $s"; python3 -I $D/bin/depcheck.py $D/ai-apis/help $G/out/$s; done > $C/depcheck.txt 2>&1
echo done
