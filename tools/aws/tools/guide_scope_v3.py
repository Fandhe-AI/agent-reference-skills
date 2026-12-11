#!/usr/bin/env python3 -I
"""AWS 波 1 の手書きガイドの v3 の行を作る（ユーザー決定 2026-12-02 の 2 回目、decisions-guides.md）。

v2（data/guides/v2/_rows.tsv、out/guides-units-v2/）はそのまま残し、v3 の入力を data/guides/v3/ に書く。
guide_units.py が --rows で読む。v2 の行を写し、status = option の行だけを決定どおりに変える:

  - include: SDKs and Tools Reference Guide（sdkref、55 件）→ aws-cli のカテゴリ sdkref。
    CloudFormation TemplateReference のリソース以外（intrinsic functions / transforms / helper scripts / 仕様と
    スキーマ / 導入）→ aws-cloudformation のカテゴリ template-reference。決定 3-3（TemplateReference は除外）に
    対するユーザーの明示的な上書きで、リソース以外の部分に限る。リソース型の索引ページ（Alexa_ASK、
    cfn-reference-shared）は「Resource and property reference」の下にあるリソース部分なので exclude。
  - exclude: SDK のコード例ページ 883、Identity Center のアプリ別カタログ 328、boto3 の波 1 以外の例 27、Cloud9 1。
  - deferred: CDK Blocks 27、cfn-guard 22、S3 Encryption Client 12（後の波で再検討）。

include にした行には v2 と同じ規則を当てる: 言語タブの scope（guide_scope_v2.scope）、20 行以下・コード無しの
リンク一覧は toc-merged、短い本文は merge-short。見出しの索引は data/guides/v3/sections/ に書く（入力の隣には
書かない）。入力は信頼しないデータ（読むだけ）。
Usage: python3 -I guide_scope_v3.py <A>
"""
import collections
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide_inventory import slug  # noqa: E402
from guide_scope_v2 import COLS, TOC_MAX_LINES, scope  # noqa: E402

D = "decision 2026-12-02 (option pages): "
INCLUDE = {
    "sdkref": ("aws-cli", "sdkref", "AWS SDKs and Tools Reference Guide (shared config / credentials settings)"),
    "template-reference": ("aws-cloudformation", "template-reference",
                           "Template reference: intrinsic functions, transforms, helper scripts, resource specification"),
}
RESOURCE_PART = {"Alexa_ASK.md", "cfn-reference-shared.md"}
# 決定 4（言語だけのページは exclude）を sdkref にも当てる: JVM（AWS SDK for Java / Kotlin）専用の設定ページ
LANGUAGE_ONLY = {"jvm-system-properties.md"}
EXCLUDE_REASON = {
    "SDK code-example": "exclude (SDK code-example pages)",
    "per-application setup catalog": "exclude (Identity Center per-application catalog)",
    "outside wave 1": "exclude (boto3 example for a service outside wave 1)",
    "Cloud9": "exclude (AWS Cloud9 tool page)",
}
DEFER_REASON = {
    "CDK Blocks": "deferred (AWS CDK Blocks)",
    "CloudFormation Guard": "deferred (cfn-guard)",
    "S3 Encryption Client": "deferred (Amazon S3 Encryption Client)",
}
FENCE = re.compile(r"^\s*(```+|~~~+)")


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def sections(text):
    ls = text.split("\n")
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


def main():
    A = sys.argv[1]
    V3 = os.path.join(A, "data", "guides", "v3")
    SD = os.path.join(V3, "sections")
    os.makedirs(SD, exist_ok=True)
    rows = tsv(os.path.join(A, "data", "guides", "v2", "_rows.tsv"))
    used = collections.defaultdict(set)
    for r in rows:
        if r["target_path"] and r["status"] != "option":
            used[r["skill"]].add(r["target_path"])
    changed = collections.Counter()
    for r in rows:
        if r["status"] != "option":
            continue
        fn = r["url"].rsplit("/", 1)[1]
        if r["guide"] in INCLUDE and fn in LANGUAGE_ONLY:
            r.update(status="exclude", reason=D + "exclude (language-only page, decision 4: AWS SDK for Java / Kotlin) (" + r["reason"] + ")")
            changed[(r["skill"], "exclude")] += 1
            continue
        if r["guide"] in INCLUDE and fn not in RESOURCE_PART:
            sk, cat, lab = INCLUDE[r["guide"]]
            assert sk == r["skill"], (sk, r["skill"], r["url"])
            name = slug(fn[:-3], 100)
            tp = f"skills/{sk}/references/{cat}/{name}.md"
            k = 2
            while tp in used[sk]:
                tp = f"skills/{sk}/references/{cat}/{name}-x{k}.md"
                k += 1
            used[sk].add(tp)
            t = open(r["input_path"], encoding="utf-8").read()
            sl, sb, fk, dr = scope(t)
            sp = os.path.join(SD, sk, cat, os.path.basename(tp)[:-3] + ".sections.tsv")
            os.makedirs(os.path.dirname(sp), exist_ok=True)
            with open(sp, "w", encoding="utf-8") as f:
                f.write("heading\tlevel\tstart\tend\n")
                for h, lv, s, e in sections(t):
                    f.write(f"{h}\t{lv}\t{s}\t{e}\n")
            r.update(status="include", reason=D + "include (" + r["reason"] + ")", category=cat, category_label=lab,
                     target_path=tp, scope_lines=sl, scope_bytes=sb, fences_kept=fk, dropped_langs=",".join(sorted(dr)),
                     sections_index=sp)
            if r["guide"] == "template-reference":
                r["note"] = (r["note"] + " " if r["note"] else "") + "user override of decision 3-3 (non-resource part only)"
            if int(r["fences"]) == 0 and int(r["lines"]) <= TOC_MAX_LINES:
                body = [ln for ln in t.split("\n")[1:] if ln.strip()]
                links = [ln for ln in body if re.match(r"^\s*([-+*]|\d+\.)\s*\[.*\]\(.*\)\s*$", ln)]
                prose = [ln for ln in body if ln not in links and not ln.startswith("#")]
                if not prose or (links and len(links) >= len(prose)):
                    r.update(status="toc-merged", reason="decision 2026-12-02: short TOC page (link list, no code)")
                else:
                    r["reason"] = "short-prose: decision 2026-12-02, merge into a related page of the category"
            changed[(sk, r["status"])] += 1
            continue
        if fn in RESOURCE_PART:
            r.update(status="exclude", reason=D + "exclude (TemplateReference resource part; decision 3-3 stands) (" + r["reason"] + ")")
            changed[(r["skill"], "exclude")] += 1
            continue
        hit = None
        for key, why in EXCLUDE_REASON.items():
            if key in r["reason"]:
                hit = ("exclude", why)
        for key, why in DEFER_REASON.items():
            if key in r["reason"]:
                hit = ("deferred", why)
        assert hit, r["reason"]
        r.update(status=hit[0], reason=D + hit[1] + " (" + r["reason"] + ")")
        changed[(r["skill"], hit[0])] += 1
    assert not [r for r in rows if r["status"] == "option"]
    with open(os.path.join(V3, "_rows.tsv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(COLS)
        for r in rows:
            w.writerow([str(r.get(c, "")).replace("\t", " ").replace("\n", " ") for c in COLS])
    for k in sorted(changed):
        print(*k, changed[k], sep="\t")
    print("status", collections.Counter(r["status"] for r in rows))


if __name__ == "__main__":
    main()
