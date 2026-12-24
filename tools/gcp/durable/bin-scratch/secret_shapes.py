#!/usr/bin/env python3
"""標準入力の追加行（secret_gate.py --added-lines の出力）の秘密情報パターン一致を、値を出力せず形だけで分類する。説明できない形が 1 件でもあれば exit 3（fail-closed）。"""
import collections
import re
import sys

RX = re.compile(r'(password|passwd|secret|client_secret|api_?key|[a-z_]*token|aws_secret_access_key|private_?key)\s*[:=]\s*(\S{8,})', re.I)
c = collections.Counter()
if len(sys.argv) > 1: sys.exit('secret_shapes: 差分のファイルは受け取らない。secret_gate.py --added-lines の出力を標準入力で渡す')
for ln in sys.stdin:
    for _k, v in RX.findall(ln):
        u = v.lstrip('"\'`')
        if u.startswith('$('):
            c['command substitution'] += 1
        elif u.startswith(('$', '{', '<')):
            c['variable or placeholder'] += 1
        elif re.match(r'(os\.(environ|getenv)|process\.env|getpass|None\b|null\b|true\b|false\b)', u):
            c['code reference'] += 1
        elif re.fullmatch(r'["\'`]?[A-Z_][A-Z0-9_]*["\'`,;)}\]]*', v):  # `]` は gcloud SYNOPSIS の任意部分の閉じ括弧。数字入り（OAUTH2 等）も大文字のプレースホルダー。数字だけの値は数えない
            c['upper-case placeholder'] += 1
        elif re.fullmatch(r'["\'`]?your[-_a-z]*["\'`,;)}]*', v):
            c['your-* placeholder'] += 1
        else:
            c['UNEXPLAINED'] += 1
for k, n in sorted(c.items()):
    print(f'{k}: {n}')
sys.exit(3 if c['UNEXPLAINED'] else 0)
