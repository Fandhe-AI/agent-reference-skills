"""main と再生成木の差分の +/- 行を、先頭の語（Notes の定型句など）で数える。使い方: sigs.py <regen> <clone skills> <cats comma> [skills comma|all] [nchars]"""
import os,sys,difflib,re,collections
gen,main,cats=sys.argv[1],sys.argv[2],sys.argv[3].split(',')
sks=None if len(sys.argv)<5 or sys.argv[4]=='all' else set(sys.argv[4].split(','))
N=int(sys.argv[5]) if len(sys.argv)>5 else 70
cnt=collections.Counter()
for sk in sorted(os.listdir(gen)):
    if not sk.startswith('gcp-') or (sks and sk not in sks): continue
    for cat in cats:
        a=os.path.join(main,sk,'references',cat); b=os.path.join(gen,sk,'references',cat)
        fs=set()
        for r0 in (a,b):
            if os.path.isdir(r0):
                for r,_,f in os.walk(r0): fs|={os.path.relpath(os.path.join(r,x),r0) for x in f}
        for f in fs:
            pa,pb=os.path.join(a,f),os.path.join(b,f)
            la=open(pa).read().splitlines() if os.path.exists(pa) else []
            lb=open(pb).read().splitlines() if os.path.exists(pb) else []
            if la==lb: continue
            for l in difflib.unified_diff(la,lb,n=0,lineterm=''):
                if l.startswith(('+++','---','@@')): continue
                s=l[1:].strip()
                s=re.sub(r'`[^`]*`','`X`',s); s=re.sub(r'\d+','N',s)
                cnt[(l[0],s[:N])]+=1
for (sgn,s),c in cnt.most_common(int(os.environ.get('TOP','60'))): print(c,sgn,s)
