"""measure-*.json（main との差分）から、pr_plan.py と同じ単位規則（iam・平坦カテゴリは 1 単位、他は references/<cat>/<name>/、
カテゴリ直下の README は最後）で、差分の重さ max((+行 + −行)/MAX, 差分バイト/MAXB) を詰めて PR 本数を数える。
使い方: pack_diff.py <measure json> [MAX=4500] [MAXB=340000]"""
import json,sys,collections
d=json.load(open(sys.argv[1])); MAX=int(sys.argv[2]) if len(sys.argv)>2 else 4500; MAXB=int(sys.argv[3]) if len(sys.argv)>3 else 340000
tot=0; over=[]; rows=[]
for sk in sorted(d):
    units=collections.OrderedDict(); tops=[]
    for x in sorted(d[sk], key=lambda x:(x['cat'],x['file'])):
        w=max((x['add']+x['rem'])/MAX, x['dbytes']/MAXB)
        if w>1: over.append((sk,x['cat'],x['file'],x['add']+x['rem'],x['dbytes']))
        parts=x['file'].split('/')
        if x['cat']=='iam' or len(parts)==1 and parts[0]!='README.md': key=x['cat']
        elif len(parts)==1: tops.append(w); continue
        else: key=x['cat']+'/'+parts[0]
        units.setdefault(key,[]).append((x['file'].endswith('README.md'),w))
    chunks=[]; cur=0; have=False
    for k,fs in units.items():
        sz=sum(w for _,w in fs)
        if sz>1:
            if have: chunks.append(cur); cur=0; have=False
            pn=0; ph=False
            for rd,w in [f for f in fs if not f[0]]:
                if ph and pn+w>1: chunks.append(pn); pn=0
                pn+=w; ph=True
            pn+=sum(w for rd,w in fs if rd); chunks.append(pn)
        else:
            if have and cur+sz>1: chunks.append(cur); cur=0
            cur+=sz; have=True
    if have: chunks.append(cur)
    if tops:
        if chunks and chunks[-1]+sum(tops)<=1.1: chunks[-1]+=sum(tops)
        else: chunks.append(sum(tops))
    n=len(chunks); tot+=n
    rows.append((sk,len(d[sk]),n,round(sum(chunks),2)))
print('| skill | 変わるファイル | PR 本数 | 重さの合計（1.0 = 1 PR の上限） |'); print('|---|---|---|---|')
for r in rows: print('| %s | %d | %d | %s |'%r)
print('| **合計** | %d | **%d** | %s |'%(sum(r[1] for r in rows),tot,round(sum(r[3] for r in rows),2)))
print('\n単独で上限を超えるファイル:',len(over))
for o in over: print(' ',*o)
