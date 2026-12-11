"""分割連鎖の各時点のブランチ状態を模擬し、前の時点との実差分（行・バイト）を測る。使い方: sim_chain.py <skill> <SS>"""
import json,os,shutil,sys,subprocess,re
k,SS=sys.argv[1],sys.argv[2]
p=json.load(open(f'_/tools/gcp/out/plan-all-{k}.json'))
prev=f'{SS}/sim/{k}-prev'; cur=f'{SS}/sim/{k}-cur'
shutil.rmtree(f'{SS}/sim',ignore_errors=True); shutil.rmtree(f'{SS}/sim30',ignore_errors=True); os.makedirs(prev)
mx=[]
for n in range(1,len(p)+1):
    shutil.rmtree(cur,ignore_errors=True); shutil.copytree(prev,cur) if os.listdir(prev) else os.makedirs(cur)
    d=cur; e=p[n-1]
    for f in e['files']:
        os.makedirs(os.path.dirname(f'{d}/{f}'),exist_ok=True); shutil.copyfile(f"{e['root']}/{k}/{f}",f'{d}/{f}')
    dirs=set()
    for f in e['files']:
        x=os.path.dirname(f)
        while x and x!='references' and x not in dirs: dirs.add(x); x=os.path.dirname(x)
    for x in sorted(dirs):
        rd=f'{x}/README.md'
        full=f'_/tools/gcp/out/{k}/{rd}'
        if rd in e['files'] or not os.path.exists(full): continue
        subprocess.run([sys.executable,'_/tools/gcp/partial_readme.py',full,f'{d}/{rd}'],check=True)
    if k=='gcp-bigquery': subprocess.run([sys.executable,'-I',f'{SS}/bin/sqlref_branch.py',d],check=True,stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable,'-I','_/tools/gcp/partial_skill.py',f'_/tools/gcp/hand/{k}/SKILL.md',d,f'{d}/SKILL.md'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    r=subprocess.run(['git','diff','--no-index','--numstat',prev,cur],capture_output=True,text=True).stdout
    ins=dele=0; byts=0; nf=0
    for line in r.splitlines():
        a,b,_=line.split('\t',2); ins+=int(a); dele+=int(b); nf+=1
    r2=subprocess.run(['git','diff','--no-index',prev,cur],capture_output=True,text=True).stdout
    byts=len(r2.encode())
    lc=subprocess.run([sys.executable,'-I',f'{SS}/bin/linkcheck_md.py',d],capture_output=True,text=True).stdout.strip().split('\n')[-1]
    flag='' if ins<=4500 and byts<=380000 else ' <<<'
    if n==30: shutil.copytree(cur,f'{SS}/sim30',dirs_exist_ok=True); break
    print(f'{n:2d} files {nf:3d} +{ins} -{dele} diffbytes {byts//1000}K {lc}{flag}')
    shutil.rmtree(prev); os.rename(cur,prev)
