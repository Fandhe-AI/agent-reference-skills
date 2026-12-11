import sys,os,re
root=sys.argv[1]
KW=re.compile(r'^(SELECT|UPDATE|INSERT|DELETE|MERGE|CREATE|DROP|ALTER|WITH|TRUNCATE|DECLARE|EXPORT|LOAD|GRANT|REVOKE|ASSERT)\b')
def strip(l):
    l=re.sub(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"|`[^`]*`",'',l)
    return l.split('--')[0]
hits=0
for dp,_,fs in os.walk(root):
  for f in sorted(fs):
    if not f.endswith('.md'): continue
    p=os.path.join(dp,f); L=open(p,encoding='utf-8').read().split('\n')
    infence=False; lang=''
    for i,l in enumerate(L):
      m=re.match(r'^(\s*)```(\w*)',l)
      if m:
        if not infence: infence=True; lang=m.group(2); depth=0; started=False; prev=''; incomment=False; continue
        else: infence=False; continue
      if not infence or lang not in ('sql','googlesql'): continue
      s=l
      if incomment:
        if '*/' in s: incomment=False
        continue
      if s.strip().startswith('/*'):
        if '*/' not in s: incomment=True
        continue
      if not s.strip() or s.strip().startswith('--') or s.strip().startswith('#'): continue
      if KW.match(s) and depth==0 and started and prev and not strip(prev).rstrip().endswith((';',',','(')) and not re.search(r'\b(UNION|INTERSECT|EXCEPT)\b',prev,re.I) and not prev.strip().startswith('#') and not re.search(r'\b(UNION ALL|UNION DISTINCT|INTERSECT DISTINCT|EXCEPT DISTINCT|AS|THEN|ELSE|BEGIN|DO|LOOP)\s*$',prev.strip(),re.I) and not (KW.match(s).group(1) in('SELECT','WITH') and re.match(r'^(INSERT|CREATE|WITH|MERGE)\b',prevstart or '')) :
        hits+=1; print(f"{os.path.relpath(p,root)}:{i+1}: {prev.strip()[:60]!r} -> {s.strip()[:60]!r}")
      if KW.match(s) and depth==0: prevstart=s; started=True
      t=strip(s); depth+=t.count('(')-t.count(')')
      if depth<0: depth=0
      if t.rstrip().endswith(';'): prevstart=None
      prev=s
print('hits',hits)
