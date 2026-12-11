"""Secret-pattern gate for a unified diff on stdin. Prints counts and file:line of non-placeholder hits only
(never values). Exit 0 = no non-placeholder hits, 1 = review needed, 2 = error. Key match is case-insensitive;
placeholder shape is case-sensitive ($, <, {{, ALL_CAPS, YOUR, REPLACE)."""
import re, sys
try:
    key = re.compile(r'(password|passwd|secret|client_secret|api_?key|[a-z_]*token|aws_secret_access_key|private_?key)\s*[:=]\s*(\S{8,})', re.I)
    ph = re.compile(r'''^["'`]?(\$|<|\{\{|[A-Z][A-Z0-9_]{3,}(["'`\s,;)\]]|$)|YOUR|REPLACE)''')
    f = None; ln = 0; hits = 0; bad = []
    for l in sys.stdin:
        if l.startswith('+++ '): f = l[6:].strip(); continue
        m = re.match(r'@@ -\S+ \+(\d+)', l)
        if m: ln = int(m.group(1)); continue
        if l.startswith('+'):
            for k in key.finditer(l[1:]):
                hits += 1
                if not ph.match(k.group(2)): bad.append(f'{f}:{ln}')
            ln += 1
        elif not l.startswith('-'):
            ln += 1
    print(f'secret-pattern hits {hits} non-placeholder {len(bad)}')
    for b in sorted(set(bad)): print('  REVIEW', b)
    sys.exit(1 if bad else 0)
except Exception as e:
    print('secret_gate error', type(e).__name__); sys.exit(2)
