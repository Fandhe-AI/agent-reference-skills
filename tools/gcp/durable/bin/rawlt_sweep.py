"""公式 HTML のインライン <code> 内に、エスケープされていない <TYPE...> が含まれる箇所を列挙する。
ブラウザ・twin ではタグ扱いで消えるため、twin 由来の生成物では型が欠ける。"""
import re,sys,glob,os,html,collections
HD=sys.argv[1]
KNOWN=r'(?:/?(?:var|a|span|b|em|strong|sup|sub|br|wbr|i|code|devsite-[a-z-]+)\b[^>]*)'
res=collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(HD,'*.html'))):
    t=open(f,encoding='utf-8',errors='replace').read()
    t=re.sub(r'<pre\b.*?</pre>','',t,flags=re.S)
    for m in re.finditer(r'<code\b[^>]*>(.*?)</code>',t,re.S):
        inner=m.group(1)
        if re.search(r'<(?!'+KNOWN+r'>)[A-Za-z]',inner):
            raw=html.unescape(re.sub(r'<'+KNOWN+r'>','',inner))
            shown=html.unescape(re.sub(r'<[^>]*>','',inner))
            res[os.path.basename(f)].append((raw,shown))
n=0
for k,v in res.items():
    for raw,shown in v:
        n+=1; print(f'{k}\t{raw!r}\t{shown!r}')
print('TOTAL',n,'files',len(res),file=sys.stderr)
