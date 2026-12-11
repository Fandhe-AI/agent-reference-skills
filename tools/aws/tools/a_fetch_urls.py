#!/usr/bin/env python3 -I
"""docs.aws.amazon.com の URL 一覧を、並列度と投入間隔を指定して scratchpad へ保存する取得器（Phase 0 part A 用）。

part B の fetch_list.py（段階的に並列度を上げる版）とは別物。part A では llms.txt の一括取得と
.md twin / HTML のサンプル取得、HEAD による full.md の有無確認に使う。
既存ファイルは上書きするだけで削除はしない（リポジトリ規約: ファイル削除禁止）。
429 / 503 を 1 件でも受けたら新規リクエストの投入を止め、終了コード 3 で返す
（呼び出し側はそこで並列度を上げるのをやめ、閾値として記録する）。

Usage: python3 -I a_fetch_urls.py <urls.txt> <out_dir> <parallel> <interval_sec> <log.tsv> [GET|HEAD]
  urls.txt: 1 行 1 URL。保存名は URL のパスの "/" を "__" に置換したもの。
log.tsv: url, status, content_type, bytes, seconds, retry_after, saved_path
"""
import concurrent.futures as cf
import os
import sys
import threading
import time
import urllib.error
import urllib.request
from collections import Counter

UA = "Mozilla/5.0 (docs-research)"


def fname(url):
    return url.split("://", 1)[1].replace("/", "__")


def fetch(url, out_dir, method):
    t0 = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method=method)
    path = ""
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read() if method == "GET" else b""
            status, ctype, ra = r.status, r.headers.get("Content-Type", ""), r.headers.get("Retry-After", "")
            clen = len(body) if method == "GET" else int(r.headers.get("Content-Length") or -1)
    except urllib.error.HTTPError as e:
        status, ctype, ra, clen = e.code, e.headers.get("Content-Type", ""), e.headers.get("Retry-After", ""), -1
        body = b""
    except Exception as e:  # ネットワーク断・タイムアウトは status=0 として記録する
        return (url, 0, type(e).__name__, -1, round(time.time() - t0, 2), "", "")
    if method == "GET" and status == 200:
        path = os.path.join(out_dir, fname(url))
        with open(path, "wb") as f:
            f.write(body)
    return (url, status, ctype, clen, round(time.time() - t0, 2), ra, path)


def main():
    urls_file, out_dir, par, interval, log = sys.argv[1:6]
    method = sys.argv[6] if len(sys.argv) > 6 else "GET"
    par, interval = int(par), float(interval)
    os.makedirs(out_dir, exist_ok=True)
    urls = [u.strip() for u in open(urls_file, encoding="utf-8") if u.strip()]
    stop = threading.Event()
    results = []
    t_start = time.time()
    with cf.ThreadPoolExecutor(max_workers=par) as ex:
        futs = []
        for u in urls:
            if stop.is_set():
                break
            futs.append(ex.submit(fetch, u, out_dir, method))
            time.sleep(interval)  # 平均 1/interval req/s で投入する
            for f in futs:
                if f.done() and f.result()[1] in (429, 503):
                    stop.set()
        for f in futs:
            r = f.result()
            results.append(r)
            if r[1] in (429, 503):
                stop.set()
    with open(log, "a", encoding="utf-8") as f:
        for r in results:
            f.write("\t".join(str(x) for x in r) + "\n")
    el = time.time() - t_start
    c = Counter(r[1] for r in results)
    print(f"requested={len(results)} of {len(urls)} parallel={par} interval={interval} elapsed={el:.1f}s "
          f"rate={len(results)/el:.2f}/s statuses={dict(c)}")
    sys.exit(3 if stop.is_set() else 0)


if __name__ == "__main__":
    main()
