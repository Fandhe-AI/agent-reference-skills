#!/usr/bin/env python3
"""smithy.api#examples の文字列値に、HTML の文字実体参照の形のトークン（&name;）が入っている例を数える（2026-12-03、
#1791 の Codex P0 = GetBucketPolicy の `&TCX5-2025-waiver;`。読むだけ）。
使い方: python3 -I scan_example_entities.py <api-models-aws dir>"""
import glob, json, os, re, sys

TOK = re.compile(r"&[A-Za-z][A-Za-z0-9-]*;")
hits = []


def walk(v, path, out):
    if isinstance(v, str):
        for t in TOK.findall(v):
            out.append((path, t))
    elif isinstance(v, dict):
        for k, x in v.items():
            walk(x, f"{path}.{k}", out)
    elif isinstance(v, list):
        for x in v:
            walk(x, path + "[]", out)


for f in sorted(glob.glob(os.path.join(sys.argv[1], "models", "*", "service", "*", "*.json"))):
    model = f.split(os.sep)[-4]
    for sid, s in json.load(open(f, encoding="utf-8"))["shapes"].items():
        for ex in s.get("traits", {}).get("smithy.api#examples", []):
            out = []
            walk({k: ex.get(k) for k in ("input", "output", "error")}, "", out)
            for p, t in out:
                hits.append((model, sid.split("#")[1], ex.get("title", ""), p, t))
for h in hits:
    print("HIT", *h)
print("TOTAL", len(hits))
