"""Usage: python3 -I selfcheck.py <gcp dir> <prefix> -> scope / guides / twin / dropped の整合、行数上下限、
候補への包含、他スキル（<S>/*-guides.txt・_/tools/gcp/durable/guides/*-guides.txt・durable/agent-platform/*-guides.txt・durable/data-pipelines/*-guides.txt・durable/agent-platform-ml/*-guides.txt・durable/ai-apis/*-guides.txt（arch で追加）、gcp-foundation の twin 一覧 foundation-paths.txt（durable/guides から複製）、収録済み gcp-* スキルの references / samples / scripts の source: 一覧 repo-sources.txt（2026-11-30、#1421 の後に reposrc.py で skills/gcp-*/ から再抽出、6,849 件））との重複を検査。読み込んだ件数を出す。
上限 22 カテゴリ。例外は <prefix>-tools/oversize-exceptions.txt（ページ名、または main 承認のカテゴリ名）・stub-exceptions.txt・cat-oversize-exceptions.txt（実質行数で判定）。# で始まる行は注釈。
追加の検査: 選定が core 群だけであること（union-class.tsv。copy・partner・stub・jumpstart・index・relnotes・moved・asset を選ばない）、neardup.txt の対（行集合 jaccard >= 0.8）を両方選んでいないこと、
H2 見出しの並び（3 個以上）が同一の対を選んでいないこと、<prefix>-tools/must-cover.tsv（あれば）の各行の根拠パスが選定に含まれカテゴリが一致すること。"""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import n, PREFIXES, skill_of
S, pre = sys.argv[1], sys.argv[2]; T = f"{S}/{pre}-tools"
OVX = {l.split()[0] for l in open(T + "/oversize-exceptions.txt") if l.strip() and not l.startswith("#")}
EXC = {l.split()[0] for l in open(T + "/stub-exceptions.txt") if l.strip() and not l.startswith("#")}
sc = {os.path.basename(f)[:-4]: [l.split("\t")[0].strip() for l in open(f) if l.strip()] for f in sorted(glob.glob(f"{S}/{pre}-scopes/*.txt"))}
# scope ファイルは <twin 絶対パス>\t<案 A の担当>\t<案 B>\t<案 C>。担当列が plans.tsv のカテゴリの行と一致することも検査する
from common import plans as _plans, PLANS, EXISTING
PL = _plans(T)
plancol = [(os.path.basename(f)[:-4], l.rstrip("\n").split("\t")) for f in sorted(glob.glob(f"{S}/{pre}-scopes/*.txt")) for l in open(f) if l.strip()]
planbad = [(k, c[0].rsplit("/", 1)[-1]) for k, c in plancol if k not in PL or c[1:] != PL[k]]
# 案ごと・スキルごとのカテゴリ数（上限 22。案 C の gcp-gemini-enterprise-cx は既存のガイドカテゴリ数を足す）・ページ数・行数
per = {}
for k, cols in PL.items():
    for i, sk in enumerate(cols):
        if sk == "-": continue
        r = per.setdefault((PLANS[i], sk), [EXISTING.get(sk, 0) if PLANS[i] == "C" else 0, 0, 0]); r[0] += 1
planover = sorted(k for k, v in per.items() if v[0] > 22)
order = [l.strip()[1:-1] for l in open(T + "/categories.txt") if l.startswith("[")]
allp = [p for v in sc.values() for p in v]
tw = set(os.listdir(f"{S}/{pre}-twin")); dr = set(os.listdir(f"{S}/{pre}-twin-dropped"))
gl = [l.strip() for l in open(f"{S}/{pre}-guides.txt") if l.strip()]; gs = {g.replace("/", "__") + ".md" for g in gl}
cand = {l.strip() for l in open(f"{S}/{pre}-candidates.txt") if l.strip()}
other = {}; srcn = {}
D = "<REPO_ROOT>/_/tools/gcp/durable"
for f in sorted(glob.glob(S + "/*-guides.txt") + glob.glob(D + "/guides/*-guides.txt") + glob.glob(D + "/agent-platform/*-guides.txt") + glob.glob(D + "/data-pipelines/*-guides.txt") + glob.glob(D + "/agent-platform-ml/*-guides.txt") + glob.glob(D + "/ai-apis/*-guides.txt")):
    b = os.path.basename(f)[:-len("-guides.txt")]
    if b == pre: continue
    k = 0
    for l in open(f):
        if l.strip(): other.setdefault(l.strip(), b); k += 1
    srcn[f] = k
for name, tag in (("foundation-paths.txt", "foundation"), ("repo-sources.txt", "repo-skills")):
    k = 0
    for l in open(os.path.dirname(os.path.abspath(__file__)) + "/" + name):
        if l.strip(): other.setdefault(l.strip(), tag); k += 1
    srcn[name] = k
