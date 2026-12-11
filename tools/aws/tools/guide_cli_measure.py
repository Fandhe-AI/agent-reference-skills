#!/usr/bin/env python3 -I
"""AWS CLI v2 command reference の「モデルに無いコマンド」（cli-hand-commands.tsv の 209 行 = 197 コマンド + 12 名前空間の索引）
の twin を数える（brief-guides.md task 4a、2026-12-02）。

`wait` / `wizard` / `generate` 等のグループは `<cmd>/index.md` に「Available Commands」のリンクがあり、サブコマンドは別ページ。
list: グループのサブコマンドの URL を書き出す（取得は a_fetch_urls.py）。
measure: 取得済みの全ページ（グループ索引・サブコマンド）の行・バイト・fence 数を、行の kind / 名前空間ごとに集計する。
入力は信頼しないデータ（読むだけ）。
Usage: python3 -I guide_cli_measure.py list <cli_dir>      → <cli_dir>/sub-urls.txt
       python3 -I guide_cli_measure.py measure <cli_dir>   → <cli_dir>/cli-measure.tsv と集計
"""
import collections
import csv
import os
import re
import sys

REF = "https://docs.aws.amazon.com/cli/latest/reference/"


def raw_name(u):
    return u.split("://", 1)[1].replace("/", "__")


def logs(d):
    out = {}
    for fn in ("fetch-log.tsv", "fetch-log-retry.tsv", "fetch-log-sub.tsv"):
        p = os.path.join(d, fn)
        if os.path.exists(p):
            for r in csv.reader(open(p, encoding="utf-8"), delimiter="\t"):
                if len(r) > 2 and r[1] == "200":
                    out[r[0]] = os.path.join(d, "raw", raw_name(r[0]))
    return out


def subs(text, url):
    if "## Available Commands" not in text:
        return []
    sec = text.split("## Available Commands", 1)[1].split("\n## ", 1)[0]
    base = url.rsplit("/", 1)[0] + "/"
    return [base + h for h in re.findall(r"\]\(([a-z0-9-]+(?:/index)?\.md)\)", sec)]


def main():
    sub, d = sys.argv[1], sys.argv[2]
    rows = list(csv.DictReader(open(os.path.join(d, "cli-hand-commands.tsv"), encoding="utf-8"), delimiter="\t"))
    got = logs(d)

    def page_of(u):
        if u in got:
            return u
        u2 = u[:-3] + "/index.md"
        return u2 if u2 in got else None

    if sub == "list":
        out = []
        for r in rows:
            u = page_of(r["url"])
            if u and u.endswith("/index.md") and r["kind"] != "namespace-index":
                out += subs(open(got[u], encoding="utf-8").read(), u)
        out = list(dict.fromkeys(out))
        open(os.path.join(d, "sub-urls.txt"), "w").write("\n".join(out) + "\n")
        print("subcommand urls", len(out))
        return 0
    res = []
    for r in rows:
        u = page_of(r["url"])
        if not u:
            res.append(dict(r, page=r["url"], role="missing", lines=0, bytes=0, fences=0))
            continue
        t = open(got[u], encoding="utf-8").read()
        role = "index" if u.endswith("/index.md") else "command"
        res.append(dict(r, page=u, role=role, lines=t.count("\n"), bytes=len(t.encode()), fences=len(re.findall(r"^```", t, re.M)) // 2))
        if role == "index" and r["kind"] != "namespace-index":
            for s in subs(t, u):
                if s in got:
                    ts = open(got[s], encoding="utf-8").read()
                    res.append(dict(r, page=s, role="subcommand", lines=ts.count("\n"), bytes=len(ts.encode()),
                                    fences=len(re.findall(r"^```", ts, re.M)) // 2))
                else:
                    res.append(dict(r, page=s, role="subcommand-missing", lines=0, bytes=0, fences=0))
    cols = list(rows[0].keys()) + ["page", "role", "lines", "bytes", "fences"]
    with open(os.path.join(d, "cli-measure.tsv"), "w", encoding="utf-8") as f:
        f.write("\t".join(cols) + "\n")
        for x in res:
            f.write("\t".join(str(x[c]) for c in cols) + "\n")
    agg = collections.defaultdict(lambda: [0, 0, 0, 0])
    for x in res:
        k = (x["kind"], x["role"])
        agg[k][0] += 1
        agg[k][1] += int(x["lines"])
        agg[k][2] += int(x["bytes"])
        agg[k][3] += int(x["fences"]) == 0
    for k, v in sorted(agg.items()):
        print(k, "pages", v[0], "lines", v[1], "bytes", v[2], "no-fence", v[3])
    tl = sum(int(x["lines"]) for x in res)
    tb = sum(int(x["bytes"]) for x in res)
    print("TOTAL pages", len(res), "lines", tl, "bytes", tb)
    return 0


if __name__ == "__main__":
    sys.exit(main())
