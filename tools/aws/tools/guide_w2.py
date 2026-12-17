#!/usr/bin/env python3 -I
"""AWS 波 2・3 の手書きガイドの入力を 1 スキルずつ作る（2026-12-11、波 2 パイロット aws-cognito）。

波 1 の guide_inventory.py / guide_fetch.py / guide_scope_v2.py / guide_scope_v3.py は W1 と data/guides/ 直下の共有ファイル
（_summary.tsv・_guides.tsv・_excluded.tsv・_doc_history.tsv・raw/_fetch_log.tsv・pages/_index.tsv・v2|v3/_rows.tsv）に
書くため、波 2 で走らせると波 1 の入力を上書きする。このスクリプトはそれらを変えずに関数だけを読み込み、書き込み先を
スキルごとの名前空間に限る:

  W = $A/data/guides/w2/<skill>/   llms/・toc/（取得済み）、raw/（twin）、html/（描画済み HTML、ラベル照合用）、dochist/、
                                   _inventory.tsv、_index.tsv、_rows.tsv、_note_parity.tsv、sections/
  P = $A/data/guides/pages/<skill>/<category>/<file>.md（整形済みの twin。issue のエージェントが絶対パスで読む）

既存のファイルは上書きしない（raw / html / pages の書き込み前に存在を確かめ、あれば中止）。取得物は信頼しないデータ。

サブコマンド（順に実行）:
  inventory <A> <conf.json>   llms.txt と toc-contents.json から棚卸し（波 1 と同じ page_status・カテゴリ割り当て）
  fetch     <A> <conf.json>   include のページの twin を raw/ に（並列 4 まで、汎用 UA、429 / 503 で停止）
  html      <A> <conf.json>   include のページの描画済み HTML を html/ に（決定 3-1 のラベル照合用。twin と同じ規則）
  dochist   <A> <conf.json>   Document history の twin の最新日付
  clean     <A> <conf.json>   clean_twin.py → pages/、sections、_index.tsv、ラベル欠落（a_note_parity.py の判定）の印
  rows      <A> <conf.json>   言語の範囲（guide_scope_v2.scope）、toc-merged / merge-short → _rows.tsv（guide_units.py --rows 用）

conf.json: {"skill": "aws-cognito", "guides": [[base, short, primary(bool), reason]], "exclude_url": [regex, ...]}
"""
import collections
import concurrent.futures as cf
import csv
import datetime
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import threading
import time

D = "https://docs.aws.amazon.com/"
TODAY = datetime.date.today().isoformat()


