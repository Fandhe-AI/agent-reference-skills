"""Usage: python3 -I lccheck.py <lifecycle.json> <pool dir> [extra twin dir,...] -> 各エントリの quote と notes 内の引用（\"...\"、25 字以上）が twin（cand-twin・depr-out・extra-out・legacy-probe）の原文に（空白を正規化して）含まれるか。"""
import json, re, os, glob, sys
P = sys.argv[2]; W = lambda s: " ".join(s.split())
txt = {}
for d in ("cand-twin", "depr-out", "extra-out", "legacy-probe"):
    for f in glob.glob(f"{P}/{d}/*.md"): txt[os.path.basename(f)[:-3].replace("__", "/")] = W(open(f, encoding="utf-8").read())
for d in (sys.argv[3].split(",") if len(sys.argv) > 3 else []):
    for f in glob.glob(f"{d}/*.md"): txt.setdefault(os.path.basename(f)[:-3].replace("__", "/"), W(open(f, encoding="utf-8").read()))
bad = 0
for e in json.load(open(sys.argv[1], encoding="utf-8")):
    p = e["url"].replace("https://docs.cloud.google.com/", "").replace(".md.txt", "")
    ok = W(e["quote"]) in txt.get(p, ""); bad += not ok
    print(e["svc"], "url-twin", p in txt, "quote", ok)
    for q in re.findall(r'"([^"]{25,}?)"', e["notes"]):
        if not any(W(q) in t for t in txt.values()): print("   not verbatim:", q[:100])
print("bad quotes", bad)
