#!/usr/bin/env python3 -I
"""HTML 版と .md twin の Note / Important / Warning ブロックを突き合わせ、twin で本文・ラベルが残るかを数える（0-1 の HTML と MD の差分の実測）。

twin を verbatim 転記の一次ソースにしてよいかの判断材料。HTML の awsdocs-note ブロックごとに、種別（class）、
置かれた場所（table / dl / list / top）、本文が twin に残るか、本文の直前 300 字以内にラベル（**Note** 等）があるかを記録する。
Usage: python3 -I a_note_parity.py <html_dir> <md_dir> <out.tsv>
html_dir の <name>.html と md_dir の <name>.md を対で読む。
"""
import html as H
import os
import re
import sys
from collections import Counter

BLOCK = re.compile(r'<div class="awsdocs-note( awsdocs-(important|warning|tip|caution))?"')
TEXT = re.compile(r'<div class="awsdocs-note-text">(.*?)</div>', re.S)
LABEL = re.compile(r"\*\*(Note|Important|Warning|Tip|Caution)\*\*")


def norm(s):
    # タグ・バッククォート・強調記号・空白差を落として本文だけで照合する
    s = re.sub(r"\]\([^)\s]*\)", "]", s)  # Markdown リンクの URL 部分（HTML 側には無い）
    s = H.unescape(re.sub(r"<[^>]+>", " ", s))
    s = re.sub(r"\\([!#*_\[\](){}.+-])", r"\1", s)  # twin の Markdown エスケープ（`\!` 等）
    for ch in "`*[]":
        s = s.replace(ch, "")
    s = s.replace("\u200b", "")
    s = " ".join(s.split())
    return re.sub(r" ([,.;:)])", r"\1", s).replace("( ", "(")  # タグ除去で句読点の前に入った空白


def container(h, pos):
    # 直前で開いていて閉じていない要素のうち最も近いもの（table / dl / ul・ol）を置き場所とみなす
    best, kind = -1, "top"
    for tag, k in (("table", "table"), ("dl", "dl"), ("ul", "list"), ("ol", "list")):
        o = h.rfind("<" + tag, 0, pos)
        c = h.rfind("</" + tag + ">", 0, pos)
        if o > c and o > best:
            best, kind = o, k
    return kind


def main():
    hd, md, out = sys.argv[1:4]
    rows = []
    for fn in sorted(os.listdir(hd)):
        if not fn.endswith(".html"):
            continue
        h = open(os.path.join(hd, fn), encoding="utf-8", errors="replace").read()
        mp = os.path.join(md, fn[:-5] + ".md")
        if not os.path.exists(mp):
            continue
        m_raw = open(mp, encoding="utf-8", errors="replace").read()
        m = norm(m_raw)
        m_lab = norm(LABEL.sub(lambda x: f" @@{x.group(1)}@@ ", m_raw))
        for b in BLOCK.finditer(h):
            kind = b.group(2) or "note"
            t = TEXT.search(h, b.end())
            body = norm(t.group(1)) if t else ""
            key = body[:40]  # 段落の切れ目が HTML と twin で異なるため短めに照合する
            found = bool(key) and key in m
            labeled = "-"
            if found:
                i = m_lab.find(key)
                # ラベルが本文の直前（間に 40 字以内）にあるときだけ「ラベル付き」とみなす
                labeled = "yes" if i >= 0 and "@@" in m_lab[max(0, i - 40):i] else "no"
            rows.append((fn[:-5].split("__", 1)[-1], kind, container(h, b.start()), "yes" if found else "no", labeled, key))
    with open(out, "w", encoding="utf-8") as f:
        f.write("page\tkind\tcontainer\ttext_in_md\tlabel_before\tkey\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    print(f"blocks={len(rows)}")
    for k, v in sorted(Counter((r[1], r[2], r[3], r[4]) for r in rows).items(), key=lambda x: -x[1]):
        print(f"  kind={k[0]} container={k[1]} text_in_md={k[2]} label_before={k[3]}: {v}")


if __name__ == "__main__":
    main()
