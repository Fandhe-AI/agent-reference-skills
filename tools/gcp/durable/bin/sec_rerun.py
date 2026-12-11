"""sec-err.tsv の各行を --project=p 無しで再実行し、全 stderr を JSON に保存する。
使い方: G=<gcloud> python3 -I sec_rerun.py <sec-err.tsv> <out.json>"""
import sys, os, json, shlex, subprocess, re
from concurrent.futures import ThreadPoolExecutor
G = os.environ['G']
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])]
OKPAT = re.compile(r'active account|authenticated account|credential|gcloud auth login|Reauthentication|not currently have an active')
def run(r):
    i, fn, cmd, c, res = r
    try: toks = shlex.split(c)
    except Exception as e: return (i, 'SHLEX ' + str(e), '')
    try: p = subprocess.run([G] + toks[1:], capture_output=True, text=True, timeout=90, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired: return (i, 'TIMEOUT', '')
    e = ' '.join(p.stderr.split())
    st = 'OK' if 'ERROR' not in p.stderr else ('OK-auth' if OKPAT.search(e) else 'ERR')
    return (i, st, p.stderr)
with ThreadPoolExecutor(8) as ex:
    out = {i: {'st': st, 'err': e} for i, st, e in ex.map(run, rows)}
json.dump(out, open(sys.argv[2], 'w'), indent=0)
from collections import Counter; print(Counter(v['st'] for v in out.values()))
