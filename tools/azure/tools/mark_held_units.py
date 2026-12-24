"""PR 単位の案（plan_units.py の出力）に「秘密情報らしい値の利用者確認待ち」の印を付ける（decisions.md 2026-12-02「gen3 の結果を受けて」）。
data/secret_held.tsv の値（sha256 のみ。利用者が out/gen3-secret-review.tsv で確認中の azurerm の例の 72 種）を含むページが
1 つでもある unit は、確認が済むまで起票しない（held_for_secret_review=yes）。値そのものは読み出さず、ページの各行を secret_gate.py と
同じ規則で走査して sha256 を突き合わせるだけで、標準出力にも値を出さない。
さらに secret_gate.py の出力（REVIEW の行）を渡すと、要確認のヒットがすべて保留の unit に入っていることを確かめる（外にあれば終了コード 1）。
Usage: python3 -I mark_held_units.py GEN_ROOT PLAN_TSV HELD_TSV OUT_PLAN_TSV OUT_HELD_LIST [SECRET_GATE_TXT]"""
import csv, hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import secret_gate as G
gen, plan, held_tsv, out_plan, out_list = sys.argv[1:6]
gate_txt = sys.argv[6] if len(sys.argv) > 6 else None
held = {r["sha256"] for r in csv.DictReader(open(held_tsv, encoding="utf-8"), delimiter="\t")}
G._ALLOW_HASH.clear()


def held_hits(path):
    n = 0
    for l in open(path, encoding="utf-8"):
        if not [r for r, ok in G.scan_line(l) if not ok]:
            continue
        vals = [G.strip(v) for _, v in G.keys(l)] + [m.group(2) for m in G.CONN.finditer(l)]
        n += sum(hashlib.sha256(v.encode()).hexdigest() in held for v in vals)
    return n


rows = [l.rstrip("\n").split("\t") for l in open(plan, encoding="utf-8")]
hdr, body = rows[0], rows[1:]
li = hdr.index("list")
page_unit, held_units, hits_total, found = {}, [], 0, set()
out = [hdr + ["held_for_secret_review", "held_hits"]]
for r in body:
    if len(r) > li and r[li].endswith(".txt") and not os.path.exists(r[li]):
        sys.exit(f"unit list not found: {r[li]} (cannot check it for held values; fix PLAN_TSV or restore the list)")
    if len(r) <= li or not r[li].endswith(".txt"):
        out.append(r + ["-", "-"])
        continue
    n = 0
    for f in open(r[li], encoding="utf-8").read().split():
        rel = f[len("skills/"):] if f.startswith("skills/") else f
        page_unit.setdefault(rel, os.path.basename(r[li])[:-4])
        p = os.path.join(gen, rel)
        if f.endswith(".md") and os.path.exists(p) and not f.endswith(("SKILL.md", "README.md", "LICENSE.md")):
            k = held_hits(p)
            n += k
            if k:
                found.add(rel)
    hits_total += n
    out.append(r + ["yes" if n else "no", str(n)])
    if n:
        held_units.append(os.path.basename(r[li])[:-4])
# 保留の unit を後回しにしても、先に起票する unit のページが保留の unit のページへ相対リンクしていると、その PR の時点でリンクが
# 解決しない（plan_units.py はリンク先を先の unit に置く前提で並べている）。リンク先が保留（または同じ理由で後回し）の unit に
# あれば、その unit も後回しにする（推移的に閉じる）。README / SKILL.md / LICENSE.md は各 PR の部分版に入るので数えない
def rel_links(path):
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    t = re.sub(r"`[^`\n]*`", "", t)
    return [l for l in re.findall(r"\]\(([^)#\s]+)", t) if not l.startswith(("http://", "https://", "mailto:"))]


unit_pages = {}
for r in body:
    if len(r) > li and r[li].endswith(".txt") and os.path.exists(r[li]):
        unit_pages[os.path.basename(r[li])[:-4]] = [f[len("skills/"):] if f.startswith("skills/") else f
                                                    for f in open(r[li], encoding="utf-8").read().split()]
deps = {}
for u, fs in unit_pages.items():
    ds = set()
    for rel in fs:
        if not rel.endswith(".md") or os.path.basename(rel) in ("README.md", "SKILL.md", "LICENSE.md"):
            continue
        for l in rel_links(os.path.join(gen, rel)):
            tgt = os.path.normpath(os.path.join(os.path.dirname(rel), l))
            if os.path.basename(tgt) in ("README.md", "SKILL.md", "LICENSE.md"):
                continue
            tu = page_unit.get(tgt)
            if tu and tu != u:
                ds.add(tu)
    deps[u] = ds
blocked = set()
changed_ = True
while changed_:
    changed_ = False
    for u, ds in deps.items():
        if u in held_units or u in blocked:
            continue
        if ds & (set(held_units) | blocked):
            blocked.add(u)
            changed_ = True
for r in out[1:]:
    u = os.path.basename(r[li])[:-4] if len(r) > li and r[li].endswith(".txt") else None
    r.append("-" if u is None else ("yes" if u in blocked else "no"))
out[0] = out[0] + ["blocked_by_held"]
with open(out_list[:-4] + ".blocked.txt" if out_list.endswith(".txt") else out_list + ".blocked", "w", encoding="utf-8") as f:
    f.write("# units that link to pages in held units (directly or through other blocked units); file them after the held units\n")
    f.write("".join(u + "\n" for u in sorted(blocked, key=lambda x: (x.rsplit("-m", 1)[0], int(x.rsplit("-m", 1)[1])))))
print(f"units blocked by held units (link closure): {len(blocked)}")
with open(out_plan, "w", encoding="utf-8") as f:
    f.write("".join("\t".join(r) + "\n" for r in out))
with open(out_list, "w", encoding="utf-8") as f:
    f.write("# units held until the user clears the secret-shaped example values (data/secret_held.tsv; review table out/gen3-secret-review.tsv)\n")
    f.write("".join(u + "\n" for u in held_units))
print(f"units held {len(held_units)}; held-value hits {hits_total} in {len(found)} pages")
rc = 0
if gate_txt:
    outside = 0
    gate = open(gate_txt, encoding="utf-8").read().splitlines()
    m = next((x for x in (re.match(r"secret-pattern hits \d+ .* review (\d+)$", l) for l in gate) if x), None)
    if not m or (int(m.group(1)) > 0) != any(re.match(r"\s*REVIEW ", l) for l in gate):
        sys.exit(f"secret_gate output is incomplete (no summary line, or it does not match the REVIEW lines): {gate_txt}")
    for l in gate:
        m = re.match(r"^\s*REVIEW (\S+):\d+ ", l)
        if m and page_unit.get(m.group(1)) not in held_units:
            outside += 1
    print(f"secret_gate REVIEW hits outside held units: {outside}")
    rc = 1 if outside else 0
sys.exit(rc)
