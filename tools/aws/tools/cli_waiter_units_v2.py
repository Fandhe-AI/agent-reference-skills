#!/usr/bin/env python3 -I
"""cli-waiters の PR 単位を詰め直す（2026-12-02、v2）。out/cli-waiters/_units.tsv（v1）は変えず、
out/cli-waiters/units-v2/_units.tsv に同じ列（unit pages lines bytes files）で書く。

v1 はページと README の行だけで 4,350 行まで詰めたため、cli-waiters-1 に LICENSE.md（LICENSE.draft.md、325 行）と
部分版 SKILL.md が加わると PR の上限（4,500 行 / 340,000 B）を超えた。v2 は unit_tree.py build が書くファイルを
実ファイルから数える: ページ（gen_cli_waiters.py の生成物）、README（最初の unit は見出し部分 + 行、以後は行だけ）、
LICENSE.md（最初の unit だけ）、SKILL.md の見込み 150 行 / 12,000 B（全 unit）。上限は 4,350 行 / 328,000 B
（guide_units.py と同じ。git diff のバイトは本文 + 1 行 1 B の '+' + 1 ファイル 300 B の見出しで見積もる）。
ページの順は v1（_pages.tsv）のまま。
Usage: python3 -I cli_waiter_units_v2.py <A>
"""
import os
import sys

CAP_L, CAP_B = 4350, 328000
SKILL_L, SKILL_B = 150, 12000
FILE_HDR_B = 300


def cost(path):
    t = open(path, encoding="utf-8").read()
    n = t.count("\n")
    return n, len(t.encode("utf-8")) + n + FILE_HDR_B


def main():
    A = sys.argv[1]
    W = os.path.join(A, "out", "cli-waiters")
    D = os.path.join(W, "skills", "aws-cli", "references", "cli-waiters")
    pages = [l.split("\t")[0] for l in open(os.path.join(W, "_pages.tsv"), encoding="utf-8").read().split("\n")[1:] if l]
    readme = open(os.path.join(D, "README.md"), encoding="utf-8").read().split("\n")
    row = {}
    for l in readme:
        for f in pages:
            if f"](./{f})" in l:
                row[f] = (1, len(l.encode("utf-8")) + 2)
    assert len(row) == len(pages), (len(row), len(pages))
    hdr_l = sum(1 for l in readme[:-1] if not any(f"](./{f})" in l for f in pages))
    hdr_b = sum(len(l.encode("utf-8")) + 2 for l in readme if not any(f"](./{f})" in l for f in pages)) + FILE_HDR_B
    lic_l, lic_b = cost(os.path.join(A, "LICENSE.draft.md"))
    units, cur = [], []

    def total(us, first):
        l = SKILL_L + sum(cost(os.path.join(D, f))[0] + row[f][0] for f in us)
        b = SKILL_B + FILE_HDR_B + sum(cost(os.path.join(D, f))[1] + row[f][1] for f in us)
        if first:
            l, b = l + lic_l + hdr_l, b + lic_b + hdr_b
        return l, b

    for f in pages:
        first = not units
        l, b = total(cur + [f], first)
        if cur and (l > CAP_L or b > CAP_B):
            units.append(cur)
            cur = []
        cur.append(f)
    if cur:
        units.append(cur)
    out = os.path.join(W, "units-v2")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "_units.tsv"), "w", encoding="utf-8") as fh:
        fh.write("unit\tpages\tlines\tbytes\tfiles\n")
        for i, u in enumerate(units, 1):
            l, b = total(u, i == 1)
            assert l <= CAP_L and b <= CAP_B, (i, l, b)
            fh.write(f"cli-waiters-{i}\t{len(u)}\t{l}\t{b}\t{' '.join(u)}\n")
            print(f"cli-waiters-{i}", len(u), l, b, sep="\t")
    print("units", len(units), "pages", sum(len(u) for u in units), "license", lic_l, lic_b, "readme_header", hdr_l, hdr_b)


if __name__ == "__main__":
    main()
