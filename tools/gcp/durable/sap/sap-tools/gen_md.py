"""usage: python3 -I gen_md.py <scratch dir $S> <durable/sap> -> durable/sap/sap-selection.md を sel.tsv / unsel.tsv / inv.tsv / budget.tsv / borrow.tsv / tables/*.md / h2/*.tsv / selfcheck.out から組み立てる（静的な判断の文はこのスクリプトに書く）"""
import sys, csv, os, collections
S, OUT = sys.argv[1:3]
rd = lambda f: list(csv.DictReader(open(os.path.join(S, f)), delimiter="\t"))
sel, uns, inv, bud, bor = rd("sel.tsv"), rd("unsel.tsv"), {r["path"]: r for r in rd("inv.tsv")}, rd("budget.tsv"), rd("borrow.tsv")
o = []; w = o.append
tot = {}
for r in bud:
    if r["skill"].startswith("TOTAL"): continue
    t = tot.setdefault(r["skill"], [0, 0, 0, 0, 0]); t[0] += 1; t[1] += int(r["pages"]); t[2] += int(r["lines"]); t[3] += int(r["est"]); t[4] += int(r["nofence"])
def ucls(reason):
    for k, v in (("Deployment Manager の 14", "DM（確定）"), ("25 行以下", "25 行以下のスタブ・索引"), ("索引ページ", "索引・ランディング"), ("ランディング", "索引・ランディング"), ("本文 0 行", "索引・ランディング"),
                 ("DM で VM", "NetWeaver HA の DM 版の対（案 B）"), ("DM ベース", "Db2 HA（DM のみ）"), ("旧版の構成からの移行", "VIP 移行手順（旧構成）"), ("旧版・非推奨", "非推奨（scp）"), ("細部の how-to", "細部の how-to（1 回限りの移行）")):
        if k in reason: return v
    return "その他"
ub = collections.OrderedDict()
for r in uns:
    k = (inv[r["path"]]["skill"], ucls(r["reason"])); b = ub.setdefault(k, [0, 0]); b[0] += 1; b[1] += int(inv[r["path"]]["lines"])
uskill = collections.Counter(); ulines = collections.Counter()
for (sk, _), (n, l) in ub.items(): uskill[sk] += n; ulines[sk] += l

w("# gcp-sap / gcp-sap-apps ガイド選定（2026-12-01）\n")
w("依頼: `brief-sap-selection.md`。母数は core 261 ページ（`sap-phase0/core-prod.tsv`）、twin は `apimig/apimig-twin-dropped/sap__*.md`（2026-11-30 取得、取り直しなし）。行数は `count('\\n')`。\n")
w("## 要約\n")
w("| スキル | カテゴリ | ページ | twin 行（統合前の合計） | 統合後見込み | fence 無し | 予算（約 55,000） |\n|---|---|---|---|---|---|---|")
for sk in ("gcp-sap", "gcp-sap-apps"):
    t = tot[sk]; w(f"| {sk} | {t[0]} | {t[1]} | {t[2]:,} | {t[3]:,} | {t[4]} | {'見込みで内（合計は超過）' if t[2] > 55000 else '内'} |")
w(f"\n- 非選定 {len(uns)} ページ（gcp-sap {uskill['gcp-sap']} / {ulines['gcp-sap']:,} 行、gcp-sap-apps {uskill['gcp-sap-apps']} / {ulines['gcp-sap-apps']:,} 行）。選定 {len(sel)} + 非選定 {len(uns)} = 261。")
w("- 統合後見込み = 統合組ごとに「最大 twin の行数 + 他 twin の非空行のうち最大 twin に無い行数」、統合しないページは twin 行のまま。gcp-sap は統合前の合計 64,043 行で 55,000 を超えるが、HA の RHEL / SLES 対を統合ページにする前提で見込み 54,452 行。予算の判定を見込みで行うか合計で行うかはユーザー確認（下の確認事項 5）。")
w("- 統合ページは執筆時に H2 の組で 150〜250 行の reference ページに分ける（コマンドは両 OS 分 verbatim）。`sap-scopes/<category>.txt` の 3 列目 `merge:<name>` が統合の組。\n")

