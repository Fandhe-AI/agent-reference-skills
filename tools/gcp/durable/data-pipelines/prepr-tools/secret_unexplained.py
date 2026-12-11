#!/usr/bin/env python3
"""UNEXPLAINED の一致だけを file:line・鍵名・直前の文脈 40 字（鍵より前）・値の形で出す。値は既知の見本語の一覧に一致する場合だけ名前を出す。"""
import os, re, sys
RX = re.compile(r'(password|passwd|secret|client_secret|api_?key|[a-z_]*token|aws_secret_access_key|private_?key)\s*[:=]\s*(\S{8,})', re.I)
KNOWN = {'fakepassword', 'mypassword', 'password123', 'secret-ref', 'my-secret'}
def shape(v): return re.sub(r'[a-z]', 'a', re.sub(r'[A-Z]', 'A', re.sub(r'[0-9]', '9', v)))
root = sys.argv[1]
for d, _, fs in os.walk(root):
    for f in sorted(fs):
        if not f.endswith('.md'): continue
        p = os.path.join(d, f)
        for i, ln in enumerate(open(p, encoding='utf-8'), 1):
            for m in RX.finditer(ln):
                k, v = m.group(1), m.group(2); u = v.lstrip('"\'`')
                if u.startswith(('$(', '$', '{', '<')) or re.match(r'(os\.(environ|getenv)|process\.env|getpass|None\b|null\b|true\b|false\b)', u) \
                   or re.fullmatch(r'["\'`]?[A-Z_][A-Z0-9_]*["\'`,;)}\]]*', v) or re.fullmatch(r'["\'`]?your[-_a-z]*["\'`,;)}]*', v): continue
                core = re.sub(r'^["\'`]+|["\'`,;)}\].]+$', '', v)
                kind = 'UPPER+DIGIT placeholder' if re.fullmatch(r'[A-Z0-9_]+', core) else ('KNOWN:' + core if core.lower() in KNOWN else 'OTHER')
                pre = ln[max(0, m.start()-40):m.start()].replace('\n', '')
                print(f'{os.path.relpath(p, root)}:{i} | {kind} | pre=[{pre}] | {k} = {shape(v)}')
