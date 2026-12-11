"""Discovery のパス引数で、説明文中の Format 例（projects/{x}/... 形）と pattern の段の名前・数が食い違うものを列挙する。
使い方: python3 -I disc_pattern_scan2.py <discovery_dir> <api.ver>..."""
import sys,json,re,os
D=sys.argv[1]
def walk(res,pre=''):
  for rn,r in res.items():
    for mn,m in r.get('methods',{}).items(): yield pre+rn+'.'+mn,m
    yield from walk(r.get('resources',{}),pre+rn+'.')
def segs(p): return [s for s in p.strip('^$').replace('[^/]+','*').replace('.*','*').split('/')]  # [^/]+ を 1 段として扱う
n=0
for av in sys.argv[2:]:
  d=json.load(open(os.path.join(D,av+'.json')))
  for mid,m in walk(d.get('resources',{})):
    for pn,p in m.get('parameters',{}).items():
      pat=p.get('pattern'); desc=p.get('description','')
      if not pat or p.get('location')!='path': continue
      ps=segs(pat)
      for ex in re.findall(r'`?((?:projects|organizations|folders|locations)/[\w{}\-/*.]+)`?',desc):
        es=[s for s in ex.rstrip('.`').split('/') if s]
        if len(es)<2: continue
        # literal collection names at even positions of the pattern
        lits=[s for s in ps if not s.startswith('[') and s!='.*' and '*' not in s and '[' not in s]
        elits=[s for i,s in enumerate(es) if not s.startswith('{') and not s.isupper() and '*' not in s and i%2==0]
        if lits[:len(elits)]!=elits[:len(lits)] or (len(elits)>=len(lits) and len(es)<len(ps)):
          print(f'{av}\t{mid}\t{pn}\tpattern={pat}\tdesc={ex}'); n+=1
        break
print('total',n,file=sys.stderr)
