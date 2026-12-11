"""python フェンスの import 文を版固定の wheel 展開（sdksrc）で照合する。
使い方: python3 -I pyimport_check.py <sdksrc> <root>...  google.genai / google.adk / agentplatform / vertexai / google.cloud.aiplatform* のみ対象"""
import sys,re,glob,os,ast
src=sys.argv[1]; roots=sys.argv[2:]
pkgroots=[d for d in glob.glob(src+'/*/') if os.path.isdir(d)]
def modpath(m):
    parts=m.split('.')
    for r in pkgroots:
        p=os.path.join(r,*parts)
        if os.path.isdir(p) or os.path.isfile(p+'.py'): return p
    return None
def names_in(p):
    f=p+'/__init__.py' if os.path.isdir(p) else p+'.py'
    try: t=open(f).read()
    except Exception: return None
    return t
TARGET=re.compile(r'^(google\.genai|google\.adk|agentplatform|vertexai|google\.cloud\.aiplatform)')
bad=0; seen=0
for root in roots:
  for f in sorted(glob.glob(root+'/**/*.md',recursive=True)):
    L=open(f).read().split('\n'); inb=False; lang=''
    for i,l in enumerate(L):
        if l.startswith('```'):
            inb=not inb; lang=l[3:].strip(); continue
        if not inb or lang!='python': continue
        m=re.match(r'^\s*from\s+([\w.]+)\s+import\s+(.+)$',l) or re.match(r'^\s*import\s+([\w.]+)(\s+as\s+\w+)?\s*$',l)
        if not m: continue
        mod=m.group(1)
        if not TARGET.match(mod): continue
        seen+=1
        p=modpath(mod)
        if not p: bad+=1; print('NOMOD',os.path.relpath(f),i+1,l.strip()); continue
        if l.lstrip().startswith('from'):
            for nm in re.split(r'\s*,\s*',m.group(2).strip('() ')):
                nm=nm.split(' as ')[0].strip()
                if not nm or nm=='*': continue
                if modpath(mod+'.'+nm): continue
                t=names_in(p)
                if t is None or not re.search(r'\b'+re.escape(nm)+r'\b',t): bad+=1; print('NONAME',os.path.relpath(f),i+1,l.strip())
print('import lines checked',seen,'problems',bad)
