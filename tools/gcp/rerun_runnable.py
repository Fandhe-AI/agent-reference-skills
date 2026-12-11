"""add_runnable.py の追記（runnable form と Notes 行）を外してから process / dep_note をやり直す。
訂正表を変えたページは process が MARK を見て飛ばすため、この往復で最新の訂正表に揃える。"""
import importlib.util, re, sys
sp = importlib.util.spec_from_file_location('ar', sys.argv[1]); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
check = '--check' in sys.argv
for path in [a for a in sys.argv[2:] if a != '--check']:
    s = open(path).read()
    b = path.rsplit('/', 1)[-1]
    t = re.sub(r'\n' + re.escape(m.MARK) + r'[^\n]*\n\n```bash\n.*?\n```\n', '', s, flags=re.S)
    drop = ('- Adapted from the official docs: where `gcloud help`', '- Corrected from the official docs (')
    fixed = {f'- {v}.\n' for v in (m.WARN.get(b), m.DEPRECATED.get(b)) if v}
    t = ''.join(ln for ln in t.splitlines(keepends=True) if not ln.startswith(drop) and ln not in fixed)
    open(path, 'w').write(t)
    m.process(path); m.dep_note(path)
    print(path, 'changed' if open(path).read() != s else 'same')
    if check:
        open(path, 'w').write(s)
