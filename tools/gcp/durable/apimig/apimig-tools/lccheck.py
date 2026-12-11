"""Usage: python3 -I lccheck.py <lifecycle.json> <dir>... -> 各エントリの quote と notes 内の \"...\" 引用（15 字以上）が、保存した twin（*.md）か HTML 本文のテキスト（*.txt、htmltext.py の出力）に
そのまま含まれるかを照合する。HTML の表は htmltext.py でセルが改行に分かれるため、表の行（| で始まる引用）は | と空白を外して連結した形でも探す。"""
import json, os, re, sys
L = json.load(open(sys.argv[1])); txt = []
for d in sys.argv[2:]:
    for f in os.listdir(d):
        if f.endswith((".md", ".txt")): txt.append(open(os.path.join(d, f), encoding="utf-8").read())
blob = "\n".join(txt); flat = re.sub(r"\s+", " ", blob); flat2 = re.sub(r"[|\s]+", " ", blob)
bad = 0
for e in L:
    qs = [e["quote"]] + [q for q in re.findall(r'"([^"]{15,})"', e.get("notes", "")) ]
    for q in qs:
        ok = q in blob or re.sub(r"\s+", " ", q) in flat or re.sub(r"[|\s]+", " ", q).strip() in flat2
        if not ok: bad += 1
        print("OK " if ok else "NG ", e["svc"], q[:110])
print("mismatch", bad)
