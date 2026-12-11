import re,sys,json,glob,os
files=[l.strip() for l in open(sys.argv[1]) if l.strip()]
twins=sys.argv[2:]
def norm(s): return '\n'.join(l.rstrip() for l in s.strip('\n').split('\n'))
tw='\n'.join(norm(open(p,encoding='utf-8',errors='replace').read()) for p in twins)
tws=[tw]+['\n'.join(l[k:] if l.startswith(' '*k) else l for l in tw.split('\n')) for k in (2,3,4,5,6,8)]
for f in files:
    t=open(f,encoding='utf-8').read(); L=t.split('\n')
    h2=[l for l in L if l.startswith('## ')]
    order=['## Signature / Usage','## Options / Props','## Notes','## Related']
    if [o for o in order if o in h2]!=h2: print(f,'H2',h2)
    for m in re.finditer(r'^```([^\n]*)\n(.*?)^```',t,re.S|re.M):
        ln=t[:m.start()].count('\n'); prev=L[ln-2] if ln>=2 else ''
        b=norm(m.group(2)); ad=prev.startswith('Adapted (not in the official docs)')
        if m.group(1).strip()=='json':
            try: json.loads(b)
            except Exception as e: print(f,ln+1,'JSON',e)
        if not ad and not any(b in x for x in tws): print(f,ln+1,'UNMARKED',repr(b[:90]))
    n_ad=sum(1 for l in L if l.startswith('Adapted (not in the official docs)'))
    n_nt=sum(1 for l in L if l.startswith('- Adapted from the official docs') or l.startswith('- Corrected from the official docs'))
    if n_ad and not n_nt: print(f,'Adapted without Notes line')
