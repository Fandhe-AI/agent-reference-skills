"""Discovery の説明に残る、プレースホルダーを落とした跡の候補を数える（読み取り専用）。使い方: scan_droptrace.py <discovery dir> <apis.txt>"""
import json,sys,re,collections
D=sys.argv[1]; apis=open(sys.argv[2]).read().split()
pats={'empty``':re.compile(r'(?<!`)``(?!`)'),'/`':re.compile(r'/`(?=[\s.,;)]|$)'),'//nonscheme':re.compile(r'(?<![:/])//(?!/)'),
      '-@':re.compile(r'[-_/]@|\s@[a-z]'),'\\" \\"':re.compile(r'"\s*"'),'empty<>':re.compile(r'<\s*>'),'{}empty':re.compile(r'\{\s*\}'),'[]empty':re.compile(r'\[\s*\]')}
def walk(d,path):
    if isinstance(d,dict):
        for k,v in d.items():
            if k=='description' and isinstance(v,str): yield path,v
            else: yield from walk(v,path+[k])
    elif isinstance(d,list):
        for i,v in enumerate(d): yield from walk(v,path+[str(i)])
cnt=collections.Counter()
for a in apis:
    d=json.load(open(f'{D}/{a}.json'))
    for path,v in walk(d,[]):
        for k,p in pats.items():
            for m in p.finditer(v):
                cnt[k]+=1
                print(f'{a}\t{k}\t{".".join(path[-4:])}\t' + v[max(0,m.start()-70):m.end()+40].replace('\n',' '))
print('totals', dict(cnt), file=sys.stderr)