w("## カテゴリ別の表\n")
w("借用元は「同じスキル・同じ製品で fence を持つ選定ページ」の上位（fence 数）。ページ別の候補は下の「fence 無しページの借用候補」。\n")
w("| スキル | カテゴリ | ページ | twin 行 | 統合後見込み | fence 無し | 統合の組（ページ数） | 借用元（カテゴリ内の fence あり） |\n|---|---|---|---|---|---|---|---|")
for r in sorted((x for x in bud if not x["skill"].startswith("TOTAL")), key=lambda x: (x["skill"], x["category"])):
    fen = sorted((x for x in sel if x["category"] == r["category"] and x["fences"] != "0"), key=lambda x: -int(x["fences"]))
    b = ", ".join(f"`{x['path'][9:]}`({x['fences']})" for x in fen[:2]) or ("別カテゴリの同製品ページ（ページ別の表）" if any(y["category"] == r["category"] and y["candidates"] != "(候補なし)" for y in bor) else "候補なし（下の難所）")
    if r["nofence"] == "0": b = "—"
    flag = " ⚠️" if int(r["est"]) > 2500 else ""
    w(f"| {r['skill']} | `{r['category']}` | {r['pages']} | {int(r['lines']):,} | {int(r['est']):,}{flag} | {r['nofence']} | {r['merges'] or '—'} | {b} |")
w("\n⚠️ = 統合後見込みが 2,500 行超。いずれも 1 つの手順書（HA の構成・Agent for SAP の Backint・ABAP の認証方式など）が大きく、執筆時に H2 単位で 150〜250 行のページに分ける前提。分けられない手順の途中では切らない。\n")

w("## 外したもの（内訳）\n")
w("| スキル | 区分 | ページ | 行 |\n|---|---|---|---|")
for (sk, c), (n, l) in ub.items(): w(f"| {sk} | {c} | {n} | {l:,} |")
w("\n全件の path と理由は `sap-unselected.tsv`。\n")
w("| path | スキル | 行 | 理由 |\n|---|---|---|---|")
for r in sorted(uns, key=lambda r: (inv[r["path"]]["skill"], r["path"])):
    w(f"| `{r['path']}` | {inv[r['path']]['skill']} | {inv[r['path']]['lines']} | {r['reason'].replace('|', '\\|')} |")

w("\n## HA 対の統合案\n")
w(open(os.path.join(S, "ha-plan.md")).read())
for f in sorted(os.listdir(os.path.join(S, "tables"))):
    w(f"\n### 対応表: `{f[:-3].replace('--', '` / `')}`\n")
    w("`bin/pair.py --table` の出力（H2 / H3 と行番号、equal = 同名、differ = 位置の対応で名前が違う）。\n")
    w("```text\n" + "\n".join(open(os.path.join(S, "tables", f)).read().splitlines()[:4]) + "\n```\n")
    w("\n".join(open(os.path.join(S, "tables", f)).read().splitlines()[4:]))
for f in sorted(os.listdir(os.path.join(S, "h2"))):
    w(f"\n### H2 ごとの block 数: `{f[:-4]}` と相手\n")
    w("`bin/h2stats.py` の出力（both = 両方にある fenced block、onlyA / onlyB = 片方にしか無い block）。\n")
    rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(S, "h2", f))]
    w("| " + " | ".join(rows[0]) + " |\n|" + "---|" * len(rows[0]))
    for x in rows[1:]: w("| " + " | ".join(c.replace("|", "\\|") for c in x) + " |")

w("\n## fence 無しページの借用候補\n")
w(open(os.path.join(S, "borrow-hard.md")).read())
w("\n| スキル | カテゴリ | ページ | 行 | 候補（fence 数、@ は別カテゴリ） |\n|---|---|---|---|---|")
for r in bor: w(f"| {r['skill']} | `{r['category']}` | `{r['page']}` | {r['lines']} | {r['candidates']} |")
w("\n" + open(os.path.join(S, "rest.md")).read())
w("\n## 自己検査（`sap-tools/selfcheck.py`）\n\n```text\n" + open(os.path.join(S, "selfcheck.out")).read().rstrip() + "\n```\n")
open(os.path.join(OUT, "sap-selection.md"), "w").write("\n".join(o) + "\n")
print("lines", sum(x.count("\n") + 1 for x in o))
