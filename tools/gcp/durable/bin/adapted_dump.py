"""verbatim_html.py の ADAPTED 行ごとに、Adapted 行・フェンスと最も近い <pre> の差分・ページの Adapted / Corrected Notes 行を書き出す（監査用）。
使い方: python3 -I adapted_dump.py <vhtml 出力> <hand references root> <help dir> <html dir>... > out.md"""
import difflib, os, re, sys
import html as H

vh, root, helpd, hdirs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]


def pres(p):
    s = open(p, encoding='utf-8').read()
    a = s.find('devsite-article-body')
    e = s.find('devsite-content-footer', max(a, 0))
    s = s[max(a, 0):e if e > 0 else len(s)]
    return [H.unescape(re.sub(r'</?[a-z][a-z0-9-]*(?:\s[^<>]*)?/?>', '', re.sub(r'<br\s*/?>', '\n', m.group(2)))).strip('\n').replace('\xa0', ' ')
            for m in re.finditer(r'<pre([^>]*)>(.*?)</pre>', s, re.S)]


n = 0
for line in open(vh, encoding='utf-8'):
    t = line.split()
    if not t or t[0] != 'ADAPTED':
        continue
    n += 1
    rel, ln, best = t[1], int(t[2]), t[-1]
    p = os.path.join(root, rel)
    L = open(p, encoding='utf-8').read().split('\n')
    i = ln - 1
    f = re.match(r'^(`{3,}|~{3,})', L[i]).group(1)
    j = i + 1
    while not L[j].startswith(f):
        j += 1
    k = i - 1
    while not L[k].strip():
        k -= 1
    print(f'## {n}. {rel}:{ln}\n')
    print('Adapted line: ' + L[k] + '\n')
    url, _, idx = best.partition('#pre')
    page = [x.rstrip() for x in L[i + 1:j]]
    src = None
    if url.startswith('help:'):
        hp = os.path.join(helpd, *url[len('help:sdk/gcloud/reference/'):].split('/'))
        for c in (hp, os.path.join(hp, 'GROUP')):
            if os.path.isfile(c):
                src = open(c, encoding='utf-8', errors='replace').read().split('\n')
                a = src.index('EXAMPLES') if 'EXAMPLES' in src else 0
                src = src[a:a + 60]
                print(f'Source: gcloud help {c} (EXAMPLES section, first 60 lines)\n')
                break
    elif url and int(idx) >= 0:
        fn = url.replace('/', '__') + '.html'
        for d in hdirs:
            if os.path.isfile(os.path.join(d, fn)):
                src = pres(os.path.join(d, fn))[int(idx)].split('\n')
                print(f'Source: https://docs.cloud.google.com/{url} <pre> #{idx} (closest block)\n')
                break
    if src is None:
        print('Source: no matching block found in the cited sources\n')
        print('```text\n' + '\n'.join(page) + '\n```\n')
    else:
        d = list(difflib.unified_diff([x.rstrip() for x in src], page, 'source', 'page', n=2, lineterm=''))
        print('```diff\n' + '\n'.join(d) + '\n```\n')
    notes = [x for x in L if re.match(r'^- (Adapted|Corrected)', x)]
    print('Notes lines on this page (Adapted / Corrected):\n')
    for x in notes:
        print(x)
    print()
print(f'<!-- {n} entries -->')
