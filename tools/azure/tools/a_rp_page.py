#!/usr/bin/env python3 -I
"""「Resource providers for Azure services」ページ（Markdown 本文）から、リソースプロバイダー名前空間 → サービス名 / docs リンクの表を抜き出す
（Azure Phase 0 part A, item 4 の照合元の 1 つ）。

出典: https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/azure-services-resource-providers
ページ内の `## <カテゴリ> resource providers` 節ごとの表 `| Resource provider namespace | Azure service |` を読む。
リンクはページ URL 基準で絶対化し、/en-us と クエリを除いたパスにする（a_services.py のキーと同じ形）。

Usage: python3 -I a_rp_page.py <page.md> <out_rp_map.tsv>
out: namespace, service, link_path, rp_category
"""
import re
import sys
import urllib.parse

PAGE = "https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/azure-services-resource-providers"


def main():
    src, out = sys.argv[1:3]
    cat = ""
    rows = []
    for ln in open(src, encoding="utf-8"):
        m = re.match(r"^## (.+?) resource providers\s*$", ln)
        if m:
            cat = m.group(1)
            continue
        if ln.startswith("## "):
            cat = ""
        if not cat or not ln.startswith("| ") or ln.startswith("| ---") or "Resource provider namespace" in ln:
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        ns = cells[0].replace("\\_", "_")
        svc = cells[1]
        link = ""
        mm = re.match(r"^\[([^\]]+)\]\(([^)]+)\)", svc)
        if mm:
            svc, href = mm.group(1), mm.group(2)
            u = urllib.parse.urljoin(PAGE, href)
            if u.startswith("https://learn.microsoft.com/"):
                link = re.sub(r"^https://learn\.microsoft\.com(/en-us)?", "", u).split("?")[0].split("#")[0].rstrip("/").lower()
            else:
                link = u
        rows.append((ns, svc, link, cat))
    with open(out, "w", encoding="utf-8") as f:
        f.write("namespace\tservice\tlink_path\trp_category\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    print(f"rp_rows={len(rows)} namespaces={len(set(r[0] for r in rows))} categories={len(set(r[3] for r in rows))}")


if __name__ == "__main__":
    main()
