"""SQL フェンス内で、関数の引数の間のカンマ抜け（次行が TABLE / STRUCT( / name => 等で始まるのに前行がカンマ・開き括弧で終わらない）を列挙する。"""
import re,sys,glob,os
nxt=re.compile(r'^\s*(TABLE\s|STRUCT\s*\(|MODEL\s|[a-z_]+\s*=>)',re.I)
for root in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(root,'**','*.md'),recursive=True)):
        L=open(f,encoding='utf-8').read().split('\n'); infence=False; lang=''
        for i,l in enumerate(L):
            m=re.match(r'^\s*(```+|~~~+)(\w*)',l)
            if m: infence=not infence; lang=m.group(2); continue
            if not infence or lang not in ('sql','googlesql','') or i==0: continue
            if nxt.match(l):
                p=L[i-1].rstrip()
                if p and not p.endswith((',','(')) and not re.match(r'^\s*(```|~~~)',L[i-1]) and not re.search(r'\b(FROM|JOIN|AS|SELECT|WHERE|ON|IN)\s*$',p,re.I) and not p.lstrip().startswith('--'):
                    print(f'{f}:{i+1}: {p.strip()[:60]} || {l.strip()[:60]}')
