"""azure-* の規模・PR 数・期間の見積もり（第 2 版。Azure Phase 0-5、2026-12-02 のユーザー決定を反映）。

estimate.py（第 1 版）との違い:
- 割り当ては part A の現行表（assign.tsv / assign_providers.tsv / assign_az.tsv / assign_sdk.tsv / assign_rbac_ops.tsv /
  assign_rbac_roles.tsv）。assign_b.tsv は使わない。
- 機械生成の行数・バイト数は gen_sample.py で全件を試作した実測値（gen_measure.tsv）。式の仮定は使わない。
- ライセンス tier の決定（decisions.md）: tier 2（公開リポジトリ無し）と tier 不明は手書きガイドを 0 行にし、URL と見出しだけの索引にする。
  tier 1 と tier 3（entra-docs）は転記する。
- PR は 1 PR ≤ 4,500 行かつ ≤ 340,000 バイト（GCP / AWS の運用）から部分版 SKILL.md の 150 行 / 12,000 バイトを引いた
  4,350 行 / 328,000 バイトで、スキルごと・手書き / 機械生成ごとに切り上げて数える。行数基準と バイト基準の PR 数を並べ、大きい方を採る。

Usage: python3 -I estimate2.py DATA_DIR GCP_HAND_LINES GCP_HAND_BYTES GCP_HAND_PAGES [PR_LINE_LIMIT] > estimate2.txt

仮定（実測が無いもの）:
- 手書きガイド: 転記対象の Learn ページ数（part A の toc_local_pages。toc_url で重複除去、生成系 TOC の /azure/templates・
  /rest/api/azure を除く）× GCP の手書きページの実測平均（GCP_HAND_LINES / GCP_HAND_PAGES 行、バイトも同様）。
  「対象範囲の全ページを GCP の密度で蒸留する」前提の上限寄りの値。GCP 並みの取捨（1 スキル 140 ページ前後）なら別行の値。
- tier 2 の索引: 1 ページ 1 行 + 1 サービス 20 行、1 行 120 バイト。
- SDK のパッケージ一覧: 1 パッケージ 1 行 + 20 行、1 行 150 バイト。
- samples（計画の「サービススキルは 3 言語の samples 必須」）: samples_owner を持つスキルごとに 3 言語 × 5 件 × 80 行 = 1,200 行、
  1 行 45 バイト（コード主体）。tier 2 のスキルも SDK リポジトリ（MIT）の例から作れる前提で数える。
- ラウンド: GCP 抽出 30 PR の中央値（手書き 4 / 機械生成 2）と 2〜5、期間は GCP 実績 119.6 rounds/day。
"""
import collections
import csv
import math
import os
import sys

D = sys.argv[1]
G_LINES, G_BYTES, G_PAGES = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
GL, GB = G_LINES / G_PAGES, G_BYTES / G_LINES
# 5 番目の引数で 1 PR の行数上限を変えられる（brief の 1,500 行との比較用）。既定は GCP / AWS の運用の 4,500 行
PR_L, PR_B = (int(sys.argv[5]) if len(sys.argv) > 5 else 4500) - 150, 340_000 - 12_000
RH, RM, RATE = 4, 2, 119.6
GENERATED_TOCS = ("/azure/templates", "/rest/api/azure")


def rows(fn):
    return list(csv.DictReader(open(os.path.join(D, fn), encoding="utf-8"), delimiter="\t"))


plan, new = [], []
cur = None
for ln in open(os.path.join(D, "planned_names.txt"), encoding="utf-8"):
    ln = ln.strip()
    if ln.startswith("#"):
        cur = new if "new" in ln else plan
    elif ln:
        cur.append(ln)
SK = plan + new
C = collections.defaultdict(collections.Counter)  # skill -> part -> value

