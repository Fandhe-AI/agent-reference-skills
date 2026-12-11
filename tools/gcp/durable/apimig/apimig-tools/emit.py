"""Usage: python3 -I emit.py <scratch gcp dir> <prefix>
-> <prefix>-candidates.txt / -guides.txt / -twin/ / -twin-dropped/ / -twin-failed.txt / -scopes/*.txt を
<prefix>-tools/categories.txt とプール（apimig-pool/ の cand-twin・extra-out・depr-cand）。scope の各行は <twin 絶対パス>\t<担当スキル>（plans.tsv のそのカテゴリの行。案 A / B / C の 3 列、未決定）から生成。出力先のディレクトリが既にあれば失敗する（消して作り直さない）。候補・取得失敗は common.skill_of で振り分ける。"""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import POOL, H, pool, cats, p2f, f2p, skill_of
from common import plans
PL = plans()
S, pre = sys.argv[1], sys.argv[2]; allf = pool(); order, res = cats(S, pre)
mine = {f: src for f, src in allf.items() if skill_of(f2p(f)) == pre}
for d in ("twin", "twin-dropped", "scopes"): os.makedirs(f"{S}/{pre}-{d}")
sel = []
for c in order:
    with open(f"{S}/{pre}-scopes/{c}.txt", "w") as o:
        for p in res[c]:
            f = p2f(p); shutil.copy2(mine[f], f"{S}/{pre}-twin/{f}")
            o.write("\t".join([f"{S}/{pre}-twin/{f}"] + PL[c]) + "\n"); sel.append(p)
open(f"{S}/{pre}-guides.txt", "w").write("\n".join(sel) + "\n")
selset = {p2f(p) for p in sel}
for f, src in mine.items():
    if f not in selset: shutil.copy2(src, f"{S}/{pre}-twin-dropped/{f}")
# 候補 = ナビ ∪ sitemap のコア（all-candidates.txt。旧パス・HTML 404 の stale twin を除く）+ sitemap / ナビ外の追加（extra.txt）+ 廃止告知の確認用（depr-out）
cand = [l.strip() for l in open(H + "/all-candidates.txt") if l.strip()]
if os.path.exists(f"{H}/extra.txt"): cand += [l.strip() for l in open(f"{H}/extra.txt") if l.strip()]
cand += [f2p(f) for f in sorted(os.listdir(POOL + "/depr-cand")) if f.endswith(".md")]
cand = sorted({p for p in cand if skill_of(p) == pre})
open(f"{S}/{pre}-candidates.txt", "w").write("\n".join(cand) + "\n")
tw = {l.split()[0]: l.split()[1] for l in open(f"{H}/failed-main.txt") if l.strip()}
moved = {l.split("\t")[0] for l in open(f"{H}/moved.tsv") if l.strip()}
fails = sorted((p, r) for p, r in (l.split() for l in open(f"{H}/probe-all.txt") if l.strip()) if skill_of(p) == pre and p not in moved and p in tw)
with open(f"{S}/{pre}-twin-failed.txt", "w") as o:
    o.write("# twin を取得できなかった候補（再試行後も）。twin= は .md.txt の HTTP コード、html= は HTML の HTTP コードと解決先（apimig-tools/failed-main.txt・probe-all.txt）。旧パス（apimig-tools/moved.tsv）は候補から外し、ここには載せない\n")
    for p, r in fails: o.write(f"{p} twin={tw.get(p, '?')} html={r}\n")
print(pre, "candidates", len(cand), "selected", len(sel), "dropped", len(mine) - len(selset), "fetched", len(mine), "failed", len(fails))
