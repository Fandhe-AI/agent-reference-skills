"""索引スキル azure-services-index の機械生成（layout.md §3.4）。Phase 0 の表（services.tsv / assign.tsv / retirements.tsv /
a_retire_quotes_pages.tsv / old_names.tsv / rbac_ops_by_provider.tsv / rest_providers.tsv / assign_kind.tsv / assign_sdk.tsv）から
1 サービス 1 ページを `references/<hub-category>/<service-slug>.md` に書く。退役告知のある 13 件（ユーザー決定: 索引のみ）もここに載る。

サービス → REST / RBAC / SDK の対応は Phase 0 の表に直接は無い。ここでは次の機械規則で引き、規則をページの Notes に書く:
RBAC provider = rbac_ops_by_provider.tsv の azure_service がサービス名と一致するもの、REST unit = その provider 名前空間の unit、
SDK = その REST unit の先頭ディレクトリと service_dir が一致するパッケージ。az グループはサービス単位の対応が無いので、
担当スキルの az グループを「担当スキルの」と明記して並べる。一致しないものは「対応なし」と書く（推測で埋めない）。
tier 2（公開ミラーなし）のサービスは告知文も転記せず、URL・日付だけと `- Not transcribed:` 行（decisions.md）。

Usage: python3 -I gen_index.py DATA_DIR OUT_DIR [--allow-existing]
"""
import argparse
import gzip
import json
import urllib.parse
import collections
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_common import RETRIEVED, code, esc, pack, page, readme, require_empty, write  # noqa: E402

SK = "azure-services-index"
LEARN = "https://learn.microsoft.com/en-us"


# decisions.md（2026-12-02）: /azure/developer の 33 ページは各言語の azure-sdk-* か azure-developer-tools（Phase 0 の表は索引スキル）
OWNER_OVERRIDE = {"/azure/developer": "azure-sdk-js;azure-sdk-python;azure-sdk-rust;azure-developer-tools"}


def toc_items(data_dir, toc_url):
    """data/toc/ に保存した toc.json（gzip のことがある）を読み、(タイトルの階層, 絶対 URL) を順に返す。無ければ空。"""
    if not toc_url:
        return []
    fn = os.path.join(data_dir, "toc", toc_url.split("://", 1)[-1].replace("/", "__") + ".json")
    if not os.path.exists(fn):
        return []
    b = open(fn, "rb").read()
    try:
        d = json.loads(gzip.decompress(b).decode("utf-8") if b[:2] == b"\x1f\x8b" else b.decode("utf-8"))
    except Exception:
        return []
    base = toc_url.rsplit("/", 1)[0] + "/"
    out = []

    def walk(items, path):
        for it in items or []:
            if not isinstance(it, dict):
                continue
            t = path + [it.get("toc_title") or ""]
            h = it.get("href")
            if h:
                if re.match(r"^https?://", h):
                    u = h
                elif h.startswith("/"):
                    u = "https://learn.microsoft.com" + (h if re.match(r"^/[a-z]{2}-[a-z]{2}/", h) else "/en-us" + h)
                else:
                    u = urllib.parse.urljoin(base, h)
                out.append((t, u))
            walk(it.get("children"), t)
    walk(d.get("items"), [])
    return out


