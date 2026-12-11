import sys, shlex, subprocess, os
from concurrent.futures import ThreadPoolExecutor
G = os.environ['G']
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if not l.rstrip('\n').endswith(('\tOK', '\tOK-auth'))]
def run(i_r):
    i, r = i_r
    c = r[2]
    out = []
    try:
        toks = shlex.split(c)
    except Exception as e:
        return i, r, ['SHLEX ' + str(e)]
    for extra in (['--project=p'], []):
        try:
            p = subprocess.run([G] + toks[1:] + extra, capture_output=True, text=True, timeout=90)
            out.append(('with-p' if extra else 'no-p') + ': ' + ' '.join(p.stderr.split()))
        except subprocess.TimeoutExpired:
            out.append('TIMEOUT')
    return i, r, out
with ThreadPoolExecutor(8) as ex:
    for i, r, out in ex.map(run, list(enumerate(rows, 1))):
        print(f'#{i} {r[0]} :: {r[2]}')
        for o in out: print('   ', o[:1500])
