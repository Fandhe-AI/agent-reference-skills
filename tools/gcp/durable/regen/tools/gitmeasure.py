"""clone の git diff（stdin）をファイル別に分け、measure.py と同じ形の json を作る（pack_diff.py に渡す）。使い方: git diff | gitmeasure.py <out json>"""
import sys,re,json
d=sys.stdin.buffer.read().decode('utf-8','replace'); res={}
for blk in re.split(r'(?m)^(?=diff --git )',d):
    m=re.match(r'diff --git a/skills/([^/]+)/references/([^/]+)/(\S+) b/',blk)
    if not m: continue
    sk,cat,f=m.groups(); L=blk.splitlines()
    add=sum(1 for l in L if l.startswith('+') and not l.startswith('+++')); rem=sum(1 for l in L if l.startswith('-') and not l.startswith('---'))
    res.setdefault(sk,[]).append({'cat':cat,'file':f,'st':'M','add':add,'rem':rem,'dbytes':len(blk.encode()),'fbytes':0,'flines':0})
json.dump(res,open(sys.argv[1],'w'))
print('files',sum(len(v) for v in res.values()),'add',sum(x['add'] for v in res.values() for x in v),'rem',sum(x['rem'] for v in res.values() for x in v),'KB',sum(x['dbytes'] for v in res.values() for x in v)//1024)
