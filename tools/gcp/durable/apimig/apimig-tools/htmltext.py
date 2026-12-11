"""Usage: python3 -I htmltext.py <html> -> 本文（<article> または devsite-content）のタグを外したテキスト（行単位）"""
import re, sys, html
s = open(sys.argv[1], encoding="utf-8", errors="replace").read()
i = s.find("<article"); j = s.find("</article>", i)
if i < 0: i = s.find('class="devsite-article-body'); j = s.find("</devsite-content>", i)
t = s[i:j] if i >= 0 else s
t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", "", t); t = re.sub(r"(?i)<br\s*/?>|</(p|li|tr|h[1-6]|div|td|th)>", "\n", t)
t = html.unescape(re.sub(r"<[^>]+>", " ", t))
for l in t.splitlines():
    l = re.sub(r"\s+", " ", l).strip()
    if l: print(l)
