#!/usr/bin/env python3 -I
"""API Reference の full.md をストリームで読み、"Constraints (AI generated)" 節の出現数と所属 operation を数える（0-3 の実測用）。

full.md 本体は保存しない（Phase 0 は mirroring しない方針）。節の本文だけを最大 40 行ずつ out_dir に書き出し、
扱いの判断材料にする。full.md では見出しレベルが 1 段下がる（ページ H1 → "## "、節 H2 → "#### " 等）ため、
見出しレベルではなく文字列で判定し、直前の "## " 見出しを operation 名とみなす。

Usage: python3 -I a_scan_ai_sections.py <urls.txt> <out.tsv> <excerpt_dir> [parallel=4] [regex]
  regex: 既定は "Constraints (AI generated)" の固定文字列。AI 生成の告知文の別表記も拾うときに指定する。
out.tsv: url, status, ai_sections, operations_with_ai(;区切り), see_also_count
"""
import concurrent.futures as cf
import os
import re
import sys
import time
import urllib.request

UA = "Mozilla/5.0 (docs-research)"
AI = "Constraints (AI generated)"
AI_RX = re.compile(re.escape(AI))


def scan(url, excerpt_dir):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    ops, n, see_also, cur = [], 0, 0, ""
    grab, buf = 0, []
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            status = r.status
            for raw in r:
                ln = raw.decode("utf-8", "replace").rstrip("\n")
                if ln.startswith("## "):
                    cur = ln[3:].strip()
                if re.match(r"^#+ See Also\s*$", ln):
                    see_also += 1
                if grab:
                    buf.append(ln)
                    grab -= 1
                if AI_RX.search(ln):
                    n += 1
                    ops.append(cur)
                    buf.append(f"=== {url} :: {cur}")
                    buf.append(ln)
                    grab = 40
    except urllib.error.HTTPError as e:
        return (url, e.code, 0, "", 0)
    except Exception as e:  # 接続エラーは status=0 で記録し、後で再試行対象にする
        return (url, 0, 0, type(e).__name__, 0)
    if buf:
        name = url.split("://", 1)[1].replace("/", "__") + ".ai.txt"
        with open(os.path.join(excerpt_dir, name), "w", encoding="utf-8") as f:
            f.write("\n".join(buf) + "\n")
    return (url, status, n, ";".join(ops), see_also)


def main():
    urls_file, out, ex_dir = sys.argv[1:4]
    par = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    global AI_RX
    if len(sys.argv) > 5:
        AI_RX = re.compile(sys.argv[5], re.I)
    os.makedirs(ex_dir, exist_ok=True)
    urls = [u.strip() for u in open(urls_file, encoding="utf-8") if u.strip()]
    t0 = time.time()
    res = []
    with cf.ThreadPoolExecutor(par) as ex:
        futs = []
        for u in urls:
            futs.append(ex.submit(scan, u, ex_dir))
            time.sleep(1.0 / par)
        for f in futs:
            res.append(f.result())
    with open(out, "w", encoding="utf-8") as f:
        f.write("url\tstatus\tai_sections\toperations_with_ai\tsee_also_count\n")
        for r in res:
            f.write("\t".join(str(x) for x in r) + "\n")
    tot = sum(r[2] for r in res)
    print(f"guides={len(res)} with_ai={sum(1 for r in res if r[2])} ai_sections={tot} "
          f"see_also_total={sum(r[4] for r in res)} errors={sum(1 for r in res if r[1] != 200)} "
          f"elapsed={time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
