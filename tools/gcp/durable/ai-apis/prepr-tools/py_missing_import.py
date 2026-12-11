#!/usr/bin/env python3
"""Python フェンスのうち import を 1 つ以上含む（完結した例として書かれた）もので、未定義のまま参照される名前を出す
（#1365〜 の「import 抜けで NameError」の型）。関数引数・代入・for・with・except・内包表記・global を定義とみなす。
使い方: py_missing_import.py <hand skill dir>"""
import ast, builtins, os, re, sys
root = sys.argv[1]; B = set(dir(builtins)) | {'__file__', '__name__'}
n = 0; hits = 0
for d, _, fs in os.walk(root):
    for f in sorted(fs):
        if not f.endswith('.md'): continue
        p = os.path.join(d, f); t = open(p, encoding='utf-8').read()
        for m in re.finditer(r'^(\s*)(`{3,})(python|py)\s*\n(.*?)^\1\2\s*$', t, re.S | re.M):
            body = m.group(4)
            try: tree = ast.parse(body)
            except SyntaxError: continue
            if not any(isinstance(x, (ast.Import, ast.ImportFrom)) for x in ast.walk(tree)): continue
            n += 1
            defined = set(); used = {}
            for x in ast.walk(tree):
                if isinstance(x, ast.Import):
                    for a in x.names: defined.add((a.asname or a.name).split('.')[0])
                elif isinstance(x, ast.ImportFrom):
                    for a in x.names: defined.add(a.asname or a.name)
                elif isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    defined.add(x.name)
                    if hasattr(x, 'args'):
                        for a in x.args.args + x.args.kwonlyargs + x.args.posonlyargs: defined.add(a.arg)
                        if x.args.vararg: defined.add(x.args.vararg.arg)
                        if x.args.kwarg: defined.add(x.args.kwarg.arg)
                elif isinstance(x, ast.Lambda):
                    for a in x.args.args: defined.add(a.arg)
                elif isinstance(x, ast.Name):
                    if isinstance(x.ctx, (ast.Store, ast.Del)): defined.add(x.id)
                    else: used.setdefault(x.id, x.lineno)
                elif isinstance(x, ast.ExceptHandler) and x.name: defined.add(x.name)
                elif isinstance(x, (ast.Global, ast.Nonlocal)): defined.update(x.names)
                elif isinstance(x, ast.arg): defined.add(x.arg)
                elif hasattr(ast, 'MatchAs') and isinstance(x, ast.MatchAs) and x.name: defined.add(x.name)
            und = sorted(k for k in used if k not in defined and k not in B)
            if und:
                hits += 1
                ln = t[:m.start()].count('\n') + 1
                print(f'{os.path.relpath(p, root)}:{ln}\t{" ".join(und)}')
print(f'python fences with imports: {n}, with undefined names: {hits}', file=sys.stderr)
