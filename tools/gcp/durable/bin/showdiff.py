"""手書きページのフェンス（開始行番号）と HTML の n 番目の <pre> の差分を出す。
使い方: python3 -I showdiff.py <page.md> <fence line> <html file> <pre index>"""
import difflib, re, sys
import html as H


def pres(p):
    s = open(p, encoding='utf-8').read()
    a = s.find('devsite-article-body')
    e = s.find('devsite-content-footer', max(a, 0))
    s = s[max(a, 0):e if e > 0 else len(s)]
    return [H.unescape(re.sub(r'</?[A-Za-z][^<>]*>', '', re.sub(r'<br\s*/?>', '\n', m.group(2)))).strip('\n')
            for m in re.finditer(r'<pre([^>]*)>(.*?)</pre>', s, re.S)]


p, ln, h, n = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
L = open(p, encoding='utf-8').read().split('\n')
i = ln - 1
f = re.match(r'^(`{3,}|~{3,})', L[i]).group(1)
j = i + 1
while not L[j].startswith(f):
    j += 1
a = [x.strip() for x in L[i + 1:j] if x.strip()]
b = [x.strip() for x in pres(h)[n].split('\n') if x.strip()]
sys.stdout.writelines(x + '\n' for x in difflib.unified_diff(b, a, 'html', 'page', n=1, lineterm=''))
