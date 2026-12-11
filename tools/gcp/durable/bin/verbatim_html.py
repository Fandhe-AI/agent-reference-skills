"""手書きページのフェンス中身を、出典ページのレンダリング済み HTML の <pre> と照合する（twin のコード崩れ対策）。
使い方: python3 -I verbatim_html.py <hand references root> <help dir> <html dir>...
- 出典 URL（frontmatter source / Notes の Source: / Snippet taken from）を <path を __ でつないだもの>.html に写す。
- 各フェンスの行（strip・空行除去・行頭 `$ ` 除去）が、ある 1 つの <pre> の行列に連続部分列として現れれば OK。
- 出力: OK 以外を 1 行ずつ。HTMLMISS は HTML に無いフェンス。ADAPTED は Adapted 行付き（HTML と一致すれば ADAPTED-SAME）。
  BEST <ratio> <pre 番号> は最も近い <pre>（行単位の difflib 比）。"""
import difflib, html as H, os, re, sys

root, helpd, hdirs = sys.argv[1], sys.argv[2], sys.argv[3:]
URL = re.compile(r'https://docs\.cloud\.google\.com/([^\s)>`"\']+)')


def pres(p):
    s = open(p, encoding='utf-8').read()
    a = s.find('devsite-article-body')
    e = s.find('devsite-content-footer', max(a, 0))
    s = s[max(a, 0):e if e > 0 else len(s)]
    out = []
    for m in re.finditer(r'<pre([^>]*)>(.*?)</pre>', s, re.S):
        body = re.sub(r'<br\s*/?>', '\n', m.group(2))
        out.append(H.unescape(re.sub(r'</?[a-z][a-z0-9-]*(?:\s[^<>]*)?/?>', '', body)).strip('\n'))
    return out


def norm(lines):
    out = []
    for l in lines:
        s = l.strip()
        if s.startswith('$ '):
            s = s[2:]
        if s:
            out.append(s)
    return out


def sources(t):
    res = []
    for u in set(URL.findall(t)):
        u = u.rstrip('.,;:').split('#')[0].rstrip('/')
        if u.startswith('sdk/gcloud/reference/'):
            p = os.path.join(helpd, *u[len('sdk/gcloud/reference/'):].split('/'))
            for c in (p, os.path.join(p, 'GROUP')):
                if os.path.isfile(c):
                    res.append(('help:' + u, [open(c, encoding='utf-8', errors='replace').read()]))
            continue
        f = u.replace('/', '__') + '.html'
        for d in hdirs:
            if os.path.isfile(os.path.join(d, f)):
                res.append((u, pres(os.path.join(d, f))))
                break
    return res


def rawn(lines):
    """norm() と同じ行を残し、インデントは保つ（行頭 `$ ` はインデントの後ろで除く・タブは展開・rstrip）。"""
    out = []
    for l in lines:
        s = l.replace('\xa0', ' ').expandtabs(4).rstrip()
        b = s.lstrip()
        if b.startswith('$ '):
            s = s[:len(s) - len(b)] + b[2:]
        if s.strip():
            out.append(s)
    return out


def dedent(lines):
    n = min((len(x) - len(x.lstrip()) for x in lines), default=0)
    return [x[n:] for x in lines]


def where(hay, nd):
    n = len(nd)
    return [i for i in range(len(hay) - n + 1) if hay[i:i + n] == nd]


def contig(hay, nd):
    n = len(nd)
    return any(hay[i:i + n] == nd for i in range(len(hay) - n + 1)) if n else True


c = {}
for d, _, fs in os.walk(root):
    for f in sorted(fs):
        if not f.endswith('.md') or f == 'README.md':
            continue
        p = os.path.join(d, f)
        t = open(p, encoding='utf-8').read()
        L = t.split('\n')
        src = sources(t)
        i = 0
        while i < len(L):
            m = re.match(r'^(`{3,}|~{3,})(\S*)', L[i])
            if not m:
                i += 1
                continue
            j = i + 1
            while j < len(L) and not L[j].startswith(m.group(1)):
                j += 1
            nb = norm(L[i + 1:j])
            nr = dedent(rawn(L[i + 1:j]))
            indent_ok = None
            k = i - 1
            while k >= 0 and not L[k].strip():
                k -= 1
            ad = k >= 0 and L[k].startswith('Adapted (not in the official docs)')
            best = (0, '', -1)
            ok = False
            for u, ps in src:
                for n, pr in enumerate(ps):
                    hay = norm(pr.split('\n'))
                    if contig(hay, nb):
                        ok = True
                        hr = rawn(pr.split('\n'))
                        indent_ok = any(dedent(hr[w:w + len(nb)]) == nr for w in where(hay, nb))
                        break
                    r = difflib.SequenceMatcher(None, hay, nb, autojunk=False).ratio()
                    if r > best[0]:
                        best = (r, u, n)
                if ok:
                    break
            rel = os.path.relpath(p, root)
            st = ('ADAPTED-SAME' if ok else 'ADAPTED') if ad else ('OK' if ok else ('NOSRC' if not src else 'HTMLMISS'))
            if st in ('OK', 'ADAPTED-SAME') and indent_ok is False:
                st += '-INDENT'
            c[st] = c.get(st, 0) + 1
            if st != 'OK':
                if st.endswith('-INDENT'):
                    best = (1.0, u, n)
                print(st, rel, i + 1, m.group(2), f'BEST {best[0]:.2f} {best[1]}#pre{best[2]}' if not ok or st.endswith('-INDENT') else '')
            i = j + 1
print(c)
