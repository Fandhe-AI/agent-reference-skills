"""ローカルファイル不在で失敗した行を、空のダミーファイル（{}）を置いた作業ディレクトリで再実行し、ファイル以外の失敗が隠れていないか見る。
絶対パスは作業ディレクトリ内の相対パスに置き換える。使い方: G=... sec_files.py <sec-err.tsv> <noproj.json> <workdir> <out.json>"""
import sys, os, json, shlex, subprocess, re
G = os.environ['G']
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])]
np = json.load(open(sys.argv[2])); wd = sys.argv[3]; out = {}
FP = re.compile(r"(?:Unable to read file|Failed to load YAML from|Failed to read file|Failed to read ciphertext file|record file) \[([^\]]+)\]")
OKPAT = re.compile(r'active account|authenticated account|credential|gcloud auth login|Reauthentication|not currently have an active')
for i, fn, cmd, c, res in rows:
    e0 = res if FP.search(res) else np[i]['err']
    if not FP.search(e0) and not FP.search(np[i]['err']): continue
    d = os.path.join(wd, i); os.makedirs(d, exist_ok=True)
    toks = shlex.split(c)
    toks = [re.sub(r'(^|=|,)/(?=[A-Za-z])', r'\1abs/', t) for t in toks]
    noproj = np[i]['st'] == 'OK-auth' or 'At most one of' in res or 'Exactly one of (--folder' in res or 'should not be specified' in res
    hist = []
    for _ in range(6):
        p = subprocess.run([G] + toks[1:] + ([] if noproj else ['--project=p']), capture_output=True, text=True, timeout=90, cwd=d, stdin=subprocess.DEVNULL)
        e = ' '.join(p.stderr.split())
        m = FP.search(e)
        if m and 'No such file' in e:
            path = os.path.join(d, m.group(1))
            if os.path.exists(path): break
            os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w').write('{}\n'); hist.append(m.group(1)); continue
        break
    if not noproj and re.search(r'At most one of --folder|Exactly one of \(--folder|Failed to determine type of|should not be specified', e):
        noproj = True; hist.append('(rerun without --project=p)')
        p = subprocess.run([G] + toks[1:], capture_output=True, text=True, timeout=90, cwd=d, stdin=subprocess.DEVNULL)
        e = ' '.join(p.stderr.split())
    st = 'OK' if 'ERROR' not in p.stderr else ('OK-auth' if OKPAT.search(e) else 'ERR')
    k = e.find('ERROR')
    out[i] = {'st': st, 'files': hist, 'err': e[k:k+500] if k >= 0 else ''}
    print(i, fn, st, hist, '' if st == 'OK-auth' else e[k:k+300])
json.dump(out, open(sys.argv[4], 'w'), indent=0)
