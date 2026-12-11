#!/usr/bin/env python3 -I
"""Azure 手書きガイドの取得・整形（brief-guides.md の task 2、2026-12-02）。

guide_inventory.py の data/guides/<skill>.tsv を入力に、learn.microsoft.com（en-us のみ）のページを取得し、clean_page.py で
整形して issue エージェントが絶対パスで読める入力を $Z/data/guides/pages/<skill>/<category>/<name>.md に置く。
a_fetch.py・clean_page.py は変更せず、この wrapper が再開・退避・検査を受け持つ。

サブコマンド:
  md     <S_raw_dir> <log.tsv> [skills...]  Markdown（`Accept: text/markdown`）を取得。保存済みは飛ばす（再開可）
  html   <S_raw_dir> <log.tsv> [skills...]  取得済み Markdown のうち、フェンス外に表の区切り行があるページだけ HTML を取得
  clean  <S_raw_dir> <Z_pages_dir> [skills...] clean_page.py（版付きページは --moniker、HTML があれば --html）と
                                              split_sections.py（長いページ）を実行し、_index.tsv と _manual_review.tsv を書く
取得の規則:
  - 並列 4（スレッド）、投入間隔は全体で 0.25 秒以上（= 最大 4 req/s）。429 / 503 は Retry-After か 30・60・120・240 秒待って
    同じ URL を再試行し、その間は全スレッドの投入を止める。status 0（タイムアウト等）は 3 回まで再試行
  - Content-Type が text/markdown であること、最終 URL が en-us であることを検査し、外れたものは失敗として記録
  - UA は汎用の `Mozilla/5.0 (docs-research)`。認証情報・Azure API は使わない
ファイルは上書きのみで削除しない。
"""
import collections
import concurrent.futures as cf
import csv
import datetime
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (docs-research)"
HERE = os.path.dirname(os.path.abspath(__file__))
Z = os.path.dirname(HERE)
GUIDES = os.path.join(Z, "data", "guides")
FENCE = re.compile(r"^\s*(```|~~~)")
SEP = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")
LONG_LINES = 400  # これを超える整形済みページには節の行範囲索引（split_sections.py）を作る
RETRIEVED = datetime.date.today().isoformat()


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def inventory(skills):
    # 対象スキルは最新の棚卸しの _summary.tsv にあるものだけ（以前の版の <skill>.tsv が残っていても読まない）
    current = [r["skill"] for r in rows(os.path.join(GUIDES, "_summary.tsv"))]
    out = []
    for sk in current:
        fn = sk + ".tsv"
        if skills and sk not in skills:
            continue
        for r in rows(os.path.join(GUIDES, fn)):
            r["skill"] = sk
            out.append(r)
    return out


def raw_path(base, url, ext):
    """URL のパスを鏡写しにしたファイル名（URL が一意ならファイルも一意）。"""
    u = urllib.parse.urlparse(url)
    p = u.path[len("/en-us/"):] if u.path.startswith("/en-us/") else u.path.lstrip("/")
    p = p.rstrip("/") + ("/_index" if p.endswith("/") or not p else "")
    q = urllib.parse.parse_qs(u.query).get("view", [""])[0]
    if q:
        p += "__view-" + re.sub(r"[^A-Za-z0-9._-]", "_", q)
    return os.path.join(base, ext, p + "." + ext)


class Gate:
    """全スレッド共通の投入間隔と 429 / 503 の一時停止。"""

    def __init__(self, interval):
        self.interval = interval
        self.lock = threading.Lock()
        self.next_at = 0.0
        self.pause_until = 0.0
        self.throttled = 0

    def wait(self):
        while True:
            with self.lock:
                now = time.time()
                t = max(self.next_at, self.pause_until)
                if now >= t:
                    self.next_at = now + self.interval
                    return
            time.sleep(min(t - now, 5))

    def pause(self, sec):
        with self.lock:
            self.throttled += 1
            self.pause_until = max(self.pause_until, time.time() + sec)


