#!/usr/bin/env python3 -I
"""AWS 波 1 の手書きガイドを PR 単位（issue = unit = PR）に分ける（brief-guides.md task 5、2026-12-02）。

Azure の guide_units.py に倣う。入力は data/guides/pages/_index.tsv（guide_fetch.py clean の結果）と各スキルの
data/guides/<skill>.tsv（棚卸しの順 = llms.txt の順）。status = include かつ取得済みのページだけを詰める。

見積もり: 整形済み入力の行・バイト × 比（引数。GCP の手書きと twin の実測、パイロットで較正）。1 ページの下限は
MIN_PAGE_LINES 行 / MIN_PAGE_BYTES（frontmatter・H1・節見出し・fence・Notes の Source・Related）。
カテゴリ README は新設 4 行 + 1 ページ 1 行。上限: 1 unit の出力 4,350 行 / 328,000 B（4,500 / 340,000 から部分版
SKILL.md の 150 / 12,000 を引く。plan_units.py の RESERVE と同じ）、1 unit MAX_PAGES ページ。
1 ページの見積もりが 1,500 行 / 100,000 B を超えるものは、入力の見出し（sections.tsv、レベル 2〜3）で
part=k/n の行に分ける（1 行 = 1 出力ページ `<name>-<k>.md`）。
カテゴリはできるだけ 1 unit に収め、入らなければ次の unit を始め、1 カテゴリが上限を超えるときだけ分ける。
unit の番号はそのスキルの機械生成 unit（out/units-v7/<skill>-<n>.txt）の後に続ける。
コードの無いページ（fence 0）には no-code、同じ toc の親（カテゴリ）に fence のあるページがあれば donor 候補を付ける
（task 3 の 3 区分: has-code / no-code+donor / no-code+no-donor）。

Usage: python3 -I guide_units.py <A> <out_dir> <ratio_lines> <ratio_bytes> [--max-pages N] [--skills a,b] [--overhead L,B]
出力: <out_dir>/<skill>-<n>.tsv、_units.tsv、_summary.tsv、_skipped.tsv、_codeless.tsv
"""
import argparse
import collections
import csv
import math
import os
import re
import sys

PR_LINES, PR_BYTES = 4350, 328000
PAGE_LINES, PAGE_BYTES = 1500, 100000
MIN_PAGE_LINES, MIN_PAGE_BYTES = 25, 1500
README_NEW_LINES, README_NEW_BYTES = 4, 120
README_ROW_LINES, README_ROW_BYTES = 1, 160
W1 = ["aws-iam", "aws-cli", "aws-sdk-js", "aws-sdk-python", "aws-sdk-rust", "aws-cloudformation", "aws-cdk",
      "aws-lambda", "aws-s3", "aws-dynamodb"]
# 未決のユーザー判断に依存して unit を止めるもの（ISSUE の Flags に出す）
BLOCKED = {
    "aws-sdk-python": "blocked: LICENSE.md has no chapter for the boto3 rst source (boto/boto3 1.44.15, Apache-2.0); "
                      "make_license_draft.py must add it before these units are issued",
}


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


NOCODE_L, NOCODE_B = 25, 1000
OVER_L, OVER_B = 0, 0  # 1 ページの固定分（frontmatter・H2・Notes の Source・Related）。--overhead で与える


def est(lines, by, rl, rb):
    return (max(MIN_PAGE_LINES, math.ceil(lines * rl) + OVER_L), max(MIN_PAGE_BYTES, math.ceil(by * rb) + OVER_B))


FENCE_RE = re.compile(r"^\s*(```+|~~~+)")
OPT_RE = re.compile(r"^`--[A-Za-z0-9][A-Za-z0-9-]*` \(")


def _headings(text):
    """sections_index が無い入力の見出し [(start, level)]（fence の外の # 行）。"""
    out, in_f = [], False
    for i, ln in enumerate(text, 1):
        if FENCE_RE.match(ln):
            in_f = not in_f
            continue
        m = re.match(r"^(#{1,6})\s+", ln)
        if m and not in_f:
            out.append((i, len(m.group(1))))
    return out


