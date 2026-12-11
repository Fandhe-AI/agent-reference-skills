#!/usr/bin/env python3 -I
"""learn の Markdown 本文と HTML 版で、コードブロックの中身（行数と正規化テキスト）を順に突き合わせる（Azure Phase 0 part A, item 1）。

構造数（a_md_html_parity.py）が一致しても、コード内の改行が落ちる事例（REST 例の Go コードが 1 行に潰れる）を
検出するための計測器。HTML の <pre><code> と Markdown の ``` フェンスを出現順に対応させ、
空白をすべて除いたテキストが一致するか、行数が一致するかを数える。

Usage: python3 -I a_code_parity.py <md_dir> <html_dir> <out.tsv>
out.tsv: page, md_blocks, html_blocks, text_equal, lines_equal, collapsed (テキストは同じで md の行数が少ない), nonblank_merged (非空行が結合された = 実害), examples
"""
import html as H
import os
import re
import sys


def md_blocks(text):
    if text.startswith("---\n"):
        e = text.find("\n---\n", 4)
        text = text[e + 5:] if e != -1 else text
    out, cur, fence = [], None, None
    for ln in text.split("\n"):
        s = ln.strip()
        if cur is None and (s.startswith("```") or s.startswith("~~~")):
            cur, fence = [], s[:3]
            continue
        if cur is not None and s.startswith(fence) and s.strip(fence[0]) == "":
            out.append("\n".join(cur))
            cur = None
            continue
        if cur is not None:
            cur.append(ln)
    return out


def html_blocks(text):
    m = re.search(r"<main[^>]*>(.*)</main>", text, re.S)
    b = m.group(1) if m else text
    out = []
    for m in re.finditer(r"<pre[^>]*>(.*?)</pre>", b, re.S):
        c = re.sub(r"<[^>]+>", "", m.group(1))
        out.append(H.unescape(c).strip("\n"))
    return out


def squash(s):
    return re.sub(r"\s+", "", s)


def main():
    md_dir, html_dir, out = sys.argv[1:4]
    rows = []
    for fn in sorted(os.listdir(md_dir)):
        if not fn.endswith(".md"):
            continue
        hp = os.path.join(html_dir, fn[:-3] + ".html")
        if not os.path.exists(hp):
            continue
        mb = md_blocks(open(os.path.join(md_dir, fn), encoding="utf-8").read())
        hb = html_blocks(open(hp, encoding="utf-8").read())
        # md 側を順に、テキストが一致する html 側ブロックへ貪欲に対応させる
        hs = [squash(x) for x in hb]
        used = set()
        teq = leq = coll = merged = 0
        ex = []
        for m in mb:
            sm = squash(m)
            j = next((k for k, x in enumerate(hs) if k not in used and x == sm), None)
            if j is None:
                continue
            used.add(j)
            teq += 1
            ml = len(m.strip("\n").split("\n"))
            hl = len(hb[j].strip("\n").split("\n"))
            if ml == hl:
                leq += 1
            elif ml < hl:
                coll += 1
                # 空行の連続が 1 行に畳まれただけか、非空行どうしが結合されたか（実害）を分ける
                mn = sum(1 for x in m.split("\n") if x.strip())
                hn = sum(1 for x in hb[j].split("\n") if x.strip())
                if mn < hn:
                    merged += 1
                if len(ex) < 2:
                    ex.append(f"md{ml}/html{hl}:{m.strip()[:50]!r}")
        rows.append((fn[:-3], len(mb), len(hb), teq, leq, coll, merged, " | ".join(ex)))
    with open(out, "w", encoding="utf-8") as f:
        f.write("page\tmd_blocks\thtml_blocks\ttext_equal\tlines_equal\tcollapsed\tnonblank_merged\texamples\n")
        for r in rows:
            f.write("\t".join(str(x) for x in r) + "\n")
    print("pages=%d md_blocks=%d html_blocks=%d text_equal=%d lines_equal=%d collapsed=%d nonblank_merged=%d pages_with_merged=%d" % (
        len(rows), sum(r[1] for r in rows), sum(r[2] for r in rows), sum(r[3] for r in rows),
        sum(r[4] for r in rows), sum(r[5] for r in rows), sum(r[6] for r in rows), sum(1 for r in rows if r[6])))


if __name__ == "__main__":
    main()
