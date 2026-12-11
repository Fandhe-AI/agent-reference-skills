#!/bin/bash
# hand + out を scratch に組み立て、gcp 検査・リンク検査・lint を通す
S=<SCRATCH>
R=<REPO_ROOT>
SK=gcp-observability
A="$S/assembled-obs"
rm -rf "${A:?}"; mkdir -p "$A/$SK" || exit 1
cp -R "$R/_/tools/gcp/out/$SK/." "$A/$SK/"
cp -R "$R/_/tools/gcp/hand/$SK/." "$A/$SK/"
cd "$R"
echo "----- check_gcp_skills"; python3 -I _/tools/gcp/check_gcp_skills.py "$A" "$SK" 2>&1 | tail -5
echo "----- check_gcp_coverage"; python3 -I _/tools/gcp/check_gcp_coverage.py skill _/tools/gcp/data "$A" "$SK" 2>&1 | tail -5
echo "----- links"; python3 -I - "$A/$SK" <<'PY'
import os,re,sys
root=sys.argv[1]; bad=0; n=0
for d,_,fs in os.walk(root):
  for f in fs:
    if not f.endswith('.md'): continue
    p=os.path.join(d,f); t=open(p,encoding='utf-8').read()
    t=re.sub(r'```.*?```','',t,flags=re.S)
    for m in re.finditer(r'\]\(([^)#\s]+)(#[^)]*)?\)',t):
      u=m.group(1)
      if re.match(r'[a-z]+:',u): continue
      n+=1
      if not os.path.exists(os.path.normpath(os.path.join(d,u))): bad+=1; print('BROKEN',os.path.relpath(p,root),u)
print('links',n,'broken',bad)
PY
echo "----- markdownlint"; cd "$A" && npx -y markdownlint-cli2 --config "$R/.markdownlint.jsonc" "$SK/**/*.md" 2>&1 | grep -E "Linting:|Summary:|MD[0-9]" | head -20
