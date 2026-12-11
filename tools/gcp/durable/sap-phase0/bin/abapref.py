"""usage: python3 -I abapref.py <ref-raw dir> <out.tsv>  ABAP SDK のクラス別リファレンス twin（reference/googcl_*）を解析する。
## Methods 配下の ### を数え、Visibility（PUBLIC / PROTECTED / PRIVATE）と CONSTRUCTOR を分ける。Description を抽出する。"""
import sys,os,re,glob,collections
d,out=sys.argv[1:3]
rows=[]
for f in sorted(glob.glob(d+'/sap__docs__abap-sdk__*__latest__reference__googcl_*.md')):
    s=open(f,encoding='utf-8').read(); b=os.path.basename(f)[:-3]
    ed='btp' if '__btp__' in b else 'onprem'; cls=b.split('__reference__')[1]
    m=re.search(r'^## Methods\n(.*?)(?=^## |\Z)',s,re.M|re.S); ms=m.group(1) if m else ''
    meths=re.findall(r'^### (\S+)\n(.*?)(?=^### |\Z)',ms,re.M|re.S)
    vis=collections.Counter()
    for name,body in meths:
        v=re.search(r'Visibility:\s*(\w+)',body); v=v.group(1) if v else '?'
        vis['CONSTRUCTOR' if name=='CONSTRUCTOR' else v]+=1
    desc=re.search(r'Description:\s*`([^`]*)`',s); desc=desc.group(1) if desc else ''
    inh=re.search(r'Inheriting from:\s*`([^`]*)`',s); inh=inh.group(1) if inh else ''
    types=len(re.findall(r'^\| `TY_',s,re.M))
    rows.append((ed,cls,desc,inh,len(meths),vis['PUBLIC'],vis['PROTECTED'],vis['PRIVATE'],vis['CONSTRUCTOR'],vis['?'],types,s.count('\n'),len(s.encode())))
with open(out,'w') as o:
    o.write('edition\tclass\tdescription\tinherits\tmethods\tpublic\tprotected\tprivate\tconstructor\tunknown\ttypes\tlines\tbytes\n')
    for r in rows: o.write('\t'.join(map(str,r))+'\n')
for ed in ('btp','onprem'):
    R=[r for r in rows if r[0]==ed]
    if not R: continue
    print(ed,'classes',len(R),'methods',sum(r[4] for r in R),'public',sum(r[5] for r in R),'protected',sum(r[6] for r in R),'private',sum(r[7] for r in R),'ctor',sum(r[8] for r in R),'unknown',sum(r[9] for r in R),'types',sum(r[10] for r in R),'lines',sum(r[11] for r in R),'bytes',sum(r[12] for r in R))
b={r[1] for r in rows if r[0]=='btp'}; o={r[1] for r in rows if r[0]=='onprem'}
print('btp∩onprem',len(b&o),'union',len(b|o),'btp only',sorted(b-o)[:20])
