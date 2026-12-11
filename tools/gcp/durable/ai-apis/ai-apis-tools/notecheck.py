import json,re,sys,glob
W=lambda s:re.sub(r'\s+',' ',s.replace('**','').replace('\\',''))
txt=' '.join(W(open(f,encoding='utf-8').read()) for d in sys.argv[2:] for f in glob.glob(d+'/*.md'))
for e in json.load(open(sys.argv[1])):
  for q in re.findall(r'"([^"]{20,})"',e['notes']):
    print(e['svc'], W(q) in txt, q[:90])
