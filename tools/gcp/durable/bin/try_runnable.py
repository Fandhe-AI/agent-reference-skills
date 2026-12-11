"""runnable form（Adapted 行直後の bash フェンス）の各コマンドを gcloud でパース検査する。
使い方: G=<gcloud> python3 -I try_runnable.py <skill> <out.tsv>"""
import re, sys, subprocess, os, shlex, glob
from concurrent.futures import ThreadPoolExecutor
G = os.environ['G']; skill, outp = sys.argv[1], sys.argv[2]
OKPAT = re.compile(r'active account|authenticated account|credential|gcloud auth login|Reauthentication|not currently have an active')
jobs = []
for f in sorted(glob.glob(f'_/tools/gcp/out/{skill}/references/gcloud/**/*.md', recursive=True)):
    s = open(f).read()
    for mm in re.finditer(r'^Adapted \(not in the official docs\)[^\n]*\n\n```bash\n(.*?)\n```', s, re.S | re.M):
        for c in re.split(r'\n\s*\n', mm.group(1).replace('\\\n', ' ')):
            c = ' '.join(c.split())
            if c: jobs.append((f.rsplit('/', 1)[1], c))
def run(j):
    fn, c = j
    c2 = re.sub(r'"\$\{?([A-Z_][A-Z0-9_]*)\}?"', lambda m: m.group(1).lower().replace('_', '-'), c)
    try: toks = shlex.split(c2)
    except Exception as e: return (fn, c, 'SHLEX ' + str(e))
    if not toks or toks[0] != 'gcloud': return (fn, c, 'SKIP-not-gcloud')
    extra = [] if any(t.startswith(('--project', '--organization')) for t in toks) else ['--project=p']
    try: r = subprocess.run([G] + toks[1:] + extra, capture_output=True, text=True, timeout=90, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired: return (fn, c, 'TIMEOUT')
    e = ' '.join(r.stderr.split())
    if 'ERROR' not in r.stderr: return (fn, c, 'OK')
    return (fn, c, 'OK-auth' if OKPAT.search(e) else 'ERR ' + e[:300])
with ThreadPoolExecutor(8) as ex, open(outp, 'w') as o:
    for fn, c, res in ex.map(run, jobs): o.write(f'{fn}\t{c}\t{res}\n')
