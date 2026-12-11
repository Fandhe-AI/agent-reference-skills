"""usage: python3 -I fence.py <twin-dir> <all.tsv> -> nav1 ごとの fenced code の無いページ数と言語の集計（インデントされた fence も数える）"""
import sys,os,re,csv,collections
D,T=sys.argv[1:3]
rows=[r for r in csv.DictReader(open(T),delimiter='\t') if r['class']=='core']
nofence=collections.Counter(); tot=collections.Counter(); langs=collections.Counter(); nf=[]
for r in rows:
    s=open(os.path.join(D,r['path'].replace('/','__')+'.md'),encoding='utf-8').read()
    opens=[]; inside=False
    for m in re.finditer(r'^[ \t]*(```|~~~)([^\n`]*)$',s,re.M):
        if not inside: opens.append(m.group(2).strip()); inside=True
        else: inside=False
    k=r['nav1']; tot[k]+=1
    if not opens: nofence[k]+=1; nf.append(r['path'])
    for l in opens: langs[l.split()[0] if l else '(none)']+=1
print('no fence', sum(nofence.values()), 'of', sum(tot.values()))
for k in tot: print(f'  {k}: {nofence[k]}/{tot[k]}')
print('fences by lang', langs.most_common(15), 'total', sum(langs.values()))
open('nofence.txt','w').write('\n'.join(nf)+'\n')
