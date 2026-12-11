"""ガイド twin のコードブロックを、同じページのレンダリング済み HTML の <pre> の本文で置き換えた「復元 twin」を作る。
twin はクライアントライブラリのコード中の識別子をリファレンスの URL に置き換え、結果表の罫線の `-` を潰しているため。
使い方: python3 -I restore_twin.py <out dir> <html dir> <twin>...
- コードブロックの判定は gen_sqlref.parse_blocks（fence とインデントのコードブロック）。
- 照合: twin 側の URL を除いた本文と各 <pre> を difflib で比べ、比 0.6 以上で最も近い未使用の <pre> を採る。
- 置き換えたブロックは fence（twin に fence があればその言語、無ければ HTML の言語）で出す。それ以外の本文は変えない。
- 出力: 各 twin の統計（blocks / replaced / same / unmatched）と、unmatched の先頭行。"""
import difflib
import os
import re
import sys

sys.path.insert(0, '<REPO_ROOT>/_/tools/gcp')
import gen_sqlref as G  # noqa: E402

out_dir, hdir, twins = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(out_dir, exist_ok=True)
URLRE = re.compile(r'https://docs\.cloud\.google\.com/[^\s()"\'<>]*')


def key(t):
    return re.sub(r'\s+', ' ', re.sub(r'-{2,}', '-', URLRE.sub('', t))).strip()


tot = {'blocks': 0, 'replaced': 0, 'same': 0, 'unmatched': 0}
for tw in twins:
    name = os.path.basename(tw)[:-3]
    hp = os.path.join(hdir, name + '.html')
    text = open(tw, encoding='utf-8').read()
    if not os.path.isfile(hp):
        print('NOHTML', name)
        open(os.path.join(out_dir, name + '.md'), 'w', encoding='utf-8').write(text)
        continue
    pres, _ = G.html_pres(hp)
    pk = [key(t) for t, _ in pres]
    used = [False] * len(pres)
    res = []
    st = {'blocks': 0, 'replaced': 0, 'same': 0, 'unmatched': 0}
    cur = 0
    for kind, v in G.parse_blocks(text.split('\n')):
        if kind == 'text':
            res.append(v)
            continue
        st['blocks'] += 1
        body = '\n'.join(v['lines']).strip('\n')
        k = key(body)
        best, br = -1, 0.0
        for n in list(range(cur, len(pres))) + list(range(0, cur)):
            if used[n] or not pk[n]:
                continue
            if pk[n] == k:
                best, br = n, 1.0
                break
            r = difflib.SequenceMatcher(None, pk[n], k, autojunk=False).ratio()
            if r > br:
                best, br = n, r
        if best < 0 or br < 0.6:
            st['unmatched'] += 1
            res.extend(v['raw'])
            print('  UNMATCHED', name, repr(body[:80]))
            continue
        used[best] = True
        cur = best + 1
        txt, lang = pres[best]
        if txt == body:
            st['same'] += 1
        else:
            st['replaced'] += 1
        lang = v.get('lang') or lang or 'text'
        pre = v['pre']
        fch = '~~~' if '```' in txt else '```'
        res.append(pre + fch + lang)
        res.extend((pre + x) if x.strip() else '' for x in txt.split('\n'))
        res.append(pre + fch)
    open(os.path.join(out_dir, name + '.md'), 'w', encoding='utf-8').write('\n'.join(res))
    print(name, st)
    for a in tot:
        tot[a] += st[a]
print('TOTAL', tot)
