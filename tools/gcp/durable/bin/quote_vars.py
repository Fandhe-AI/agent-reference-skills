"""bash フェンス内の未クォートの $VAR / ${VAR} / $(...) を含む語を二重引用符で囲む。
使い方: python3 -I quote_vars.py [--apply] <root>
変更したフェンスの直前に Adapted 行（既存なら追記）、ページの ## Notes に 1 行を足す。"""
import os, re, sys
apply = sys.argv[1] == '--apply'; root = sys.argv[-1]
LANGS = ('bash', 'sh', 'shell', 'console', 'zsh')
ADA = 'Adapted (not in the official docs): '
MSG = 'shell variable expansions are double-quoted to prevent word splitting and globbing.'
NOTE = '- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).'

def split_words(line):
    """(start,end,word,quoted_any) の列。クォート内の空白は区切らない。"""
    out = []; i = 0; n = len(line)
    while i < n:
        if line[i] in ' \t':
            i += 1; continue
        s = i; q = None; depth = 0
        while i < n:
            c = line[i]
            if q:
                if c == '\\' and q == '"': i += 2; continue
                if c == q: q = None
            elif c in '\'"': q = c
            elif c == '$' and i + 1 < n and line[i+1] == '(':
                depth += 1; i += 2; continue
            elif c == ')' and depth: depth -= 1
            elif c in ' \t' and not depth: break
            elif c == '\\' and i + 1 < n: i += 2; continue
            i += 1
        out.append((s, i, line[s:i]))
    return out

def fix_word(w):
    if '$' not in w or w.startswith('#'): return None
    if '"' in w or "'" in w: return None  # 一部クォート済み・複雑なものは触らない
    if w in ('\\',): return None
    if re.search(r'[|;&<>`]', w): return None
    m = re.match(r'^([A-Za-z_][A-Za-z0-9_]*=|--?[A-Za-z0-9-]+=)(.*)$', w)
    pre, body = (m.group(1), m.group(2)) if m else ('', w)
    if '$' not in body: return None
    if '$(' in body and (body.count('(') != body.count(')') or re.search(r'\$\([^)]*\$', body)): return None
    trail = ''
    if body.endswith('\\'): body, trail = body[:-1], ' \\'
    body = re.sub(r'\$([A-Za-z_][A-Za-z0-9_]*)', r'${\1}', body)
    return pre + '"' + body + '"' + trail

changed_pages = 0; changed_fences = 0; skipped = []
for d, _, fs in os.walk(root):
    for f in sorted(fs):
        if not f.endswith('.md') or f == 'README.md': continue
        p = os.path.join(d, f); L = open(p, encoding='utf-8').read().split('\n')
        i = 0; page_changed = False; out = []
        while i < len(L):
            line = L[i]
            m = re.match(r'^```(\w+)', line)
            if m and m.group(1) in LANGS:
                j = i + 1
                while j < len(L) and not L[j].startswith('```'): j += 1
                body = L[i+1:j]; nb = []; fc = False; heredoc = None
                for b in body:
                    if heredoc:
                        nb.append(b)
                        if b.strip() == heredoc: heredoc = None
                        continue
                    hm = re.search(r"<<-?\s*'?\"?(\w+)", b)
                    if b.lstrip().startswith('#'):
                        nb.append(b); continue
                    words = split_words(b); new = b
                    for s, e, w in reversed(words):
                        fw = fix_word(w)
                        if fw and fw != w:
                            new = new[:s] + fw + new[e:]
                        elif '$' in w and fw is None and ('"' not in w and "'" not in w) and not w.startswith('#'):
                            skipped.append(f'{os.path.relpath(p, root)}:{w}')
                    if new != b: fc = True
                    nb.append(new)
                    if hm: heredoc = hm.group(1)
                if fc:
                    changed_fences += 1; page_changed = True
                    print('FENCE', os.path.relpath(p, root), i + 1)
                    for a, b2 in zip(body, nb):
                        if a != b2: print('  -', a.strip()); print('  +', b2.strip())
                    # Adapted 行
                    k = len(out) - 1
                    while k >= 0 and not out[k].strip(): k -= 1
                    if k >= 0 and out[k].startswith(ADA):
                        if MSG not in out[k]: out[k] = out[k].rstrip() + ' Also, ' + MSG
                    else:
                        out += [ADA + MSG[0].upper() + MSG[1:], '']
                out.append(line); out += nb
                if j < len(L): out.append(L[j])
                i = j + 1; continue
            out.append(line); i += 1
        if page_changed:
            changed_pages += 1
            t = '\n'.join(out)
            if NOTE not in t:
                t = re.sub(r'(\n## Notes\n\n)', r'\1' + NOTE.replace('\\', '\\\\') + '\n', t, count=1) if '\n## Notes\n\n' in t else t.replace('\n## Notes\n', '\n## Notes\n' + NOTE + '\n', 1)
                if NOTE not in t: print('NO NOTES', p)
            if apply: open(p, 'w', encoding='utf-8').write(t)
print(f'pages {changed_pages} fences {changed_fences}')
for s in skipped: print('SKIP', s)
