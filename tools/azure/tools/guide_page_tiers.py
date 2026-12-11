#!/usr/bin/env python3
"""ページ単位の tier の表（check_skills.py の --doc-tiers が読む effective_url / tier 形式）を整形の索引から作る。

decisions.md のライセンスの tier はページの frontmatter の原本リポジトリで決まる（guide_fetch.py clean の tier_page 列）。
data/services.tsv をそのまま --doc-tiers に渡すと、docs_path "/" の行（operator-5g-core、tier 空欄）が最長一致の受け皿になり、
サービスの接頭辞に入らない URL（/kusto 等）が全部 tier "?" になるため、guide_check_unit.py --check-skills はこの表を渡す。
guide_fetch.py clean を実行し直したら、これも実行し直す。

Usage: python3 -I guide_page_tiers.py <pages/_index.tsv> <out.tsv>
"""
import csv
import sys


def main():
    src, out = sys.argv[1], sys.argv[2]
    seen = set()
    n = 0
    with open(out, "w", encoding="utf-8") as f:
        f.write("effective_url\ttier\tsource_repo\n")
        for r in csv.DictReader(open(src, encoding="utf-8"), delimiter="\t"):
            if r["tier_page"] not in ("1", "2", "3"):
                continue
            u = r["url"].split("?")[0].split("#")[0].rstrip("/")
            if u in seen:
                continue
            seen.add(u)
            f.write(f"{u}\t{r['tier_page']}\t{r['source_repo']}\n")
            n += 1
    print(f"page tiers {n}")


if __name__ == "__main__":
    main()
