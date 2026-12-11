#!/usr/bin/env python3 -I
"""guides-units の row-split（決定 guides v4）を検査する読み取り専用ツール。

各ページの部分（part=k/m、row-split）の input_range を順に並べ、(1) 範囲が隙間・重なり無しで連続すること、
(2) 各部分の行 = 繰り返す見出し行（repeat-header）+ 入力の input_range の行、から見出し行を除いて連結したものが
入力の該当範囲とバイト一致すること、(3) 連結した中の表の行（| で始まる行）が入力の表の行と同じ順で一致すること、
(4) repeat-header が実際に表の見出し行と区切り行を指すこと、を確かめる。あわせて全 unit・全行の上限を確かめる。
Usage: python3 -I verify_row_split.py <units_dir>
"""
import collections
import csv
import glob
import os
import re
import sys

PR_LINES, PR_BYTES, PAGE_LINES, PAGE_BYTES = 4350, 328000, 1500, 100000


def main():
    d = sys.argv[1]
    ng = []
    pages = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(d, "aws-*.tsv"))):
        for x in csv.DictReader(open(f, encoding="utf-8"), delimiter="\t"):
            if int(x["est_lines"]) > PAGE_LINES or int(x["est_bytes"]) > PAGE_BYTES:
                ng.append(f"page over cap: {os.path.basename(f)} {x['target_path']} {x['est_lines']} / {x['est_bytes']}")
            if "oversized-part" in x["flags"]:
                ng.append(f"oversized-part flag: {x['target_path']}")
            if "row-split" in x["flags"].split():
                pages[(x["input_path"], x["url"])].append((os.path.basename(f)[:-4], x))
    for u in csv.DictReader(open(os.path.join(d, "_units.tsv"), encoding="utf-8"), delimiter="\t"):
        if int(u["est_lines"]) > PR_LINES or int(u["est_bytes"]) > PR_BYTES:
            ng.append(f"unit over cap: {u['unit']} {u['est_lines']} / {u['est_bytes']}")
    for (ip, url), parts in sorted(pages.items()):
        src = open(ip, encoding="utf-8").read().split("\n")
        parts.sort(key=lambda t: int(re.search(r"part=(\d+)/", t[1]["flags"]).group(1)))
        m = {re.search(r"part=\d+/(\d+)", x["flags"]).group(1) for _, x in parts}
        if len(m) != 1 or int(m.pop()) != len(parts):
            ng.append(f"{url}: part count mismatch")
        rng = [tuple(int(v) for v in x["input_range"].split("-")) for _, x in parts]
        for (a, b), (c, _) in zip(rng, rng[1:]):
            if c != b + 1:
                ng.append(f"{url}: gap/overlap between {b} and {c}")
        body, rows_out = [], []
        for (u, x), (a, b) in zip(parts, rng):
            hm = re.search(r"repeat-header=(\d+)-(\d+)", x["flags"])
            part_lines = []
            if hm:
                h1, h2 = int(hm.group(1)), int(hm.group(2))
                if not (src[h1 - 1].lstrip().startswith("|") and re.match(r"^\s*\|[\s:|-]+\|?\s*$", src[h2 - 1])):
                    ng.append(f"{url}: repeat-header {h1}-{h2} is not a table header + separator")
                if not (h2 < a and all(src[k - 1].lstrip().startswith("|") for k in range(h1, a))):
                    ng.append(f"{url}: part starting at {a} is not inside the table of header {h1}")
                part_lines += src[h1 - 1:h2]
            part_lines += src[a - 1:b]
            body += part_lines[(h2 - h1 + 1) if hm else 0:]
            rows_out += [ln for ln in part_lines[(h2 - h1 + 1) if hm else 0:] if ln.lstrip().startswith("|")]
        a0, b0 = rng[0][0], rng[-1][1]
        if body != src[a0 - 1:b0]:
            ng.append(f"{url}: concatenated parts != source lines {a0}-{b0}")
        src_rows = [ln for ln in src[a0 - 1:b0] if ln.lstrip().startswith("|")]
        ok = rows_out == src_rows
        if not ok:
            ng.append(f"{url}: table rows differ")
        units = sorted({u for u, _ in parts}, key=lambda s: (s.rsplit('-', 1)[0], int(s.rsplit('-', 1)[1])))
        print(f"{os.path.basename(ip)}\tlines {a0}-{b0}\tparts {len(parts)}\ttable_rows {len(src_rows)}\t"
              f"rows_equal {ok}\tmax_part_est {max(int(x['est_lines']) for _, x in parts)} lines / "
              f"{max(int(x['est_bytes']) for _, x in parts)} B\tunits {','.join(units)}")
    for x in ng:
        print("NG", x)
    print("findings", len(ng))
    sys.exit(1 if ng else 0)


if __name__ == "__main__":
    main()
