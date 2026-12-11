"""enum を持つフィールドの説明文に、enum に無い大文字の値（`FOO_BAR` / "FOO"）が出る箇所を列挙する。"""
import sys,json,os,re
D=sys.argv[1]
def props(d):
  for sn,s in d.get('schemas',{}).items():
    for pn,p in s.get('properties',{}).items():
      yield sn+'.'+pn,p
      if 'items' in p: yield sn+'.'+pn+'[]',p['items']
for av in sys.argv[2:]:
  d=json.load(open(os.path.join(D,av+'.json')))
  for k,p in props(d):
    en=set(p.get('enum',[]))
    if not en: continue
    txt=p.get('description','')+' '+' '.join(p.get('enumDescriptions',[]))
    toks=set(re.findall(r'[`"]([A-Z][A-Z0-9_]{2,})[`"]',txt))
    bad=sorted(t for t in toks-en if '_' in t or len(t)>3)
    if bad: print(av,k,bad,sorted(en)[:8],sep='\t')
