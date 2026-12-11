import sys,re,glob,os,subprocess
root=sys.argv[1]; n=bad=0
for p in sorted(glob.glob(root+'/**/*.md',recursive=True)):
    t=open(p,encoding='utf-8').read().split('\n'); i=0
    while i<len(t):
        m=re.match(r'(\s*)```(bash|sh|shell|console)\s*$',t[i])
        if m:
            ind=len(m.group(1)); j=i+1; body=[]
            while not re.match(r'\s*```\s*$',t[j]): body.append(t[j][ind:]); j+=1
            n+=1
            r=subprocess.run(['bash','-n'],input='\n'.join(body)+'\n',capture_output=True,text=True)
            if r.returncode: bad+=1; print('BAD',os.path.relpath(p,root)+':'+str(i+1),r.stderr.strip().replace('\n',' | ')[:200])
            i=j
        i+=1
print('bash fences',n,'bad',bad)
