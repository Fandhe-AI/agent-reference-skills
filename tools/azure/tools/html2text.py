"""Strip an HTML file to plain text (stdout). Usage: python3 -I html2text.py FILE"""
import sys, html, re
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in ('script','style','nav','header','footer'): s.skip+=1
        if t in ('p','li','h1','h2','h3','h4','br','div','tr'): s.out.append('\n')
    def handle_endtag(s,t):
        if t in ('script','style','nav','header','footer') and s.skip: s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
p=P(); p.feed(open(sys.argv[1],encoding='utf-8',errors='replace').read())
t=re.sub(r'[ \t]+',' ',''.join(p.out)); t=re.sub(r'\n\s*\n+','\n\n',t)
print(t)