def tables(text):
    """Markdown の表 [(header_line, last_line)]（1 始まり）。header の次の行が区切り行（---）のものだけ。fence の外。"""
    out, in_f, i, n = [], False, 1, len(text)
    while i <= n:
        ln = text[i - 1]
        if FENCE_RE.match(ln):
            in_f = not in_f
            i += 1
            continue
        if not in_f and ln.lstrip().startswith("|") and i < n and re.match(r"^\s*\|[\s:|-]+\|?\s*$", text[i]) \
                and "-" in text[i]:
            j = i + 1
            while j + 1 <= n and text[j].lstrip().startswith("|"):
                j += 1
            out.append((i, j))
            i = j + 1
            continue
        i += 1
    return out


def fine_cuts(text):
    """行単位の分割点 {line: (header_start, header_end) or None}（決定 guides v4、2026-12-02）。
    表の各データ行の前（2 行目以降のデータ行。分けた部分の先頭に表の見出し行と区切り行を繰り返す）と、
    CLI リファレンスの Options の各項目（`--name` (type) で始まる行）の前。"""
    cuts, in_f = {}, False
    for h, e in tables(text):
        for k in range(h + 3, e + 1):
            cuts[k] = (h, h + 1)
    for i, ln in enumerate(text, 1):
        if FENCE_RE.match(ln):
            in_f = not in_f
            continue
        if not in_f and OPT_RE.match(ln) and i not in cuts:
            cuts[i] = None
    return cuts


def _pack(cuts, hdr, n, acc, limit_l, limit_b):
    parts, start, last_cut = [], 1, None
    def size(a, b):  # 部分 [a, b] の行・バイト（繰り返す見出し行を含む）
        h = hdr.get(a)
        hl = (h[1] - h[0] + 1) if h else 0
        hb = (acc[h[1]] - acc[h[0] - 1]) if h else 0
        return b - a + 1 + hl, acc[b] - acc[a - 1] + hb
    for c in cuts + [n + 1]:
        sl, sb = size(start, c - 1)
        if (sl > limit_l or sb > limit_b) and last_cut and last_cut > start:
            parts.append((start, last_cut - 1))
            start = last_cut
        last_cut = c
    parts.append((start, n))
    return parts, size


def split_rows(r, rl, rb):
    """見積もりがページ上限を超える入力を見出しで分ける。[(start, end, est_l, est_b, header)]。
    見出しだけでは 1 部分が上限を超える入力は、表の行と CLI の Options の項目でも分ける（header は繰り返す表の
    見出し行の範囲 (a, b) か None。決定 guides v4）。"""
    path = r["input_path"]
    text = open(path, encoding="utf-8").read().split("\n")
    n = len(text)
    secs = []
    sp = r.get("sections_index") or ""
    if sp and os.path.exists(sp):
        secs = [(int(x["start"]), int(x["level"])) for x in tsv(sp) if int(x["level"]) in (2, 3, 4)]  # AWS のタブは #### [ Label ]
    elif r.get("note", "").startswith("cli-reference"):
        secs = [(s, lv) for s, lv in _headings(text) if lv in (2, 3, 4)]
    cuts = sorted({s for s, _ in secs if s > 1})
    limit_l = PAGE_LINES * 0.85 / max(rl, 0.01)
    limit_b = PAGE_BYTES * 0.85 / max(rb, 0.01)
    acc = [0] * (n + 2)
    for i, ln in enumerate(text, 1):
        acc[i] = acc[i - 1] + len(ln.encode("utf-8")) + 1
    parts, size = _pack(cuts, {}, n, acc, limit_l, limit_b)
    hdr = {}
    if any(size(s, e)[0] > limit_l or size(s, e)[1] > limit_b for s, e in parts):
        hdr = fine_cuts(text)
        parts, size = _pack(sorted(set(cuts) | set(hdr)), hdr, n, acc, limit_l, limit_b)
    out = []
    for s, e in parts:
        lines, by = size(s, e)
        el, eb = est(lines, by, rl, rb)
        out.append((s, e, el, eb, hdr.get(s)))
    return out, bool(hdr)


