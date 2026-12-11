"""全 gcloud ページの各トラック（GA / beta / alpha）の EXAMPLES を同梱 gcloud でパース検査する。
使い方: G=<gcloud> python3 -I try_all.py <skill> <out.tsv>   （リポジトリ直下で実行）"""
import re, sys, subprocess, os, shlex, glob
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, '_/tools/gcp'); import add_runnable as m
G = os.environ['G']; skill, outp = sys.argv[1], sys.argv[2]
OKPAT = re.compile(r'active account|authenticated account|credential|gcloud auth login|Reauthentication|not currently have an active')
jobs = []
for f in sorted(glob.glob(f'_/tools/gcp/out/{skill}/references/gcloud/**/*.md', recursive=True)):
    if f.endswith('README.md'): continue
    s = open(f).read()
    for mm in re.finditer(r'^### (gcloud [^\n]+)\n\n```text\n(.*?)\n```', s, re.S | re.M):
        cmd, body = mm.group(1), mm.group(2)
        ex = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
        if not ex: continue
        for c, b in m.parse_examples(ex.group(1)):
            if c.startswith(cmd): jobs.append((f.rsplit('/', 1)[1], cmd, c))
def run(j):
    fn, cmd, c = j
    try: toks = shlex.split(c)
    except Exception as e: return (fn, cmd, c, 'SHLEX ' + str(e))
    if any('$' in t for t in toks): pass
    try: r = subprocess.run([G] + toks[1:] + ['--project=p'], capture_output=True, text=True, timeout=90)
    except subprocess.TimeoutExpired: return (fn, cmd, c, 'TIMEOUT')
    err = [l for l in r.stderr.split('\n') if l.startswith('ERROR')]
    if not err: return (fn, cmd, c, 'OK')
    e = ' '.join(r.stderr.split())
    return (fn, cmd, c, 'OK-auth' if OKPAT.search(e) else 'ERR ' + e[:300])
with ThreadPoolExecutor(8) as ex, open(outp, 'w') as o:
    for fn, cmd, c, res in ex.map(run, jobs):
        o.write(f'{fn}\t{cmd}\t{c}\t{res}\n')
print('examples', len(jobs))
