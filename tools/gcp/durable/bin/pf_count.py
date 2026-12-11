import sys,json,glob,os,re
src=open(sys.argv[1]).read()
ns={'re':re,'REST_ERRATA':[]}
exec(src[src.index('_PF_FORM'):src.index('def src_url')],ns)
cnt={}; ex=[]
for f in glob.glob(sys.argv[2]+'/*.json'):
    d=json.load(open(f)); meths={}
    def walk(r):
        for v in r.get('resources',{}).values():
            for m in v.get('methods',{}).values(): meths[m['id']]={'m':m}
            walk(v)
    walk(d)
    n=ns['pathform_notes'](list(meths),meths)
    if n: cnt[os.path.basename(f)]=len(n); ex+=n
print(len(cnt), sum(cnt.values())); print(sorted(cnt.items(), key=lambda x:-x[1])[:30])
import random; random.seed(1)
for l in random.sample(ex,min(25,len(ex))): print(l[:330])
