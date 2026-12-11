#!/usr/bin/env python3 -I
"""SDK パッケージ（part B の sdk_packages.tsv: JS / Python / Rust）を担当スキルへ割り当てる（Azure Phase 0 part A, item 4）。

計画: azure-sdk-* は共通パターン（Identity / core / 命名 / パッケージ一覧）を担当し、サービス固有の呼び出し例は各サービススキルの
samples に置く。そこで「パッケージの一覧上の担当」= azure-sdk-<lang>、「サービス固有の samples の担当」= サービススキル、の 2 列を出す。
サービススキルは SDK リポジトリの service_dir（sdk/<dir>）を REST の spec dir 表（a_assign_providers.py の S / OVERRIDE）で引き、
無ければ SDK_EXTRA で補う。core / identity 等の横断パッケージは azure-sdk-<lang> だけが持つ。

Usage: python3 -I a_assign_sdk.py <sdk_packages.tsv> <out_assign_sdk.tsv>
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I でも同じ tools ディレクトリの表を読むため
import a_assign_providers as P  # noqa: E402

# SDK リポジトリ側の dir 名が spec dir と異なるもの・SDK にしか無いもの
SDK_EXTRA = {
    "core": ("CROSS", "SDK core (pipeline / retry / LRO / paging)"),
    "identity": ("CROSS", "azure-identity (DefaultAzureCredential); patterns also referenced by azure-rbac-identity"),
    "template": ("OUT", "SDK repo template package"),
    "test-utils": ("CROSS", "SDK test utilities"),
    "tables": ("azure-storage-account", "Table storage data-plane (also Cosmos DB Table API)"),
    "cosmos": ("azure-cosmos-db-nosql", ""),
    "cosmosdb": ("azure-cosmos-db-nosql", ""),
    "keyvault": ("azure-key-vault-security", ""),
    "openai": ("azure-foundry-models", ""),
    "ai": ("azure-foundry-models", "azure-ai-* (projects/inference/agents): split per package in Phase 2"),
    "search": ("azure-ai-search-services", ""),
    "eventhub": ("azure-service-bus-events", ""),
    "servicebus": ("azure-service-bus-events", ""),
    "monitor": ("azure-monitor-insights", ""),
    "appconfiguration": ("NEW:azure-app-dev-services", ""),
    "communication": ("NEW:azure-communication-services", ""),
    "containerregistry": ("azure-container-apps-acr", ""),
    "storage": ("azure-storage-account", ""),
    "web-pubsub": ("azure-service-bus-events", ""),
    "webpubsub": ("azure-service-bus-events", ""),
    "schemaregistry": ("azure-service-bus-events", ""),
    "maps": ("NEW:azure-app-dev-services", ""),
    "healthinsights": ("OUT", "retired: Azure AI Health Insights"),
    "translation": ("azure-ai-search-services", ""),
    "translator": ("azure-ai-search-services", ""),
    "textanalytics": ("azure-ai-search-services", ""),
    "formrecognizer": ("azure-ai-search-services", ""),
    "documentintelligence": ("azure-ai-search-services", ""),
    "contentsafety": ("azure-ai-search-services", ""),
    "vision": ("azure-ai-search-services", ""),
    "face": ("azure-ai-search-services", ""),
    "language": ("azure-ai-search-services", ""),
    "cognitivelanguage": ("azure-ai-search-services", ""),
    "speech": ("azure-ai-search-services", ""),
    "loadtesting": ("NEW:azure-developer-tools", ""),
    "loadtestservice": ("NEW:azure-developer-tools", ""),
    "developer": ("NEW:azure-developer-tools", ""),
    "devcenter": ("OUT", "retiring: Dev Box / Deployment Environments -> index only"),
    "digitaltwins": ("OUT", "plan: IoT excluded"),
    "iot": ("OUT", "plan: IoT excluded"),
    "purview": ("OUT", "plan: Purview excluded"),
    "eventgrid": ("azure-service-bus-events", ""),
    "batch": ("azure-virtual-machines", ""),
    "confidentialledger": ("azure-key-vault-security", ""),
    "attestation": ("azure-key-vault-security", ""),
    "containerservice": ("azure-aks", ""),
    "appcontainers": ("azure-container-apps-acr", ""),
    "netapp": ("NEW:azure-storage-solutions", ""),
    "resources": ("azure-bicep-arm", ""),
    "mixedreality": ("OUT", "Mixed reality - not in plan; confirm"),
    "remoterendering": ("OUT", "Mixed reality - not in plan; confirm"),
    "personalizer": ("OUT", "retired: Personalizer (August 25, 2026)"),
    "metricsadvisor": ("azure-ai-search-services", "retirement status not checked in Phase 0; confirm"),
    "anomalydetector": ("azure-ai-search-services", "retirement status not checked in Phase 0; confirm"),
    "playwrighttesting": ("NEW:azure-developer-tools", ""),
    "onlineexperimentation": ("NEW:azure-app-dev-services", ""),
    # --- 2 回目の追加（前方一致で拾えなかった dir） ---
    "agentserver": ("azure-foundry-agents", "confirm"), "evaluation": ("azure-foundry-models", "confirm"),
    "contentunderstanding": ("azure-ai-search-services", ""), "documenttranslator": ("azure-ai-search-services", ""),
    "transcription": ("azure-ai-search-services", "Speech"), "voicelive": ("azure-ai-search-services", "Speech Voice Live"),
    "aks": ("azure-aks", ""), "devhub": ("azure-aks", ""), "containerorchestratorruntime": ("OUT", "plan: Arc excluded; confirm"),
    "hybridcontainerservice": ("OUT", "plan: Arc / Azure Local excluded"), "disconnectedoperations": ("OUT", "plan: Azure Local excluded; confirm"),
    "alertprocessingrules": ("azure-monitor-insights", ""), "alertrulerecommendations": ("azure-monitor-insights", ""),
    "previewalertrule": ("azure-monitor-insights", ""), "prometheusrulegroups": ("azure-monitor-insights", ""),
    "tenantactivitylogalerts": ("azure-monitor-insights", ""), "loganalytics": ("azure-monitor-insights", ""),
    "instrumentation": ("azure-monitor-insights", "OpenTelemetry instrumentation; confirm"), "managedops": ("azure-monitor-insights", "confirm"),
    "changes": ("azure-governance-cost", "confirm"), "selfhelp": ("azure-governance-cost", ""), "servicegroups": ("azure-governance-cost", ""),
    "databoundaries": ("azure-governance-cost", ""), "policy": ("azure-governance-cost", ""), "features": ("azure-bicep-arm", ""),
    "links": ("azure-bicep-arm", ""), "locks": ("azure-bicep-arm", ""), "managedapplications": ("azure-bicep-arm", ""),
    "templatespecs": ("azure-bicep-arm", ""), "appservice": ("azure-app-service-swa", ""), "appnetwork": ("azure-networking", "confirm"),
    "enclave": ("azure-networking", ""), "kusto": ("azure-analytics", ""), "datalake": ("OUT", "retired: Data Lake Storage Gen1 / Analytics"),
    "rdbms": ("azure-sql-relational", ""), "cosmosdbforpostgresql": ("azure-sql-relational", "Cosmos DB for PostgreSQL; confirm owner"),
    "cosmosforpostgresql": ("azure-sql-relational", "Cosmos DB for PostgreSQL; confirm owner"),
    "defendereasm": ("azure-key-vault-security", ""), "easm": ("azure-key-vault-security", ""),
    "secretsstoreextension": ("azure-key-vault-security", ""), "trustedsigning": ("azure-key-vault-security", "Trusted Signing package name (service now Artifact Signing per docs path)"),
    "ml": ("NEW:azure-machine-learning", ""), "dependencymap": ("NEW:azure-migrate-transfer", ""),
    "migrationdiscovery": ("NEW:azure-migrate-transfer", ""), "migrationdiscoverysap": ("NEW:azure-migrate-transfer", ""),
    "springappdiscovery": ("NEW:azure-migrate-transfer", ""), "resiliencemanagement": ("NEW:azure-backup-recovery", ""),
    "playwright": ("NEW:azure-developer-tools", ""), "largeinstance": ("NEW:azure-enterprise-workloads", ""),
    "planetarycomputer": ("NEW:azure-specialized-services", ""), "sitemanager": ("NEW:azure-specialized-services", "confirm"),
    "arizeaiobservabilityeval": ("NEW:azure-native-isv", ""), "astro": ("OUT", "retired: Astro ISV service"),
    "commvaultcontentstore": ("NEW:azure-native-isv", ""), "koreaiartemis": ("NEW:azure-native-isv", ""),
    "lambdatesthyperexecute": ("NEW:azure-native-isv", ""), "mongodbatlas": ("NEW:azure-native-isv", ""),
    "neonpostgres": ("OUT", "retired: Neon ISV integration"), "pineconevectordb": ("NEW:azure-native-isv", ""),
    "qumulo": ("NEW:azure-native-isv", ""), "weightsandbiases": ("NEW:azure-native-isv", ""),
    "avs": ("OUT", "plan: AVS excluded"), "azureadexternalidentities": ("OUT", "plan: Entra tenant management excluded"),
    "entra": ("OUT", "plan: Entra tenant management excluded; confirm"), "graphservices": ("OUT", "plan: Microsoft 365 excluded"),
    "iotfirmwaredefense": ("OUT", "plan: IoT excluded"), "workloadorchestration": ("OUT", "plan: Arc excluded"),
    "media": ("OUT", "retired: Azure Media Services"), "videoanalyzer": ("OUT", "retired: Video Analyzer"),
    "storsimple1200series": ("OUT", "retired: StorSimple"), "storsimple8000series": ("OUT", "retired: StorSimple"),
    "visualstudio": ("OUT", "not an Azure service"), "voiceservices": ("OUT", "operator (Operator Connect) - confirm"),
    "canary": ("OUT", "SDK repo test package"), "nspkg": ("OUT", "Python namespace packages (no API)"),
    "dataai": ("OUT", "unknown; confirm"),
}


def main():
    src, out = sys.argv[1:3]
    rows = [ln.rstrip("\n").split("\t") for ln in open(src, encoding="utf-8")]
    head, body = rows[0], rows[1:]
    c, orph = Counter(), Counter()
    with open(out, "w", encoding="utf-8") as f:
        f.write("lang\tpackage\tservice_dir\tplane\tlist_owner\tsamples_owner\tskill_status\treason\n")
        for r in body:
            d = dict(zip(head, r))
            sd = d["service_dir"]
            sk, why = SDK_EXTRA.get(sd, P.S.get(sd, (None, "")))
            if sk is None:
                # SDK の dir 名は spec dir に接尾辞が付く形が多い（mysqlflexibleservers, newrelicobservability 等）。
                # 4 文字以上の spec dir が前方一致する最長のものを採る（推定なので reason に明記する）
                cands = [k for k in P.S if len(k) >= 4 and sd.startswith(k.lower())]
                if cands:
                    k = max(cands, key=len)
                    sk, why = P.S[k][0], f"prefix match to spec dir '{k}' (inferred)"
            if sk is None:
                sk, why = "ORPHAN", "no rule for sdk dir " + sd
                orph[sd] += 1
            lang = d["lang"]
            owner = f"azure-sdk-{lang}"
            samples = "" if sk == "CROSS" else sk.replace("NEW:", "")
            st = ("cross" if sk == "CROSS" else "out" if sk == "OUT" else "proposed-new" if sk.startswith("NEW:")
                  else "orphan" if sk == "ORPHAN" else "plan")
            if sk == "OUT":
                owner = "OUT"
            c[st] += 1
            f.write("\t".join([lang, d["package"], sd, d.get("plane", ""), owner, samples, st, why]) + "\n")
    print(f"packages={len(body)} {dict(c)} orphan_dirs={len(orph)}")
    for k, v in sorted(orph.items()):
        print("ORPHAN_DIR", k, v)


if __name__ == "__main__":
    main()
