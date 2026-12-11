"""手書きページのフェンス中身が出典 twin / gcloud help に verbatim で存在するかを照合する。
使い方: python3 -I verbatim_check.py <hand references root> <help dir> <twin dir>...
- 出典: frontmatter source、Notes の Source: / Snippet taken from の URL を twin ファイル名
  （docs.cloud.google.com/<path> → <path を __ でつないだもの>.md）と help パスへ写す。
- 直前の非空行が `Adapted (not in the official docs)` のフェンスは ADAPTED として数えるだけ。
- 比較は各行を strip し空行を除いた列が、出典本文（同様に正規化、行頭の `$ ` を除去）に連続部分列として現れるか。
- 出力: MISS <page> <fence 開始行> <最初に一致しなかった行>。最後に集計。"""
import os, re, sys

root, helpd, twins = sys.argv[1], sys.argv[2], sys.argv[3:]
URL = re.compile(r'https://docs\.cloud\.google\.com/([^\s)>`"\']+)')


def norm(lines):
    out = []
    for l in lines:
        s = l.strip()
        if s.startswith('$ '):
            s = s[2:]
        if s:
            out.append(s)
    return out


def src_texts(page_text):
    urls = set(URL.findall(page_text))
    texts = []
    for u in urls:
        u = u.rstrip('.,;:').split('#')[0].rstrip('/')
        if u.endswith('.md.txt'):
            u = u[:-7]
        if u.startswith('sdk/gcloud/reference/'):
            p = os.path.join(helpd, *u[len('sdk/gcloud/reference/'):].split('/'))
            for c in (p, os.path.join(p, 'GROUP')):
                if os.path.isfile(c):
                    texts.append(open(c, encoding='utf-8', errors='replace').read())
            continue
        f = u.replace('/', '__') + '.md'
        for d in twins:
            if os.path.isfile(os.path.join(d, f)):
                texts.append(open(os.path.join(d, f), encoding='utf-8').read())
                break
    return texts


def contains(hay, needle):
    if not needle:
        return True, None
    n = len(needle)
    best = 0
    for i in range(len(hay) - n + 1):
        if hay[i] == needle[0]:
            k = 0
            while k < n and hay[i + k] == needle[k]:
                k += 1
            if k == n:
                return True, None
            best = max(best, k)
    return False, needle[best] if best < n else needle[0]


tot = adapted = miss = nosrc = 0
for d, _, fs in os.walk(root):
    for f in sorted(fs):
        if not f.endswith('.md') or f == 'README.md':
            continue
        p = os.path.join(d, f)
        t = open(p, encoding='utf-8').read()
        lines = t.split('\n')
        srcs = [norm(x.split('\n')) for x in src_texts(t)]
        i = 0
        while i < len(lines):
            if lines[i].startswith('```') and len(lines[i]) > 3:
                start = i
                j = i + 1
                while j < len(lines) and not lines[j].startswith('```'):
                    j += 1
                body = lines[i + 1:j]
                tot += 1
                k = start - 1
                while k >= 0 and not lines[k].strip():
                    k -= 1
                if k >= 0 and lines[k].startswith('Adapted (not in the official docs)'):
                    adapted += 1
                elif not srcs:
                    nosrc += 1
                    print('NOSRC', os.path.relpath(p, root), start + 1)
                else:
                    nb = norm(body)
                    res = [contains(s, nb) for s in srcs]
                    if not any(r[0] for r in res):
                        miss += 1
                        print('MISS', os.path.relpath(p, root), start + 1, (res[0][1] or '')[:120])
                i = j + 1
            else:
                i += 1
print(f'fences {tot} adapted {adapted} miss {miss} nosrc {nosrc}')
