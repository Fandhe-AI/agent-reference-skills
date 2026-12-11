"""読み取りのみ: 収録済みスキルの gcloud ページの help の `$ ` の例に、新旧の add_runnable.missing_resource_attrs() を当て、足される属性の差を数える。
使い方: attr_delta.py <old gen dir> <new gen dir> <skills root>"""
import sys, os, re, glob, importlib.util, collections
def load(d, n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(d, 'add_runnable.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
old, new = load(sys.argv[1], 'ar_old'), load(sys.argv[2], 'ar_new')
root = sys.argv[3]
BLK = re.compile(r'^### (gcloud [^\n]+)\n\n(?:[^`\n][^\n]*\n\n)*```text\n(.*?)\n```\n', re.S | re.M)
c = collections.Counter(); pages = collections.defaultdict(set)
for f in glob.glob(os.path.join(root, 'gcp-*', 'references', 'gcloud', '**', '*.md'), recursive=True):
    sk = f[len(root):].strip('/').split('/')[0]
    s = open(f).read()
    for m in BLK.finditer(s):
        full, body = m.group(1), m.group(2)
        syn = re.search(r'^SYNOPSIS\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
        syn = syn.group(1) if syn else ''
        L = body.split('\n'); i = 0
        while i < len(L):
            st = L[i].strip()
            if st.startswith('$ gcloud '):
                cmd = st[2:]
                while cmd.endswith('\\') and i + 1 < len(L):
                    i += 1; cmd = cmd[:-1].rstrip() + ' ' + L[i].strip()
                a, b = set(old.missing_resource_attrs(cmd, full, syn, body)), set(new.missing_resource_attrs(cmd, full, syn, body))
                for x in b - a:
                    c[(sk, x.split('=')[0])] += 1; pages[sk].add(f)
            i += 1
tot = sum(c.values())
for sk in sorted(pages): print(sk, 'pages', len(pages[sk]), 'added', sum(v for (s_, _), v in c.items() if s_ == sk), dict((k[1], v) for k, v in c.items() if k[0] == sk))
print('TOTAL added', tot, 'pages', sum(len(v) for v in pages.values()))
