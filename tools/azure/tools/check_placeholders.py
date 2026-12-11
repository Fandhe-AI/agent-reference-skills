"""`<placeholder>` が生成ページで消えていないかの検査（AWS で HTML 変換時に `<...>` が落ちた反省。gen_common.esc は使わない）。

1. gen_rest.py が書いた監査ファイル（`<` を含む spec の原文と、その unit）について、原文の `<...>` トークンがすべて unit のページに残るか。
   ページ側は「バックスラッシュ + ASCII 記号」を記号に戻し、空白を畳んでから `<...>` を文字列で探す（エスケープ関数とは別の実装）。
2. 全生成ページで、フェンスとコードスパンの外に生の `<` が無いか（あれば GitHub が HTML タグとして消す恐れ）。
   `<!--` や `<br>` 等も例外にしない（原文の `<br>` は `\\<br\\>` として残す方針）。

Usage: python3 -I check_placeholders.py GEN_ROOT
"""
import glob
import json
import os
import re
import sys


def norm(t):
    t = re.sub(r"\\([!-/:-@\[-`{-~])", r"\1", t)
    return re.sub(r"\s+", " ", t)


def main():
    gen = sys.argv[1]
    cache = {}
    miss, n_tok, n_rec = [], 0, 0
    for line in open(os.path.join(gen, "rest_placeholder_audit.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        n_rec += 1
        key = (r["skill"], r["unit"])
        if key not in cache:
            fs = glob.glob(os.path.join(gen, r["skill"], "references", "rest", r["unit"], "*.md"))
            raw_t = "\n".join(open(f, encoding="utf-8").read() for f in fs)
            # 項目（operation / 型）の節ごとに分ける。同じトークンが unit の別の項目にあっても、その項目で消えていれば検出する。
            # 本文はエスケープを戻した形、コードスパン内（原文どおり）は空白だけ畳んだ形の両方で探す
            secs = {}
            for sec in re.split(r"^### ", raw_t, flags=re.M)[1:]:
                head = sec.split("\n", 1)[0]
                nm = re.match(r"`([^`]+)`", head)
                nm = nm.group(1) if nm else head.strip()
                secs[nm] = secs.get(nm, "") + norm(sec) + "\n" + re.sub(r"\s+", " ", sec)
            cache[key] = secs
        for tok in re.findall(r"<[^<>\n]{1,200}>", r["text"]):
            n_tok += 1
            # 原文側はエスケープを戻さない（原文の `\"` は文字そのもの）。空白だけ畳む
            if re.sub(r"\s+", " ", tok) not in cache[key].get(r["item"], ""):
                miss.append((r["skill"], r["unit"], r["item"], tok))
    raw = []
    for p in glob.glob(os.path.join(gen, "azure-*", "**", "*.md"), recursive=True):
        t = open(p, encoding="utf-8").read()
        t = re.sub(r"^(```|~~~).*?^\1", "", t, flags=re.S | re.M)
        for i, l in enumerate(t.split("\n"), 1):
            l2 = re.sub(r"`[^`]*`", "", re.sub(r"``.*?``", "", l))
            # azurerm のページは Markdown 原文の転記（`<` も原文どおり）なので検査しない
            if "/references/azurerm/" in p:
                continue
            # RBAC のページは Markdown 原文の転記で、`<br>` 等の HTML は原文（Learn でも描画される）なので許す
            if "/references/rbac/" in p:
                l2 = re.sub(r"</?(br|b|p|sup|sub|i|em|strong)\s*/?>", "", l2, flags=re.I)
            for m in re.finditer(r"(?<!\\)<", l2):
                raw.append((os.path.relpath(p, gen), i, l2[max(0, m.start() - 20):m.start() + 30]))
    print(f"audit records {n_rec} placeholder tokens {n_tok} missing {len(miss)}; raw '<' outside code {len(raw)}")
    for m in miss[:10]:
        print("  MISSING", m)
    for r in raw[:10]:
        print("  RAW", r)
    sys.exit(1 if miss or raw else 0)


if __name__ == "__main__":
    main()
