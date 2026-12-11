"""EXAMPLES 内で `run:        $ gcloud` のように行頭以外にある例を抜き出し、gcloud でパース検査する"""
import re, sys, glob, shlex, subprocess, os
sys.path.insert(0, '_/tools/gcp'); import add_runnable as m
G = os.environ['G']
for f in sorted(glob.glob('_/tools/gcp/out/gcp-observability/references/gcloud/**/*.md', recursive=True)):
    s = open(f).read()
    for mm in re.finditer(r'^### (gcloud (?!alpha |beta )[^\n]+)\n\n```text\n(.*?)\n```', s, re.S | re.M):
        ex = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', mm.group(2), re.S | re.M)
        if not ex: continue
        t = ex.group(1)
        t2 = re.sub(r'(\S)( {2,})\$ gcloud ', r'\1\n        $ gcloud ', t)
        if t2 == t: continue
        old = {c for c, _ in m.parse_examples(t)}
        for c, _ in m.parse_examples(t2):
            if c in old or not c.startswith('gcloud'): continue
            toks = shlex.split(c)
            r = subprocess.run([G] + toks[1:] + ['--project=p'], capture_output=True, text=True, timeout=90)
            e = ' '.join(r.stderr.split())
            print(f.rsplit('/',1)[1], '::', c, '||', e[:400])
