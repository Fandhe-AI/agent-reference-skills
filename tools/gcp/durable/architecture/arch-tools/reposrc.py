"""Usage: python3 -I reposrc.py <repo root> -> skills/gcp-*/ の references / samples / scripts の *.md の frontmatter source: のうち
docs.cloud.google.com / cloud.google.com のパス（ホスト・#・? を外し、末尾 / と .md.txt を外す）を重複なしで 1 行 1 件。"""
import os, re, sys, glob
R = sys.argv[1]; out = set(); nf = 0
for f in glob.glob(R + "/skills/gcp-*/**/*.md", recursive=True):
    rel = os.path.relpath(f, R).split(os.sep)
    if len(rel) < 4 or rel[2] not in ("references", "samples", "scripts"): continue
    s = open(f, encoding="utf-8").read(8000)
    if not s.startswith("---"): continue
    fm = s.split("---", 2)[1] if s.count("---") >= 2 else ""
    for m in re.finditer(r"(?m)^source:\s*['\"]?(https?://(?:docs\.)?cloud\.google\.com/[^\s'\"]+)", fm):
        nf += 1
        p = re.sub(r"^https?://(?:docs\.)?cloud\.google\.com/", "", m.group(1)); p = re.split(r"[#?]", p)[0]
        p = re.sub(r"\.md\.txt$", "", p).rstrip("/")
        if p: out.add(p)
print("\n".join(sorted(out)))
print("sources", nf, "unique", len(out), file=sys.stderr)