def machine_units(A, sk):
    if sk == "aws-cli" and os.path.exists(os.path.join(A, "out", "cli-waiters", "_units.tsv")):
        return len(tsv(os.path.join(A, "out", "cli-waiters", "_units.tsv")))
    d = os.path.join(A, "out", "units-v7")
    return len([f for f in os.listdir(d) if re.match(rf"^{re.escape(sk)}-\d+\.txt$", f)]) if os.path.isdir(d) else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("A")
    ap.add_argument("out")
    ap.add_argument("rl", type=float)
    ap.add_argument("rb", type=float)
    ap.add_argument("--max-pages", type=int, default=30)
    ap.add_argument("--skills", default=",".join(W1))
    ap.add_argument("--overhead", default="0,0", help="1 ページの固定分 lines,bytes（パイロットで較正）")
    ap.add_argument("--rows", default="", help="v2: guide_scope_v2.py の data/guides/v2/_rows.tsv を入力にする")
    # 波 2 以降（2026-12-11）: 機械生成 unit の数と 1 unit の出力上限（部分版 SKILL.md の予約を引いた値）を与える
    ap.add_argument("--machine-units", type=int, default=None, help="unit の番号をこの数の後から振る（既定: out/units-v7 を数える）")
    ap.add_argument("--pr-lines", type=int, default=None)
    ap.add_argument("--pr-bytes", type=int, default=None)
    a = ap.parse_args()
    global PR_LINES, PR_BYTES
    PR_LINES = a.pr_lines or PR_LINES
    PR_BYTES = a.pr_bytes or PR_BYTES
    if a.rows:
        BLOCKED.clear()  # v2: aws-sdk-python は LICENSE.draft.aws-sdk-python.md（6 章 boto3）で解除
    global OVER_L, OVER_B
    OVER_L, OVER_B = (int(x) for x in a.overhead.split(","))
    A, OUT = a.A, a.out
    os.makedirs(OUT, exist_ok=True)
    G = os.path.join(A, "data", "guides")
    idx = {r["url"]: r for r in tsv(os.path.join(G, "pages", "_index.tsv"))} if not a.rows else {}
    units, skipped, codeless, summary = [], [], [], []
    v2 = collections.defaultdict(list)
    if a.rows:
        for r in tsv(a.rows):
            v2[r["skill"]].append(r)
    for sk in a.skills.split(","):
        inv = tsv(os.path.join(G, f"{sk}.tsv")) if not a.rows else []
        rows = []
        for r in v2.get(sk, []):
            # v2: 見積もりは外す言語を除いた scope、コードの有無は残す fence（fences_kept）で決める
            if r["status"] != "include":
                continue
            if not r["input_path"]:
                skipped.append((sk, r["url"], "not fetched / not cleaned"))
                continue
            if "html-not-markdown" in r["note"] or "moved-stub" in r["note"] or "redirect:" in r["note"]:
                skipped.append((sk, r["url"], r["note"]))
                continue
            rows.append(dict(r, clean_lines=r["lines"], lines=r["scope_lines"], bytes=r["scope_bytes"],
                             fences=r["fences_kept"]))
        for r in inv:
            if r["status"] != "include":
                continue
            x = idx.get(r["url"])
            if not x or x["http"] != "200" or not x["input_path"]:
                skipped.append((sk, r["url"], "not fetched / not cleaned: " + ((x or {}).get("note") or "")))
                continue
            if "html-not-markdown" in x["note"] or "moved-stub" in x["note"] or "redirect:" in x["note"]:
                skipped.append((sk, r["url"], x["note"]))
                continue
            rows.append(dict(r, **{k: x[k] for k in ("input_path", "lines", "bytes", "fences", "fence_langs", "retrieved",
                                                     "doc_history_date", "sections_index", "note")}))
        # task 3: コードの無いページの区分（donor 候補 = 同じカテゴリで fence のあるページ）
        by_cat = collections.defaultdict(list)
        for r in rows:
            by_cat[r["category"]].append(r)
        by_top = collections.defaultdict(list)
        by_guide = collections.defaultdict(list)
        for r in rows:
            by_top[(r["guide"], r.get("toc1", ""))].append(r)
            by_guide[r["guide"]].append(r)
        for r in rows:
            r["flags"] = []
            if r.get("dropped_langs"):
                r["flags"].append("dropped-lang=" + r["dropped_langs"].replace(" ", "_"))
            for tag in ("cli-reference", "cdk-readme"):
                if (r.get("note") or "").startswith(tag):
                    r["flags"].append(tag)
            if (r.get("reason") or "").startswith("short-prose"):
                # 決定 guides 1: 短い本文のページは同じカテゴリの関連ページへ統合（借用しない）。donors は統合先の候補
                r["flags"].append("merge-short")
                r["donors"] = " ".join(x["html_url"] for x in by_cat[r["category"]] if x["url"] != r["url"]
                                       and not (x.get("reason") or "").startswith("short-prose"))[:600]
                codeless.append((sk, r["category"], r["url"], "short-prose-merge", 0))
            elif int(r["fences"]) == 0:
                # donor: 同じカテゴリ → (v2) 同じガイドで TOC の第 1 階層が同じ → 同じガイド
                tiers = [by_cat[r["category"]]]
                if a.rows:
                    tiers += [by_top[(r["guide"], r.get("toc1", ""))] if r.get("toc1") else [], by_guide[r["guide"]]]
                donors, tier = [], 0
                for k, pool in enumerate(tiers, 1):
                    donors = [x for x in pool if int(x["fences"]) > 0 and x["url"] != r["url"]]
                    if donors:
                        tier = k
                        break
                r["flags"].append("no-code")
                if tier != 1:
                    # 決定 guides 1: カテゴリに借用元が無いページ（v1 の no-donor）は統合する。donors は統合先の候補
                    r["flags"].append("merge")
                r["donors"] = " ".join(x["html_url"] for x in donors[:5])
                codeless.append((sk, r["category"], r["url"],
                                 ["no-code+no-donor", "no-code+donor(category)", "no-code+donor(toc-top)", "no-code+donor(guide)"][tier],
                                 len(donors)))
            else:
                r["donors"] = ""
            if r.get("sections_index") == "" and int(r["lines"]) > 400:
                r["flags"].append("no-sections-index")
            if "label-restore" in (r.get("note") or ""):
                r["flags"].append("label-restore")
        # 出力行（分割を含む）
        out_rows = []
        for r in rows:
            el, eb = est(int(r["lines"]), int(r["bytes"]), a.rl, a.rb)
            if el > PAGE_LINES * 0.85 or eb > PAGE_BYTES * 0.85:
                parts, fine = split_rows(r, a.rl, a.rb)
                for k, (s, e, pl, pb, h) in enumerate(parts, 1):
                    if fine:
                        # 決定 guides v4: 表の行・CLI の項目でも分けたページは <page>-part-<n>.md、Notes に
                        # "Part n of m of <URL>"、Related に他の部分。repeat-header は部分の先頭に繰り返す表の見出し行
                        tp = r["target_path"][:-3] + f"-part-{k}.md"
                        fl = list(r["flags"]) + [f"part={k}/{len(parts)}", "row-split"] + \
                            ([f"repeat-header={h[0]}-{h[1]}"] if h else [])
                    else:
                        tp = r["target_path"][:-3] + (f"-{k}.md" if len(parts) > 1 else ".md")
                        fl = list(r["flags"]) + ([f"part={k}/{len(parts)}"] if len(parts) > 1 else [])
                    if pl > PAGE_LINES or pb > PAGE_BYTES:
                        fl.append("oversized-part")
                    out_rows.append(dict(r, input_range=f"{s}-{e}", target_path=tp, est_lines=pl, est_bytes=pb, flags=fl))
            else:
                if "no-code" in r["flags"]:  # 借用した fence・見出し・Notes の Snippet 行（パイロット aws-iam-46 の実測 +37 行 / +1,936 B）
                    el, eb = el + NOCODE_L, eb + NOCODE_B
                out_rows.append(dict(r, input_range=f"1-{int(r.get('clean_lines', r['lines'])) + 1}", est_lines=el, est_bytes=eb, flags=r["flags"]))
        # 詰める（カテゴリ単位、入らなければ次の unit）
        cats = collections.OrderedDict()
        for r in out_rows:
            cats.setdefault(r["category"], []).append(r)
        packs, cur, cl, cb, seen_cat = [], [], 0, 0, set()

        def cost(rs, new_cat):
            return (sum(int(x["est_lines"]) + README_ROW_LINES for x in rs) + (README_NEW_LINES if new_cat else 0),
                    sum(int(x["est_bytes"]) + README_ROW_BYTES for x in rs) + (README_NEW_BYTES if new_cat else 0))

        for c, rs in cats.items():
            l, b = cost(rs, True)
            if cur and (cl + l > PR_LINES or cb + b > PR_BYTES or len(cur) + len(rs) > a.max_pages):
                packs.append(cur)
                cur, cl, cb = [], 0, 0
            if l <= PR_LINES and b <= PR_BYTES and len(rs) <= a.max_pages:
                cur += rs
                cl += l
                cb += b
                continue
            for x in rs:  # 1 カテゴリが上限を超える: ページ単位で詰める
                first = x["category"] not in {y["category"] for y in cur}
                l1, b1 = cost([x], first)
                if cur and (cl + l1 > PR_LINES or cb + b1 > PR_BYTES or len(cur) + 1 > a.max_pages):
                    packs.append(cur)
                    cur, cl, cb = [], 0, 0
                    l1, b1 = cost([x], True)
                cur.append(x)
                cl += l1
                cb += b1
        if cur:
            packs.append(cur)
        m = machine_units(A, sk) if a.machine_units is None else a.machine_units
        made_cats = set()
        for gi, p in enumerate(packs, 1):
            n = m + gi
            name = f"{sk}-{n}"
            new_c, app_c = [], []
            for x in p:
                c = x["category"]
                if c not in made_cats and c not in new_c:
                    new_c.append(c)
                elif c in made_cats and c not in app_c:
                    app_c.append(c)
            lines_tot = sum(int(x["est_lines"]) for x in p) + len(p) + README_NEW_LINES * len(new_c)
            bytes_tot = sum(int(x["est_bytes"]) for x in p) + README_ROW_BYTES * len(p) + README_NEW_BYTES * len(new_c)
            cols = ["seq", "url", "html_url", "input_path", "input_range", "sections_index", "target_path", "category",
                    "category_label", "readme_path", "readme_action", "est_lines", "est_bytes", "clean_lines", "scope_lines", "fences",
                    "fence_langs", "retrieved", "doc_history_date", "guide", "guide_base", "title", "desc", "donors", "flags"]
            with open(os.path.join(OUT, f"{name}.tsv"), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter="\t", lineterminator="\n")
                w.writerow(cols)
                for i, x in enumerate(p, 1):
                    c = x["category"]
                    act = "create" if (c in new_c and not any(y["category"] == c for y in p[:i - 1])) else "append"
                    if c in made_cats:
                        act = "append"
                    w.writerow([i, x["url"], x["html_url"], x["input_path"], x["input_range"], x.get("sections_index", ""),
                                x["target_path"], c, x.get("category_label", ""),
                                f"skills/{sk}/references/{c}/README.md", act, x["est_lines"], x["est_bytes"], x.get("clean_lines", x["lines"]), x["lines"],
                                x["fences"], x["fence_langs"], x["retrieved"], x["doc_history_date"], x["guide"],
                                x["guide_base"], x["title"], x["desc"], x.get("donors", ""), " ".join(x["flags"])])
            made_cats.update(new_c)
            fl = collections.Counter(f.split("=")[0] for x in p for f in x["flags"])
            units.append(dict(unit=name, skill=sk, guide_part=gi, guide_of=len(packs), machine_units=m, pages=len(p),
                              est_lines=lines_tot, est_bytes=bytes_tot, new_categories=",".join(new_c),
                              appended_categories=",".join(app_c),
                              flag_counts=" ".join(f"{k}:{v}" for k, v in sorted(fl.items())),
                              blocked=BLOCKED.get(sk, "")))
        summary.append(dict(skill=sk, pages_in=len(rows), output_pages=len(out_rows), units=len(packs), machine_units=m,
                            est_lines=sum(u["est_lines"] for u in units if u["skill"] == sk),
                            est_bytes=sum(u["est_bytes"] for u in units if u["skill"] == sk),
                            input_lines=sum(int(r["lines"]) for r in rows), input_bytes=sum(int(r["bytes"]) for r in rows),
                            categories=len(cats), blocked=BLOCKED.get(sk, "")))
    for fn, data in (("_units.tsv", units), ("_summary.tsv", summary)):
        with open(os.path.join(OUT, fn), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(list(data[0].keys()))
            for d in data:
                w.writerow(list(d.values()))
    with open(os.path.join(OUT, "_skipped.tsv"), "w", encoding="utf-8") as f:
        f.write("skill\turl\treason\n")
        for s in skipped:
            f.write("\t".join(s) + "\n")
    with open(os.path.join(OUT, "_codeless.tsv"), "w", encoding="utf-8") as f:
        f.write("skill\tcategory\turl\tbucket\tdonor_candidates\n")
        for s in codeless:
            f.write("\t".join(str(x) for x in s) + "\n")
    tot = collections.Counter()
    for s in summary:
        for k in ("pages_in", "output_pages", "units", "est_lines", "est_bytes", "input_lines", "input_bytes"):
            tot[k] += s[k]
        print("\t".join(str(v) for v in s.values()))
    print("TOTAL", dict(tot), "skipped", len(skipped), "codeless", collections.Counter(c[3] for c in codeless))


if __name__ == "__main__":
    main()