def get(url, mode, gate):
    headers = {"User-Agent": UA}
    if mode == "md":
        headers["Accept"] = "text/markdown"
    backoff = [30, 60, 120, 240]
    tries0 = 0
    while True:
        gate.wait()
        t0 = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=90) as r:
                return r.status, r.headers.get("Content-Type", ""), r.read(), r.geturl(), round(time.time() - t0, 2)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and backoff:
                ra = e.headers.get("Retry-After", "")
                wait = int(ra) if ra.isdigit() else backoff[0]
                backoff.pop(0)
                print(f"THROTTLED {e.code} {url} wait={wait}s", file=sys.stderr, flush=True)
                gate.pause(wait)
                continue
            return e.code, e.headers.get("Content-Type", ""), b"", e.geturl() or "", round(time.time() - t0, 2)
        except Exception as e:  # タイムアウト・接続断
            tries0 += 1
            if tries0 < 3:
                time.sleep(5 * tries0)
                continue
            return 0, type(e).__name__, b"", "", round(time.time() - t0, 2)


def fetch_all(items, raw, log, mode, par=4, interval=0.25):
    gate = Gate(interval)
    done = set()
    if os.path.exists(log):
        for ln in open(log, encoding="utf-8"):
            p = ln.rstrip("\n").split("\t")
            if len(p) > 3 and p[1] == mode and p[2] == "200" and os.path.exists(p[3]):
                done.add(p[0])
    todo = [u for u in items if u not in done]
    print(f"{mode}: total={len(items)} already={len(items) - len(todo)} todo={len(todo)}", flush=True)
    lock = threading.Lock()
    c = collections.Counter()
    t_start = time.time()
    lf = open(log, "a", encoding="utf-8")

    def one(u):
        st, ct, body, final, sec = get(u, mode, gate)
        path, note = "", ""
        fu = urllib.parse.urlparse(final) if final else None
        if st == 200:
            if mode == "md" and "text/markdown" not in ct:
                note = "not-markdown"
                st = -1
            elif fu and fu.netloc == "learn.microsoft.com" and not fu.path.startswith("/en-us/"):
                note = "non-en-us final url"
                st = -2
            else:
                path = raw_path(raw, u, "md" if mode == "md" else "html")
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "wb") as f:
                    f.write(body)
                if final and final.split("?")[0].rstrip("/") != u.split("?")[0].rstrip("/"):
                    note = "redirected"
        with lock:
            c[st] += 1
            lf.write("\t".join(map(str, (u, mode, st, path, ct, len(body), sec, final, note))) + "\n")
            lf.flush()
            n = sum(c.values())
            if n % 500 == 0:
                el = time.time() - t_start
                print(f"  {mode} {n}/{len(todo)} {n / el:.2f}/s statuses={dict(c)} throttled={gate.throttled}", flush=True)

    with cf.ThreadPoolExecutor(max_workers=par) as ex:
        list(ex.map(one, todo))
    lf.close()
    el = time.time() - t_start
    print(f"{mode}: requested={sum(c.values())} elapsed={el:.0f}s rate={sum(c.values()) / el if el else 0:.2f}/s "
          f"statuses={dict(c)} throttled={gate.throttled}", flush=True)
    return c


def has_table(md_text):
    in_f = False
    for ln in md_text.split("\n"):
        if FENCE.match(ln):
            in_f = not in_f
            continue
        if not in_f and SEP.match(ln):
            return True
    return False


def front(text):
    fm = {}
    if text.startswith("---\n"):
        e = text.find("\n---\n", 4)
        key = None
        for ln in text[4:e].split("\n"):
            m = re.match(r"^([A-Za-z0-9_.-]+): ?(.*)$", ln)
            if m:
                key = m.group(1)
                fm[key] = m.group(2).strip()
            elif key and ln.startswith("- "):
                fm[key] = (fm[key] + "\n" if fm[key] else "") + ln[2:].strip()
    return fm


