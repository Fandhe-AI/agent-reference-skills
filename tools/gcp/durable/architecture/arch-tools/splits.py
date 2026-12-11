"""Usage: python3 -I splits.py <S> <prefix> -> 選定ページの分割案（TSV: category path lines chunks 各チャンクの「H2 見出し(行数)」を ' + ' で連結、チャンク間は ' || '）。
300 行を超えるページだけを H2 単位で貪欲に 150〜300 行のチャンクへまとめる（H2 の前の導入部は最初のチャンクに入れる。
1 つの H2 が 300 行を超えるときは単独チャンクとし、*（H3 で更に分ける候補）を付ける）。300 行以下のページは 1 チャンク。
各チャンクにコード片の有無を付ける: [F] fenced（npx skills だけのフェンスは除く）、[I] インデントのコードのみ、[N] npx skills のフェンスのみ、[-] なし。
列: category path lines chunks chunks_with_code(F+I) desc。最終行 #TOTAL にチャンク総数と F / I / N / なし の内訳。"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from codescan import scan
S, pre = sys.argv[1], sys.argv[2]; H = os.path.dirname(os.path.abspath(__file__))
order = [l.strip()[1:-1] for l in open(H + "/categories.txt") if l.startswith("[")]
tot = {}; K = {"F": 0, "I": 0, "N": 0, "-": 0}
for c in order:
    for f in [l.split("\t")[0].strip() for l in open(f"{S}/{pre}-scopes/{c}.txt") if l.strip()]:
        ls = open(f"{S}/{pre}-twin/{os.path.basename(f)}", encoding="utf-8").read().split("\n"); n = len(ls)
        secs = [["(intro)", 0]]; inf = False
        for l in ls:
            if re.match(r"^\s*(```|~~~)", l): inf = not inf
            if not inf and l.startswith("## "): secs.append([l[3:].strip(), 0])
            secs[-1][1] += 1
        if secs[0][1] < 40 and len(secs) > 1: secs[1][1] += secs[0][1]; secs = secs[1:]
        if n <= 300: ch = [secs]
        else:
            ch, cur, cl = [], [], 0
            for s in secs:
                if cur and cl + s[1] > 300 and cl >= 150 or (cur and s[1] > 300): ch.append(cur); cur, cl = [], 0
                cur.append(s); cl += s[1]
            if cur:
                if ch and cl < 60: ch[-1] += cur
                else: ch.append(cur)
        tot[c] = tot.get(c, 0) + len(ch)
        Fs, Ns, Is = scan(ls); marks = []; pos = 0
        for x in ch:
            a, b = pos, pos + sum(k for _, k in x); pos = b
            mk = "F" if any(a <= i < b for i in Fs) else "I" if any(a <= i < b for i in Is) else "N" if any(a <= i < b for i in Ns) else "-"
            marks.append(mk); K[mk] += 1
        desc = " || ".join(f"[{mk}] " + " + ".join(f"{t}({k}){'*' if k > 300 else ''}" for t, k in x) for x, mk in zip(ch, marks))
        print(c, os.path.basename(f)[:-3].replace("__", "/"), n, len(ch), sum(m in "FI" for m in marks), desc, sep="\t")
print("#TOTAL", sum(tot.values()), " ".join(f"{k}={v}" for k, v in K.items()), " ".join(f"{c}={v}" for c, v in tot.items()), sep="\t")
