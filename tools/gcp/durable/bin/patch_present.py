import sys
gp=sys.argv[1]; t=open(gp,encoding='utf-8').read()
def R(a,b):
    global t; assert t.count(a)==1,a; t=t.replace(a,b)
R("    def relink(text, here_path, here_file):\n        def rep(m):",
  "    def relink(text, here_path, here_file, rev=None):\n        # rev が渡されたときは未投入ページへのリンクもいったんローカルに張り、元のリンクを rev に記録する\n        # （SQL_FIXES の old はすべて揃った状態の本文で書くため。適用後に unrelink で公式 URL に戻す）\n        def rep(m):")
R("            if not is_present(b['group'], tf):\n                return m.group(0)\n",
  "            back = rev is not None and not is_present(b['group'], tf)\n            if not back and not is_present(b['group'], tf):\n                return m.group(0)\n")
R("            rel = tf if b['group'] == built[here_path]['group'] else f'../{b[\"group\"]}/{tf}'\n            return '](' + rel + ('#' + a if a else '') + ')'\n",
  "            rel = tf if b['group'] == built[here_path]['group'] else f'../{b[\"group\"]}/{tf}'\n            r = '](' + rel + ('#' + a if a else '') + ')'\n            if back:\n                rev.setdefault(r, []).append(m.group(0))\n            return r\n")
R("            text = ''.join(s if k % 2 else relink(s, path, fname) for k, s in enumerate(segs))\n",
  "            rev = {}\n            text = ''.join(s if k % 2 else relink(s, path, fname, rev) for k, s in enumerate(segs))\n")
R("            if path in BORROW and i == n:\n                url, lang, code = BORROW[path]\n",
  "            if rev:\n                segs = re.split(r'(^\\s*(?:`{3,}|~{3,})[^\\n]*\\n.*?^\\s*(?:`{3,}|~{3,})\\s*$)', text, flags=re.S | re.M)\n                pat = re.compile('|'.join(re.escape(r) for r in sorted(rev, key=len, reverse=True)))\n                text = ''.join(s if k % 2 else pat.sub(lambda mm: rev[mm.group(0)][0], s) for k, s in enumerate(segs))\n            if path in BORROW and i == n:\n                url, lang, code = BORROW[path]\n")
open(gp,'w',encoding='utf-8').write(t); print('patched')
