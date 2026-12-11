"""Usage: python3 -I canon.py <paths.txt> -> "<path> <code> <canonical path>"（HTML の <link rel="canonical"> を読む。並列 8）"""
import re, subprocess, sys, concurrent.futures as cf
ps = [l.strip() for l in open(sys.argv[1]) if l.strip()]
def f(p):
    r = subprocess.run(['curl', '-sL', '-m', '40', '-w', '\n%{http_code}', 'https://docs.cloud.google.com/' + p], capture_output=True, text=True)
    body, _, code = r.stdout.rpartition('\n')
    m = re.search(r'<link rel="canonical" href="https://(?:docs\.)?cloud\.google\.com/([^"?#]*)"', body)
    return f"{p} {code} {m.group(1).rstrip('/') if m else '-'}"
with cf.ThreadPoolExecutor(8) as ex:
    for line in ex.map(f, ps): print(line)
