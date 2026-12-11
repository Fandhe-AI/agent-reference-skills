import sys, subprocess, shlex
G = '<SCRATCH>/gcp/iac-audit/bin/g3.sh'
for f in sys.argv[1:]:
    s = open(f).read()
    i = s.index('the commands are rewritten so that they run as described')
    j = s.index('```bash\n', i) + 8
    blk = s[j:s.index('\n```', j)]
    for cmd in blk.split('\n\n'):
        a = shlex.split(cmd.replace('\\\n', ' '))
        r = subprocess.run([G] + a[1:], capture_output=True, text=True)
        out = (r.stderr + r.stdout).strip().splitlines()
        print(f.rsplit('/', 1)[-1], ' '.join(a[2:4]), a[-1][:40], '|', (out[0] if out else '(no output)')[:100])
