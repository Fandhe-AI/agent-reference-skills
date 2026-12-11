#!/usr/bin/env python3
"""operation の説明（モデルの documentation）が名指しする `<prefix>:<Action>` のうち、prefix は SAR にあるが action が SAR の
action 表に無いものを数える（2026-12-03、#1791 の Codex P2 = GetPart の `s3:GetIncompleteUpload`。読むだけ）。
gen_ops.desc_actions と同じ正規表現。使い方: python3 -I scan_desc_unknown_actions.py <api-models-aws dir> <sar_full.md>"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from md_ops import load_md

models, full = sys.argv[1:3]
mdp = load_md(full)
SAR = {p: set(s["actions"]) for p, s in mdp.items()}
hits = []
for f in sorted(glob.glob(os.path.join(models, "models", "*", "service", "*", "*.json"))):
    model = f.split(os.sep)[-4]
    for sid, s in json.load(open(f, encoding="utf-8"))["shapes"].items():
        if s.get("type") != "operation":
            continue
        d = s.get("traits", {}).get("smithy.api#documentation", "")
        seen = []
        for p_, a_ in re.findall(r'(?<![A-Za-z0-9:/-])([a-z0-9][a-z0-9-]*):([A-Z][A-Za-z0-9]+)\b', d):
            x = f"{p_}:{a_}"
            if p_ != "aws" and p_ in SAR and a_ not in SAR[p_] and x not in seen:
                seen.append(x)
        for x in seen:
            hits.append((model, sid.split("#")[1], x))
for h in hits:
    print("HIT", *h)
print("TOTAL", len(hits), "operations", len({(m, o) for m, o, _ in hits}), "models", len({m for m, _, _ in hits}))
