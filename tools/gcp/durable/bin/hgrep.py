# usage: hgrep.py <html-glob-substring> <needle> [ctx]
import sys,re,html,glob
d='<SCRATCH>/gcp/sqlref-html/'
pat,needle=sys.argv[1],sys.argv[2]; ctx=int(sys.argv[3]) if len(sys.argv)>3 else 120
for f in sorted(glob.glob(d+'*'+pat+'*.html')):
    t=open(f,encoding='utf-8').read(); t=html.unescape(re.sub(r'<[^>]+>','',t))
    n=t.count(needle); print('==',f.split('__')[-1],'count',n)
    i=t.find(needle)
    if i>=0: print(repr(t[max(0,i-ctx):i+len(needle)+ctx]))
