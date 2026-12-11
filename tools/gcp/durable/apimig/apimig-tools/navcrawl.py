"""Usage: python3 -I navcrawl.py <workdir> <seeds.txt> <sitemap-target.txt> <rounds>
devsite-book-nav を辿って対象接頭辞の目次ページを列挙する。各ラウンドで、既取得 HTML の nav にも出てこない
（= まだどの book の nav でも覆われていない）パスを、親ディレクトリごとに 1 件だけ HTML 取得し、nav を足す。
出力: <workdir>/nav-all.txt（nav に出た全パス）、<workdir>/fetched.txt（取得した HTML のパスと HTTP コード・解決先）"""
import os, re, subprocess, sys, concurrent.futures as cf
W, seeds, smf, R = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from tgt import TGT
SKIP = re.compile(r'/reference(/|$)|/(rest|rpc)(/|$)|/samples(/|$)|release-notes|/sla|\.(png|svg|jpg|gif|txt|yaml|json|pdf)$')
os.makedirs(W + '/h', exist_ok=True)
def norm(h):
    h = re.sub(r'[?#].*', '', h)
    m = re.match(r'^(?:https?://(?:docs\.)?cloud\.google\.com)?/(.+)$', h)
    return m.group(1).rstrip('/') if m else None
def nav(path):
    s = open(path, encoding='utf-8', errors='replace').read()
    i = s.find('<devsite-book-nav'); j = s.find('</devsite-book-nav>', i)
    return {p for p in (norm(h) for h in re.findall(r'href="([^"]*)"', s[i:j] if i >= 0 else '')) if p}
def tabs(path):
    s = open(path, encoding='utf-8', errors='replace').read()
    i = s.find('<devsite-tabs class="lower-tabs">'); j = s.find('</devsite-tabs>', i)
    return {p for p in (norm(h) for h in re.findall(r'href="([^"]*)"', s[i:j] if i >= 0 else '')) if p}
def fetch(p):
    f = W + '/h/' + p.replace('/', '__') + '.html'
    if os.path.exists(f + '.st'):
        return p, f, open(f + '.st').read()
    r = subprocess.run(['curl', '-sL', '-m', '40', '-o', f, '-w', '%{http_code} %{url_effective}', 'https://docs.cloud.google.com/' + p], capture_output=True, text=True)
    open(f + '.st', 'w').write(r.stdout)
    return p, f, r.stdout
navall, fetched, covered, tabset = set(), {}, set(), set()
sm = {l.strip() for l in open(smf) if l.strip()}
todo = [l.strip() for l in open(seeds) if l.strip()]
for rnd in range(R):
    with cf.ThreadPoolExecutor(6) as ex:
        for p, f, st in ex.map(fetch, todo):
            fetched[p] = st
            code, eff = (st.split(' ', 1) + [''])[:2]
            covered.add(p)
            if code == '200':
                n = nav(f); navall |= n; covered |= n; tabset |= tabs(f)
                e = norm(eff)
                if e: covered.add(e)
    pool = sorted(p for p in (navall | sm) if TGT.match(p) and not SKIP.search(p) and p not in covered and p not in fetched)
    seen, todo = set(), [p for p in sorted(tabset) if TGT.match(p) and not SKIP.search(p) and p not in fetched]
    for p in pool:
        d = p.rsplit('/', 1)[0]
        if d in seen: continue
        seen.add(d); todo.append(p)
    print(f'round {rnd}: fetched={len(fetched)} nav={len(navall)} uncovered={len(pool)} next={len(todo)}', file=sys.stderr)
    if not todo: break
open(W + '/nav-all.txt', 'w').write('\n'.join(sorted(navall)) + '\n')
open(W + '/fetched.txt', 'w').write('\n'.join(f'{p} {s}' for p, s in sorted(fetched.items())) + '\n')