print("other-skill sources (paths loaded):", {os.path.basename(k) if "/" in k else k: v for k, v in srcn.items()}, "total unique", len(other))
clash = sorted((g, other[g]) for g in gl if g in other)
checks = {
    "cats<=22 per plan and skill": not planover, "plans.tsv covers categories": sorted(PL) == sorted(order), "cats==categories.txt": sorted(sc) == sorted(order),
    "no dup": len(allp) == len(set(allp)) == len(gl),
    "scope files in twin dir": all(os.path.isfile(p) and os.path.dirname(p) == f"{S}/{pre}-twin" for p in allp),
    "scopes==guides==twin": {os.path.basename(p) for p in allp} == gs == tw, "twin∩dropped empty": not (tw & dr),
    "guides⊆candidates": set(gl) <= cand, "all guides this skill": all(skill_of(g) == pre for g in gl),
    "no clash with other skills": not clash, "plan columns match plans.tsv": not planbad,
}
cl = {k: sum(n(p) for p in v) for k, v in sc.items()}
bad = [(os.path.basename(p), n(p)) for p in allp if (n(p) <= 25 and os.path.basename(p) not in EXC) or (n(p) > 2570 and os.path.basename(p) not in OVX)]
# カテゴリ単位の例外: <prefix>-tools/cat-oversize-exceptions.txt に載せたカテゴリは、収録しない言語タブ（C++ / C# / Go / Java / PHP / Ruby、langlines.py と同じ判定）を除いた実質行数で 2570 と比べる
import re as _re
def _eff(p):
    L = _re.compile(r"^(#{2,4}) (C\+\+|C#|Go|Java|PHP|Ruby)\s*$"); H = _re.compile(r"^(#{1,6}) "); o = 0; lv = None
    for l in open(p):
        m = L.match(l); h = H.match(l)
        if m: lv = len(m.group(1)); o += 1; continue
        if h and lv is not None and len(h.group(1)) <= lv: lv = None
        if lv is not None: o += 1
    return n(p) - o
CEX = {l.split()[0] for l in open(T + "/cat-oversize-exceptions.txt") if l.strip() and not l.startswith("#")} if os.path.exists(T + "/cat-oversize-exceptions.txt") else set()
# oversize-exceptions.txt にカテゴリ名を書いたものは main が承認したカテゴリ単位の例外（実質行数が 2570 を超えても可）。ページ名（*.md）はページ単位の例外
over = [k for k, v in cl.items() if v > 2570 and k not in OVX and not (k in CEX and sum(_eff(p) for p in sc[k]) <= 2570)]
print("approved category exceptions (raw / effective lines)", {k: (cl[k], sum(_eff(p) for p in sc[k])) for k in OVX if k in sc})
print("category exceptions (effective lines)", {k: sum(_eff(p) for p in sc[k]) for k in CEX if k in sc})
print(pre, checks); print("categories", len(sc), "pages", len(allp), "dropped", len(dr), "total", sum(cl.values()), "max", max(cl.values()), "min", min(cl.values()))
from common import n as _n
for k, v in PL.items():
    for i, sk in enumerate(v):
        if sk != "-" and k in sc: per[(PLANS[i], sk)][1] += len(sc[k]); per[(PLANS[i], sk)][2] += sum(_n(p) for p in sc[k])
print("per plan/skill (categories incl. existing, pages, lines):", {f"{a}:{b}": tuple(v) for (a, b), v in sorted(per.items())}, "over 22", planover)
print("plan column mismatches", planbad[:5]); print("over 2570", over, "stub/oversize selected", bad, "clash", clash)
H = os.path.dirname(os.path.abspath(__file__)); gset = set(gl)
grp = {l.split("\t")[1].strip(): l.split("\t")[0] for l in open(H + "/union-class.tsv") if "\t" in l}
badgrp = sorted((g, grp[g]) for g in gl if grp.get(g) != "core")
nd = [l.split()[3:5] for l in open(H + "/neardup.txt") if l.strip()]
ndsel = sorted(tuple(x) for x in nd if x[0] in gset and x[1] in gset)
import re
hd = {}
for p in allp:
    hs = tuple(re.findall(r"(?m)^## (.+)$", open(p, encoding="utf-8").read()))
    if len(hs) >= 3: hd.setdefault(hs, []).append(os.path.basename(p))
# samehd-exceptions.txt: H2 の並びが同じでも本文は別物のシリーズ（同じ節立てのテンプレート）。1 行 = 許可するグループのファイル名（空白区切り）。
# overlap.py（jaccard >= 0.3 または包含率 >= 0.5）に出ないことを確かめた組だけを載せる（arch で追加）。
SHX = [set(l.split()) for l in open(T + "/samehd-exceptions.txt") if l.strip() and not l.startswith("#")] if os.path.exists(T + "/samehd-exceptions.txt") else []
samehd = [v for v in hd.values() if len(v) > 1 and not any(set(v) <= g for g in SHX)]
p2c = {os.path.basename(p)[:-3].replace("__", "/"): k for k, v in sc.items() for p in v}
mc = []
for l in (open(T + "/must-cover.tsv") if os.path.exists(T + "/must-cover.tsv") else []):
    if l.startswith("#") or not l.strip(): continue
    row, cs, ps = l.rstrip("\n").split("\t")
    if ps == "-": continue
    for p in ps.split():
        if p not in p2c or p2c[p] not in cs.split(): mc.append((row, p, p2c.get(p)))
checks2 = {"only core selected (no copy/partner/stub/jumpstart/index/relnotes/moved/asset)": not badgrp, "no neardup pair selected": not ndsel, "no identical-H2 pair selected": not samehd, "must-cover anchors selected": not mc}
print(checks2, badgrp, ndsel, samehd, mc)
sys.exit(0 if all(checks.values()) and all(checks2.values()) and not bad and not over else 1)
