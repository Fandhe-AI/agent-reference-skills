"""Usage: python3 -I navtree.py <html>... -> "<path>\t<breadcrumb>"（devsite-book-nav の本体（mobile の tabs を除く）を辿り、
各リンクの祖先の節見出し（展開項目の title と devsite-nav-heading）を " > " で連ねる。カテゴリ分けの手がかり用）。"""
import re, sys
from html.parser import HTMLParser
def norm(h):
    h = re.sub(r'[?#].*', '', h)
    m = re.match(r'^(?:https?://(?:docs\.)?cloud\.google\.com)?/(.+)$', h)
    return m.group(1).rstrip('/') if m else None
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack = []; s.cur = None; s.txt = None; s.out = []; s.heading = {}
    def handle_starttag(s, t, a):
        a = dict(a); c = a.get('class', '') or ''
        if t == 'li':
            s.stack.append({'title': None, 'exp': 'devsite-nav-expandable' in c, 'heading': 'devsite-nav-heading' in c})
        elif t in ('a', 'span', 'div') and 'devsite-nav-title' in c and s.stack:
            s.cur = (t, norm(a['href']) if t == 'a' and a.get('href') else None); s.txt = ''
        elif t == 'span' and 'devsite-nav-text' in c and s.cur is not None:
            s.txt = ''
    def handle_endtag(s, t):
        if t in ('a', 'span', 'div') and s.cur is not None and s.cur[0] == t and s.txt is not None and s.txt.strip():
            title = ' '.join(s.txt.split()); li = s.stack[-1]
            if li['title'] is None: li['title'] = title
            if s.cur[1]:
                crumbs = [s.heading[d] for d in sorted(s.heading)] + [x['title'] for x in s.stack[:-1] if (x['exp'] or x['heading']) and x['title']]
                s.out.append((s.cur[1], ' > '.join(crumbs + [title])))
            s.cur = None; s.txt = None
        elif t == 'li' and s.stack:
            li = s.stack.pop()
            if li['heading']:
                # 見出しは兄弟の後続項目に効く: 同じ深さの heading として保持
                s.heading = {len(s.stack): li['title']} if li['title'] else s.heading
            # 深さが浅くなったら深い heading を消す
            s.heading = {d: v for d, v in s.heading.items() if d <= len(s.stack)}
    def handle_data(s, d):
        if s.txt is not None: s.txt += d
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8', errors='replace').read()
    i = s.find('class="devsite-book-nav-wrapper"'); i = s.find('<nav class="devsite-book-nav', i) if False else i
    j = s.find('</devsite-book-nav>', i); body = s[i:j]
    k = body.find('devsite-mobile-nav-bottom')
    body = body[k:] if k >= 0 else body
    p = P(); p.feed(body)
    for path, bc in p.out: print(f"{path}\t{bc}")
