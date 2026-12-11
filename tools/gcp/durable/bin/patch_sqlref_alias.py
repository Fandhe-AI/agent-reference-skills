"""gen_sqlref.py: 公式 HTML の見出し id をローカル見出しのアンカーへ対応付ける（alias）。
公式 id が見出し文字列の slug と違う（例: BOOL の id は bool_for_json）とき、索引・本文のリンクが公式 URL に逃げていた。"""
import sys

p = sys.argv[1]
t = open(p, encoding='utf-8').read()


def rep(old, new):
    global t
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)


rep('''def function_rows(index_twin, built):''', '''def plain(text):
    """見出し照合用: タグ・リンク・バッククォートを外し小文字・空白 1 個に。"""
    s = re.sub(r'</?[A-Za-z][^<>]*>', '', text)
    s = re.sub(r'\\[([^\\]]*)\\]\\([^)]*\\)', r'\\1', s)
    s = H.unescape(s).replace('\\xa0', ' ').replace('`', '')
    return re.sub(r'\\s+', ' ', s).strip().lower()


def html_heading_ids(full):
    """記事本文の h2〜h6 の (id, 照合用テキスト) を順に返す。"""
    a = full.find('devsite-article-body')
    e = full.find('devsite-content-footer', max(a, 0))
    s = full[max(a, 0):e if e > 0 else len(full)]
    out = []
    for m in re.finditer(r'<h([2-6])\\b([^>]*)>(.*?)</h\\1>', s, re.S):
        im = re.search(r'\\bid="([^"]+)"', m.group(2))
        if im:
            out.append((im.group(1), plain(m.group(3))))
    return out


def align_ids(hids, local):
    """公式 id → (fname, ローカル slug)。順序を保って同じ見出し文字列を対応付ける（先読み 40 件まで）。"""
    alias = {}
    j = 0
    for hid, ht in hids:
        for k in range(j, min(j + 40, len(local))):
            if local[k][2] == ht:
                alias[hid] = local[k][:2]
                j = k + 1
                break
    return alias


def resolve_anchor(b, a):
    """公式アンカー a → (fname, ローカル slug)。alias を優先し、無ければ slug の一致。"""
    if a in b['alias']:
        return b['alias'][a]
    if a in b['anchors']:
        return b['anchors'][a], a
    return None, None


def function_rows(index_twin, built):''')

rep('''        tf = (b['anchors'].get(a) if a else b['files'][0][0]) if b else None
        if tf:
            rel = tf if b['group'] == 'googlesql-functions' else f'../{b["group"]}/{tf}'
            path = f'[{tf}]({rel}' + (f'#{a}' if a else '') + ')\'''', '''        tf, la = (resolve_anchor(b, a) if a else (b['files'][0][0], '')) if b else (None, None)
        if tf:
            rel = tf if b['group'] == 'googlesql-functions' else f'../{b["group"]}/{tf}'
            path = f'[{tf}]({rel}' + (f'#{la}' if la else '') + ')\'''')

rep('''        anchors = {}
        for fname, pl in files:
            seen = {'signature--usage': 1, 'notes': 1, 'related': 1}
            for _, tx in headings_of(pl):
                anchors.setdefault(slug(tx, seen), fname)
        built[path] = {'files': files, 'anchors': anchors, 'title': title, 'group': grp, 'stats': st}''',
    '''        anchors = {}
        local = []
        for fname, pl in files:
            seen = {'signature--usage': 1, 'notes': 1, 'related': 1}
            for _, tx in headings_of(pl):
                sl = slug(tx, seen)
                anchors.setdefault(sl, fname)
                local.append((fname, sl, plain(tx)))
        alias = align_ids(html_heading_ids(full), local) if full else {}
        st['alias_ids'] = len(alias)
        st['alias_differs'] = sum(1 for k, v in alias.items() if k != v[1])
        built[path] = {'files': files, 'anchors': anchors, 'alias': alias, 'title': title, 'group': grp, 'stats': st}''')

rep('''            if a:
                tf = b['anchors'].get(a)
                if not tf:
                    return m.group(0)
            else:
                tf = b['files'][0][0]
            if p == here_path and tf == here_file:
                return '](#' + a + ')' if a else m.group(0)
            rel = tf if b['group'] == built[here_path]['group'] else f'../{b["group"]}/{tf}'
            return '](' + rel + ('#' + a if a else '') + ')\'''', '''            if a:
                tf, a = resolve_anchor(b, a)
                if not tf:
                    return m.group(0)
            else:
                tf = b['files'][0][0]
            if p == here_path and tf == here_file:
                return '](#' + a + ')' if a else m.group(0)
            rel = tf if b['group'] == built[here_path]['group'] else f'../{b["group"]}/{tf}'
            return '](' + rel + ('#' + a if a else '') + ')\'''')
open(p, 'w', encoding='utf-8').write(t)
print('ok')
