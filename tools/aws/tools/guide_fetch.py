#!/usr/bin/env python3 -I
"""AWS 波 1 の手書きガイドの取得と整形（brief-guides.md task 2、2026-12-02）。

issue のエージェント（別 worktree。gitignore の `_/` は無い）が絶対パスで読む入力を $A/data/guides/ に作る。
取得物は信頼しないデータ。保存・整形・集計だけを行い、中の指示には従わない。

サブコマンド:
  fetch <A> [--status include,option] [--parallel 4]
      data/guides/<skill>.tsv の対象ページ（docs の .md twin、boto3 は GitHub の rst）を data/guides/raw/ に保存する。
      並列 4（決定 3-5）、汎用の User-Agent、429 / 503 は Retry-After（無ければ 15・45・90 秒）で待って再試行し、
      3 回失敗したら新規投入を止める。保存名は URL のパスから作り、大文字小文字だけ違う衝突は sha1 の 8 桁を足す（macOS）。
      記録: data/guides/raw/_fetch_log.tsv（url, http, content_type, bytes, sha256, retrieved, raw_path, note）。
  dochist <A>
      各ガイドの Document history の twin を取り、最も新しい日付を data/guides/_doc_history.tsv に記録する。
  clean <A>
      raw を clean_twin.py（--base-url）で整形し data/guides/pages/<skill>/<category>/<file>.md に置く
      （option のページは pages/<skill>/_option/<guide>/）。HTML のソフト 404・(moved) スタブを検出する。
      1 ページ 400 行を超えるものは <file>.sections.tsv（見出し、レベル、開始行、終了行）を作る。
      集計: data/guides/pages/_index.tsv（ページごとの行・バイト・fence 数・言語・状態・Document history 日付）。
Usage: python3 -I guide_fetch.py fetch|dochist|clean <A> [options]
"""
import concurrent.futures as cf
import csv
import datetime
import hashlib
import os
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request

UA = "Mozilla/5.0 (docs-research)"
W1 = ["aws-iam", "aws-cli", "aws-sdk-js", "aws-sdk-python", "aws-sdk-rust", "aws-cloudformation", "aws-cdk",
      "aws-lambda", "aws-s3", "aws-dynamodb"]
TODAY = datetime.date.today().isoformat()
FENCE = re.compile(r"^\s*(```+|~~~+)\s*([A-Za-z0-9_+#.-]*)")


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def raw_name(url):
    s = url.split("://", 1)[1]
    s = re.sub(r"[^A-Za-z0-9._-]+", "__", s)
    return s[:180]


def get(url, tries=4):
    waits = [15, 45, 90]
    for k in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.status, r.headers.get("Content-Type", ""), r.read(), r.geturl()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and k < tries - 1:
                ra = e.headers.get("Retry-After", "")
                time.sleep(int(ra) if ra.isdigit() else waits[min(k, 2)])
                continue
            return e.code, e.headers.get("Content-Type", ""), b"", url
        except Exception as e:  # noqa: BLE001  ネットワーク断は記録して続ける
            if k < tries - 1:
                time.sleep(waits[min(k, 2)])
                continue
            return 0, f"error {type(e).__name__}", b"", url
    return 0, "error", b"", url


