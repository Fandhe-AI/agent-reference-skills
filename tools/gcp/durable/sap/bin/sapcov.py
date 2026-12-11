"""カテゴリの完成度の目安: twin ごとに、twin のフェンスのうちページに verbatim で入った割合と、
twin の H2 見出しの語がページに現れる割合を出す。途中で止まったエージェントの書き残しを見つけるための検査。

usage: python3 -I sapcov.py <hand-skill-dir> <category>...   （_/tools/gcp から実行）
出力: <cat> <twin> fences found/total  h2 found/total  [LOW]
  フェンスの照合は行末空白を落とし、フェンス自身の字下げ分だけ各行を戻して比べる（sapchk と同じ方針）。
  見出しの照合は、見出しの主要語（4 文字以上）の過半がページ本文に現れれば見つかったとみなす（目安）。
"""
import os
import re
import sys

SC = 'durable/sap/sap-scopes'


def fences(text):
    out, cur, ind = [], None, 0
    for line in text.splitlines():
        m = re.match(r'^([ >]*)(```|~~~)', line)
        if m:
            if cur is None:
                cur, ind = [], len(m.group(1))
            else:
                out.append('\n'.join(cur).strip('\n'))
                cur = None
            continue
        if cur is not None:
            cur.append((line[ind:] if line[:ind].strip(' >') == '' else line).rstrip())
    return [b for b in out if b.strip()]


def norm(s):
    return '\n'.join(l.rstrip() for l in s.splitlines())


def main():
    skill, cats = sys.argv[1], sys.argv[2:]
    if not cats:
        sys.exit('sapcov: no categories given')
    for c in cats:
        d = os.path.join(skill, 'references', c)
        pages = ''.join(open(os.path.join(d, f), encoding='utf-8').read() + '\n'
                        for f in sorted(os.listdir(d)) if f.endswith('.md') and f != 'README.md')
        pn = norm(pages)
        pl = pn.lower()
        for line in open(os.path.join(SC, c + '.txt'), encoding='utf-8').read().splitlines():
            if not line.strip():
                continue
            tw = line.split('\t')[0]
            t = open(tw, encoding='utf-8').read()
            fs = fences(t)
            ff = sum(1 for b in fs if norm(b) in pn)
            h2 = [h for h in re.findall(r'^## (.+)$', t, re.M)]
            hf = 0
            for h in h2:
                ws = [w for w in re.findall(r'[A-Za-z0-9/_.-]{4,}', h.lower())]
                if not ws or sum(1 for w in ws if w in pl) * 2 >= len(ws):
                    hf += 1
            low = (fs and ff / len(fs) < 0.4) or (h2 and hf / len(h2) < 0.6)
            name = os.path.basename(tw)[:-3].replace('sap__docs__', '')
            print(f'{c} {name} fences {ff}/{len(fs)} h2 {hf}/{len(h2)}' + ('  LOW' if low else ''))


main()
