"""読み取りのみ: help の列挙値と例の値の照合。
(a) フラグの説明の辞書キーの表（`roles  repeated string  ...  Valid values are `a`, `b`.`）→ 例の `--flag='...,key=v1;v2,...'` の値
(b) "FLAG must be one of: a, b, c." → 例の `--flag=v`
help 本文（text フェンス、GA の help。alpha / beta のブロックは prevhelp の `--help` から列挙値を取る）の `$ ` の例と、bash フェンスの例が対象。
使い方: scan_enum.py <gcloud dir> <prevhelp dir>"""
import sys, os, re, glob, shlex
root, ph = sys.argv[1:3]
BLK = re.compile(r'^### (gcloud [^\n]+)\n\n(?:[^`\n][^\n]*\n\n)*```text\n(.*?)\n```\n', re.S | re.M)
def enums(text):
    """{flag: {'choice': set, 'keys': {key: set}}}"""
    out = {}
    lines = text.split('\n'); cur = None
    for i, l in enumerate(lines):
        h = re.match(r'^ {5,6}(--[a-z0-9-]+)(?:[= ]|$)', l)
        if h: cur = h.group(1); out.setdefault(cur, {'choice': set(), 'keys': {}})
        if not cur: continue
        k = re.match(r'^\s{6,}([a-zA-Z][A-Za-z0-9_-]*)\s{2,}(?:repeated\s+)?(?:string|int|bool|float|list)\b', l)
        if k:
            # 表の行の説明（次の行に続くことがある）から Valid values を拾う
            t = l + ' ' + (lines[i + 1] if i + 1 < len(lines) else '') + ' ' + (lines[i + 2] if i + 2 < len(lines) else '')
            vm = re.search(r'Valid values are\s+((?:`[^`]+`(?:,\s*|\s*(?:and|or)\s*)?)+)', t)
            if vm:
                out[cur]['keys'][k.group(1)] = set(re.findall(r'`([^`]+)`', vm.group(1)))
    t = ' '.join(text.split())
    for m in re.finditer(r'(?<![\w-])([A-Z][A-Z0-9_]*) must be one of: ([^.]+?)\.(?:\s|$)', t):
        vals = {v.strip() for v in m.group(2).split(',')}
        fl = '--' + m.group(1).lower().replace('_', '-')
        if all(re.fullmatch(r'[A-Za-z0-9_.-]+', v) for v in vals):
            out.setdefault(fl, {'choice': set(), 'keys': {}})['choice'] |= vals
    return out
def cmds_of(text, dollar_only=True):
    L = text.split('\n'); i = 0; res = []
    while i < len(L):
        s = L[i].strip()
        if s.startswith('$ gcloud ') or (not dollar_only and s.startswith('gcloud ')):
            st = i + 1; c = s[2:] if s.startswith('$ ') else s
            while c.endswith('\\') and i + 1 < len(L):
                i += 1; c = c[:-1].rstrip() + ' ' + L[i].strip()
            res.append((st, c))
        i += 1
    return res
rows = []
for f in sorted(glob.glob(os.path.join(root, '**', '*.md'), recursive=True)):
    s = open(f).read(); rel = os.path.relpath(f, root)
    en = {}
    for m in BLK.finditer(s):
        full, body = m.group(1), m.group(2)
        w = full.split()
        if w[1] in ('alpha', 'beta'):
            p = os.path.join(ph, f'{w[1]}_{"_".join(w[2:])}.txt')
            src = re.sub(r'\x1b\[[0-9;]*m', '', open(p).read()) if os.path.exists(p) else body
        else:
            src = body
        en[full] = enums(src)
        ln0 = s[:m.start(2)].count('\n')
        for st, c in cmds_of(body):
            rows.append((rel, ln0 + st, 'help', full, c))
    for m in re.finditer(r'^```bash\n(.*?)\n```$', s, re.S | re.M):
        ln0 = s[:m.start(1)].count('\n')
        for st, c in cmds_of(m.group(1), dollar_only=False):
            full = max((k for k in en if c == k or c.startswith(k + ' ')), key=len, default=None)
            if full: rows.append((rel, ln0 + st, 'bash', full, c))
    for rel_, ln, kind, full, c in [r for r in rows if r[0] == rel]:
        try:
            toks = shlex.split(c)
        except ValueError:
            try:  # help の折り返しで閉じ引用符が無い例（dataproc clusters gke create の 2 つ目の --pools）
                toks = shlex.split(c + "'")
            except ValueError:
                continue
        e = en.get(full, {})
        for t in toks:
            mm = re.match(r'^(--[a-z0-9-]+)=(.*)$', t, re.S)
            if not mm or mm.group(1) not in e: continue
            fl, val = mm.group(1), mm.group(2)
            info = e[fl]
            if info['keys']:
                for kv in re.split(r',(?=[A-Za-z][A-Za-z0-9_-]*=)', val):
                    k, _, v = kv.partition('=')
                    if k in info['keys']:
                        for x in v.split(';'):
                            if x and x not in info['keys'][k] and x.lower() not in {y.lower() for y in info['keys'][k]}:
                                print(f'{rel}:{ln} [{kind}] {fl} {k}={x!r} not in {sorted(info["keys"][k])} :: {c[:120]}')
            elif info['choice'] and not re.fullmatch(r'[A-Z][A-Z0-9_]*', val):
                for x in val.split(','):
                    if x and x not in info['choice'] and x.lower().replace('_', '-') not in {y.lower().replace('_', '-') for y in info['choice']}:
                        print(f'{rel}:{ln} [{kind}] {fl}={x!r} not in {sorted(info["choice"])[:12]} :: {c[:120]}')
print('commands checked', len(rows))
