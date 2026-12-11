import sys,ast,re,os
gp,root=sys.argv[1],sys.argv[2]
src=open(gp,encoding='utf-8').read()
m=re.search(r'^SQL_FIXES = \[',src,re.M); start=m.end()-1
# find matching list via ast on module
mod=ast.parse(src)
for node in mod.body:
    if isinstance(node,ast.Assign) and getattr(node.targets[0],'id','')=='SQL_FIXES':
        fixes=ast.literal_eval(node.value); break
cnt=0
for i,(fp,old,new,note) in enumerate(fixes):
    if old is None or 'Adapted (not in the official docs)' in (new or ''): continue
    p=os.path.join(root,fp)
    t=open(p,encoding='utf-8').read()
    k=t.find(new)
    if k<0: print('NOTFOUND',i,fp); continue
    before=t[:k].split('\n')
    inf=False; fstart=None
    for j,l in enumerate(before[:-1] if not t[:k].endswith('\n') else before):
        if l.startswith('```'):
            inf=not inf; fstart=j if inf else None
    # also handle new itself starting with fence? ignore
    if inf:
        prev=[l for l in before[:fstart] if l.strip()][-1] if fstart else ''
        has='Adapted (not in the official docs)' in prev
        cnt+=1; print(i,fp,'line',fstart+1,'ADAPTED' if has else 'NO-ADAPTED', repr(old[:60]))
print('total',cnt)