# 手書きガイドと tier
sv = {r["service"]: r for r in rows("services.tsv")}
seen_toc = set()
svc_tier = collections.defaultdict(collections.Counter)
for a in rows("assign.tsv"):
    sk = a["skill"]
    if sk == "OUT":
        continue
    s = sv[a["service"]]
    tier = (s.get("license_tier") or "?")[:1]
    t = "t13" if tier in ("1", "3") else "t2"
    svc_tier[sk][t] += 1
    key = s.get("toc_url") or a["service"]
    if any(s["docs_path"].rstrip("/").endswith(g) for g in GENERATED_TOCS):
        C[sk]["generated_toc_pages_excluded"] += int(s.get("toc_local_pages") or 0)
        continue
    if key in seen_toc:
        continue
    seen_toc.add(key)
    pages = int(s.get("toc_local_pages") or 0)
    if t == "t13":
        C[sk]["guide_pages"] += pages
    else:
        C[sk]["t2_pages"] += pages
        C[sk]["t2_services"] += 1
# Terraform azurerm provider の docs（hashicorp/terraform-provider-azurerm v5.15.0 の website/docs、1,672 ファイル。
# 2026-12-02 の決定で MPL-2.0 の表示付きで転記）。行数・バイトは原本の実測（`find website/docs -type f -exec cat {} + | wc -lc`）
C["azure-terraform"]["azurerm_l"], C["azure-terraform"]["azurerm_b"] = 210219, 8566826
for sk in SK:
    c = C[sk]
    c["guide_l"] = round(c["guide_pages"] * GL)
    c["guide_b"] = round(c["guide_l"] * GB)
    c["t2idx_l"] = c["t2_pages"] + 20 * c["t2_services"]
    c["t2idx_b"] = c["t2idx_l"] * 120

# 機械生成（gen_measure.tsv の実測）
gm = collections.defaultdict(dict)
for r in rows("gen_measure.tsv"):
    gm[(r["kind"], r["id"])][r["part"]] = (int(r["n_items"]), int(r["lines"]), int(r["bytes"]))
ap = {r["spec_path"]: r["skill"] for r in rows("assign_providers.tsv")}
for (kind, ident), parts in gm.items():
    if kind == "rest":
        sk = ap.get(ident, "UNASSIGNED")
        for p in ("ops", "examples", "defs", "ops_table"):
            n, l, b = parts[p]
            C[sk][f"rest_{p}_l"] += l
            C[sk][f"rest_{p}_b"] += b
        C[sk]["rest_n"] += parts["ops"][0]
aa = {r["group"]: r["skill"] for r in rows("assign_az.tsv")}
for (kind, ident), parts in gm.items():
    if kind == "az":
        sk = aa.get(ident, "UNASSIGNED")
        for p in ("full", "sig", "full_core", "sig_core"):
            n, l, b = parts[p]
            C[sk][f"az_{p}_l"] += l
            C[sk][f"az_{p}_b"] += b
        C[sk]["az_n"] += parts["full"][0]
        C[sk]["az_core_n"] += parts["full_core"][0]
ao = {r["provider"].lower(): r["skills"].split(";") for r in rows("assign_rbac_ops.tsv")}
for (kind, ident), parts in gm.items():
    if kind == "rbac_ops":
        for sk in ao.get(ident.lower(), ["UNASSIGNED"]):
            n, l, b = parts["ops"]
            C[sk]["rbac_ops_l"] += l
            C[sk]["rbac_ops_b"] += b
            C[sk]["rbac_ops_n"] += n
ar = {r["id"]: [x for x in r["skills"].split(";") if x] for r in rows("assign_rbac_roles.tsv")}
role_unique = collections.Counter()
for (kind, ident), parts in gm.items():
    if kind == "rbac_role":
        sks = ar.get(ident, ["UNASSIGNED"])
        role_unique["full_l"] += parts["full"][1]
        for sk in sks:
            for p in ("full", "list"):
                C[sk][f"role_{p}_l"] += parts[p][1]
                C[sk][f"role_{p}_b"] += parts[p][2]
            C[sk]["role_n"] += 1
