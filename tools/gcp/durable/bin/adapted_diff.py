"""Adapted 行の直後のフェンスを twin のフェンス（インデント除去）と最良一致で突き合わせ、unified diff を出す。
使い方: python3 -I adapted_diff.py <hand references root> <twin dir> > out.txt"""
import sys,re,glob,os,difflib
root,tdir=sys.argv[1],sys.argv[2]
def fences(L):
    i=0
    while i<len(L):
        m=re.match(r'^(\s*)(`{3,}|~{3,})',L[i])
        if m:
            ind=len(m.group(1)); j=i+1
            while j<len(L) and not re.match(r'^\s*'+re.escape(m.group(2)[0])*3,L[j]): j+=1
            yield i,[x[ind:] if x[:ind].strip()=='' else x.lstrip() for x in L[i+1:j]]
            i=j+1
        else: i+=1
# also indented (4-space) code blocks in twins
def indented(L):
    i=0
    while i<len(L):
        if L[i].startswith('    ') and L[i].strip() and (i==0 or L[i-1].strip()==''):
            j=i
            while j<len(L) and (L[j].startswith('    ') or L[j].strip()==''): j+=1
            b=[x[4:] for x in L[i:j]]
            while b and b[-1]=='': b.pop()
            yield i,b; i=j
        else: i+=1
TW=[]
for f in glob.glob(tdir+'/*.md'):
    L=open(f,errors='replace').read().split('\n')
    for i,b in list(fences(L))+list(indented(L)):
        if b: TW.append((os.path.basename(f),i+1,b))
n=0
for p in sorted(glob.glob(root+'/**/*.md',recursive=True)):
    L=open(p).read().split('\n')
    for i,b in fences(L):
        k=i-1
        while k>=0 and L[k].strip()=='': k-=1
        if k<0 or not L[k].startswith('Adapted (not in the official docs)'): continue
        n+=1
        key=set(x.strip() for x in b if x.strip())
        cands=[t for t in TW if key & set(x.strip() for x in t[2] if x.strip())]
        best=max(cands,key=lambda t: difflib.SequenceMatcher(None,b,t[2]).ratio(),default=None)
        rel=os.path.relpath(p,root)
        print(f'=== {rel}:{i+1}')
        print('ADAPTED:',L[k][len('Adapted (not in the official docs): '):][:400])
        if not best: print('NO TWIN MATCH'); continue
        r=difflib.SequenceMatcher(None,b,best[2]).ratio()
        print(f'TWIN: {best[0]}:{best[1]} ratio={r:.2f}')
        for d in difflib.unified_diff(best[2],b,'twin','page',lineterm='',n=0):
            if d.startswith(('---','+++')): continue
            print(d[:300])
print('adapted fences',n,file=sys.stderr)
