"""secret_gate.py の要確認ヒットを「値を出さずに」分類する補助。値は形だけ（英大文字→A、小文字→a、数字→9、記号はそのまま、
16 字で打ち切り）と長さ、鍵名、ページの種類で集計し、値の sha256 と出典の照合結果を data/secret_allow.tsv の候補として書く。
候補にするのは「値が pin した原典（az リファレンス YAML / spec）に verbatim にある」ものだけ。値そのものは標準出力にも候補ファイルにも出さない。
Usage: python3 -I secret_shapes.py GEN_ROOT SOURCES_ROOT... > shapes.txt  （候補は GEN_ROOT/secret_allow_candidates.tsv）"""
import collections, glob, hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import secret_gate as G
G._ALLOW_HASH.clear()   # 許可済みの値も含めて棚卸しする（候補を作り直すため）
gen, srcs = sys.argv[1], sys.argv[2:]
shape = lambda v: re.sub(r"[A-Z]", "A", re.sub(r"[a-z]", "a", re.sub(r"[0-9]", "9", v)))[:16]
vals = {}
c = collections.Counter()
for p in sorted(glob.glob(os.path.join(gen, "azure-*", "**", "*.md"), recursive=True)):
    for ln, l in enumerate(open(p, encoding="utf-8"), 1):
        bad = [r for r, ok in G.scan_line(l) if not ok]
        if not bad:
            continue
        for name, v in G.keys(l):
            core = G.strip(v)
            c[(name.lower(), shape(core), len(core), p.split("/references/")[1].split("/")[0])] += 1
            vals.setdefault(core, []).append(os.path.relpath(p, gen) + f":{ln}")
        for m in G.CONN.finditer(l):
            core = m.group(2)
            c[("conn:" + m.group(1), shape(core), len(core), p.split("/references/")[1].split("/")[0])] += 1
            vals.setdefault(core, []).append(os.path.relpath(p, gen) + f":{ln}")
for k, v in c.most_common():
    print(v, k)
# 原典にあるか（値を出さずに照合）。最初に見つかった原典のファイルと行を記録する
loc = {}
for src_root in srcs:
    for q in sorted(glob.glob(os.path.join(src_root, "**", "*.*"), recursive=True)):
        if not q.endswith((".yml", ".json", ".md", ".markdown")) or len(loc) == len(vals):
            continue
        try:
            t = open(q, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        for v in vals:
            if v not in loc:
                i = t.find(v)
                if i >= 0:
                    loc[v] = f"{os.path.relpath(q, src_root)}:{t[:i].count(chr(10)) + 1}"
with open(os.path.join(gen, "secret_allow_candidates.tsv"), "w", encoding="utf-8") as f:
    f.write("sha256\tsource\tnote\n")
    for v, locs in vals.items():
        if v in loc:
            f.write(f"{hashlib.sha256(v.encode()).hexdigest()}\t{loc[v]}\tverbatim in the pinned source (first generated page {locs[0]}); shape {shape(v)} len {len(v)}\n")
print(f"distinct values {len(vals)} found verbatim in sources {len(loc)}")
