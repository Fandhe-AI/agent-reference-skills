"""references 配下の相対リンク（file.md / file.md#a / #a）が実在ファイル・実在見出しアンカーに解決するか検査する。
使い方: python3 -I linkcheck_md.py <root>   アンカーは GitHub / markdownlint MD051 の規則（重複は -1, -2）。"""
import os, re, sys
from urllib.parse import unquote

root = sys.argv[1]


def slugs(p):
    seen, out, inf = {}, set(), False
    for l in open(p, encoding='utf-8').read().split('\n'):
        if re.match(r'^\s*(`{3,}|~{3,})', l):
            inf = not inf
            continue
        if inf:
            continue
        m = re.match(r'^#{1,6} (.*?)\s*#*\s*$', l)
        if not m:
            continue
        t = re.sub(r'</?[A-Za-z][^<>]*>', '', m.group(1))
        t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t).strip().lower()
        t = re.sub(r'[^\w\- ]', '', t).replace(' ', '-')
        n = seen.get(t, 0)
        seen[t] = n + 1
        out.add(t if n == 0 else f'{t}-{n}')
    for m in re.finditer(r'<a (?:id|name)="([^"]+)"', open(p, encoding='utf-8').read()):
        out.add(m.group(1))
    return out


cache = {}
bad = ok = 0
for d, _, fs in os.walk(root):
    for f in sorted(fs):
        if not f.endswith('.md'):
            continue
        p = os.path.join(d, f)
        txt = open(p, encoding='utf-8').read()
        txt = re.sub(r'^\s*(`{3,}|~{3,}).*?^\s*\1\s*$', '', txt, flags=re.S | re.M)
        txt = re.sub(r'`[^`\n]*`', '', txt)
        for m in re.finditer(r'(?<!\\)\]\(([^)\s]+)\)', txt):
            u = m.group(1)
            if re.match(r'^[a-z]+:', u):
                continue
            fp, _, a = u.partition('#')
            tp = os.path.normpath(os.path.join(d, unquote(fp))) if fp else p
            if not os.path.isfile(tp):
                bad += 1
                print('NOFILE', os.path.relpath(p, root), u)
                continue
            if a and tp.endswith('.md'):
                if tp not in cache:
                    cache[tp] = slugs(tp)
                if a not in cache[tp]:
                    bad += 1
                    print('NOANCHOR', os.path.relpath(p, root), u)
                    continue
            ok += 1
print('ok', ok, 'bad', bad)
