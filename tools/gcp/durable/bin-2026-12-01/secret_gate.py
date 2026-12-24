"""Secret-pattern gate for a unified diff on stdin. Prints counts and file:line of non-placeholder hits only
(never values). Exit 0 = no non-placeholder hits, 1 = review needed, 2 = error (also for a combined diff, `@@@`). Key match is case-insensitive;
placeholder shape is case-sensitive ($, <, {{, ALL_CAPS, YOUR, REPLACE).
Known key formats (GitHub, Google, AWS, Slack, PEM, JWT, sk-, credentials in a URL) are checked on every added line, whatever
the key name and even if the value looks like a placeholder. A self-test with samples built at run time comes first in every
run: if a format is not detected, or a harmless line is, exit 2. --selftest runs only the self-test.
--added-lines prints the text of the added lines instead of checking them, for the scripts that run their own pattern on them
(the only mode that prints page text; pipe it, do not log it)."""
import random, re, string, sys
FMT = {
    'github': r'\bgh[pousr]_[A-Za-z0-9]{36,}|\bgithub_pat_[A-Za-z0-9_]{60,}|(?<![A-Za-z0-9])ghs_[0-9]+_eyJ[0-9A-Za-z_-]{10,}',
    'google-api': r'\bAIza[0-9A-Za-z_-]{35}|\bAQ\.[0-9A-Za-z_-]{30,}',
    'google-oauth': r'\bya29\.[0-9A-Za-z_.-]{20,}',
    'google-secret': r'\bGOCSPX-[0-9A-Za-z_-]{20,}',
    'aws': r'\b(?:AKIA|ASIA)[0-9A-Z]{16}\b',
    'slack': r'\bxox[abprs]-[0-9A-Za-z-]{20,}',
    'pem': r'-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----',
    'jwt': r'(?<![A-Za-z0-9])eyJ[0-9A-Za-z_-]{10,}\.eyJ[0-9A-Za-z_-]{10,}\.[0-9A-Za-z_-]{10,}',
    'sk': r'\bsk-(?:[a-z]+-){0,20}[A-Za-z0-9_]{32,}|\bsk-(?:proj|svcacct|admin|or-v1|ant-[a-z]+[0-9]{2})-[A-Za-z0-9_-]{32,}',
    'url-cred': r'\b[a-z][a-z0-9+.-]{0,30}://[^\s/:@<>"\'`]*:[^\s/@<>"\'`]{6,}@[A-Za-z0-9$\[{]',
}


def formats(line):
    return [k for k, r in FMT.items() if re.search(r, line, re.A)]  # re.A: a key right after Japanese text is still at a word boundary


def selftest():
    """Names of the formats that fail; the samples are random and split in the source, so no key-shaped text is stored here."""
    rnd = random.Random(1)
    an = lambda n, c=string.ascii_letters + string.digits: ''.join(rnd.choice(c) for _ in range(n))
    up = string.ascii_uppercase + string.digits
    samples = [('github', 'gh' + 'p_' + an(36)), ('github', 'github' + '_pat_' + an(70)), ('google-api', 'AI' + 'za' + an(35)), ('google-api', 'A' + 'Q.' + an(45)),
               ('google-oauth', 'ya' + '29.' + an(40)), ('google-secret', 'GOC' + 'SPX-' + an(28)), ('aws', 'AK' + 'IA' + an(16, up)),
               ('aws', 'AS' + 'IA' + an(16, up)), ('slack', 'xo' + 'xb-' + an(30)), ('pem', '-----BEGIN RSA ' + 'PRIVATE KEY-----'),
               ('pem', '-----BEGIN ' + 'PRIVATE KEY-----'), ('jwt', '.'.join(['ey' + 'J' + an(20), 'ey' + 'J' + an(20), an(20)])),
               ('sk', 'sk' + '-' + an(40)), ('sk', 'sk' + '-proj-' + an(40)), ('url-cred', 'postgres://u:' + an(10) + '@h.example'),
               ('github', '_gh' + 's_' + an(6, string.digits) + '_ey' + 'J' + an(12) + '-_' + an(9)), ('google-oauth', 'ya' + '29.' + '.'.join(an(8) for _ in range(4))),
               ('jwt', '_' + '.'.join(['ey' + 'J' + an(20), 'ey' + 'J' + an(20), an(20)])),
               *(('sk', 'sk' + x + '-'.join(an(9) for _ in range(5))) for x in ('-proj-', '-svcacct-', '-admin-', '-or-v1-', '-ant-api03-')),
               *(('url-cred', 'redis://' + u + ':' + an(10) + '@' + h) for u, h in (('', 'h.example'), ('u', '$HOST'), ('u', '{host}'), ('u', '[::1]')))]
    harmless = ['hyperdisk-balanced-high-availability', 'https://example.com:443/a@b', 'gs://BUCKET/a:b', 'id-token: write', 'PROJECT_ID']
    return sorted({k for k, v in samples if k not in formats(f'x {v} y') or k not in formats(f'キー{v}。')} | {'harmless' for v in harmless if formats(v)})



def added(stream):
    """(file, line number, text) of every added line of a unified diff. The line counts of the hunk header tell headers from content."""
    f = None; ln = old = new = 0  # old / new: lines left in the hunk
    for l in stream:
        if l.startswith('@@@') and old <= 0 and new <= 0: print('secret_gate error: combined diff is not supported'); sys.exit(2)
        if l.startswith('\\'): continue  # "\ No newline at end of file"
        if old <= 0 and new <= 0:  # headers are read only outside a hunk: an added line that starts with "++ " looks like one
            if l.startswith('+++ '): f = l[6:].strip(); continue
            m = re.match(r'@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', l)
            if m: old, ln, new = int(m.group(1) or 1), int(m.group(2)), int(m.group(3) or 1); continue
        old -= not l.startswith('+'); new -= not l.startswith('-')
        if l.startswith('+'): yield f, ln, l[1:]
        if not l.startswith('-'): ln += 1


try:
    failed = selftest()
    if failed:
        print('secret_gate selftest failed', *failed); sys.exit(2)
    if '--selftest' in sys.argv:
        print('selftest ok'); sys.exit(0)
    sys.stdin.reconfigure(newline='\n')  # a lone CR inside a line is not a line end: it would break the line counts
    if '--added-lines' in sys.argv:
        for _, _, t in added(sys.stdin): sys.stdout.write(t if t.endswith('\n') else t + '\n')
        sys.stdout.flush(); sys.exit(0)
    key = re.compile(r'(password|passwd|secret|client_secret|api_?key|(?<![a-z_])[a-z_]*token|aws_secret_access_key|private_?key)\s*[:=]\s*(\S{8,})', re.I)
    ph = re.compile(r'''^["'`]?(\$|<|\{\{|[A-Z][A-Z0-9_]{3,}(["'`\s,;)\]]|$)|YOUR|REPLACE)''')
    hits = 0; bad = []; keys = []
    for f, ln, t in added(sys.stdin):
        keys += [(f'{f}:{ln}', k) for k in formats(t)]
        for k in key.finditer(t):
            hits += 1
            if not ph.match(k.group(2)): bad.append(f'{f}:{ln}')
    print(f'secret-pattern hits {hits} non-placeholder {len(bad)}')
    print(f'key-format hits {len(keys)}')
    for b in sorted(set(bad)): print('  REVIEW', b)
    for b, k in sorted(set(keys)): print('  REVIEW', b, f'key-format:{k}')
    sys.exit(1 if bad or keys else 0)
except Exception as e:
    print('secret_gate error', type(e).__name__); sys.exit(2)
