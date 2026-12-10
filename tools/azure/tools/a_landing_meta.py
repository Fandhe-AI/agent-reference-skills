#!/usr/bin/env python3 -I
"""各サービス候補の着地ページ（Markdown 本文）からフロントマターを読み、toc.json の URL を決める
（Azure Phase 0 part A, item 4 の第 2 段）。

learn の toc.json はサービスごとの docset 単位で置かれ、URL は着地ページの `toc_rel`（ページ URL からの相対パス）で決まる。
Hub / Landing レイアウトのページは `toc_rel` を持たないことがあるため、その場合は「ディレクトリ + toc.json」を候補にする
（存在確認は取得時の 200 / 404 で行う）。退役・移動した docset は着地ページが 404 になるか、別パスへリダイレクトされる。

Usage: python3 -I a_landing_meta.py <fetch_log.tsv> <out_meta.tsv> <out_toc_urls.txt> [base_dir]
  base_dir: ログの saved_path が相対パスのときの基準ディレクトリ（取得時のカレント）
fetch_log.tsv は a_fetch.py のログ（url, mode, status, ctype, bytes, sec, retry_after, saved_path, final_url）。
out_meta: url, status, final_url, title, layout, ms_service, toc_url, toc_from(toc_rel/dir), retire_hint
"""
import os
import re
import sys
import urllib.parse

RETIRE = re.compile(r"(retir|deprecat|end of support|no longer (available|supported)|will be (shut ?down|discontinued)|"
                    r"has been discontinued|sunset)", re.I)


def front(text):
    if not text.startswith("---\n"):
        return {}, text
    e = text.find("\n---\n", 4)
    fm = {}
    for ln in text[4:e].split("\n"):
        m = re.match(r"^([A-Za-z0-9_.-]+): ?(.*)$", ln)
        if m:
            fm[m.group(1)] = m.group(2).strip()
    return fm, text[e + 5:]


def main():
    log, out_meta, out_toc = sys.argv[1:4]
    base_dir = sys.argv[4] if len(sys.argv) > 4 else "."
    rows = {}
    for ln in open(log, encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if len(p) < 9:
            continue
        rows[p[0]] = p  # 同じ URL の再取得は後勝ち
    tocs = []
    with open(out_meta, "w", encoding="utf-8") as f:
        f.write("url\tstatus\tfinal_url\ttitle\tlayout\tms_service\ttoc_url\ttoc_from\tretire_hint\n")
        for url, p in rows.items():
            status, path, final = p[2], p[7], p[8]
            title = layout = svc = toc = how = hint = ""
            if status == "200" and path:
                text = open(os.path.join(base_dir, path), encoding="utf-8", errors="replace").read()
                fm, body = front(text)
                title, layout, svc = fm.get("title", ""), fm.get("layout", ""), fm.get("ms.service", "")
                base = final or url
                if not base.endswith("/") and layout in ("Hub", "Landing", "LandingPage", "HubPage"):
                    base += "/"
                if fm.get("toc_rel"):
                    toc = urllib.parse.urljoin(base, fm["toc_rel"])
                    how = "toc_rel"
                else:
                    toc = urllib.parse.urljoin(base if base.endswith("/") else base.rsplit("/", 1)[0] + "/", "toc.json")
                    how = "dir"
                m = RETIRE.search(body[:6000])
                if m:
                    s = body[max(0, m.start() - 160): m.end() + 200].replace("\n", " ").replace("\t", " ")
                    hint = s.strip()
                if toc and toc not in tocs:
                    tocs.append(toc)
            f.write("\t".join([url, status, final, title, layout, svc, toc, how, hint]) + "\n")
    open(out_toc, "w", encoding="utf-8").write("\n".join(tocs) + "\n")
    print(f"landing={len(rows)} ok={sum(1 for p in rows.values() if p[2]=='200')} toc_urls={len(tocs)}")


if __name__ == "__main__":
    main()