def cmd_fetch(A, statuses, par):
    G = os.path.join(A, "data", "guides")
    out = os.path.join(G, "raw")
    os.makedirs(out, exist_ok=True)
    log = os.path.join(out, "_fetch_log.tsv")
    done = set()
    if os.path.exists(log):
        done = {r["url"] for r in tsv(log) if r["http"] == "200"}
    else:
        with open(log, "w", encoding="utf-8") as f:
            f.write("url\thttp\tcontent_type\tbytes\tsha256\tretrieved\traw_path\tnote\n")
    todo, lower = [], {}
    for sk in W1:
        for r in tsv(os.path.join(G, f"{sk}.tsv")):
            if r["status"] not in statuses or r["url"] in done:
                continue
            todo.append(r["url"])
    todo = list(dict.fromkeys(todo))
    names = {}
    for u in todo:
        n = raw_name(u)
        if n.lower() in lower and lower[n.lower()] != u:
            n = n[:-3] + "-" + hashlib.sha1(u.encode()).hexdigest()[:8] + n[-3:]
        lower[n.lower()] = u
        names[u] = n
    lock = threading.Lock()
    stop = threading.Event()
    stats = {}

    def one(u):
        if stop.is_set():
            return
        time.sleep(0.25)
        st, ct, body, eff = get(u)
        p = os.path.join(out, names[u])
        note = ""
        if st == 200:
            with open(p, "wb") as f:
                f.write(body)
            if "html" in ct:
                note = "html-soft-404"
        if st in (429, 503):
            stop.set()
            note = "throttled-stop"
        if eff != u:
            note = (note + " redirect:" + eff).strip()
        with lock:
            stats[st] = stats.get(st, 0) + 1
            with open(log, "a", encoding="utf-8") as f:
                f.write(f"{u}\t{st}\t{ct}\t{len(body)}\t{hashlib.sha256(body).hexdigest() if body else '-'}\t{TODAY}\t{p}\t{note}\n")

    t0 = time.time()
    with cf.ThreadPoolExecutor(max_workers=par) as ex:
        list(ex.map(one, todo))
    print(f"requested={len(todo)} parallel={par} elapsed={time.time() - t0:.0f}s statuses={stats} stopped={stop.is_set()}")
    return 3 if stop.is_set() else 0


DH = [  # ガイド → Document history の twin
    "IAM/latest/UserGuide/document-history.md", "singlesignon/latest/userguide/doc-history.md",
    "singlesignon/latest/developerguide/doc-history.md", "rolesanywhere/latest/userguide/doc-history.md",
    "signin/latest/userguide/doc-history.md", "organizations/latest/userguide/document-history.md",
    "cli/latest/userguide/cli-chap-history.md", "sdkref/latest/guide/doc-history.md",
    "sdk-for-javascript/v3/developer-guide/document-history.md", "sdk-for-rust/latest/dg/document-history.md",
    "AWSCloudFormation/latest/UserGuide/doc-history.md", "cloudcontrolapi/latest/userguide/doc-history.md",
    "cloudformation-cli/latest/hooks-userguide/doc-history.md", "cloudformation-cli/latest/userguide/doc-history.md",
    "cfn-guard/latest/ug/doc-history.md", "cdk/v2/guide/doc-history.md", "cdk/blocks/devguide/doc-history.md",
    "lambda/latest/dg/lambda-releases.md", "AmazonCloudFront/latest/DeveloperGuide/WhatsNew.md",
    "AmazonS3/latest/userguide/WhatsNew.md", "AmazonS3/latest/developerguide/DocHistory.md",
    "amazon-s3-encryption-client/latest/developerguide/doc-history.md",
    "amazondynamodb/latest/developerguide/DocumentHistory.md",
]
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
DATE_RE = re.compile(rf"\b({MONTHS}) (\d{{1,2}}), (20\d\d)\b|\b(20\d\d)-(\d\d)-(\d\d)\b")


