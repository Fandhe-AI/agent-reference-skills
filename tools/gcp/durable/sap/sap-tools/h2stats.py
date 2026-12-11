"""usage: python3 -I h2stats.py <twin-dir> <slugA> <slugB> -> H2 を対応付け、H2 ごとに A 行 / B 行 / 共通 block / A のみ / B のみ を出す（タブ区切り）"""
import sys, os, re, difflib
from collections import Counter
TW, A, B = sys.argv[1:4]
OS = re.compile(r"\b(sles|suse linux enterprise server|suse|rhel|red hat enterprise linux|red hat|redhat|crm|pcs|crmsh|zypper|yum|dnf)\b", re.I)
def norm(h): return re.sub(r"\s+", " ", OS.sub("OS", h.lower())).replace("optional: ", "").replace(" your ", " the ").strip(" `")
def secs(s):
    out = [["(intro)", [], []]]; inside = False; cur = None
    for l in s.split("\n"):
        if re.match(r"^[ \t]*(```|~~~)", l):
            if cur is None: cur = []
            else: out[-1][2].append("\n".join(x.strip() for x in cur).strip()); cur = None
            out[-1][1].append(l); continue
        if cur is not None: cur.append(l); out[-1][1].append(l); continue
        m = re.match(r"^## (.+)$", l)
        if m: out.append([m.group(1).strip(), [], []])
        out[-1][1].append(l)
    return out
def load(s): return open(os.path.join(TW, "sap__docs__" + s + ".md"), encoding="utf-8").read()
sa, sb = secs(load(A)), secs(load(B))
# 名前（OS 語を正規化）で対応付ける。順序が違っても同名の H2 を同じ行に置く。A の順に並べ、B にしか無い H2 は B の位置の直後に置く
nb = [norm(x[0]) for x in sb]; used = set(); pairs = []
for a in sa:
    j = next((j for j, x in enumerate(nb) if x == norm(a[0]) and j not in used), None)
    if j is not None: used.add(j)
    pairs.append((a, sb[j] if j is not None else None))
for j, b in enumerate(sb):
    if j in used: continue
    prev = max([k for k, (a, bb) in enumerate(pairs) if bb is not None and sb.index(bb) < j], default=-1)
    pairs.insert(prev + 1, (None, b))
print("#\tA H2\tB H2\tA lines\tB lines\tboth\tonlyA\tonlyB")
n = 0
for a, b in pairs:
    n += 1
    ca = Counter(a[2]) if a else Counter(); cb = Counter(b[2]) if b else Counter(); both = sum((ca & cb).values())
    print(f"{n}\t{a[0] if a else '—'}\t{b[0] if b else '—'}\t{len(a[1]) if a else 0}\t{len(b[1]) if b else 0}\t{both}\t{sum(ca.values())-both}\t{sum(cb.values())-both}")
