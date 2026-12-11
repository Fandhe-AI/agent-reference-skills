import sys
gp=sys.argv[1]; t=open(gp,encoding='utf-8').read()
FN='''def restore_code_links(lines, full, path, st):
    """twin がリンク付きのコード表記（<code><a href=URL>TEXT</a></code>）を `URL` に置き換えた箇所を、
    HTML のリンク文字列で [`TEXT`](URL) に戻す。同じ URL に複数の文字列があるものは戻さない。"""
    m = {}
    for _q, h, tx in re.findall(r'<code[^>]*>\\s*<a\\s[^>]*?href=(["\\x27])(.*?)\\1[^>]*>(.*?)</a>\\s*</code>', full, re.S):
        h = H.unescape(h)
        if h.startswith('#'):
            h = BASE + path + h
        elif h.startswith('/'):
            h = BASE.rstrip('/') + h
        tx = H.unescape(re.sub(r'<[^>]+>', '', tx)).strip()
        if tx and '`' not in tx:
            m.setdefault(h, set()).add(tx)
    done = st.setdefault('codelinks', [])
    wbr = bool(re.search(r'</code>\\s*<wbr\\s*/?>\\s*<code', full))
    out, inf = [], False
    for ln in lines:
        if re.match(r'\\s*(`{3,}|~{3,})', ln):
            inf = not inf
        elif not inf:
            def rep(mm):
                u = mm.group(1)
                v = m.get(u)
                if not v or len(v) != 1:
                    return mm.group(0)
                r = f'[`{next(iter(v))}`]({u})'
                done.append(r)
                return r + (' ' if ln[mm.end():mm.end() + 1] == '[' else '')
            ln = re.sub(r'`(https?://[^`\\s]+)`', rep, ln)
            if wbr and re.search(r'[^\\s`]``[^\\s`]', ln):
                ln = re.sub(r'(?<=[^\\s`])``(?=[^\\s`])', '', ln)
                st.setdefault('wbr', []).append(ln.strip())
        out.append(ln)
    return out


def convert(path, twin_text, pres):'''
a='def convert(path, twin_text, pres):'
assert t.count(a)==1; t=t.replace(a,FN)
a='        body, st = convert(path, twin, pres)\n'
assert t.count(a)==1; t=t.replace(a,a+'        body = restore_code_links(body, full, path, st)\n')
a="    if st.get('hr'):\n"
assert t.count(a)==1
t=t.replace(a,"""    if any(x in text for x in st.get('wbr', [])):
        did.append('a code value that the rendered page splits into two code elements with a line-break hint (`<wbr>`) '
                   'is written as one code span (the twin leaves a doubled backtick in it)')
    cl = [x for x in st.get('codelinks', []) if x in text]
    if cl:
        did.append('inline code that the twin replaces with its link URL (' + ', '.join(sorted(set(cl))[:3]) +
                   (', ...' if len(set(cl)) > 3 else '') + ') is restored from the link text of the rendered page')
"""+a)
open(gp,'w',encoding='utf-8').write(t); print('patched')
