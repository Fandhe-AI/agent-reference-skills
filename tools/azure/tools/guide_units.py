#!/usr/bin/env python3 -I
"""手書きガイドの PR 単位（issue = unit = PR）を作る（brief-guides.md の task 3、2026-12-02）。

入力: data/guides/pages/_index.tsv（guide_fetch.py clean の結果）。status が ok* で tier 1 / 3、ランディング（page_type
landing / hub。リンクカードだけで本文が無い）以外のページを、スキルごと・カテゴリの順（inventory の順 = TOC の順）に詰める。
出力の見積もり: 整形済み入力の行・バイト × GCP の比（guide_ratio.py の実測）。1 ページの下限 MIN_PAGE_LINES 行
（frontmatter・H1・節見出し・fence・Notes の Source・Related の最小構成）。カテゴリ README は新設 4 行 + 1 ページ 1 行。
上限: 1 unit の出力 4,350 行 / 328,000 B（layout.md §8 = 4,500 / 340,000 から部分版 SKILL.md の 150 / 12,000 を引いた値）と
MAX_PAGES ページ（1 エージェントが 1 PR で読み書きする量。GCP の手書き PR は 25〜30 ページ/PR）。
カテゴリはできるだけ 1 unit に収め、入らなければ次の unit を新しく始め、1 カテゴリが上限を超えるときだけ分割する。
1 ページの見積もりが layout.md §8 のページ上限（1,500 行 / 100,000 B）を超えるもの、入力が 1,500 行を超えるものには
split の目印を付ける（節索引 sections.tsv で複数ページに分ける）。

Usage: python3 -I guide_units.py <Z> <out_dir> <ratio_lines> <ratio_bytes> [--max-pages N]
出力: <out_dir>/<skill>-<n>.tsv（1 unit 1 ファイル）、<out_dir>/_units.tsv（一覧）、<out_dir>/_summary.tsv（スキル別）、
      <out_dir>/_skipped.tsv（unit に入れなかったページと理由）
"""
import argparse
import collections
import csv
import json
import math
import urllib.parse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide_scope_lines import scope_size, scope_stats  # noqa: E402
from guide_check_unit import _has_dropped_code  # noqa: E402  検査と同じ判定で dropped-code を付ける


def _tag_check(text):
    """C# を `C`、Java を `groovy` と誤ってタグ付けしたフェンスの候補数（試行 2026-12-02。テンプレートの mis-tagged 規則で
    中身を見て外すか決める。印だけで、外す判定はしない）。"""
    return len(re.findall(r"^\s*(?:```+|~~~+)\s*(?:C|c|groovy)\s*$", text, re.M)) // 1


def _range_text(path, s=None, e=None):
    ls = open(path, encoding="utf-8").read().split("\n")
    return "\n".join(ls[(s or 1) - 1:(e or len(ls))])

PR_LINES, PR_BYTES = 4350, 328000
PAGE_LINES, PAGE_BYTES = 1500, 100000
MIN_PAGE_LINES, MIN_PAGE_BYTES = 25, 1500
README_NEW_LINES, README_NEW_BYTES = 4, 120
README_ROW_BYTES = 160
PAGE_FIXED_LINES, PAGE_FIXED_BYTES = 12, 900  # front matter・H1・H2 4 つ・Notes の Source / Omitted・Related（試行の実測の目安）


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


CHUNK_LINES, CHUNK_BYTES = 1400, 95000


