# Options / Props 節を表のみにする: 箇条書き → 表、段落 → Notes 先頭（見出し名を前置き）、ラベル行 → 小見出し
# 使い方: python3 -I opts_to_notes.py [--apply] FILE...
import re,sys
apply='--apply' in sys.argv
files=[a for a in sys.argv[1:] if not a.startswith('--')]
def cell(s): return s.replace('|','\\|').strip()
def items_of(b):
    its=[]
    for l in b:
        if l.startswith('- '): its.append(l[2:].strip())
        elif re.match(r'\s+- ',l): its[-1]+='; '+l.strip()[2:].strip()
        else: its[-1]+=' '+l.strip()
    return its
def to_table(its,title):
    kv=[re.match(r'^((?:`[^`]+`|\*\*[^*]+\*\*|[^:`]){1,70}?): (.+)$',x) for x in its]
    if all(kv) and len(its)>=1:
        rows=['| Item | Details |','|---|---|']+[f'| {cell(m.group(1).strip("*"))} | {cell(m.group(2))} |' for m in kv]
    else:
        rows=[f'| {cell(title or "Item")} |','|---|']+[f'| {cell(x)} |' for x in its]
    return '\n'.join(rows)
tot=0
for f in files:
    t=open(f).read()
    m=re.search(r'\n## Options / Props\n(.*?)(?=\n## )',t,re.S)
    if not m: continue
    body=m.group(1)
    if '```' in body: print('SKIP fence',f); continue
    blocks=[];cur=[]
    for l in body.split('\n'):
        if l.strip()=='':
            if cur: blocks.append(cur); cur=[]
        else: cur.append(l)
    if cur: blocks.append(cur)
    out=[];notes=[];h3=None;label=None;changed=False
    for i,b in enumerate(blocks):
        nxt=blocks[i+1] if i+1<len(blocks) else None
        if len(b)==1 and b[0].startswith('#'):
            out.append(b[0]); h3=b[0].lstrip('#').strip(); label=None; continue
        if all(x.startswith('|') for x in b):
            out.append('\n'.join(b)); label=None; continue
        changed=True
        isb=b[0].startswith('- ')
        if isb:
            title=label or h3
            out.append(to_table(items_of(b),'Details' if label else h3)); label=None; continue
        # 段落
        txt=' '.join(x.strip() for x in b)
        if len(b)==1 and txt.endswith(':') and nxt and (nxt[0].startswith('|') or nxt[0].startswith('- ')) and len(txt)<=80:
            cap=txt[:-1].strip()
            out.append(('#### ' if h3 else '### ')+cap); label=cap; continue
        pre=' / '.join(x for x in (h3,) if x)
        notes.append('- '+(pre+': ' if pre else '')+txt)
    if not changed: continue
    tot+=1
    if not apply: print(f,len(notes)); continue
    # 表を持たない見出しを落とす（直後に表が無い見出し）
    res=[]
    for j,x in enumerate(out):
        if x.startswith('#'):
            lvl=len(x)-len(x.lstrip('#'))
            k=j+1; has=False
            while k<len(out):
                y=out[k]
                if y.startswith('#'):
                    if len(y)-len(y.lstrip('#'))<=lvl: break
                elif y.startswith('|'): has=True; break
                k+=1
            # 直後の要素が表、または配下の小見出しが表を持つ
            if not has:
                k=j+1
                while k<len(out) and out[k].startswith('#') and len(out[k])-len(out[k].lstrip('#'))>lvl:
                    if k+1<len(out) and out[k+1].startswith('|'): has=True; break
                    k+=1
            if not has: continue
        res.append(x)
    newsec=('\n## Options / Props\n\n'+'\n\n'.join(res)+'\n') if any(x.startswith('|') for x in res) else ''
    t2=t[:m.start()]+newsec+t[m.end():]
    if notes:
        n=re.search(r'\n## Notes\n\n',t2)
        ins='\n'.join(notes)+'\n'
        if n: t2=t2[:n.end()]+ins+t2[n.end():]
        else:
            r=t2.index('\n## Related'); t2=t2[:r]+'\n## Notes\n\n'+ins+t2[r:]
    open(f,'w').write(t2)
print('pages',tot)
