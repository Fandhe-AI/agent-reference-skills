"""Usage: python3 -I probe.py <paths.txt> -> "<path> <code>><effective url>" (HTML を curl -L で解決, 並列 8)"""
import subprocess, sys, concurrent.futures as cf
ps = [l.strip() for l in open(sys.argv[1]) if l.strip()]
def f(p):
    r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-L', '-m', '40', '-w', '%{http_code}>%{url_effective}', 'https://docs.cloud.google.com/' + p], capture_output=True, text=True)
    return f"{p} {r.stdout}"
with cf.ThreadPoolExecutor(8) as ex:
    for line in ex.map(f, ps): print(line)
