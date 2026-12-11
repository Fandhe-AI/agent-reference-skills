"""Usage: python3 -I sm_extract.py <child dir> <out run-all-en.txt> -> 子 sitemap の <url><loc> のうち hl= を含まないもの（英語の正本 URL）を
https://docs.cloud.google.com/ を外したパス（末尾 / を外す）で出す。重複は除く。標準エラーに子 sitemap ごとの件数と総 loc 数を出す。"""
import os, re, sys
D, out = sys.argv[1], sys.argv[2]
paths = set(); tot = 0; per = []
for f in sorted(os.listdir(D)):
    s = open(os.path.join(D, f), encoding="utf-8", errors="replace").read()
    locs = re.findall(r"<loc>([^<]+)</loc>", s); tot += len(locs); k = 0
    for u in locs:
        u = u.strip().replace("&amp;", "&")
        if "hl=" in u: continue
        m = re.match(r"^https://docs\.cloud\.google\.com/(.*)$", u)
        if not m: continue
        p = m.group(1).split("#")[0].rstrip("/")
        if p: paths.add(p); k += 1
    per.append((f, len(locs), k))
open(out, "w").write("\n".join(sorted(paths)) + "\n")
for f, a, b in per: print(f, a, b, sep="\t", file=sys.stderr)
print("children", len(per), "locs", tot, "english(unique)", len(paths), file=sys.stderr)
