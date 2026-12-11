"""minex（add_runnable.py）が、別ページにある GA の EXAMPLES を見ずに alpha / beta へ最小の例を足したものを数える。使い方: minex_split.py <skills root or out root> [skill glob]"""
import re,glob,sys,collections
root=sys.argv[1]; pat=sys.argv[2] if len(sys.argv)>2 else 'gcp-*'
c=collections.Counter(); ex=[]
for sk in sorted(glob.glob(f'{root}/{pat}/references/gcloud')):
    blocks={}
    files=glob.glob(sk+'/**/*.md',recursive=True)
    for f in files:
        s=open(f).read()
        for m in re.finditer(r'^### (gcloud [^\n]+)\n\n(?:[^\n]+\n\n)*?(`{3,})text\n(.*?)\n\2$',s,re.M|re.S): blocks[m.group(1)]=(f,'\nEXAMPLES\n' in '\n'+m.group(3))
    for f in files:
        s=open(f).read()
        for m in re.finditer(r'^Adapted \(not in the official docs\): minimal example.*?\n\n```bash\n(.*?)\n```',s,re.M|re.S):
            cmd=' '.join(m.group(1).replace('\\\n',' ').split())
            cands=[h for h in blocks if cmd.startswith(h+' ') or cmd==h]
            if not cands: continue
            name=max(cands,key=len)
            if name.split()[1] not in ('alpha','beta'): continue
            ga=' '.join(x for x in name.split() if x not in ('alpha','beta'))
            if ga in blocks and blocks[ga][0]!=f and blocks[ga][1]:
                c[sk.split('/')[-3]]+=1; ex.append((f.split('/')[-1],name,blocks[ga][0].split('/')[-1]))
print(dict(c))
for e in ex: print(' ',*e)
