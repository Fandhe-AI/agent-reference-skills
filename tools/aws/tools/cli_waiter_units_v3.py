#!/usr/bin/env python3
"""cli-waiters の PR 単位 v3（2026-12-03、#1769 の Codex P1 = Options / Props を表に、で作り直した cli-waiters-v10 用）。

使い方: python3 -I cli_waiter_units_v3.py <waiters out dir（$A/out/cli-waiters-v10）> <units-v2 の _units.tsv> <main の skills dir（読むだけ）>
- cli-waiters-1〜8 は units-v2 と同じページの割り当て（1〜4 はマージ済み、5 は #1769）。
- main に入った ec2-1〜6（unit 3・4、#1767 / #1768）は Options / Props が散文のままなので、表にしたページへの差し替えを
  cli-waiters-9〜11 に 2 ページずつ入れる（unit_tree.py build は既存ページを MODIFIED として置き換える）。
- lines / bytes の列: 新しいページは全行とバイト、main にあって内容の違うページは unified diff の +/- 行数と diff のバイト数
  （README・LICENSE・SKILL は含まない。実際の大きさは unit_tree.py check の git diff で測る）。
出力: <waiters out dir>/units-v3/_units.tsv（列は units-v2 と同じ unit pages lines bytes files）。既にあれば止める。"""
import csv, difflib, os, sys

W, OLD, MAIN = sys.argv[1:4]
D = os.path.join(W, "skills", "aws-cli", "references", "cli-waiters")
M = os.path.join(MAIN, "aws-cli", "references", "cli-waiters")
out = os.path.join(W, "units-v3", "_units.tsv")
if os.path.exists(out):
    raise SystemExit(f"{out} exists; not overwritten")
rows = [(r["unit"], r["files"].split()) for r in csv.DictReader(open(OLD, encoding="utf-8"), delimiter="\t")]
rows += [("cli-waiters-9", ["ec2-1.md", "ec2-2.md"]), ("cli-waiters-10", ["ec2-3.md", "ec2-4.md"]),
         ("cli-waiters-11", ["ec2-5.md", "ec2-6.md"])]
seen = [f for _, fs in rows[:8] for f in fs]
pages = sorted(f for f in os.listdir(D) if f.endswith(".md") and f != "README.md")
if sorted(seen) != pages:
    raise SystemExit(f"units 1-8 do not cover the pages exactly: {sorted(set(pages) ^ set(seen))}")


def cost(f):
    new = open(os.path.join(D, f), encoding="utf-8").read()
    mp = os.path.join(M, f)
    if not os.path.exists(mp):
        return new.count("\n"), len(new.encode()), "new"
    old = open(mp, encoding="utf-8").read()
    if old == new:
        return 0, 0, "same"
    d = list(difflib.unified_diff(old.split("\n"), new.split("\n"), lineterm=""))
    return sum(1 for l in d[2:] if l[:1] in "+-"), len("\n".join(d).encode()), "refresh"


os.makedirs(os.path.dirname(out))
with open(out, "w", encoding="utf-8") as fh:
    fh.write("unit\tpages\tlines\tbytes\tfiles\n")
    for u, fs in rows:
        c = [cost(f) for f in fs]
        l, b = sum(x[0] for x in c), sum(x[1] for x in c)
        kinds = sorted(set(x[2] for x in c))
        fh.write(f"{u}\t{len(fs)}\t{l}\t{b}\t{' '.join(fs)}\n")
        print(u, len(fs), l, b, ",".join(kinds), sep="\t")