def load(A, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(A, "tools", name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def wtsv(p, cols, rows):
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cols)
        for r in rows:
            w.writerow([str(r.get(c, "")).replace("\t", " ").replace("\n", " ") for c in cols])


def fname(base):
    return (D + base).split("://", 1)[1].replace("/", "__")


def toc_paths(W, base):
    p = os.path.join(W, "toc", fname(base) + "toc-contents.json")
    out = {}
    if not os.path.exists(p):
        return out

    def walk(n, path):
        for c in n.get("contents") or []:
            pp = path + [c.get("title", "")]
            h = (c.get("href") or "").split("#")[0]
            if h and h not in out:
                out[h] = pp
            walk(c, pp)
    walk(json.load(open(p, encoding="utf-8")), [])
    return out


def cmd_inventory(A, W, conf):
    gi = load(A, "guide_inventory")
    sk = conf["skill"]
    recs = []
    for base, short, primary, why in conf["guides"]:
        pages = gi.parse_llms(os.path.join(W, "llms", fname(base) + "llms.txt"), base)
        for i, (title, u, desc, h2, h3, is_head, h3n) in enumerate(pages):
            st, rs = gi.page_status("include", why, base, title, u, h2, h3)
            for rx in conf.get("exclude_url", []):
                if re.search(rx, u) and st != "exclude":
                    st, rs = "exclude", "exclude (" + rx + ")"
            if st == "option" and "SDK code-example" in rs:
                # 波 1 の決定 2026-12-02（2 回目）: SDK のコード例ページは exclude
                st, rs = "exclude", "decision 2026-12-02 (option pages): exclude (SDK code-example pages)"
            if st == "option" and "language" in rs:
                # 波 1 の決定 2026-12-02（言語）: 言語だけのページは exclude
                st, rs = "exclude", "language decision 2026-12-02 (" + rs + ")"
            recs.append(dict(skill=sk, status=st, reason=rs, guide=short, guide_base=D + base, url=u,
                             html_url=u[:-3] + ".html", title=title, desc=desc, h2=h2, h3=h3, primary=primary))
    inc = [r for r in recs if r["status"] == "include"]
    groups = []
    for base, short, primary, why in conf["guides"]:
        rs = [r for r in inc if r["guide"] == short]
        tocp = toc_paths(W, base)
        for r in rs:
            r["toc"] = tocp.get(r["url"].rsplit("/", 1)[1][:-3] + ".html") or []
        by1 = collections.OrderedDict()
        for r in rs:
            # TOC の第 1 階層のページ（節の入口）は、波 1 のように "Overview" へ集めず、その節のカテゴリに入れる
            k1 = r["toc"][0] if r["toc"] else (r["h2"] or "Overview")
            by1.setdefault(k1, []).append(r)
        for k1, lst in by1.items():
            by2 = collections.OrderedDict()
            for r in lst:
                if len(r["toc"]) >= 2:
                    by2.setdefault(r["toc"][1], []).append(r)
            groups.append((k1, lst, list(by2.items())))
    cats = gi.assign_categories(groups)
    used = set()
    for n, lst, labels in cats:
        b = gi.slug(n)
        name, k = b, 2
        while name in gi.RESERVED or name in used:
            name = f"{b}-{k}"
            k += 1
        used.add(name)
        for r in lst:
            r["category"] = name
            r["category_label"] = "; ".join(labels)
    fn_used = collections.Counter()
    for r in recs:
        if r["status"] != "include":
            r["category"] = r["target_path"] = ""
            continue
        f = gi.slug(re.sub(r"\.md$", "", r["url"].rsplit("/", 1)[1]), 100)
        fn_used[(r["category"], f)] += 1
        if fn_used[(r["category"], f)] > 1:
            f = f"{f}-x{fn_used[(r['category'], f)]}"
        r["target_path"] = f"skills/{sk}/references/{r['category']}/{f}.md"
        r["toc1"] = r["toc"][0] if r.get("toc") else ""
    cols = ["seq", "skill", "status", "reason", "guide", "guide_base", "url", "html_url", "title", "desc", "h2", "h3",
            "toc1", "category", "category_label", "target_path"]
    for i, r in enumerate(recs, 1):
        r["seq"] = i
    wtsv(os.path.join(W, "_inventory.tsv"), cols, recs)
    c = collections.Counter(r["status"] for r in recs)
    print(f"{sk}: pages {len(recs)} {dict(c)} categories {len(cats)}")
    for n, lst, labels in cats:
        print(f"  {lst[0]['category']}\t{len(lst)}\t{'; '.join(labels)[:100]}")


def _fetch_many(A, W, sub, urls, par):
    gf = load(A, "guide_fetch")
    out = os.path.join(W, sub)
    os.makedirs(out, exist_ok=True)
    log = os.path.join(out, "_fetch_log.tsv")
    done = {r["url"] for r in tsv(log) if r["http"] == "200"} if os.path.exists(log) else set()
    if not os.path.exists(log):
        open(log, "w", encoding="utf-8").write("url\thttp\tcontent_type\tbytes\tsha256\tretrieved\traw_path\tnote\n")
    todo = [u for u in dict.fromkeys(urls) if u not in done]
    names, lower = {}, {}
    for u in urls:
        n = gf.raw_name(u)
        if n.lower() in lower and lower[n.lower()] != u:
            n = n[:-3] + "-" + hashlib.sha1(u.encode()).hexdigest()[:8] + n[-3:]
        lower[n.lower()] = u
        names[u] = n
    for u in todo:
        p = os.path.join(out, names[u])
        if os.path.exists(p):
            raise SystemExit(f"refuse to overwrite {p}")
    lock, stop, stats = threading.Lock(), threading.Event(), collections.Counter()

    def one(u):
        if stop.is_set():
            return
        time.sleep(0.25)
        st, ct, body, eff = gf.get(u)
        p = os.path.join(out, names[u])
        note = ""
        if st == 200:
            open(p, "wb").write(body)
            if sub == "raw" and "html" in ct:
                note = "html-soft-404"
        if st in (429, 503):
            stop.set()
            note = "throttled-stop"
        if eff != u:
            note = (note + " redirect:" + eff).strip()
        with lock:
            stats[st] += 1
            with open(log, "a", encoding="utf-8") as f:
                f.write(f"{u}\t{st}\t{ct}\t{len(body)}\t{hashlib.sha256(body).hexdigest() if body else '-'}\t{TODAY}\t{p}\t{note}\n")

    t0 = time.time()
    with cf.ThreadPoolExecutor(max_workers=min(par, 4)) as ex:
        list(ex.map(one, todo))
    print(f"{sub}: requested={len(todo)} elapsed={time.time() - t0:.0f}s statuses={dict(stats)} stopped={stop.is_set()}")
    return 3 if stop.is_set() else 0


def cmd_fetch(A, W, conf, html=False):
    rows = [r for r in tsv(os.path.join(W, "_inventory.tsv")) if r["status"] == "include"]
    urls = [r["html_url"] if html else r["url"] for r in rows]
    return _fetch_many(A, W, "html" if html else "raw", urls, 4)


def cmd_dochist(A, W, conf):
    gf = load(A, "guide_fetch")
    out = os.path.join(W, "dochist")
    os.makedirs(out, exist_ok=True)
    hist = {}
    for r in tsv(os.path.join(W, "_inventory.tsv")):
        if r["status"] == "exclude" and r["reason"].startswith("document history") and \
                re.search(r"(history|History|WhatsNew|releases)", r["url"]):
            hist.setdefault(r["guide_base"], r["url"])
    mon = {m: i + 1 for i, m in enumerate(gf.MONTHS.split("|"))}
    rows = []
    for base, u in sorted(hist.items()):
        st, ct, body, eff = gf.get(u)
        latest = ""
        if st == 200 and "markdown" in ct:
            p = os.path.join(out, gf.raw_name(u))
            if os.path.exists(p):
                raise SystemExit(f"refuse to overwrite {p}")
            open(p, "wb").write(body)
            ds = []
            for m in gf.DATE_RE.finditer(body.decode("utf-8", "replace")):
                ds.append(f"{m.group(3)}-{mon[m.group(1)]:02d}-{int(m.group(2)):02d}" if m.group(1)
                          else f"{m.group(4)}-{m.group(5)}-{m.group(6)}")
            ds = [d for d in ds if d <= TODAY]
            latest = max(ds) if ds else ""
        rows.append(dict(guide_base=base, doc_history_url=u, http=st, content_type=ct, latest_date=latest, retrieved=TODAY))
        print(base, st, latest)
    wtsv(os.path.join(W, "_doc_history.tsv"), ["guide_base", "doc_history_url", "http", "content_type", "latest_date",
                                                "retrieved"], rows)


def cmd_clean(A, W, conf):
    gf = load(A, "guide_fetch")
    sk = conf["skill"]
    P = os.path.join(A, "data", "guides", "pages", sk)
    log = {r["url"]: r for r in tsv(os.path.join(W, "raw", "_fetch_log.tsv"))}
    hlog = {r["url"]: r for r in tsv(os.path.join(W, "html", "_fetch_log.tsv"))} if os.path.exists(
        os.path.join(W, "html", "_fetch_log.tsv")) else {}
    dh = {r["guide_base"]: r["latest_date"] for r in tsv(os.path.join(W, "_doc_history.tsv"))} \
        if os.path.exists(os.path.join(W, "_doc_history.tsv")) else {}
    clean = os.path.join(A, "tools", "clean_twin.py")
    # 決定 3-1: twin がラベルを落とす Important / Warning を描画済み HTML との照合で見つける（a_note_parity.py の判定）
    parity = {}
    hd = os.path.join(W, "_parity_html")
    md = os.path.join(W, "_parity_md")
    idx, used_lower = [], {}
    for r in tsv(os.path.join(W, "_inventory.tsv")):
        if r["status"] != "include":
            continue
        L = log.get(r["url"])
        rec = dict(skill=sk, status=r["status"], url=r["url"], html_url=r["html_url"], title=r["title"], guide=r["guide"],
                   category=r["category"], target_path=r["target_path"], http=L["http"] if L else "",
                   retrieved=L["retrieved"] if L else "", doc_history_date=dh.get(r["guide_base"], ""),
                   raw_path=L["raw_path"] if L else "", input_path="", lines=0, bytes=0, fences=0, fence_langs="",
                   sections_index="", note=(L or {}).get("note", ""))
        if not L or L["http"] != "200":
            rec["note"] = (rec["note"] + " not-fetched").strip()
            idx.append(rec)
            continue
        d = os.path.join(P, r["category"])
        os.makedirs(d, exist_ok=True)
        dst = os.path.join(d, r["url"].rsplit("/", 1)[1])
        if dst.lower() in used_lower and used_lower[dst.lower()] != r["url"]:
            dst = dst[:-3] + "-" + hashlib.sha1(r["url"].encode()).hexdigest()[:8] + dst[-3:]
        used_lower[dst.lower()] = r["url"]
        if os.path.exists(dst):
            raise SystemExit(f"refuse to overwrite {dst}")
        cp = subprocess.run([sys.executable, "-I", clean, L["raw_path"], dst, "--base-url", r["url"]],
                            capture_output=True, text=True)
        if cp.returncode == 2:
            rec["note"] = (rec["note"] + " html-not-markdown").strip()
        if "WARN moved-stub" in cp.stderr:
            rec["note"] = (rec["note"] + " moved-stub").strip()
        if cp.returncode != 0:
            rec["note"] = (rec["note"] + f" clean-rc={cp.returncode}").strip()
            idx.append(rec)
            continue
        t = open(dst, encoding="utf-8").read()
        langs, n_f, in_f = [], 0, False
        for ln in t.split("\n"):
            m = gf.FENCE.match(ln)
            if m:
                if not in_f:
                    n_f += 1
                    langs.append(m.group(2).lower() or "-")
                in_f = not in_f
        rec.update(input_path=dst, lines=t.count("\n"), bytes=len(t.encode("utf-8")), fences=n_f,
                   fence_langs=",".join(sorted(set(langs))))
        if rec["lines"] > 400:
            sp = dst[:-3] + ".sections.tsv"
            if os.path.exists(sp):
                raise SystemExit(f"refuse to overwrite {sp}")
            with open(sp, "w", encoding="utf-8") as f:
                f.write("heading\tlevel\tstart\tend\n")
                for h, lv, s, e in gf.sections(dst):
                    f.write(f"{h}\t{lv}\t{s}\t{e}\n")
            rec["sections_index"] = sp
        H = hlog.get(r["html_url"])
        if H and H["http"] == "200":
            stem = r["url"].rsplit("/", 1)[1][:-3]
            os.makedirs(hd, exist_ok=True)
            os.makedirs(md, exist_ok=True)
            open(os.path.join(hd, stem + ".html"), "wb").write(open(H["raw_path"], "rb").read())
            open(os.path.join(md, stem + ".md"), "wb").write(open(dst, "rb").read())
            parity[stem] = (rec, dst, H["raw_path"])
        idx.append(rec)
    if parity:
        out = os.path.join(W, "_note_parity.tsv")
        cp = subprocess.run([sys.executable, "-I", os.path.join(A, "tools", "a_note_parity.py"), hd, md, out],
                            capture_output=True, text=True)
        print("note parity rc", cp.returncode, cp.stdout.strip()[-300:])
        if os.path.exists(out):
            for x in tsv(out):
                if x["kind"] in ("important", "warning") and x["text_in_md"] == "yes" and x["label_before"] == "no":
                    rec, dst, hp = parity[x["page"]]
                    side = dst[:-3] + ".html"
                    if not os.path.exists(side):
                        open(side, "wb").write(open(hp, "rb").read())
                    if "label-restore" not in rec["note"]:
                        rec["note"] = (rec["note"] + " label-restore").strip()
    cols = ["skill", "status", "url", "html_url", "title", "guide", "category", "target_path", "http", "retrieved",
            "doc_history_date", "raw_path", "input_path", "lines", "bytes", "fences", "fence_langs", "sections_index", "note"]
    wtsv(os.path.join(W, "_index.tsv"), cols, idx)
    print("index rows", len(idx), "notes", collections.Counter(r["note"] for r in idx if r["note"]))


HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*$")


def drop_label(sv, h):
    """見出しが言語の節なら外すラベル（`Android` / `Use Login with Amazon: iOS - Swift` 等）、そうでなければ None。"""
    h = h.strip().strip("*")
    for cand in (h, h.rsplit(": ", 1)[-1]):
        if sv.DROP_TAB.match(cand):
            return cand
    return None


def scope_w2(sv, text):
    """guide_scope_v2.scope に、普通の見出しで区切られた言語の節（Cognito の `## Android` / `### iOS - Swift` 等）を
    見出しごと外す処理を足したもの。外す範囲は同じか上の階層の次の見出しまで（fence の中の # は見ない）。"""
    keep, dropped, lvl, in_f = [], set(), 0, False
    for ln in text.split("\n"):
        if sv.FENCE.match(ln):
            in_f = not in_f
        m = None if in_f and not sv.FENCE.match(ln) else HEAD.match(ln)
        if m and not ln.startswith("#### [ "):
            if lvl and len(m.group(1)) <= lvl:
                lvl = 0
            lab = drop_label(sv, m.group(2))
            if not lvl and lab:
                lvl = len(m.group(1))
                dropped.add(lab)
        if not lvl:
            keep.append(ln)
    sl, sb, fk, dr = sv.scope("\n".join(keep))
    return sl, sb, fk, dr | dropped


def cmd_rows(A, W, conf):
    sv = load(A, "guide_scope_v2")
    inv = {r["url"]: r for r in tsv(os.path.join(W, "_inventory.tsv"))}
    idx = {r["url"]: r for r in tsv(os.path.join(W, "_index.tsv"))}
    rows = []
    for u, r in inv.items():
        row = {c: "" for c in sv.COLS}
        row.update(skill=r["skill"], status=r["status"], reason=r["reason"], url=u, html_url=r["html_url"], title=r["title"],
                   desc=r["desc"], guide=r["guide"], guide_base=r["guide_base"], category=r["category"],
                   category_label=r["category_label"], toc1=r["toc1"], target_path=r["target_path"])
        x = idx.get(u)
        if x and x["input_path"]:
            t = open(x["input_path"], encoding="utf-8").read()
            sl, sb, fk, dr = scope_w2(sv, t)
            row.update(input_path=x["input_path"], lines=x["lines"], bytes=x["bytes"], scope_lines=sl, scope_bytes=sb,
                       fences=x["fences"], fences_kept=fk, fence_langs=x["fence_langs"], dropped_langs=",".join(sorted(dr)),
                       retrieved=x["retrieved"], doc_history_date=x["doc_history_date"],
                       sections_index=x["sections_index"], note=x["note"])
            if r["status"] == "include" and int(x["fences"]) == 0 and int(x["lines"]) <= sv.TOC_MAX_LINES:
                body = [ln for ln in t.split("\n")[1:] if ln.strip()]
                links = [ln for ln in body if re.match(r"^\s*([-+*]|\d+\.)\s*\[.*\]\(.*\)\s*$", ln)]
                prose = [ln for ln in body if ln not in links and not ln.startswith("#")]
                if not prose or (links and len(links) >= len(prose)):
                    row.update(status="toc-merged", reason="decision 2026-12-02: short TOC page (link list, no code)")
                else:
                    row.update(reason="short-prose: decision 2026-12-02, merge into a related page of the category")
        elif r["status"] == "include":
            row["note"] = "not-fetched"
        rows.append(row)
    wtsv(os.path.join(W, "_rows.tsv"), sv.COLS, rows)
    print("rows", len(rows), collections.Counter(r["status"] for r in rows),
          "merge-short", sum(1 for r in rows if r["reason"].startswith("short-prose")),
          "dropped-lang pages", sum(1 for r in rows if r["dropped_langs"]))


def main():
    sub, A, confp = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3]
    conf = json.load(open(confp, encoding="utf-8"))
    W = os.path.join(A, "data", "guides", "w2", conf["skill"])
    os.makedirs(W, exist_ok=True)
    f = {"inventory": cmd_inventory, "fetch": cmd_fetch, "dochist": cmd_dochist, "clean": cmd_clean, "rows": cmd_rows,
         "html": lambda A, W, c: cmd_fetch(A, W, c, html=True)}[sub]
    return f(A, W, conf) or 0


if __name__ == "__main__":
    sys.exit(main())
