"""読み取りのみ: gcloud ページの help 本文（text フェンス）と bash フェンスの gcloud 例のうち、SYNOPSIS の主リソースの引数グループ
（`(ENV : --location=LOCATION)`・`(ENVS [ENVS ...] : ...)`・`(--environment=ENV : --location=LOCATION)`）にある --location / --region を
渡さず、短い ID を渡す例を列挙する。help の「To set the <attr> attribute」に "The default is" がある属性は除く。
使い方: scan_attr.py <gcloud dir>"""
import sys, os, re, glob
root = sys.argv[1]
GRP = re.compile(r'\(((?:--[a-z][a-z0-9-]*=)?[A-Z][A-Z0-9_]*)(?: \[[A-Z][A-Z0-9_]* \.\.\.\])? :((?: --[a-z][a-z0-9-]*=[A-Z][A-Z0-9_]*)+)\)')
BLK = re.compile(r'^### (gcloud [^\n]+)\n\n(?:[^`\n][^\n]*\n\n)*```text\n(.*?)\n```\n', re.S | re.M)
def cmds_in(text):
    out = []
    L = text.split('\n'); sec = ''; i = 0
    while i < len(L):
        l = L[i]
        if re.fullmatch(r'[A-Z][A-Z /-]+', l): sec = l; i += 1; continue
        m = re.search(r'(?:^\s*|\s)(\$ )?(gcloud\s\S.*)$', l)
        if m and sec not in ('NAME', 'SYNOPSIS', 'NOTES') and not m.group(2).startswith('gcloud help'):
            kind = ('dollar' if l.strip().startswith('$ ') else 'midline') if m.group(1) else 'nodollar'
            st = i + 1; c = m.group(2)
            while c.endswith('\\') and i + 1 < len(L):
                i += 1; c = c[:-1].rstrip() + ' ' + L[i].strip()
            out.append((st, sec, kind, c))
        i += 1
    return out
syn_of = {}
rows = []
for f in sorted(glob.glob(os.path.join(root, '**', '*.md'), recursive=True)):
    s = open(f).read(); rel = os.path.relpath(f, root)
    blocks = [(m.group(1), m.group(2), m.start(2)) for m in BLK.finditer(s)]
    for full, body, off in blocks:
        sm = re.search(r'^SYNOPSIS\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
        syn_of[full] = (' '.join(sm.group(1).split()) if sm else '', body)
    lineno0 = lambda off: s[:off].count('\n') + 1
    items = []
    for full, body, off in blocks:
        for st, sec, kind, c in cmds_in(body):
            items.append((lineno0(off) + st - 1, sec, kind, c))
    # bash フェンス
    for m in re.finditer(r'^```bash\n(.*?)\n```$', s, re.S | re.M):
        for st, sec, kind, c in cmds_in(m.group(1)):
            items.append((lineno0(m.start(1)) + st - 1, 'bash', 'runnable', c))
    for ln, sec, kind, c in items:
        c0 = c.split(' -- ')[0]
        full = max((k for k in syn_of if c0 == k or c0.startswith(k + ' ')), key=len, default=None)
        if not full: continue
        syn, body = syn_of[full]
        g = GRP.search(syn)
        if not g: continue
        rest = c0[len(full):].split()
        if g.group(1).startswith('--'):
            fl = g.group(1).split('=')[0]
            mv = re.search(r'(?<!\S)' + re.escape(fl) + r'[= ](\S+)', c0)
            if not mv or mv.group(1).strip('\'"').startswith('projects/'): continue
        else:
            if not rest or rest[0].startswith('-') or rest[0].strip('\'"').startswith('projects/'): continue
        for a, ph in re.findall(r'(--[a-z][a-z0-9-]*)=([A-Z][A-Z0-9_]*)', g.group(2)):
            if re.search(r'(?<!\S)' + re.escape(a) + r'(?:=|\s|$)', c0): continue
            name = a[2:]
            dm = (re.search(r'To set the ' + re.escape(name) + r' attribute:\n((?:[^\n]*\n){1,8})', body)
                  or re.search(r'To set the ' + re.escape(name.replace('-', '_')) + r' attribute:\n((?:[^\n]*\n){1,8})', body))
            if dm and 'The default is' in dm.group(1): continue
            rows.append((rel, ln, sec, kind, a, c))
for r in rows: print(f'{r[0]}:{r[1]} [{r[2]}|{r[3]}] missing {r[4]} :: {r[5][:150]}')
print('total', len(rows))
