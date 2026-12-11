"""try_runnable の非 OK 行を --project=p なし・ダミーファイルありで再実行する。使い方: sec_run_np.py <run.tsv> <workdir> <out.tsv>"""
import sys, os, re, shlex, subprocess
G = os.environ['G']; tsv, wd, outp = sys.argv[1:4]
OKPAT = re.compile(r'active account|authenticated account|credential|gcloud auth login|not currently have an active')
os.makedirs(wd, exist_ok=True)
with open(outp, 'w') as o:
    for l in open(tsv):
        fn, c, res = l.rstrip('\n').split('\t')
        if res.startswith('OK'): continue
        c2 = re.sub(r'"\$\{?([A-Z_][A-Z0-9_]*)\}?"', lambda m: m.group(1).lower().replace('_', '-'), c)
        toks = shlex.split(c2)
        for _ in range(4):
            r = subprocess.run([G] + toks[1:], capture_output=True, text=True, timeout=90, stdin=subprocess.DEVNULL, cwd=wd)
            e = ' '.join(r.stderr.split())
            m = re.search(r"No such file or directory: '([^']+)'", e)
            if not m or '..' in m.group(1) or m.group(1).startswith('/'): break
            p = os.path.join(wd, m.group(1)); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'a').close()
        k = e.find('ERROR')
        st = 'OK' if k < 0 else ('OK-auth' if OKPAT.search(e) else 'ERR ' + e[k:k + 220])
        o.write(f'{fn}\t{c}\t{st}\n')