for r in rows("assign_sdk.tsv"):
    if r["list_owner"] != "OUT":
        C[r["list_owner"]]["sdk_n"] += 1
    if r["samples_owner"] not in ("OUT", ""):
        C[r["samples_owner"]]["has_samples"] = 1
# 索引スキル: 全サービス行（OUT を含む）に 1 ページ、1 ページ 40 行・1 行 60 バイト（仮定）
C["azure-services-index"]["index_l"] = 40 * len(sv)
C["azure-services-index"]["index_b"] = 40 * len(sv) * 60
for sk in SK:
    c = C[sk]
    if c["sdk_n"]:
        c["sdk_l"] = c["sdk_n"] + 20
        c["sdk_b"] = c["sdk_l"] * 150
    if c["has_samples"] and not sk.startswith("azure-sdk-"):
        c["samples_l"] = 1200
        c["samples_b"] = 1200 * 45


def parts(sk, v, gmode="full"):
    c = C[sk]
    gl, gb = c["guide_l"], c["guide_b"]
    if gmode == "curated":
        # GCP 並みの取捨: 1 スキルあたり GCP の手書きページ数の中央値 140 ページを上限にする（仮定）
        gl = round(min(c["guide_pages"], 140) * GL)
        gb = round(gl * GB)
    hand_l = gl + c["t2idx_l"] + c["samples_l"] + c["index_l"] + c["azurerm_l"]
    hand_b = gb + c["t2idx_b"] + c["samples_b"] + c["index_b"] + c["azurerm_b"]
    if v == "a":
        m = [("rest_ops", "rest_examples", "rest_defs"), ("az_full",), ("rbac_ops", "role_full")]
    elif v == "b":
        m = [("rest_ops", "rest_defs"), ("az_full",), ("rbac_ops", "role_full")]
    elif v == "c":
        m = [("rest_ops", "rest_defs"), ("az_full_core",), ("rbac_ops", "role_full")]
    else:
        m = [("rest_ops_table",), ("az_sig",), ("rbac_ops", "role_list")]
    keys = [k for g in m for k in g]
    mach_l = sum(c[k + "_l"] for k in keys) + c["sdk_l"]
    mach_b = sum(c[k + "_b"] for k in keys) + c["sdk_b"]
    return hand_l, hand_b, mach_l, mach_b


def prs(l, b):
    pl, pb = math.ceil(l / PR_L) if l else 0, math.ceil(b / PR_B) if b else 0
    return pl, pb, max(pl, pb)


