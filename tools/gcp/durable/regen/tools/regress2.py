"""regress-A1.tsv の各行（main にあって A1 に無い定型行）を、main の行の全文から取ったバッククォートのトークン（4 字以上、汎用語を除く）が
A1 の同じファイルの Notes / Adapted / Caution / Corrected 行に 1 つでも現れるかで「書き換え」か「未検出」に分ける。
使い方: regress2.py <regen> <main skills> <tsv>"""
import sys,os,re,collections
gen,main,tsv=sys.argv[1:4]
GENERIC={'gcloud help','gcloud','PROJECT_ID','--project','gcloud meta generate-help-docs','core/project','describe','list','set-iam-policy','get-iam-policy','my-project','bash','zsh'}
res=collections.Counter(); nohit=[]
for ln in open(tsv):
    sk,rel,_=ln.rstrip('\n').split('\t',2); cat,f=rel.split('/',1)
    pm=os.path.join(main,sk,'references',cat,f); pa=os.path.join(gen,sk,'references',cat,f)
    ml=open(pm).read().splitlines()
    # tsv は 200 字で切ってあるので main の全文の行を前方一致で探す
    full=next((x for x in ml if x.startswith(_[:150])),_)
    toks=[t for t in re.findall(r'`([^`]{4,})`',full) if t not in GENERIC]
    al=[x for x in (open(pa).read().splitlines() if os.path.exists(pa) else []) if re.match(r'\s*(- |Adapted|Caution|Corrected)',x)]
    kind=re.match(r'\s*(?:- )?(\w+)',full).group(1)
    if toks and any(t in x for t in toks for x in al): res[(kind,'reworded')]+=1
    else: res[(kind,'NOHIT' if toks else 'NOTOKEN')]+=1; nohit.append((sk,rel,'NOHIT' if toks else 'NOTOKEN',full[:150]))
for k,v in sorted(res.items()): print(*k,v)
print('---')
for x in nohit: print(*x,sep='\t')
