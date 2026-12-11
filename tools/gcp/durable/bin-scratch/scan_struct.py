"""読み取りのみ: gcloud ページの help 本文（text フェンス）の JSON / YAML の例を取り出してパースする。
JSON: 行頭（または "...:  " の後）の `{` / `[` から括弧が閉じるまで → json.loads。
YAML: 字下げが一段深い塊で、最初の行が `key:` / `- ` のもの → yaml.safe_load（JSON として読めた塊は除く）。
失敗は分類する: ellipsis（`...` の省略）、wrap（行末の `\\` や語の途中の折り返し）、placeholder（引用符の無い大文字のプレースホルダー等）、syntax（それ以外）。
使い方: scan_struct.py <gcloud dir>（PyYAML のある python で実行）"""
import sys, os, re, glob, json
import yaml
root = sys.argv[1]
def sec_of(L, i):
    for k in range(i, -1, -1):
        if re.fullmatch(r'[A-Z][A-Z /-]+', L[k]):
            return L[k]
    return ''
def blocks_of(text):
    L = text.split('\n'); i = 0; out = []
    while i < len(L):
        l = L[i]
        # JSON の始まり: 行頭の `{`、`[` だけの行・`[{` / `["` で始まる行、または "...:  {" の行末（help の書式の崩れ）。SYNOPSIS の `[--flag]` は除く
        m = (re.match(r'^(\s*)(\{)', l) or re.match(r'^(\s*)(\[)\s*(?:$|[{"])', l) or re.match(r'^(.*?:\s{2,})([{\[])\s*$', l))
        if m and sec_of(L, i) not in ('NAME', 'SYNOPSIS'):
            start = i; buf = [l[len(m.group(1)):]]; depth = 0; ins = False; esc = False
            def feed(s):
                nonlocal depth, ins, esc
                for ch in s:
                    if esc: esc = False; continue
                    if ch == '\\' and ins: esc = True; continue
                    if ch == '"': ins = not ins
                    elif not ins and ch in '{[': depth += 1
                    elif not ins and ch in '}]': depth -= 1
            feed(buf[0])
            j = i
            while depth > 0 and j + 1 < len(L) and j - i < 200:
                j += 1; buf.append(L[j]); feed(L[j])
            if depth == 0 and j > i or (depth == 0 and buf[0].rstrip().endswith(('}', ']'))):
                out.append(('json', start + 1, '\n'.join(buf)))
                i = j + 1; continue
        i += 1
    # YAML の塊
    i = 0
    while i < len(L) - 2:
        if L[i].rstrip().endswith(':') and not L[i + 1].strip():
            base = len(L[i]) - len(L[i].lstrip())
            k = i + 2
            if k < len(L) and L[k].strip():
                ind = len(L[k]) - len(L[k].lstrip())
                first = L[k].strip()
                if ind >= base + 4 and re.match(r'^(?:[A-Za-z_][\w.-]*:(?:\s|$)|- )', first) and not first.startswith('$ '):
                    buf = []; j = k
                    while j < len(L) and (not L[j].strip() or len(L[j]) - len(L[j].lstrip()) >= ind):
                        if not L[j].strip() and (j + 1 >= len(L) or not L[j + 1].strip() or len(L[j + 1]) - len(L[j + 1].lstrip()) < ind):
                            break
                        buf.append(L[j][ind:]); j += 1
                    out.append(('yaml', k + 1, '\n'.join(buf)))
                    i = j; continue
        i += 1
    return out
def classify(t, e):
    if '...' in t or '…' in t: return 'ellipsis'
    if re.search(r'\\\s*$', t, re.M) or re.search(r'[A-Za-z0-9]\n\s*[a-z0-9]', t) and 'wrap' == '': return 'wrap'
    if re.search(r'(?<!["\w{])[A-Z][A-Z0-9_]{2,}(?!["\w}])', t) and isinstance(e, json.JSONDecodeError) and 'Expecting value' in str(e): return 'placeholder'
    return 'syntax'
stats = {}
for f in sorted(glob.glob(os.path.join(root, '**', '*.md'), recursive=True)):
    s = open(f).read(); rel = os.path.relpath(f, root)
    for m in re.finditer(r'^```text\n(.*?)\n```$', s, re.S | re.M):
        ln0 = s[:m.start(1)].count('\n')
        for kind, ln, t in blocks_of(m.group(1)):
            try:
                json.loads(t) if kind == 'json' else yaml.safe_load(t)
                stats[(kind, 'ok')] = stats.get((kind, 'ok'), 0) + 1
            except Exception as e:
                if kind == 'yaml':
                    try:
                        json.loads(t); stats[(kind, 'ok')] = stats.get((kind, 'ok'), 0) + 1; continue
                    except Exception:
                        pass
                c = classify(t, e)
                stats[(kind, c)] = stats.get((kind, c), 0) + 1
                print(f'{rel}:{ln0 + ln} {kind} {c}: {str(e).splitlines()[0][:110]} :: {" ".join(t.split())[:110]}')
print('stats', dict(sorted(stats.items())))
