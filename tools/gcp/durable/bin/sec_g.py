"""行番号（sec-err.tsv）または生コマンドを gcloud で実行し、ERROR 以降を表示。使い方: sec_g.py [-p] <n|'gcloud ...'>..."""
import sys, os, shlex, subprocess, re
S = os.path.dirname(os.path.dirname(os.path.abspath(sys.argv[0])))
G = os.environ['G']; P = '-p' in sys.argv
rows = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(S + '/gcp/sec-err.tsv')}
for a in [x for x in sys.argv[1:] if x != '-p']:
    c = rows[a][3] if a in rows else a
    toks = shlex.split(c)
    r = subprocess.run([G] + toks[1:] + (['--project=p'] if P else []), capture_output=True, text=True, timeout=90, stdin=subprocess.DEVNULL)
    e = r.stderr; k = e.find('ERROR')
    print(f'== {a}: {c[:200]}\n   ' + (' '.join(e[k:].split())[:700] if k >= 0 else 'NO ERROR: ' + ' '.join(e.split())[:200]))
