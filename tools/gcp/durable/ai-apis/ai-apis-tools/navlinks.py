"""Usage: python3 -I navlinks.py <html>... -> nav (devsite-book-nav) の docs.cloud.google.com 内パスを 1 行 1 件"""
import re, sys
out=set()
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8',errors='replace').read()
    i=s.find('<devsite-book-nav'); j=s.find('</devsite-book-nav>',i)
    for h in re.findall(r'href="([^"]*)"', s[i:j] if i>=0 else ''):
        h=re.sub(r'[?#].*','',h)
        m=re.match(r'^(?:https?://(?:docs\.)?cloud\.google\.com)?/(.+)$',h)
        if m: out.add(m.group(1).rstrip('/'))
print("\n".join(sorted(out)))