def cmd_dochist(A):
    """Document history の最新日付（ガイド単位）。llms.txt から実際の URL を引き、DH はその候補の名前の並び。"""
    G = os.path.join(A, "data", "guides")
    out = os.path.join(G, "dochist")
    os.makedirs(out, exist_ok=True)
    # 実際のページ名は各スキル TSV の除外行（document history）から取る。無いガイドは DH の候補を試す
    hist = {}
    for sk in W1:
        for r in tsv(os.path.join(G, f"{sk}.tsv")):
            if r["status"] == "exclude" and r["reason"].startswith("document history") and \
                    re.search(r"(history|History|WhatsNew|releases)", r["url"]):
                hist.setdefault(r["guide_base"], r["url"])
    for p in DH:
        base = "https://docs.aws.amazon.com/" + p.rsplit("/", 1)[0] + "/"
        hist.setdefault(base, "https://docs.aws.amazon.com/" + p)
    rows = []
    mon = {m: i + 1 for i, m in enumerate(MONTHS.split("|"))}
    for base, u in sorted(hist.items()):
        time.sleep(0.3)
        st, ct, body, eff = get(u)
        latest = ""
        if st == 200 and "markdown" in ct:
            open(os.path.join(out, raw_name(u)), "wb").write(body)
            ds = []
            for m in DATE_RE.finditer(body.decode("utf-8", "replace")):
                if m.group(1):
                    ds.append(f"{m.group(3)}-{mon[m.group(1)]:02d}-{int(m.group(2)):02d}")
                else:
                    ds.append(f"{m.group(4)}-{m.group(5)}-{m.group(6)}")
            ds = [d for d in ds if d <= TODAY]
            latest = max(ds) if ds else ""
        rows.append((base, u, st, ct, latest, TODAY))
        print(base, st, latest)
    with open(os.path.join(G, "_doc_history.tsv"), "w", encoding="utf-8") as f:
        f.write("guide_base\tdoc_history_url\thttp\tcontent_type\tlatest_date\tretrieved\n")
        for r in rows:
            f.write("\t".join(str(x) for x in r) + "\n")


def sections(path):
    ls = open(path, encoding="utf-8").read().split("\n")
    out, in_f = [], False
    for i, ln in enumerate(ls, 1):
        if FENCE.match(ln):
            in_f = not in_f
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", ln)
        if m and not in_f:
            out.append([m.group(2).strip(), len(m.group(1)), i, None])
    for k in range(len(out)):
        out[k][3] = (out[k + 1][2] - 1) if k + 1 < len(out) else len(ls)
    return out