def public_repos():
    rep = {}
    for ln in open(os.path.join(Z, "data", "microsoftdocs_public_repos.tsv"), encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if len(p) >= 2:
            rep[p[0].lower()] = p[1]
    return rep


def page_tier(fm, rep):
    """ページ単位の tier（decisions.md）。原本リポジトリ名から -pr を除いた名前が公開ミラーにあり CC-BY-4.0 なら 1、
    entra-docs は 3（LICENSE と README の食い違い）、それ以外（ミラー無し・ライセンス不明）は 2。"""
    m = re.match(r"https://github\.com/MicrosoftDocs/([^/]+)/", fm.get("original_content_git_url", ""))
    if not m:
        return "?", "", ""
    src = m.group(1)
    mir = re.sub(r"-pr$", "", src).lower()
    if mir == "entra-docs":
        return "3", src, "entra-docs"
    if rep.get(mir) == "CC-BY-4.0":
        return "1", src, mir
    return "2", src, ""


def fences(lines):
    n = go = 0
    in_f = False
    for ln in lines:
        m = re.match(r"^\s*(```|~~~)\s*([A-Za-z0-9_+-]*)", ln)
        if m:
            if not in_f:
                n += 1
                if m.group(2).lower() in ("go", "golang"):
                    go += 1
            in_f = not in_f
    return n, go


def final_urls():
    """md の取得ログから URL → 転送後の最終 URL（en-us、クエリ除去）。転送で同じ記事に着くページを 1 回だけ転記するため。"""
    fin = {}
    log = os.path.join(GUIDES, "_fetch_log.tsv")
    if os.path.exists(log):
        for ln in open(log, encoding="utf-8"):
            p = ln.rstrip("\n").split("\t")
            if len(p) > 7 and p[1] == "md" and p[2] == "200":
                fin[p[0]] = (p[7] or p[0]).split("#")[0].rstrip("/")
    return fin


def clean_all(items, raw, pages_dir):
    # issue エージェントは別の worktree から絶対パスで読むため、索引に載せるパスは必ず絶対パスにする
    pages_dir = os.path.abspath(pages_dir)
    raw = os.path.abspath(raw)
    rep = public_repos()
    fin = final_urls()
    # 最終 URL が同じページ（転送）は、最終 URL そのものが棚卸しにあればそれを、無ければ最初の行を残し、他は duplicate にする
    keeper = {}
    for r in items:
        own = r["url"].split("#")[0].rstrip("/")
        f = fin.get(r["url"], own)
        if f not in keeper or own == f:
            keeper[f] = own if (f not in keeper or own == f) else keeper[f]
    dup_of = {}
    for r in items:
        own = r["url"].split("#")[0].rstrip("/")
        f = fin.get(r["url"], own)
        if keeper.get(f) != own:
            dup_of[r["url"]] = keeper.get(f, f)
    idx_cols = ["skill", "url", "category", "target_path", "input_path", "status", "tier_page", "source_repo", "mirror_repo",
                "source_path", "git_commit_id", "updated_at", "mirror_blob_url", "retrieved", "title_md", "toc_title",
                "raw_lines", "clean_lines", "clean_bytes", "fences", "go_fences", "tables", "html", "br_restored",
                "br_unrestored", "code_restored", "moniker", "pivot_markers", "tab_labels", "callouts", "page_type", "sections_index",
                "clean_rc", "warnings"]
    idx = []
    review = []
    for r in items:
        u = r["url"]
        mdp = raw_path(raw, u, "md")
        rel = r["target_path"].split("/references/", 1)[1]
        outp = os.path.join(pages_dir, r["skill"], rel)
        rec = {k: "" for k in idx_cols}
        rec.update({"skill": r["skill"], "url": u, "category": r["category"], "target_path": r["target_path"],
                    "toc_title": r["toc_title"], "retrieved": ""})
        if u in dup_of:
            rec["status"] = "duplicate"
            rec["warnings"] = f"redirects to the same article as {dup_of[u]}"
            idx.append(rec)
            continue
        if fin.get(u) and fin[u] != u.split("#")[0].rstrip("/"):
            rec["warnings"] = f"redirected to {fin[u]}"
        if not os.path.exists(mdp):
            rec["status"] = "not-fetched"
            idx.append(rec)
            review.append((r["skill"], u, "not fetched (see md log)"))
            continue
        text = open(mdp, encoding="utf-8", errors="replace").read()
        fm = front(text)
        tier, src, mir = page_tier(fm, rep)
        rec.update({"tier_page": tier, "source_repo": src, "mirror_repo": mir, "source_path": fm.get("source_path", ""),
                    "git_commit_id": fm.get("git_commit_id", ""), "updated_at": fm.get("updated_at", ""),
                    "title_md": re.sub(r"\s*\|\s*Microsoft Learn\s*$", "", fm.get("title", "")),
                    "page_type": fm.get("page_type", "") or fm.get("layout", ""),
                    "retrieved": datetime.date.fromtimestamp(os.path.getmtime(mdp)).isoformat(),
                    "raw_lines": text.count("\n") + 1})
        if mir and rec["git_commit_id"] and rec["source_path"]:
            rec["mirror_blob_url"] = f"https://github.com/MicrosoftDocs/{mir}/blob/{rec['git_commit_id']}/{rec['source_path']}"
        if fm.get("locale") and fm["locale"] != "en-us":
            rec["status"] = "non-en-us"
            idx.append(rec)
            review.append((r["skill"], u, f"locale {fm['locale']}"))
            continue
        if tier not in ("1", "3"):
            rec["status"] = f"excluded-tier{tier}"
            idx.append(rec)
            review.append((r["skill"], u, f"page tier {tier} (source repo {src or 'unknown'}) - not transcribable"))
            continue
        args = [sys.executable, "-I", os.path.join(HERE, "guide_clean_page.py"), mdp, outp]  # 共有 clean_page.py の写しに 2 つの修正（同ファイルの先頭）
        body = text.split("\n---\n", 1)[1] if text.startswith("---\n") else text
        moniker = ""
        if re.search(r"^\s*::: ?moniker range=", body, re.M):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(u).query).get("view", [""])[0]
            moniker = q or fm.get("defaultMoniker", "")
            if moniker:
                args += ["--moniker", moniker]
        hp = raw_path(raw, u, "html")
        if os.path.exists(hp):
            args += ["--html", hp]
            rec["html"] = "yes"
        os.makedirs(os.path.dirname(outp), exist_ok=True)
        p = subprocess.run(args, capture_output=True, text=True)
        rec["clean_rc"] = p.returncode
        rec["moniker"] = moniker
        warns = [w for w in p.stderr.splitlines() if w.startswith(("WARN", "INVARIANT", "ERROR"))]
        rec["warnings"] = " | ".join(([rec["warnings"]] if rec["warnings"] else []) + warns)[:400]
        m = re.search(r"br_restored=(\d+)", p.stderr)
        rec["br_restored"] = m.group(1) if m else "0"
        m = re.search(r"br_unrestored=(\d+)", p.stderr)
        rec["br_unrestored"] = m.group(1) if m else "0"
        m = re.search(r"code_restored=(\d+)", p.stderr)
        rec["code_restored"] = m.group(1) if m else "0"
        if p.returncode not in (0, 4) or not os.path.exists(outp):
            rec["status"] = f"clean-failed rc={p.returncode}"
            idx.append(rec)
            review.append((r["skill"], u, f"clean_page rc={p.returncode}: {p.stderr.strip()[-200:]}"))
            continue
        out = open(outp, encoding="utf-8").read()
        lines = out.split("\n")
        rec["clean_lines"] = len(lines)
        rec["clean_bytes"] = len(out.encode("utf-8"))
        rec["fences"], rec["go_fences"] = fences(lines)
        rec["tables"] = sum(1 for ln in lines if SEP.match(ln))
        rec["pivot_markers"] = sum(1 for ln in lines if ln.startswith("<!-- pivot:"))
        rec["tab_labels"] = sum(1 for ln in lines if ln.strip() == "<!-- tabs-end -->")
        rec["callouts"] = sum(1 for ln in lines if ln.strip().strip("*") in ("Note", "Tip", "Important", "Warning", "Caution"))
        rec["input_path"] = outp
        rec["status"] = "ok" if p.returncode == 0 else "ok-invariant-warning"
        if rec["clean_lines"] > LONG_LINES:
            ip = outp[:-3] + ".sections.tsv"
            subprocess.run([sys.executable, "-I", os.path.join(HERE, "split_sections.py"), outp, ip],
                           capture_output=True, text=True)
            rec["sections_index"] = ip
        if p.returncode == 4:
            review.append((r["skill"], u, "INVARIANT " + rec["warnings"]))
        if rec["br_unrestored"] not in ("", "0") and os.path.exists(hp):
            # 戻せなかった表セルは HTML と目視照合する。scratch（$S）は消えうるので、該当ページの HTML だけ入力の隣に写す
            hcopy = outp[:-3] + ".html"
            with open(hp, "rb") as fi, open(hcopy, "wb") as fo:
                fo.write(fi.read())
            rec["warnings"] = (rec["warnings"] + " | html copy: " + hcopy)[:600]
        if rec["br_unrestored"] not in ("", "0"):
            review.append((r["skill"], u, f"table <br> not restored at {rec['br_unrestored']} cell(s): compare with the HTML page"))
        if rec["html"] == "" and rec["tables"]:
            review.append((r["skill"], u, "tables without HTML fetch: <br> cell breaks not checked"))
        if moniker == "" and re.search(r"^\s*::: ?moniker range=", body, re.M):
            review.append((r["skill"], u, "moniker blocks kept without selection (no view / defaultMoniker)"))
        idx.append(rec)
    os.makedirs(pages_dir, exist_ok=True)
    with open(os.path.join(pages_dir, "_index.tsv"), "w", encoding="utf-8") as f:
        f.write("\t".join(idx_cols) + "\n")
        for rec in idx:
            f.write("\t".join(str(rec[k]).replace("\t", " ").replace("\n", " ") for k in idx_cols) + "\n")
    with open(os.path.join(pages_dir, "_manual_review.tsv"), "w", encoding="utf-8") as f:
        f.write("skill\turl\tissue\n")
        for x in review:
            f.write("\t".join(str(v).replace("\t", " ").replace("\n", " ") for v in x) + "\n")
    st = collections.Counter(rec["status"] for rec in idx)
    print(f"clean: pages={len(idx)} statuses={dict(st)} manual_review={len(review)} "
          f"br_restored={sum(int(rec['br_restored'] or 0) for rec in idx)} "
          f"br_unrestored={sum(int(rec['br_unrestored'] or 0) for rec in idx)} "
          f"code_restored={sum(int(rec['code_restored'] or 0) for rec in idx)}")


