"""Usage: python3 -I alllinks.py <html>... -> ページ全体（nav を含む）の href のうち docs.cloud.google.com/architecture 配下のパス（?# を外し末尾 / を外す）を 1 行 1 件。
cloud.google.com/architecture/... の旧ホストのリンクも同じパスとして数える。"""
import re, sys
out = set()
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8', errors='replace').read()
    for h in re.findall(r'href="([^"]*)"', s):
        h = re.sub(r'[?#].*', '', h)
        m = re.match(r'^(?:https?://(?:docs\.)?cloud\.google\.com)?/(architecture(?:/.*)?)$', h)
        if m: out.add(m.group(1).rstrip('/'))
print("\n".join(sorted(out)))
