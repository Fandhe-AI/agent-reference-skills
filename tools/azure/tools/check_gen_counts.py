"""機械生成ページの中身の件数を Phase 0 の棚卸し（生成器とは別に作った data/az_commands.tsv）と突き合わせる（見出しの有無だけを
見る check_coverage.py の補い）。az: コマンドごとのパラメーター行数と例の数（コア / 拡張の版ごと）の合計。
グループが複数スキルに共有されていても 1 回だけ数える（最初に見つかったスキルのページで数える）。

Usage: python3 -I check_gen_counts.py GEN_ROOT DATA_DIR
終了コード: 不一致があれば 1。
"""
import collections
import csv
import glob
import os
import re
import sys


def main():
    gen, data = sys.argv[1:3]
    exp_p, exp_e = collections.Counter(), collections.Counter()
    for r in csv.DictReader(open(os.path.join(data, "az_commands.tsv"), encoding="utf-8"), delimiter="\t"):
        exp_p[r["command"]] += int(r["n_params"])
        exp_e[r["command"]] += int(r["n_examples"])
    got_p, got_e = collections.Counter(), collections.Counter()
    seen_groups = set()
    for gdir in sorted(glob.glob(os.path.join(gen, "azure-*", "references", "cli", "*"))):
        if not os.path.isdir(gdir) or os.path.basename(gdir) in seen_groups:
            continue
        seen_groups.add(os.path.basename(gdir))
        for p in glob.glob(os.path.join(gdir, "*.md")):
            if os.path.basename(p) == "README.md":
                continue
            t = open(p, encoding="utf-8").read()
            body = t.split("\n## Options / Props\n", 1)[-1].split("\n## Notes\n", 1)[0]
            for sec in re.split(r"^### ", body, flags=re.M)[1:]:
                name = sec.split("\n", 1)[0].strip()
                # パラメーター表の行（見出し・区切りを除く）。グローバル引数の表は Signature / Usage にあり、ここには無い
                rows = [l for l in sec.split("\n") if l.startswith("| `")]
                got_p[name] += len(rows)
                got_e[name] += sec.count("```azurecli")
    cmds = set(got_p) | set(got_e)
    bad = [(c, exp_p[c], got_p[c], exp_e[c], got_e[c]) for c in sorted(cmds) if exp_p[c] != got_p[c] or exp_e[c] != got_e[c]]
    print(f"az commands checked {len(cmds)} params expected {sum(exp_p[c] for c in cmds)} got {sum(got_p.values())} "
          f"examples expected {sum(exp_e[c] for c in cmds)} got {sum(got_e.values())} mismatches {len(bad)}")
    for b in bad[:20]:
        print("  MISMATCH", b)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