def main():
    print(f"GCP hand pages measured: {G_PAGES} pages, {G_LINES} lines, {G_BYTES} bytes -> {GL:.1f} lines/page, {GB:.1f} bytes/line")
    print(f"PR limit per PR: {PR_L} lines / {PR_B} bytes (4,500 / 340,000 minus 150 / 12,000 for the partial SKILL.md)")
    un = C["UNASSIGNED"]
    print(f"UNASSIGNED: rest ops {un['rest_n']} az cmds {un['az_n']} rbac ops {un['rbac_ops_n']} roles {un['role_n']}")
    o = C["OUT"]
    print(f"OUT (not counted): rest ops {o['rest_n']} az cmds {o['az_n']} (core {o['az_core_n']}) rbac ops {o['rbac_ops_n']} "
          f"roles {o['role_n']} generated TOC pages {sum(C[s]['generated_toc_pages_excluded'] for s in C)}")
    print(f"RBAC roles: unique role page lines {role_unique['full_l']}, after duplication into every owning skill "
          f"{sum(C[s]['role_full_l'] for s in SK)}")
    print()
    hdr = (f"{'skill':30s} {'new':3s} {'svc t13/t2':>10s} {'gd_pages':>8s} {'guides':>8s} {'t2idx':>6s} {'rest_ops':>8s} "
           f"{'az_cmds':>7s} {'roles':>5s} | " + " | ".join(f"{v}:lines  PR(l/b)" for v in "abcd")
           + " | curated b:lines PR | curated c:lines PR")
    print(hdr)
    T = {v: collections.Counter() for v in "abcd"}
    for sk in SK:
        c = C[sk]
        cells = []
        for v in "abcd":
            hl, hb, ml, mb = parts(sk, v)
            h, m = prs(hl, hb), prs(ml, mb)
            T[v]["hl"] += hl
            T[v]["hb"] += hb
            T[v]["ml"] += ml
            T[v]["mb"] += mb
            T[v]["pr_l"] += h[0] + m[0]
            T[v]["pr_b"] += h[1] + m[1]
            T[v]["pr"] += h[2] + m[2]
            T[v]["pr_h"] += h[2]
            T[v]["pr_m"] += m[2]
            cells.append(f"{hl + ml:8d} {h[2] + m[2]:3d}({h[0] + m[0]}/{h[1] + m[1]})")
        for v in "bc":
            hl, hb, ml, mb = parts(sk, v, "curated")
            cells.append(f"{hl + ml:8d} {prs(hl, hb)[2] + prs(ml, mb)[2]:3d}")
        st = svc_tier[sk]
        print(f"{sk:30s} {'*' if sk in new else '':3s} {str(st['t13']) + '/' + str(st['t2']):>10s} {c['guide_pages']:8d} "
              f"{c['guide_l']:8d} {c['t2idx_l']:6d} {c['rest_n']:8d} {c['az_n']:7d} {c['role_n']:5d} | " + " | ".join(cells))
    print()
    for gmode in ("full", "curated"):
      print(f"== guides: {gmode} ==")
      T = {v: collections.Counter() for v in "abcd"}
      for sk in SK:
        for v in "abcd":
            hl, hb, ml, mb = parts(sk, v, gmode)
            h, m = prs(hl, hb), prs(ml, mb)
            for k, x in (("hl", hl), ("hb", hb), ("ml", ml), ("mb", mb), ("pr_l", h[0] + m[0]), ("pr_b", h[1] + m[1]),
                         ("pr", h[2] + m[2]), ("pr_h", h[2]), ("pr_m", m[2])):
                T[v][k] += x
      for v, name in (("a", "as planned (guides for tier 1/3 + REST ops/defs/1 example per op + az core+ext + RBAC roles/ops + SDK lists + samples)"),
                      ("b", "a without REST examples"), ("c", "b with az core only"),
                      ("d", "table-only degraded (REST op table, az syntax+flags, RBAC role list + ops)")):
          t = T[v]
          rounds = t["pr_h"] * RH + t["pr_m"] * RM
          lo, hi = t["pr"] * 2, t["pr"] * 5
          print(f"({v}) {name}: lines hand {t['hl']} + machine {t['ml']} = {t['hl'] + t['ml']}; bytes {(t['hb'] + t['mb']) / 1e6:.1f}MB; "
                f"PRs by lines {t['pr_l']} / by bytes {t['pr_b']} / max per part {t['pr']} (hand {t['pr_h']}, machine {t['pr_m']}); "
                f"rounds {rounds} (2/PR {lo}, 5/PR {hi}); days {rounds / RATE:.1f} ({lo / RATE:.1f}-{hi / RATE:.1f})")
    plan_only = collections.Counter()
    for sk in plan:
        for v in "c":
            hl, hb, ml, mb = parts(sk, v, "curated")
            plan_only["l"] += hl + ml
            plan_only["pr"] += prs(hl, hb)[2] + prs(ml, mb)[2]
    print(f"(c, guides curated, plan's 27 skills only) lines {plan_only['l']} PRs {plan_only['pr']}")
    gp = sum(C[s]["guide_pages"] for s in SK)
    alt = sum(min(C[s]["guide_pages"], 140) for s in SK)
    print(f"guides: transcribable Learn pages (tier 1/3, generated TOCs excluded) {gp}; at GCP density {gp * GL:.0f} lines. "
          f"If curated like GCP (<= 140 pages per skill, the GCP median): {alt} pages = {alt * GL:.0f} lines")


if __name__ == "__main__":
    main()
