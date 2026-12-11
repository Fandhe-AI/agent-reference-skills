#!/usr/bin/env python3
"""指定ファイルの行範囲を、秘密情報パターンの値だけ伏せて表示する（既知の見本語は名前で出す）。使い方: show_masked.py <file> <from> <to>"""
import re, sys
RX = re.compile(r'((?:password|passwd|secret|client_secret|api_?key|[a-z_]*token|aws_secret_access_key|private_?key)\s*[:=]\s*)(\S{8,})', re.I)
KNOWN = {'fakepassword', 'fakesecuritytoken', 'fakesecret', 'airflow-secrets', 'example-key', 'service-account'}
def rep(m):
    v = m.group(2); core = re.sub(r'^["\'`]+|["\'`,;)}\].]+$', '', v)
    if core.lower() in KNOWN or re.fullmatch(r'[A-Z0-9_]+', core) or core.startswith(('$', '<', '{')): return m.group(0)
    return m.group(1) + '<MASKED:' + re.sub(r'[a-z]', 'a', re.sub(r'[A-Z]', 'A', re.sub(r'[0-9]', '9', v))) + '>'
f, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
for i, ln in enumerate(open(f, encoding='utf-8'), 1):
    if a <= i <= b: print(f'{i}: ' + RX.sub(rep, ln.rstrip('\n')))
