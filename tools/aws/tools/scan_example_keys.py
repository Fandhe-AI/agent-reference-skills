#!/usr/bin/env python3
"""smithy.api#examples の input / output のキーが、その operation の input / output シェイプ（入れ子の structure / list /
map も辿る）に無い例を数える（2026-12-03、#1796 の Codex P0 = 応答例のキーが output shape に無い型の走査。読むだけ）。
使い方: python3 -I scan_example_keys.py <api-models-aws dir> [--list <model>]
出力: モデルごとの件数（例の数・キーの不一致の数）と、--list のモデルは不一致の一覧。"""
import glob, json, os, sys

root = sys.argv[1]
LIST = sys.argv[sys.argv.index("--list") + 1] if "--list" in sys.argv else None


def walk(sh, tid, val, path, out):
    s = sh.get(tid)
    if s is None or val is None:
        return
    t = s.get("type")
    if t in ("structure", "union") and isinstance(val, dict):
        mem = s.get("members", {})
        for k, v in val.items():
            if k not in mem:
                out.append(f"{path}.{k}")
            else:
                walk(sh, mem[k]["target"], v, f"{path}.{k}", out)
    elif t in ("list", "set") and isinstance(val, list):
        for v in val:
            walk(sh, s["member"]["target"], v, path + "[]", out)
    elif t == "map" and isinstance(val, dict):
        for k, v in val.items():
            walk(sh, s["value"]["target"], v, path + "{}", out)


tot = {"models": 0, "examples": 0, "bad_examples": 0, "bad_keys": 0}
rows = []
for f in sorted(glob.glob(os.path.join(root, "models", "*", "service", "*", "*.json"))):
    model = f.split(os.sep)[-4]
    sh = json.load(open(f, encoding="utf-8"))["shapes"]
    tot["models"] += 1
    ne = nb = nk = 0
    det = []
    for sid, s in sh.items():
        if s.get("type") != "operation":
            continue
        for ex in s.get("traits", {}).get("smithy.api#examples", []):
            ne += 1
            bad = []
            for side in ("input", "output"):
                if side in ex and side in s:
                    walk(sh, s[side]["target"], ex[side], side, bad)
                elif side in ex and ex[side] and side not in s:
                    bad.append(f"{side} (operation has no {side})")
            if bad:
                nb += 1
                nk += len(bad)
                det.append((sid.split("#")[1], ex.get("title", ""), bad))
    tot["examples"] += ne; tot["bad_examples"] += nb; tot["bad_keys"] += nk
    if nb:
        rows.append((model, ne, nb, nk))
    if LIST and model == LIST:
        for d in det:
            print("LIST", *d)
for r in rows:
    print("MODEL", *r)
print("TOTAL", tot, "models with mismatches", len(rows))
