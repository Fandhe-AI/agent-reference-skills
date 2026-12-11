"""bash/sh/shell, python, javascript/js/typescript フェンスの構文を検査する。使い方: fence_syntax.py <outdir> <root>..."""
import sys, os, re, ast, subprocess
out = sys.argv[1]; res = {}; bad = []
k = 0
for root in sys.argv[2:]:
    for dp, _, fs in os.walk(root):
        for f in sorted(fs):
            if not f.endswith('.md'): continue
            p = os.path.join(dp, f); L = open(p, encoding='utf-8').read().split('\n'); i = 0
            while i < len(L):
                m = re.match(r'^(\s*)(```+|~~~+)\s*([A-Za-z0-9_+-]*)\s*$', L[i])
                if not m: i += 1; continue
                ind, fe, lang = m.group(1), m.group(2), m.group(3).lower(); j = i + 1
                while j < len(L) and not L[j].strip().startswith(fe[:3]): j += 1
                body = '\n'.join(l[len(ind):] if l.startswith(ind) else l for l in L[i+1:j]) + '\n'
                kind = {'bash': 'sh', 'sh': 'sh', 'shell': 'sh', 'python': 'py', 'py': 'py', 'javascript': 'js', 'js': 'js'}.get(lang)
                if kind:
                    k += 1; tag = f'{p}:{i+1}'
                    res[kind] = res.get(kind, 0) + 1
                    if kind == 'py':
                        try: ast.parse(body)
                        except SyntaxError as e: bad.append((tag, kind, str(e)))
                    else:
                        fn = os.path.join(out, f'b{k}.{"mjs" if kind == "js" else "sh"}'); open(fn, 'w').write(body)
                        cmd = ['bash', '-n', fn] if kind == 'sh' else ['node', '--check', fn]
                        r = subprocess.run(cmd, capture_output=True, text=True)
                        if r.returncode != 0 and kind == 'js':
                            fn2 = fn[:-4] + '.cjs'; os.rename(fn, fn2)
                            r = subprocess.run(['node', '--check', fn2], capture_output=True, text=True)
                        if r.returncode != 0: bad.append((tag, kind, (r.stderr.strip().split('\n') or [''])[-1][:200]))
                i = j + 1
print(res, 'bad', len(bad))
for b in bad: print(*b, sep=' | ')
