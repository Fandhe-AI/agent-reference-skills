"""esc() の旧版・修正版で、Discovery の apigee resourcefiles 正規表現を含む説明を表のセルにし、CommonMark のバックスラッシュエスケープだけを戻して原文と比べる。
使い方: esc_test.py <gen_machine.py のあるディレクトリ> <apigee.v1.json>"""
import sys,json,re,importlib.util
spec=importlib.util.spec_from_file_location('gm',sys.argv[1]+'/gen_machine.py')
src=open(sys.argv[1]+'/gen_machine.py').read()
# esc / cell だけを取り出して実行（モジュール全体の import は重いため）
ns={'re':re}
m=re.search(r'\ndef esc\(s[^)]*\):.*?\ndef cell\(s[^)]*\):\n.*?\n', src, re.S); exec(m.group(0), ns)
d=json.load(open(sys.argv[2]))
hits=[]
def walk(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,path+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,path+f'[{i}]')
    elif isinstance(o,str) and '{1,255}' in o and '\\!' in o: hits.append((path,o))
walk(d)
unesc=lambda t: re.sub(r'\\([!-/:-@\[-`{-~])', r'\1', t)
for p,o in hits[:4]:
    c=ns['cell'](o); seg=re.search(r'\[a-zA-Z0-9.*?\{1,255\}', o).group(0)
    r=unesc(c.replace('\\|','|'))
    print(p, 'roundtrip_ok' if seg in r else 'roundtrip_NG')
    i=c.find('a-zA-Z0-9'); print('  cell :', c[i-2:i+60])
print('hits', len(hits))
