"""抽出済みの gcloud の例（extract_cmds.py の jsonl）から、引用符の外にあるシェルのメタ文字（; & | < > ` $( ）を探す。パース検査（shlex）では見えない型。
使い方: python3 -I scan_shellmeta.py <jsonl>... """
import sys, json, shlex
for f in sys.argv[1:]:
    n = hit = 0
    for l in open(f):
        j = json.loads(l)
        if j['kind'] not in ('text', 'bash'): continue
        n += 1
        c = j['cmd']
        lx = shlex.shlex(c, posix=True, punctuation_chars=';&|<>')
        lx.whitespace_split = True
        try:
            toks = list(lx)
        except ValueError:
            continue
        bad = [t for t in toks if t and set(t) <= set(';&|<>')]
        # クォート外の ` / $( は posix shlex では残るので、元文字列で引用符状態を追って調べる
        q = None; i = 0; bt = []
        while i < len(c):
            ch = c[i]
            if q:
                if ch == q: q = None
                elif ch == '\\' and q == '"': i += 1
            else:
                if ch in '\'"': q = ch
                elif ch == '\\': i += 1
                elif ch == '`' or c.startswith('$(', i): bt.append(ch)
            i += 1
        if bad or bt:
            hit += 1; print(j['page'], '|', bad + bt, '|', c[:220])
    print(f'{f}: commands {n}, with unquoted metachar {hit}', file=sys.stderr)