def rows(d, fn):
    return list(csv.DictReader(open(os.path.join(d, fn), encoding="utf-8"), delimiter="\t"))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("out")
    ap.add_argument("--allow-existing", action="store_true")
    a = ap.parse_args()
    if not a.allow_existing:
        require_empty(a.out)
    d = a.data
    svc = rows(d, "services.tsv")
    asg = {(r["service"], r["docs_path"]): r for r in rows(d, "assign.tsv")}
    ret = {r["docs_path"]: r for r in rows(d, "retirements.tsv")}
    quotes = collections.defaultdict(list)
    for r in rows(d, "a_retire_quotes_pages.tsv"):
        quotes[r["url"]].append(r)
    old = collections.defaultdict(list)
    for r in rows(d, "old_names.tsv"):
        old[r["current_name"].lower()].append(r)
    rb = collections.defaultdict(list)
    for r in rows(d, "rbac_ops_by_provider.tsv"):
        rb[r["azure_service"].lower()].append(r["provider"])
    # rp_map.tsv（Learn「Resource providers for Azure services」の表、a_rp_page.py）: 名前空間 → サービス名 / docs パス。
    # docs パスかサービス名が一致すれば、そのサービスの provider とする
    rp_by_path, rp_by_name = collections.defaultdict(list), collections.defaultdict(list)
    for r in rows(d, "rp_map.tsv"):
        if r.get("link_path"):
            rp_by_path[r["link_path"].rstrip("/")].append(r["namespace"])
        rp_by_name[r["service"].lower()].append(r["namespace"])
    units = rows(d, "rest_providers.tsv")
    rb_all = {r["provider"] for r in rows(d, "rbac_ops_by_provider.tsv")}
    az_groups = {r["group"] for r in rows(d, "az_groups.tsv")}
    owner_kind = collections.defaultdict(list)
    for r in rows(d, "assign_kind.tsv"):
        for s in r["skill"].split(";"):
            owner_kind[(r["kind"], s)].append(r["id"])
    sdk = collections.defaultdict(list)
    for r in rows(d, "assign_sdk.tsv"):
        sdk[r["service_dir"]].append(r)
    cats = collections.defaultdict(list)
    seen = set()
    tot = collections.Counter()
    nofence = []
    unmapped = []
    ident_allow = []
    for s in svc:
        name, dp = s["service"], s["docs_path"]
        A = asg.get((name, dp), {})
        skill = OWNER_OVERRIDE.get(dp.rstrip("/"), A.get("skill", ""))
        hub = [c for c in (s.get("hub_categories") or "").split(";") if c and c != "featured"]
        cat = hub[0] if hub else "other"
        sl = slug(name)
        if (cat, sl) in seen:
            sl = slug(name + " " + dp.strip("/").split("/")[-1])
        seen.add((cat, sl))
        tier = (s.get("license_tier") or "?")[:1]
        url = LEARN + dp if dp.startswith("/") else dp
        st = s.get("status") or "unknown"
        R = ret.get(dp)
        toc = toc_items(d, s.get("toc_url"))
        # サービスの toc.json にある ARM テンプレートリファレンス（/azure/templates/microsoft.x）と az リファレンス（/cli/azure/<group>）への
        # リンクからも provider と az グループを引く（Phase 0 の表に無いサービス単位の対応を、Learn の目次そのものから取る）
        tpl = {m.group(1).lower() for _, u in toc for m in [re.search(r"/azure/templates/(microsoft\.[a-z0-9.]+)", u, re.I)] if m}
        ns_case = {p.lower(): p for p in list(rb_all) + [u["provider"] for u in units]}
        provs = sorted(set(rb.get(name.lower(), [])) | set(rp_by_path.get(dp.rstrip("/"), [])) | set(rp_by_name.get(name.lower(), []))
                       | {ns_case.get(t, t) for t in tpl})
        tgroups = sorted({m.group(1) for _, u in toc for m in [re.search(r"/cli/azure/([a-z0-9-]+)", u)] if m and m.group(1) in az_groups})
        pl = {p.lower() for p in provs}
        us = [u for u in units if u["provider"].lower() in pl]
        dirs = sorted({u["spec_path"].split("/")[0] for u in us})
        pk = sorted({(r["lang"], r["package"]) for dd in dirs for r in sdk.get(dd, [])})
        is_out = skill in ("", "OUT") or st in ("retired", "dead-link") or (R and R.get("decision") in ("index-only", "out"))
        if R and R.get("decision") == "index-only":
            owner_txt = "Index only (retirement announced; no azure-* skill covers it)"
        elif skill in ("", "OUT") or st in ("retired", "dead-link") or (R and R.get("decision") == "out"):
            owner_txt = "Out of scope (not covered by an azure-* skill)"
        else:
            owner_txt = ", ".join(f"`{x}`" for x in skill.split(";"))
        L = [f"- Service: {esc(name)}", f"- Documentation: {url}", f"- Status: {esc(st)}", f"- Covered by: {owner_txt}"]
        if s.get("all_titles"):
            L.append(f"- Titles seen on Microsoft Learn: {esc(s['all_titles'].replace(';', '; '))}")
        for o in old.get(name.lower(), []):
            L.append(f"- Former name: {esc(o['old_name'])}")
        if R:
            L.append(f"- Retirement: {esc(R['status'])}, {esc(R['date'])} (announcement: {R['url']})")
            if tier == "1" and quotes.get(R["url"]):
                q = quotes[R["url"]][0]
                L.append(f"- Announcement (verbatim): {esc(q['quote'])}")
        opt = ["| Kind | Items |", "| --- | --- |"]
        opt.append(f"| RBAC resource providers | {', '.join(code(p) for p in provs) or 'none matched'} |")
        opt.append(f"| REST specs (azure-rest-api-specs) | {', '.join(code(u['spec_path']) for u in us) or 'none matched'} |")
        opt.append(f"| SDK packages | {', '.join(code(p) + ' (' + l + ')' for l, p in pk) or 'none matched'} |")
        opt.append(f"| az command groups (linked from the service's table of contents) | {', '.join(code('az ' + g) for g in tgroups) or 'none matched'} |")
        if skill and skill != "OUT" and not is_out:
            ag = sorted(set(x for sk_ in skill.split(";") for x in owner_kind.get(("az", sk_), [])))
            opt.append(f"| az command groups of the covering skill | {', '.join(code('az ' + g) for g in ag) or 'none'} |")
        # decisions.md（2026-12-02、AWS と同じ例外）: 索引ページに公式の例は無いので fence を省き、理由を Notes に書く（借用しない）
        usage = []
        nofence.append(f"{cat}/{sl}.md")
        unmapped.append((name, st, owner_txt, bool(provs), bool(tgroups)))
        gc = s.get("git_commit_id") or ""
        if re.fullmatch(r"[0-9a-f]{7,40}", gc):
            notes = [f"- Source: {url} (git_commit_id {gc}, retrieved {RETRIEVED}; the commit is in a "
                     "Microsoft Learn content repository that may not be public)"]
        else:
            # Phase 0 の取得で git_commit_id が得られなかった（404 等）。識別子を書けないことをそのまま書く（check_skills.py は NG にする）
            notes = [f"- Source: {url} (the Learn page metadata had no commit identifier when the inventory was taken on {RETRIEVED}; status {esc(st)})"]
            # 現行の Learn ページが無い（退役・リンク切れ）ので識別子は書けない。check_skills.py の --allow（kind=ident）に理由付きで渡す
            ident_allow.append((f"{SK}/references/{cat}/{sl}.md", "ident",
                                f"no current Learn page (status {st}); services.tsv has no git_commit_id"))
        if R:
            notes.append(f"- Source: {R['url']} (retirement announcement, retrieved {RETRIEVED})")
        notes.append("- Generated from the Azure Phase 0 inventory: service list and status from the Microsoft Learn table of contents, "
                     "resource providers by matching the service name to the `Azure service` line of the Azure resource provider operations "
                     "article, REST specs by provider namespace, SDK packages by the spec's top-level directory. `none matched` means the "
                     "rule found nothing, not that none exists.")
        notes.append("- No official example: this index page is assembled from inventory data and has no code in its sources.")
        if tier == "3":
            notes.append("- License: the Microsoft Entra documentation is attributed under CC BY 4.0 (text) and MIT (code); see "
                         "[LICENSE.md](../../LICENSE.md).")
        if tier in ("2", "?"):
            notes.append("- Not transcribed: the documentation of this service has no public source repository with an explicit license, "
                         "so only its URL and facts from the inventory are listed.")
        txt = page(url, esc(name), usage, opt + [""] + L, notes, ["- [README](./README.md)"])
        write(os.path.join(a.out, SK, "references", cat, sl + ".md"), txt)
        cats[cat].append((esc(name), f"{esc(st)}; {owner_txt}", sl + ".md"))
        tot["services"] += 1
        tot["with_provider"] += 1 if provs else 0
        tot["status_" + st] += 1
    for c, rr in cats.items():
        write(os.path.join(a.out, SK, "references", c, "README.md"), readme(c, sorted(rr, key=lambda x: x[0].lower())))
    # tier 2 の docs 索引（decisions.md: 公開ミラーの無いサービスのガイドは「URL と見出しのみ」）。置き場所は azure-services-index の
    # references/docs-index/（decisions.md 2026-12-02「gen3 の結果を受けて」: AGENTS.md の azure-* の例外で fence を省けるのは
    # rbac・azure-services-index・Learn のガイドだけなので、担当スキルには置かない）。各ページに担当スキルを書く。
    # 見出しは toc.json の toc_title（ページ本文は取得しない）
    dix = []
    for s in svc:
        name, dp = s["service"], s["docs_path"]
        A = asg.get((name, dp), {})
        skill = OWNER_OVERRIDE.get(dp.rstrip("/"), A.get("skill", ""))
        tier = (s.get("license_tier") or "?")[:1]
        R = ret.get(dp)
        if tier not in ("2", "?") or skill in ("", "OUT", SK) or (s.get("status") in ("retired", "dead-link")) or (R and R.get("decision") in ("index-only", "out")):
            continue
        toc = toc_items(d, s.get("toc_url"))
        if not toc:
            tot["docs_index_no_toc"] += 1
            continue
        dix.append((s, toc, [x for x in skill.split(";") if x]))
    rr, seen = [], set()
    for s, toc, owners in sorted(dix, key=lambda x: slug(x[0]["service"])):
        sl = slug(s["service"])
        assert sl not in seen, f"docs-index slug collision {sl}"
        seen.add(sl)
        url = LEARN + s["docs_path"] if s["docs_path"].startswith("/") else s["docs_path"]
        # URL の `<` `>` `|` 空白はパーセントエンコードする（同じ URL。`view<=x` 等の生の `<` は Markdown で HTML と誤認される）
        enc = lambda u_: u_.replace("<", "%3C").replace(">", "%3E").replace("|", "%7C").replace(" ", "%20")  # noqa: E731
        items = [(i, f"| {esc(' > '.join(t for t in tl if t))} | {enc(u)} |\n") for i, (tl, u) in enumerate(toc)]
        parts = pack(items, frame=(40, 3000))
        own = ", ".join(f"`{o}`" for o in owners)
        for i, pg in enumerate(parts, 1):
            fn = f"{sl}.md" if len(parts) == 1 else f"{sl}-{i}.md"
            usage = [f"- Table of contents of the {esc(s['service'])} documentation on Microsoft Learn, as titles and links only.",
                     f"- Table of contents: {s['toc_url']}", "- Open the linked pages for the content.",
                     f"- Machine-generated pages for this service (REST, az, roles), if any, are in the owning skill: {own}."]
            opt = ["| Title (table-of-contents path) | URL |", "| --- | --- |"] + [t.rstrip("\n") for _, t in pg]
            notes = [f"- Source: {s['toc_url']} (git_commit_id of the landing page {s.get('git_commit_id') or 'n/a'}, retrieved {RETRIEVED})",
                     "- Not transcribed: the documentation of this service has no public source repository with an explicit license, "
                     "so only the table-of-contents titles and URLs are listed (`<`, `>`, `|` and spaces in URLs are percent-encoded).",
                     "- No official example: the table of contents has no code."]
            if not re.fullmatch(r"[0-9a-f]{7,40}", s.get("git_commit_id") or ""):
                notes[0] = f"- Source: {s['toc_url']} (the landing page metadata had no commit identifier; retrieved {RETRIEVED})"
            write(os.path.join(a.out, SK, "references", "docs-index", fn),
                  page(url, esc(s["service"]) + " documentation index" + (f" (part {i}/{len(parts)})" if len(parts) > 1 else ""),
                       usage, opt, notes, ["- [README](./README.md)"]))
            rr.append((esc(s["service"]) + (f" (part {i})" if len(parts) > 1 else ""),
                       f"{len(pg)} table-of-contents entries; owning skill {own}", fn))
            tot["docs_index_pages"] += 1
            tot["docs_index_entries"] += len(pg)
        tot["docs_index_services"] += 1
    if rr:
        write(os.path.join(a.out, SK, "references", "docs-index", "README.md"), readme("docs-index", rr))
    with open(os.path.join(a.out, "check_allow_generated.tsv"), "w", encoding="utf-8") as f:
        f.write("path\tkind\treason\n" + "".join("\t".join(x) + "\n" for x in ident_allow))
    with open(os.path.join(a.out, "index_unmapped.tsv"), "w", encoding="utf-8") as f:
        f.write("service\tstatus\tcovered_by\thas_provider\thas_az_group_from_toc\n")
        for u in unmapped:
            if not (u[3] and u[4]):
                f.write("\t".join(str(x) for x in u) + "\n")
    with open(os.path.join(a.out, "index_report.txt"), "w", encoding="utf-8") as f:
        f.write(f"TOTAL {dict(tot)}\ncategories {len(cats)} {sorted((c, len(v)) for c, v in cats.items())}\n")
        f.write(f"pages without a fence {len(nofence)}\n" + "".join(f"  NOFENCE {x}\n" for x in nofence))
    print(f"index: {dict(tot)} categories={len(cats)} pages_without_fence={len(nofence)}")


if __name__ == "__main__":
    main()