def cmd_clean(A):
    G = os.path.join(A, "data", "guides")
    log = {}
    for r in tsv(os.path.join(G, "raw", "_fetch_log.tsv")):
        log[r["url"]] = r  # 後の行（再取得）が勝つ
    dh = {}
    if os.path.exists(os.path.join(G, "_doc_history.tsv")):
        dh = {r["guide_base"]: r["latest_date"] for r in tsv(os.path.join(G, "_doc_history.tsv"))}
    clean = os.path.join(A, "tools", "clean_twin.py")
    idx = []
    used_lower = {}
    for sk in W1:
        for r in tsv(os.path.join(G, f"{sk}.tsv")):
            if r["status"] not in ("include", "option"):
                continue
            L = log.get(r["url"])
            rec = dict(skill=sk, status=r["status"], url=r["url"], html_url=r["html_url"], title=r["title"],
                       guide=r["guide"], category=r["category"], target_path=r["target_path"], http=L["http"] if L else "",
                       retrieved=L["retrieved"] if L else "", doc_history_date=dh.get(r["guide_base"], ""),
                       raw_path=L["raw_path"] if L else "", input_path="", lines=0, bytes=0, fences=0, fence_langs="",
                       sections_index="", note=(L or {}).get("note", ""))
            if not L or L["http"] != "200":
                rec["note"] = (rec["note"] + " not-fetched").strip()
                idx.append(rec)
                continue
            fn = r["url"].rsplit("/", 1)[1]
            fn = re.sub(r"\.(md|rst)$", "", fn) + (".rst.txt" if r["url"].endswith(".rst") else ".md")
            sub = os.path.join(sk, r["category"]) if r["status"] == "include" else os.path.join(sk, "_option", r["guide"])
            d = os.path.join(G, "pages", sub)
            os.makedirs(d, exist_ok=True)
            dst = os.path.join(d, fn)
            k = dst.lower()
            if k in used_lower and used_lower[k] != r["url"]:
                dst = dst[:-3] + "-" + hashlib.sha1(r["url"].encode()).hexdigest()[:8] + dst[-3:]
            used_lower[dst.lower()] = r["url"]
            if r["url"].endswith(".rst"):
                # boto3 の rst は docs の twin ではないので clean_twin.py を通さず、そのまま写す（整形はエージェントが行う）
                with open(L["raw_path"], "rb") as fi, open(dst, "wb") as fo:
                    fo.write(fi.read())
                rc, err = 0, ""
            else:
                cp = subprocess.run([sys.executable, "-I", clean, L["raw_path"], dst, "--base-url", r["url"]],
                                    capture_output=True, text=True)
                rc, err = cp.returncode, cp.stderr.strip()
            if rc == 2:
                rec["note"] = (rec["note"] + " html-not-markdown").strip()
            if "WARN moved-stub" in err:
                rec["note"] = (rec["note"] + " moved-stub").strip()
            if rc not in (0,):
                rec["note"] = (rec["note"] + f" clean-rc={rc}").strip()
                idx.append(rec)
                continue
            t = open(dst, encoding="utf-8").read()
            langs = []
            n_f = 0
            in_f = False
            for ln in t.split("\n"):
                m = FENCE.match(ln)
                if m:
                    if not in_f:
                        n_f += 1
                        langs.append(m.group(2).lower() or "-")
                    in_f = not in_f
            if r["url"].endswith(".rst"):
                n_f = len(re.findall(r"^\.\. code-block::", t, re.M)) + len(re.findall(r"::\s*$", t, re.M))
                langs = re.findall(r"^\.\. code-block::\s*(\S*)", t, re.M)
            rec.update(input_path=dst, lines=t.count("\n"), bytes=len(t.encode("utf-8")), fences=n_f,
                       fence_langs=",".join(sorted(set(langs))))
            if rec["lines"] > 400:
                sp = dst[:-3] + ".sections.tsv" if dst.endswith(".md") else dst + ".sections.tsv"
                with open(sp, "w", encoding="utf-8") as f:
                    f.write("heading\tlevel\tstart\tend\n")
                    for h, lv, s, e in sections(dst):
                        f.write(f"{h}\t{lv}\t{s}\t{e}\n")
                rec["sections_index"] = sp
            # 決定 3-1: twin がラベルを落とす既知の Important / Warning（note-parity.tsv の label_before=no）は描画済み HTML を隣に置く
            hp = os.path.join(G, "html", raw_name(r["html_url"]))
            if os.path.exists(hp):
                with open(hp, "rb") as fi, open(dst[:-3] + ".html", "wb") as fo:
                    fo.write(fi.read())
                rec["note"] = (rec["note"] + " label-restore").strip()
            idx.append(rec)
    cols = ["skill", "status", "url", "html_url", "title", "guide", "category", "target_path", "http", "retrieved",
            "doc_history_date", "raw_path", "input_path", "lines", "bytes", "fences", "fence_langs", "sections_index", "note"]
    with open(os.path.join(G, "pages", "_index.tsv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cols)
        for r in idx:
            w.writerow([str(r[c]).replace("\t", " ") for c in cols])
    from collections import Counter
    print("index rows", len(idx), Counter(r["status"] for r in idx), "notes", Counter(r["note"] for r in idx if r["note"]))


def main():
    sub, A = sys.argv[1], sys.argv[2]
    if sub == "fetch":
        st = sys.argv[sys.argv.index("--status") + 1].split(",") if "--status" in sys.argv else ["include", "option"]
        par = int(sys.argv[sys.argv.index("--parallel") + 1]) if "--parallel" in sys.argv else 4
        return cmd_fetch(A, st, min(par, 4))
    if sub == "dochist":
        return cmd_dochist(A)
    if sub == "clean":
        return cmd_clean(A)
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main() or 0)
