"""runnable form（Adapted 行直後の bash フェンス）で、クォート外のシェルメタ文字 ; & | < > ( ) を検出する"""
import re, sys, glob
def unq(cmd):
    q = None; out = []
    i = 0
    while i < len(cmd):
        ch = cmd[i]
        if q:
            if ch == q: q = None
            elif ch == '\\' and q == '"': i += 1
        else:
            if ch in '\'"': q = ch
            elif ch == '\\': i += 1
            elif ch in ';&|<>()': out.append(ch)
        i += 1
    return out
for root in sys.argv[1:]:
    for f in sorted(glob.glob(root + '/**/*.md', recursive=True)):
        s = open(f).read()
        for m in re.finditer(r'^Adapted \(not in the official docs\)[^\n]*\n\n```bash\n(.*?)\n```', s, re.S | re.M):
            for c in m.group(1).split('\n\n'):
                if not c.startswith('gcloud'): continue
                u = unq(c)
                if u: print(f.split('/')[-1], ''.join(u), '|', ' '.join(c.split())[:150])
