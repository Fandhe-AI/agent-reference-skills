import re,glob,sys
sys.path.insert(0,'_/tools/gcp'); import add_runnable as m
root=sys.argv[1]
def toplevel(syn):
    out=[];d=0;buf=''
    for ch in syn:
        if ch in '[(' : d+=1
        elif ch in '])': d-=1
        elif d==0: buf+=ch
    return set(re.findall(r'(?<![\w-])(--[a-z0-9][a-z0-9-]*)',buf))
for f in sorted(glob.glob(root+'/references/gcloud/**/*.md',recursive=True)):
    s=open(f).read()
    for mm in re.finditer(r'^### (gcloud (?!alpha |beta )([^\n]+))\n\n```text\n(.*?)\n```',s,re.S|re.M):
        cmd,body=mm.group(1),mm.group(3)
        syn=body.split('\nDESCRIPTION')[0].split('SYNOPSIS\n',1)[-1]
        syn=syn.split(cmd,1)[1] if cmd in syn else syn
        req=toplevel(syn)
        if not req: continue
        ex=re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)',body,re.S|re.M)
        if not ex: continue
        for c,b in m.parse_examples(ex.group(1)):
            if not c.startswith(cmd+' ') and c!=cmd: continue
            miss=[r for r in req if not re.search(re.escape(r)+r'(?![\w-])',c)]
            if miss: print(f.split('/')[-1],'|',cmd,'|',','.join(sorted(miss)),'|',c[:120])
