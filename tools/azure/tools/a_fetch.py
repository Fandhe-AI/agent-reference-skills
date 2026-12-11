#!/usr/bin/env python3 -I
"""learn.microsoft.com (en-us) の URL 一覧を、並列度と投入間隔を指定して保存する取得器（Azure Phase 0 part A 用）。

AWS part A の a_fetch_urls.py を Azure 用に変えたもの。違い:
  - mode=md は `Accept: text/markdown` ヘッダーを付ける（learn は Markdown 本文を返す）。mode=html は付けない。
    mode=mdq は URL に `accept=text/markdown` クエリを足す（ヘッダーとの比較用）。
  - en-us 以外のロケール URL は拒否する（ja-jp 等は機械翻訳のため使わない）。
既存ファイルは上書きするだけで削除はしない（リポジトリ規約: ファイル削除禁止）。
429 / 503 を 1 件でも受けたら新規リクエストの投入を止め、終了コード 3 で返す。

Usage: python3 -I a_fetch.py <urls.txt> <out_dir> <parallel> <interval_sec> <log.tsv> [md|mdq|html|head]
log.tsv: url, mode, status, content_type, bytes, seconds, retry_after, saved_path, final_url
"""
import concurrent.futures as cf
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

UA = "Mozilla/5.0 (docs-research)"


def fname(url):
    s = url.split("://", 1)[1]
    s = re.sub(r"[^A-Za-z0-9._-]+", "__", s)
    return s[:200]


def fetch(url, out_dir, mode):
    t0 = time.time()
    headers = {"User-Agent": UA}
    real = url
    method = "GET"
    if mode == "md":
        headers["Accept"] = "text/markdown"
    elif mode == "mdq":
        real = url + ("&" if "?" in url else "?") + "accept=text/markdown"
    elif mode == "head":
        method = "HEAD"
    req = urllib.request.Request(real, headers=headers, method=method)
    path = ""
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            body = r.read() if method == "GET" else b""
            status, ctype, ra = r.status, r.headers.get("Content-Type", ""), r.headers.get("Retry-After", "")
            clen = len(body) if method == "GET" else int(r.headers.get("Content-Length") or -1)
            final = r.geturl()
    except urllib.error.HTTPError as e:
        status, ctype, ra, clen = e.code, e.headers.get("Content-Type", ""), e.headers.get("Retry-After", ""), -1
        body = b""
        final = e.geturl() or ""
    except Exception as e:  # ネットワーク断・タイムアウトは status=0
        return (url, mode, 0, type(e).__name__, -1, round(time.time() - t0, 2), "", "", "")
    if method == "GET" and status == 200:
        ext = ".md" if mode in ("md", "mdq") else (".json" if url.split("?")[0].endswith(".json") else ".html")
        path = os.path.join(out_dir, fname(url) + ext)
        with open(path, "wb") as f:
            f.write(body)
    # final_url: リダイレクト後の URL（退役・改名で別ページへ飛ぶ docset の検出に使う）
    return (url, mode, status, ctype, clen, round(time.time() - t0, 2), ra, path, final)


def main():
    urls_file, out_dir, par, interval, log = sys.argv[1:6]
    mode = sys.argv[6] if len(sys.argv) > 6 else "md"
    par, interval = int(par), float(interval)
    os.makedirs(out_dir, exist_ok=True)
    urls = [u.strip() for u in open(urls_file, encoding="utf-8") if u.strip() and not u.startswith("#")]
    for u in urls:
        host = urllib.parse.urlparse(u).netloc
        p = urllib.parse.urlparse(u).path
        if host == "learn.microsoft.com" and not p.startswith("/en-us/"):
            print(f"refuse non en-us URL: {u}", file=sys.stderr)
            sys.exit(1)
    stop = threading.Event()
    results = []
    t_start = time.time()
    with cf.ThreadPoolExecutor(max_workers=par) as ex:
        futs = []
        for u in urls:
            if stop.is_set():
                break
            futs.append(ex.submit(fetch, u, out_dir, mode))
            time.sleep(interval)
            for f in futs:
                if f.done() and f.result()[2] in (429, 503):
                    stop.set()
        for f in futs:
            r = f.result()
            results.append(r)
            if r[2] in (429, 503):
                stop.set()
    with open(log, "a", encoding="utf-8") as f:
        for r in results:
            f.write("\t".join(str(x) for x in r) + "\n")
    el = time.time() - t_start
    c = Counter(r[2] for r in results)
    print(f"requested={len(results)} of {len(urls)} mode={mode} parallel={par} interval={interval} "
          f"elapsed={el:.1f}s rate={len(results)/el if el else 0:.2f}/s statuses={dict(c)}")
    sys.exit(3 if (c.get(429) or c.get(503)) else 0)


if __name__ == "__main__":
    main()