def chunks(path):
    """入力が 1 ページの上限（1,500 行 / 100,000 B）を超えるページを、出力ページ 1 つ分の行範囲に割る。
    比は 1.0 で見る（こうした長いページは表・一覧が主体で、GCP の比 0.2 で縮む保証が無い）。見出し（## / ###）の境目で切り、
    1 節がそれだけで上限を超えるときだけ行の途中（フェンスの外）で切る。戻り値: [(start_line, end_line, lines, bytes, heading)]"""
    lines = open(path, encoding="utf-8").read().split("\n")
    out, cur_s, cur_b, head = [], 0, 0, "(start)"
    in_f = False
    cur_head = head
    for i, ln in enumerate(lines):
        if re.match(r"^\s*(```|~~~)", ln):
            in_f = not in_f
        b = len(ln.encode("utf-8")) + 1
        boundary = (not in_f) and re.match(r"^#{2,3} ", ln)
        n = i - cur_s
        over = n + 1 > CHUNK_LINES or cur_b + b > CHUNK_BYTES
        if i > cur_s and ((boundary and (n >= CHUNK_LINES * 0.6 or cur_b >= CHUNK_BYTES * 0.6)) or (over and not in_f)):
            out.append((cur_s + 1, i, i - cur_s, cur_b, cur_head))
            cur_s, cur_b = i, 0
            cur_head = ln.lstrip("# ").strip() if boundary else cur_head + " (cont.)"
        elif boundary and i == cur_s:
            cur_head = ln.lstrip("# ").strip()
        cur_b += b
    if cur_s < len(lines):
        out.append((cur_s + 1, len(lines), len(lines) - cur_s, cur_b, cur_head))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("z")
    ap.add_argument("out")
    ap.add_argument("ratio_lines", type=float)
    ap.add_argument("ratio_bytes", type=float)
    ap.add_argument("--max-pages", type=int, default=30)
    # 見積もりの方式: ratio = 整形済み入力全体 × 比（brief の GCP 比 0.203 / 0.227）、scope = テンプレートの規則で残る部分
    # （guide_scope_lines.py）× 比（試行の実測で決める。既定 1.0）+ ページの固定部分 PAGE_FIXED 行
    ap.add_argument("--mode", choices=["ratio", "scope"], default="ratio")
    ap.add_argument("--raw-md", help="生の Markdown の置き場（$S/guides/raw）。description を引く")
    # 詰める上限の割合。見積もりは試行 1 unit の実測（ページごとに 0.90〜1.43 倍のばらつき）なので、既定は上限の 90% までにする
    ap.add_argument("--fill", type=float, default=0.9)
    # 整形の索引。既定は data/guides/pages/_index.tsv（v7）。v8 は data/guides/pages-v8/_index.tsv（棚卸しを変えたら新しい置き場に整形し直す）
    ap.add_argument("--index", help="guide_fetch.py clean の _index.tsv")
    a = ap.parse_args()
    if os.path.isdir(a.out) and os.listdir(a.out):
        print(f"refuse: {a.out} is not empty (use a new version directory)")
        return 1
    os.makedirs(a.out, exist_ok=True)
    global PR_LINES, PR_BYTES
    PR_LINES, PR_BYTES = int(PR_LINES * a.fill), int(PR_BYTES * a.fill)
    idx = rows(a.index or os.path.join(a.z, "data", "guides", "pages", "_index.tsv"))
    skipped = []
    by_skill = collections.OrderedDict()
    # 転送の無い重複（同じ原本 source_path を別 URL で出しているページ。例 create-first-function-cli-python と
    # how-to-create-function-azure-cli）: canonicalUrl と一致する URL を残す
    groups = collections.defaultdict(list)
    for r in idx:
        if r["status"].startswith("ok") and r["source_path"]:
            groups[(r["source_repo"], r["source_path"])].append(r)
    dup_src = {}
    for k, rs in groups.items():
        if len(rs) < 2:
            continue
        def canon(r):
            try:
                c = json.load(open(r["input_path"] + ".meta.json", encoding="utf-8")).get("canonicalUrl", "")
            except Exception:
                c = ""
            return r["url"].split("?")[0].rstrip("/") == c.rstrip("/")
        keep = next((r for r in rs if canon(r)), rs[0])
        for r in rs:
            if r is not keep:
                dup_src[r["url"]] = keep["url"]
    descs = {}
    if a.raw_md:
        from guide_fetch import front, raw_path
        for r in idx:
            mp = raw_path(a.raw_md, r["url"], "md")
            if os.path.exists(mp):
                descs[r["url"]] = front(open(mp, encoding="utf-8", errors="replace").read(8000)).get("description", "")
    for r in idx:
        reason = None
        if r["url"] in dup_src:
            reason = f"duplicate-source (same source_path as {dup_src[r['url']]})"
        if reason:
            pass
        elif not r["status"].startswith("ok"):
            reason = r["status"]
        elif r["tier_page"] not in ("1", "3"):
            reason = f"tier {r['tier_page']}"
        elif r["page_type"] in ("landing", "hub", "Hub", "Landing"):
            reason = "landing page (link cards only)"
        if reason:
            skipped.append((r["skill"], r["url"], r["target_path"], reason))
            continue
        cl, cb = int(r["clean_lines"]), int(r["clean_bytes"])
        # 入力がページ上限を超えるか、見積もり（scope）が上限を超えるページは行範囲に割る
        _big = cl > PAGE_LINES or cb > PAGE_BYTES
        if not _big and a.mode == "scope":
            _sl, _sb = scope_size(r["input_path"])
            _big = _sl * a.ratio_lines + PAGE_FIXED_LINES > PAGE_LINES or _sb * a.ratio_bytes + PAGE_FIXED_BYTES > PAGE_BYTES
        if _big:
            # 1 ページに収まらない入力: 行範囲ごとの行（part）に展開し、各 part を 1 出力ページにする
            parts = chunks(r["input_path"])
            stem = r["target_path"][:-3]
            for k, (s, e, nl, nb, hd) in enumerate(parts, 1):
                q = dict(r)
                q["description"] = descs.get(r["url"], "")
                try:
                    _m = json.load(open(r["input_path"] + ".meta.json", encoding="utf-8"))
                except Exception:
                    _m = {}
                _q = urllib.parse.parse_qs(urllib.parse.urlparse(r["url"]).query).get("view", [""])[0]
                q["view"] = _q or (_m.get("defaultMoniker", "") if _m.get("monikers", "") not in ("", "[]") else "")
                q["h1_source"] = "html" if r.get("html") == "yes" else "title"
                q["target_path"] = f"{stem}-{k}.md"
                q["input_range"] = f"{s}-{e}"
                _fl = ""
                if nl + 12 > PAGE_LINES or nb + 600 > PAGE_BYTES:
                    # 1 つのフェンス（コード・出力例）だけで上限を超える: フェンスの途中では機械的に切らない
                    # コーディネーター決定（decisions.md「guides-units-v7 の未決点」）: フェンスを分割・省略せず 1 ページのまま載せる。
                    # ページの目安 1,500 行は慣行で、unit の上限（4,350 行 / 328,000 B）を満たせばよい
                    _fl = ("; oversized-part (one code block is larger than the 1,500-line page target: keep it whole on this page, "
                           "do not split or trim it; allowed by decision because the unit stays within the PR cap)")
                # コードの有無・外すコードは part の行範囲で数える（guide_check_unit.py も範囲で判定する）
                _st = scope_stats(r["input_path"], s, e)
                if _st[2] == 0:
                    _fl += "; no-code (no in-scope code block: write no fence, add the `- No official example:` Notes line, do not borrow)"
                if _has_dropped_code(_range_text(r["input_path"], s, e)):
                    _fl += (f"; dropped-code={_st[3] - _st[2]} (C# / Java / Go code: remove it and add the Notes Adapted line, "
                            "count = fences not kept)")
                q["fences"] = _st[3]
                # ページ単位の印も part 行に付ける（試行 2026-12-02: tier3 と <br> の欠落が part 行で落ちていた）
                _rt = _range_text(r["input_path"], s, e)
                if r["br_unrestored"] not in ("", "0") and "|" in _rt:
                    _fl += (f"; br-unrestored (the page has {r['br_unrestored']} or more lost line breaks in table cells: "
                            f"check the tables of this range against {r['url']})")
                _pv = len(re.findall(r"^<!-- pivot:", _rt, re.M))
                if _pv:
                    _fl += f"; pivots={_pv} (keep every in-scope pivot, replace markers)"
                if r["tier_page"] == "3":
                    _fl += "; tier3 (show CC BY 4.0 and MIT in Notes)"
                _tc = _tag_check(_rt)
                if _tc:
                    _fl += f"; tag-check={_tc} (fences tagged C / groovy: apply the mis-tagged fence rule)"
                q.update({"est_lines": max(MIN_PAGE_LINES, nl + 12), "est_bytes": max(MIN_PAGE_BYTES, nb + 600),
                          "flags": f"part={k}/{len(parts)} (long page: read lines {s}-{e} of the input, starting at '{hd[:60].replace(';', ',')}', "
                                   f"write a full page with front matter and Notes, ratio 1.0 assumed)" + _fl})
                by_skill.setdefault(r["skill"], []).append(q)
            continue
        r["description"] = descs.get(r["url"], "")
        try:
            meta = json.load(open(r["input_path"] + ".meta.json", encoding="utf-8"))
        except Exception:
            meta = {}
        q = urllib.parse.parse_qs(urllib.parse.urlparse(r["url"]).query).get("view", [""])[0]
        mons = meta.get("monikers", "")
        # 版付きのページ（monikers が空でない）は ?view= を source に明示する（URL に無ければ既定の moniker）
        r["view"] = q or (meta.get("defaultMoniker", "") if mons and mons != "[]" else "")
        r["h1_source"] = "html" if r.get("html") == "yes" else "title"
        if a.mode == "scope":
            sl, sb = scope_size(r["input_path"])
            r["scope_lines"] = sl
            el = max(MIN_PAGE_LINES, math.ceil(sl * a.ratio_lines) + PAGE_FIXED_LINES)
            eb = max(MIN_PAGE_BYTES, math.ceil(sb * a.ratio_bytes) + PAGE_FIXED_BYTES)
        else:
            el = max(MIN_PAGE_LINES, math.ceil(cl * a.ratio_lines))
            eb = max(MIN_PAGE_BYTES, math.ceil(cb * a.ratio_bytes))
        flags = []
        r["input_range"] = f"1-{cl}"
        _f = scope_stats(r["input_path"])[2]
        if _f == 0:
            # 2026-12-02 決定: コードの無いページは gcp-architecture と同じ例外（fence を置かない。借用・捏造しない）
            flags.append("no-code (no in-scope code block: write no fence, add the `- No official example:` Notes line, do not borrow)")
        if _has_dropped_code(_range_text(r["input_path"])):
            flags.append(f"dropped-code={int(r['fences'] or 0) - _f} (C# / Java / Go code: remove it and add the Notes Adapted line, "
                         "count = fences not kept)")
        if r["br_unrestored"] not in ("", "0"):
            flags.append(f"br-unrestored={r['br_unrestored']} (a lower bound: check every table cell against the .html copy or {r['url']})")
        if int(r["pivot_markers"] or 0):
            flags.append(f"pivots={r['pivot_markers']} (keep every in-scope pivot, replace markers)")
        if r["tier_page"] == "3":
            flags.append("tier3 (show CC BY 4.0 and MIT in Notes)")
        _tc = _tag_check(_range_text(r["input_path"]))
        if _tc:
            flags.append(f"tag-check={_tc} (fences tagged C / groovy: apply the mis-tagged fence rule)")
        r.update({"est_lines": el, "est_bytes": eb, "flags": "; ".join(flags)})
        by_skill.setdefault(r["skill"], []).append(r)

    cols = ["seq", "url", "input_path", "input_range", "sections_index", "target_path", "category", "readme_path", "readme_action",
            "est_lines", "est_bytes", "clean_lines", "scope_lines", "fences", "go_fences", "tier_page", "git_commit_id", "source_repo",
            "mirror_blob_url", "updated_at", "retrieved", "view", "h1_source", "title_md", "toc_title", "description", "flags"]
    units = []
    summary = []
    for sk, ps in by_skill.items():
        cats = collections.OrderedDict()
        for p in ps:
            cats.setdefault(p["category"], []).append(p)
        sk_units = []
        # スキルの最初の unit は LICENSE.md を含む（layout.md v1.4 §6）。その大きさを最初の unit の予約に入れる。
        # 現行は layout.md §6 の生成物（v1.6 で out/gen5）。無いスキルは前の版の実物で代える（版が変わって大きさが変わったら unit を作り直す）
        lt, lic_from = "", ""
        for g in ("gen5", "gen4", "gen3", "gen2"):
            for lic in (os.path.join(a.z, "out", g, sk, "LICENSE.md"), os.path.join(a.z, "out", g, "_license-only", sk, "LICENSE.md")):
                if not lt and os.path.exists(lic):
                    lt, lic_from = open(lic, encoding="utf-8").read(), g
        lic_l, lic_b = lt.count("\n"), len(lt.encode("utf-8"))
        if not lt:
            print(f"WARN no LICENSE.md for {sk} in out/gen5 .. out/gen2")
        elif lic_from != "gen5":
            print(f"INFO LICENSE.md size for {sk} taken from out/{lic_from} ({lic_l} lines / {lic_b} B)")
        cur, cl, cb = [], lic_l, lic_b
        cats_in_cur = set()

        def cost(p, new_cat):
            return (p["est_lines"] + 1 + (README_NEW_LINES if new_cat else 0),
                    p["est_bytes"] + README_ROW_BYTES + (README_NEW_BYTES if new_cat else 0))

        def flush():
            nonlocal cur, cl, cb, cats_in_cur
            if cur:
                sk_units.append((cur, cl, cb))
                cur, cl, cb = [], 0, 0
            cats_in_cur = set()

        for c, cps in cats.items():
            tl = sum(cost(p, i == 0)[0] for i, p in enumerate(cps))
            tb = sum(cost(p, i == 0)[1] for i, p in enumerate(cps))
            # カテゴリごと入るなら現 unit に、入らないが単独なら 1 unit に収まる場合は新しい unit で始める
            fits_cur = cl + tl <= PR_LINES and cb + tb <= PR_BYTES and len(cur) + len(cps) <= a.max_pages
            fits_alone = tl <= PR_LINES and tb <= PR_BYTES and len(cps) <= a.max_pages
            if not fits_cur and fits_alone:
                flush()
            for p in cps:
                new_cat = c not in cats_in_cur
                l, b = cost(p, new_cat)
                if cur and (cl + l > PR_LINES or cb + b > PR_BYTES or len(cur) + 1 > a.max_pages):
                    flush()
                    new_cat = True
                    l, b = cost(p, True)
                cur.append(p)
                cats_in_cur.add(c)
                cl += l
                cb += b
        flush()
        seen_cat = set()
        m = len(sk_units)
        for n, (us, ul, ub) in enumerate(sk_units, 1):
            uid = f"{sk}-{n}"
            new_cats, app_cats = [], []
            for p in us:
                rp = p["target_path"].rsplit("/", 1)[0] + "/README.md"
                p["readme_path"] = rp
                if p["category"] not in seen_cat:
                    p["readme_action"] = "create"
                    seen_cat.add(p["category"])
                    new_cats.append(p["category"])
                else:
                    p["readme_action"] = "append" if p["category"] not in new_cats else "create"
                    if p["category"] not in new_cats and p["category"] not in app_cats:
                        app_cats.append(p["category"])
            with open(os.path.join(a.out, uid + ".tsv"), "w", encoding="utf-8") as f:
                f.write("\t".join(cols) + "\n")
                for i, p in enumerate(us, 1):
                    p["seq"] = i
                    f.write("\t".join(str(p.get(k, "")).replace("\t", " ") for k in cols) + "\n")
            nflag = collections.Counter()
            for p in us:
                for fl in p["flags"].split("; "):
                    if fl:
                        nflag[fl.split(" ")[0].split("=")[0]] += 1
            units.append((uid, sk, n, m, len(us), ul, ub, ",".join(new_cats), ",".join(app_cats),
                          " ".join(f"{k}:{v}" for k, v in sorted(nflag.items()))))
        summary.append((sk, len(ps), m, sum(u[1] for u in sk_units), sum(u[2] for u in sk_units), len(cats)))
    with open(os.path.join(a.out, "_units.tsv"), "w", encoding="utf-8") as f:
        f.write("unit\tskill\tpart\tof\tpages\test_lines\test_bytes\tnew_categories\tappended_categories\tflag_counts\n")
        for u in units:
            f.write("\t".join(map(str, u)) + "\n")
    with open(os.path.join(a.out, "_summary.tsv"), "w", encoding="utf-8") as f:
        f.write("skill\tpages\tunits\test_lines\test_bytes\tcategories\n")
        for s in summary:
            f.write("\t".join(map(str, s)) + "\n")
    with open(os.path.join(a.out, "_skipped.tsv"), "w", encoding="utf-8") as f:
        f.write("skill\turl\ttarget_path\treason\n")
        for s in skipped:
            f.write("\t".join(map(str, s)) + "\n")
    over = [u for u in units if u[5] > PR_LINES or u[6] > PR_BYTES]
    print(f"mode={a.mode} ratio lines={a.ratio_lines} bytes={a.ratio_bytes} max_pages={a.max_pages} fill={a.fill} "
          f"cap={PR_LINES} lines / {PR_BYTES} B")
    print(f"skills={len(summary)} pages_in_units={sum(s[1] for s in summary)} units={len(units)} "
          f"est_lines={sum(s[3] for s in summary)} est_bytes={sum(s[4] for s in summary)} skipped={len(skipped)} "
          f"units_over_cap={len(over)}")
    sc = collections.Counter(s[3] for s in skipped)
    print("skipped by reason: " + str(dict(collections.Counter(s[3].split(' (')[0] for s in skipped))))
    return 1 if over else 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
