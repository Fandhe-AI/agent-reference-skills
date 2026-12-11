#!/bin/bash
# build_prevhelp.sh（ai-apis）の写し。HOME / CLOUDSDK_CONFIG を apimig 用の空ディレクトリにする。
# 使い方: build_prevhelp.sh <gcloud pages dir> <ape.log> <cache dir>  GA の無い alpha/beta コマンド（beta 優先）と MISSING の --help を保存（API は呼ばない）
set -uo pipefail
SS=<SCRATCH>
export HOME=$SS/apimig/m/home CLOUDSDK_CONFIG=$SS/apimig/m/cfg CLOUDSDK_CORE_DISABLE_PROMPTS=1 CLOUDSDK_COMPONENT_MANAGER_DISABLE_UPDATE_CHECK=1 CLOUDSDK_CORE_DISABLE_USAGE_REPORTING=true CLOUDSDK_SURVEY_DISABLE_PROMPTS=1 CLOUDSDK_PYTHON=$SS/gcp/sdk/venv2/bin/python CLOUDSDK_PYTHON_SITEPACKAGES=1
GC=$SS/gcp/sdk593r7/google-cloud-sdk/bin/gcloud
PG="$1"; LOG="$2"; C="$3"; mkdir -p "$C"
python3 -I - "$PG" "$LOG" > "$C.cmds.txt" <<'PY'
import re,glob,sys
heads=set()
for f in glob.glob(sys.argv[1]+'/**/*.md',recursive=True): heads|=set(re.findall(r'^### gcloud (.+)$',open(f).read(),re.M))
ga={h for h in heads if not h.startswith(('alpha ','beta '))}
want=set()
for h in heads:
    m=re.match(r'(alpha|beta) (.+)',h)
    if m and m.group(2) not in ga: want.add(('beta' if f'beta {m.group(2)}' in heads else 'alpha')+' '+m.group(2))
for l in open(sys.argv[2]):
    m=re.match(r'MISSING help cache: (.+)',l)
    if m: want.add(m.group(1).strip())
print('\n'.join(sorted(want)))
PY
bad=0; n=0
while read -r line; do
  [ -z "$line" ] && continue
  case "$line" in auth*|init*|config*|components*|*" auth "*|*" init "*|*" config "*|*" components "*) echo "SKIP $line"; continue;; esac
  f="$C/$(echo "$line" | tr ' ' '_').txt"; [ -e "$f" ] && continue
  /opt/homebrew/bin/timeout 120 $GC $line --help > "$f.part" 2>/dev/null < /dev/null; rc=$?
  if [ $rc -eq 0 ] && [ -s "$f.part" ]; then mv "$f.part" "$f"; n=$((n+1)); else echo "FAIL $line"; bad=$((bad+1)); fi
done < "$C.cmds.txt"
echo "cache=$C fetched=$n bad=$bad total=$(ls $C | grep -c '\.txt$') listed=$(wc -l < $C.cmds.txt)"
