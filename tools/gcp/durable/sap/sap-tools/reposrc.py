"""usage: python3 -I reposrc.py <repo root> <out> -> skills/gcp-*/**/*.md の frontmatter の source:（単一値・リスト）のうち docs.cloud.google.com / cloud.google.com のパスを、アンカー・クエリ・末尾 / ・.md.txt を外して出す"""
import sys, os, glob, re
R, OUT = sys.argv[1:3]; out = set(); files = 0
for f in glob.glob(os.path.join(R, "skills/gcp-*/**/*.md"), recursive=True):
    t = open(f, encoding="utf-8").read()
    if not t.startswith("---"): continue
    fm = t.split("\n---", 1)[0]; files += 1
    urls = re.findall(r"https?://(?:docs\.)?cloud\.google\.com/[^\s\"')]+", fm)
    for u in urls:
        p = re.sub(r"^https?://(?:docs\.)?cloud\.google\.com/", "", u).split("#")[0].split("?")[0].rstrip("/")
        p = re.sub(r"\.md\.txt$|\.md$", "", p)
        if p: out.add(p)
open(OUT, "w").write("\n".join(sorted(out)) + "\n")
print("files", files, "paths", len(out), "sap/", sum(1 for p in out if p.startswith("sap/")))
