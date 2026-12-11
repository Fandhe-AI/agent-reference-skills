#!/usr/bin/env python3 -I
"""RBAC の provider operations（part B の rbac_ops_by_provider.tsv、名前空間単位）と組み込みロール（rbac_roles.tsv）を
担当スキルへ割り当てる（Azure Phase 0 part A, item 4。計画: 各サービススキルの rbac/ にそのサービスのロールと権限を置く）。

名前空間 → スキルは REST の割り当て（assign_providers.tsv の resource-manager 行）から引く。1 つの名前空間が複数スキルに
分かれる場合（Microsoft.Authorization 等）は「;」で全部出す。REST に無い名前空間（microsoft.aadiam 等）は RBAC_EXTRA で補い、
無ければ ORPHAN。ロールは、そのロールの providers 列の名前空間の担当スキルの集合（ロール一覧は横断で azure-rbac-identity も持つ）。

Usage: python3 -I a_assign_rbac.py <assign_providers.tsv> <rbac_ops_by_provider.tsv> <rbac_roles.tsv> <out_ops.tsv> <out_roles.tsv>
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # 同じ tools の spec dir 表を使う（-I でも読めるように）
import a_assign_providers as P  # noqa: E402

RBAC_EXTRA = {
    "microsoft.aad": ("OUT", "plan: Entra tenant management excluded (Domain Services)"),
    "microsoft.aadiam": ("OUT", "plan: Entra tenant management excluded"),
    "microsoft.support": ("azure-governance-cost", "support tickets"),
    "microsoft.insights": ("azure-monitor-insights", ""),
    "microsoft.operationalinsights": ("azure-monitor-insights", ""),
    "microsoft.features": ("azure-bicep-arm", "ARM core"),
    "microsoft.resources": ("azure-bicep-arm", "ARM core"),
    "microsoft.subscription": ("azure-governance-cost", ""),
    "microsoft.management": ("azure-governance-cost", "management groups"),
    "microsoft.marketplace": ("OUT", "Marketplace - not in plan scope; confirm"),
    "microsoft.marketplaceordering": ("OUT", "Marketplace - not in plan scope; confirm"),
    "microsoft.classiccompute": ("OUT", "retired: classic deployment model"),
    "microsoft.classicnetwork": ("OUT", "retired: classic deployment model"),
    "microsoft.classicstorage": ("OUT", "retired: classic deployment model"),
    "microsoft.classicsubscription": ("OUT", "retired: classic deployment model"),
    "microsoft.iotsecurity": ("OUT", "plan: IoT excluded (Defender for IoT)"),
    "microsoft.managedops": ("azure-monitor-insights", "managed ops (SDK dir managedops); confirm"),
    "microsoft.resourcenotifications": ("azure-service-bus-events", "Event Grid resource notifications; confirm"),
    "microsoft.serviceshub": ("azure-governance-cost", "Services Hub (support); confirm"),
    "microsoft.visualstudio": ("OUT", "not an Azure service (Visual Studio)"),
}


def main():
    ap, ops_p, roles_p, out_ops, out_roles = sys.argv[1:6]
    ns_skill = {}
    for i, ln in enumerate(open(ap, encoding="utf-8")):
        if i:
            p = ln.rstrip("\n").split("\t")
            if p[1] == "resource-manager":
                ns_skill.setdefault(p[0].lower(), set()).add(p[3])

    def skills_of(ns):
        k = ns.lower()
        if k in ns_skill:
            return sorted(ns_skill[k]), "from assign_providers.tsv"
        if k in RBAC_EXTRA:
            return [RBAC_EXTRA[k][0]], RBAC_EXTRA[k][1]
        # part B の rest_providers.tsv で名前空間が取れず dir 名になっている provider（appplatform / mariadb 等）は
        # Microsoft.<X> の <X> を spec dir 表で引く
        d = k.split(".", 1)[1] if "." in k else k
        for key in (d, d.replace("dbfor", ""), d.replace("datalakeanalytics", "datalake-analytics")):
            if key in P.S:
                return [P.S[key][0].replace("NEW:", "")], "spec dir table (namespace suffix)"
        return ["ORPHAN"], "no REST provider / no rule"

    c = Counter()
    orph = []
    with open(out_ops, "w", encoding="utf-8") as f:
        f.write("provider\tazure_service\tn_actions\tn_data_actions\tskills\tbasis\n")
        for i, ln in enumerate(open(ops_p, encoding="utf-8")):
            if not i:
                continue
            p = ln.rstrip("\n").split("\t")
            if not p[0].startswith(("Microsoft.", "microsoft.")) and " " in p[0]:
                c["parse_noise"] += 1  # part B の表に混じった見出し行（"Next steps" 等）。B へ申し送り
                continue
            sk, why = skills_of(p[0])
            if sk == ["ORPHAN"]:
                orph.append(p[0])
            c["orphan" if sk == ["ORPHAN"] else "out" if sk == ["OUT"] else "assigned"] += 1
            f.write("\t".join([p[0], p[2], p[3], p[4], ";".join(sk), why]) + "\n")
    rc = Counter()
    with open(out_roles, "w", encoding="utf-8") as f:
        f.write("role\tid\tskills\n")
        for i, ln in enumerate(open(roles_p, encoding="utf-8")):
            if not i:
                continue
            p = ln.rstrip("\n").split("\t")
            sks = set()
            for ns in (p[7].split(",") if len(p) > 7 and p[7] else []):
                s, _ = skills_of(ns.strip())
                sks.update(s)
            sks.discard("OUT")
            if not sks:
                sks = {"azure-rbac-identity"}  # プロバイダーを持たない / 全部 OUT のロールは横断スキルの一覧にだけ載る
            rc["multi" if len(sks) > 1 else "single"] += 1
            f.write("\t".join([p[0], p[1], ";".join(sorted(sks))]) + "\n")
    print(f"providers={sum(c.values())} {dict(c)} roles={sum(rc.values())} {dict(rc)}")
    for o in orph:
        print("ORPHAN", o)


if __name__ == "__main__":
    main()
