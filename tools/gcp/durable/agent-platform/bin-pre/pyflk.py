"""Per page: each python fence ast.parse; pyflakes on concatenation of the page's python fences in order."""
import sys,re,glob,os,io,ast
from pyflakes import api, reporter
root=sys.argv[1]
syn=0; und=0; pages=0
for p in sorted(glob.glob(root+'/**/*.md',recursive=True)):
    t=open(p,encoding='utf-8').read().split('\n'); i=0; blocks=[]
    while i<len(t):
        m=re.match(r'\s*```(python|py)\s*$',t[i])
        if m:
            j=i+1; body=[]
            while not re.match(r'\s*```\s*$',t[j]): body.append(t[j]); j+=1
            blocks.append((i+1,body)); i=j
        i+=1
    if not blocks: continue
    pages+=1
    rel=os.path.relpath(p,root)
    for ln,b in blocks:
        try: ast.parse('\n'.join(b))
        except SyntaxError as e: syn+=1; print(f'SYNTAX {rel}:{ln} {e.msg} (line {e.lineno})')
    src=[]; owner=[]
    for ln,b in blocks:
        try: ast.parse('\n'.join(b))
        except SyntaxError: continue
        for k,l in enumerate(b): src.append(l); owner.append(ln)
        src.append(''); owner.append(ln)
    out=io.StringIO(); r=reporter.Reporter(out,out)
    api.check('\n'.join(src)+'\n','f',r)
    for l in out.getvalue().strip().split('\n'):
        m=re.match(r'f:(\d+):\d*:? (.*)',l)
        if not m or 'undefined name' not in m.group(2): continue
        name=re.search(r"undefined name '([^']+)'",m.group(2)).group(1)
        und+=1; print(f'UNDEF {rel}:{owner[int(m.group(1))-1]} {name}')
print('pages',pages,'syntax',syn,'undef',und)
