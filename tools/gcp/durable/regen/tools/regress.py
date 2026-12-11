"""main にあって再生成木に無い Notes の定型行（Corrected / Adapted / Caution / Removed from / Source inconsistency）を数える。
同じファイルの + 側に先頭 60 字が同じ行があれば「書き換え」とみなし除外。使い方: regress.py <regen> <clone skills> [out tsv]"""
import os,sys,difflib,re,collections
gen,main=sys.argv[1],sys.argv[2]; out=open(sys.argv[3],'w') if len(sys.argv)>3 else None
PAT=re.compile(r'^\s*(?:- )?(Corrected|Adapted|Caution|Removed from|Source inconsistency|Added)')
per=collections.Counter(); kinds=collections.Counter()
for sk in sorted(os.listdir(gen)):
    if not sk.startswith('gcp-'): continue
    for cat in ('gcloud','commands','rest','rest-schemas','iam'):
        a=os.path.join(main,sk,'references',cat); b=os.path.join(gen,sk,'references',cat)
        if not os.path.isdir(a): continue
        for r,_,fs in os.walk(a):
            for f in fs:
                pa=os.path.join(r,f); rel=os.path.relpath(pa,a); pb=os.path.join(b,rel)
                la=open(pa).read().splitlines(); lb=open(pb).read().splitlines() if os.path.exists(pb) else []
                if la==lb: continue
                plus=set(); minus=[]
                for l in difflib.unified_diff(la,lb,n=0,lineterm=''):
                    if l.startswith(('+++','---','@@')): continue
                    if l[0]=='+': plus.add(l[1:61].strip())
                    elif PAT.match(l[1:]): minus.append(l[1:])
                for m in minus:
                    if m[:60].strip() in plus: continue
                    k=PAT.match(m).group(1); per[(sk,k)]+=1; kinds[k]+=1
                    if out: out.write(f'{sk}\t{cat}/{rel}\t{m[:200]}\n')
print(dict(kinds)); 
for (sk,k),c in sorted(per.items()): print(sk,k,c)
