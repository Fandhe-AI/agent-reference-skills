import sys
gp=sys.argv[1]; t=open(gp,encoding='utf-8').read()
def R(a,b):
    global t; assert t.count(a)==1,a; t=t.replace(a,b)
R("            if rev:\n                segs = re.split(",
  "            if PRESENT is not None:\n                segs = re.split(")
R("                pat = re.compile('|'.join(re.escape(r) for r in sorted(rev, key=len, reverse=True)))\n                text = ''.join(s if k % 2 else pat.sub(lambda mm: rev[mm.group(0)][0], s) for k, s in enumerate(segs))\n",
  "                text = ''.join(s if k % 2 else unrelink(s, rev, b['group']) for k, s in enumerate(segs))\n")
R("    for path, b in built.items():\n        d = os.path.join(OUT, 'references', b['group'])\n",
  """    fidx = {(bb['group'], fn): pp for pp, bb in built.items() for fn, _ in bb['files']}
    loc_re = re.compile(r'\\]\\(((?:\\.\\./([a-z-]+)/)?([A-Za-z0-9_.-]+\\.md))(?:#([^)\\s]*))?\\)')

    def unrelink(text, rev, here_group):
        \"\"\"未投入ページへのローカルリンクを公式 URL に戻す。relink が張ったものは元のリンク、
        SQL_FIXES の new が足したものは alias の逆引きで公式アンカーにする。\"\"\"
        def rep(m):
            if m.group(0) in rev:
                return rev[m.group(0)][0]
            g, fn, a = m.group(2) or here_group, m.group(3), m.group(4)
            pp = fidx.get((g, fn))
            if pp is None or is_present(g, fn):
                return m.group(0)
            if a:
                oa = next((k for k, v in built[pp]['alias'].items() if v == (fn, a)), a)
                return '](' + BASE + pp + '#' + oa + ')'
            return '](' + BASE + pp + ')'
        return loc_re.sub(rep, text)

    for path, b in built.items():
        d = os.path.join(OUT, 'references', b['group'])
""")
open(gp,'w',encoding='utf-8').write(t); print('patched')
