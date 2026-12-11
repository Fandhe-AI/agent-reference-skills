#!/usr/bin/env python3 -I
"""サービスの割り当て（assign.tsv）と REST provider の割り当て（assign_providers.tsv）が食い違う行を列挙する（Azure Phase 0 part A, item 4）。

結合キーは「Resource providers for Azure services」ページの表（rp_map.tsv: 名前空間 → docs リンク）。
docs リンクが services.tsv の docs_path（またはその配下）に当たる名前空間について、サービス側のスキルと
provider 側のスキル（同名前空間の resource-manager 行すべて）を比べる。片方だけ OUT（退役・索引のみ）になっているものを
最優先で直す（例: Dev Box は OUT なのに Microsoft.DevCenter が残る、を検出するため）。

Usage: python3 -I a_assign_consistency.py <rp_map.tsv> <assign.tsv> <assign_providers.tsv> <out.tsv>
終了コード: ALLOW に無い食い違いが 0 件なら 0、あれば 1
"""
import sys


# 意図した分割・RP ページ側の表記ずれ（理由つき）。ここに無い食い違いは直す
ALLOW = {
    "Microsoft.DataLakeStore": "RP page labels it Gen2, but the namespace is Gen1 (retired); Gen2 is Microsoft.Storage",
    "Microsoft.DevTestLab": "RP page links Lab Services, but the namespace is DevTest Labs (live)",
    "Microsoft.HanaOnAzure": "RP page link is under /azure/virtual-machines; HANA Large Instances -> azure-enterprise-workloads",
    "Microsoft.RedHatOpenShift": "RP page link is under /azure/virtual-machines; ARO -> azure-aks",
    "Microsoft.Cache": "split: redis (Azure Cache for Redis, retiring -> OUT) / redisenterprise (Managed Redis)",
    "Microsoft.KubernetesConfiguration": "Flux / extensions shared by AKS and Arc; AKS side kept",
    "Microsoft.HealthcareApis": "one namespace for FHIR service (live) and Azure API for FHIR (deprecated)",
    "Microsoft.Intune": "RP page lists it under Monitoring; Microsoft 365 is OUT",
    "Microsoft.HardwareSecurityModules": "one namespace for Dedicated HSM (retiring) and Cloud HSM / Payment HSM",
    "Microsoft.StorageCache": "one namespace for Managed Lustre (live) and HPC Cache (retired)",
    "Microsoft.Authorization": "split by spec dir: roleAssignments etc. -> azure-rbac-identity, locks / privatelinks -> azure-bicep-arm, policy -> azure-governance-cost",
}


def main():
    rp_p, as_p, ap_p, out = sys.argv[1:5]
    svc = {}
    for i, ln in enumerate(open(as_p, encoding="utf-8")):
        if i:
            p = ln.rstrip("\n").split("\t")
            svc[p[1]] = p[3]
    prov = {}
    for i, ln in enumerate(open(ap_p, encoding="utf-8")):
        if i:
            p = ln.rstrip("\n").split("\t")
            if p[1] == "resource-manager":
                prov.setdefault(p[0].lower(), set()).add(p[3])
    rows = []
    for i, ln in enumerate(open(rp_p, encoding="utf-8")):
        if not i:
            continue
        ns, name, link, cat = ln.rstrip("\n").split("\t")
        ns = ns.split(" ")[0]
        if not link.startswith("/"):
            continue
        # /azure（ルートへ転送された退役行）は docset ではないので照合に使わない
        cands = [k for k in svc if k not in ("/azure", "/") and (link == k or link.startswith(k + "/"))]
        if not cands:
            continue
        k = max(cands, key=len)
        s_skill = svc[k]
        p_skills = prov.get(ns.lower())
        if not p_skills:
            continue
        if p_skills != {s_skill}:
            rows.append((ns, name, k, s_skill, ",".join(sorted(p_skills)), ALLOW.get(ns, "")))
    with open(out, "w", encoding="utf-8") as f:
        f.write("namespace\tservice_name\tdocs_path\tservice_skill\tprovider_skills\tallowed_reason\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    bad = [r for r in rows if not r[5]]
    print(f"mismatches={len(rows)} allowed={len(rows) - len(bad)} unexplained={len(bad)}")
    for r in bad:
        print("MISMATCH", *r[:5], sep="\t")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