def main():
    cmd = sys.argv[1]
    if cmd in ("md", "html"):
        raw, log = sys.argv[2:4]
        skills = set(sys.argv[4:])
        items = inventory(skills)
        if cmd == "md":
            urls = [r["url"] for r in items]
        else:
            urls = []
            for r in items:
                mp = raw_path(raw, r["url"], "md")
                if os.path.exists(mp) and has_table(open(mp, encoding="utf-8", errors="replace").read()):
                    urls.append(r["url"])
        for u in urls:
            pu = urllib.parse.urlparse(u)
            if pu.netloc != "learn.microsoft.com" or not pu.path.startswith("/en-us/"):
                print(f"refuse non en-us URL: {u}", file=sys.stderr)
                return 1
        c = fetch_all(urls, raw, log, cmd)
        return 0 if set(c) <= {200} else 3
    if cmd == "html-urls":
        # 表は無いがコードの改行が落ちている疑いのあるページ（フェンス内に語の後のタブ）の HTML を追加で取る
        raw, log, lst = sys.argv[2:5]
        urls = [u.strip() for u in open(lst, encoding="utf-8") if u.strip()]
        for u in urls:
            pu = urllib.parse.urlparse(u)
            if pu.netloc != "learn.microsoft.com" or not pu.path.startswith("/en-us/"):
                print(f"refuse non en-us URL: {u}", file=sys.stderr)
                return 1
        c = fetch_all(urls, raw, log, "html")
        return 0 if set(c) <= {200} else 3
    if cmd == "clean":
        raw, pages_dir = sys.argv[2:4]
        clean_all(inventory(set(sys.argv[4:])), raw, pages_dir)
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
