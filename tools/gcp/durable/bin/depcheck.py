import re,glob,os,sys
H=sys.argv[1]; root=sys.argv[2]
def blocks(t):
  inb=False; buf=[]
  for l in t.split('\n'):
    if l.startswith('```'):
      if inb: yield '\n'.join(buf); buf=[]; inb=False
      else: inb=True
    elif inb: buf.append(l)
for f in sorted(glob.glob(root+'/**/*.md',recursive=True)):
  t=open(f).read()
  for b in blocks(t):
    for cmd in re.split(r'\n(?=gcloud )',b.replace('\\\n',' ')):
      cmd=cmd.strip()
      if not cmd.startswith('gcloud '): continue
      path=[]
      for x in cmd.split()[1:]:
        if x.startswith('-'): break
        if os.path.exists(os.path.join(H,*path,x)): path.append(x)
        else: break
      hp=os.path.join(H,*path)
      if not os.path.isfile(hp): continue
      h=open(hp).read()
      d=h.split('\nDESCRIPTION\n',1)[1][:300] if '\nDESCRIPTION\n' in h else ''
      rel=os.path.relpath(f,root)
      if '(DEPRECATED)' in d: print('CMD',rel,' '.join(path))
      for fl in sorted(set(re.findall(r'(--[a-z0-9-]+)',cmd))):
        if re.search(r'\n +'+re.escape(fl)+r'(?=[=\s\[])[^\n]*\n +\(DEPRECATED\)',h): print('FLAG',rel,' '.join(path),fl)
