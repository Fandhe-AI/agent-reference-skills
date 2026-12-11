"""ページのフェンスが twin（復元 twin）の本文に含まれるかを照合する。使い方: fence_verbatim.py <page.md> <twin.md>..."""
import re,sys
page=open(sys.argv[1],encoding='utf-8').read()
def norm(s): return '\n'.join(l.rstrip() for l in s.strip('\n').split('\n'))
tw='\n'.join(norm(open(p,encoding='utf-8').read()) for p in sys.argv[2:])
import re as _r
bq='\n'.join(_r.sub(r'^\s*(?:> ?)+','',l) for l in tw.split('\n'))
tws=[tw,bq,'\n'.join(l.lstrip() for l in tw.split('\n'))]+['\n'.join(l[k:] if l.startswith(' '*k) else l for l in tw.split('\n')) for k in (2,3,4,5,6,7,8,9,10,11,12,13,14,15,16)]+['\n'.join(l[k:] if l.startswith(' '*k) else l for l in bq.split('\n')) for k in (2,3,4,5,6,7,8,9,10,12)]
lines=page.split('\n'); bad=0; n=0
for m in re.finditer(r'^```[^\n]*\n(.*?)^```',page,re.S|re.M):
    n+=1; b=norm(m.group(1)); ln=page[:m.start()].count('\n')+1
    prev=lines[ln-3] if ln>=3 else ''
    if any(b in x for x in tws): continue
    tag='ADAPTED' if prev.startswith('Adapted') else 'NOT VERBATIM'
    bad+= tag!='ADAPTED'; print(f'{tag} L{ln}: {b[:100]!r}')
print(f'{sys.argv[1].split("/")[-1]}: fences {n} bad {bad}')
