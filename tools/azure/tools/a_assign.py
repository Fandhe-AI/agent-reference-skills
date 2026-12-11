#!/usr/bin/env python3 -I
"""Azure のサービス → 担当スキルの割り当て表（assign.tsv）と、最終形の services.tsv を作る（Azure Phase 0 part A, item 4 / 6）。

割り当ての規則（RULES）は docs パスの接頭辞 → スキル名 の順序付きリストで、最初に当たったものを採る（長い接頭辞を先に書く）。
スキル名の種類:
  計画の「スキル構成」にあるもの        そのまま（azure-aks 等）
  計画に無く新設を提案するもの          NEW: を付けて assign.tsv の skill_status 列に "proposed-new" と書く（ユーザー判断待ち）
  対象外                                OUT（reason に計画の除外リストのどれか、または退役を書く）
退役の扱い（item 6 の提案）: 公式の退役告知があるサービスは「索引のみ」（OUT:retiring、索引スキルに退役文を載せる）、
既に退役したもの（landing 404 / /previous-versions/ 転送 / 退役日経過）は OUT:retired。部分退役（ACS 等）は収録して Notes に書く。
RETIRE は item 6 で引用した公式文（a_retire_quotes.py の出力）から人が転記した日付と URL。

Usage: python3 -I a_assign.py <services_raw.tsv> <out_services.tsv> <out_assign.tsv> <out_retirements.tsv>
"""
import sys
from collections import Counter

PLAN = {
    "azure-services-index", "azure-cli-azd", "azure-bicep-arm", "azure-rbac-identity", "azure-functions-host",
    "azure-app-service-swa", "azure-container-apps-acr", "azure-storage-account", "azure-sdk-js", "azure-sdk-python",
    "azure-sdk-rust", "azure-cosmos-db-nosql", "azure-sql-relational", "azure-service-bus-events", "azure-monitor-insights",
    "azure-foundry-models", "azure-foundry-agents", "azure-networking", "azure-aks", "azure-governance-cost",
    "azure-key-vault-security", "azure-ai-search-services", "azure-virtual-machines", "azure-apim-integration",
    "azure-terraform", "azure-architecture", "azure-analytics",
}

# (接頭辞, スキル, 理由)。理由は OUT / 新設 / 判断が要る割り当てにだけ書く。
RULES = [
    # --- 対象外（計画の確定方針「対象外（当面）」） ---
    ("/entra/identity/managed-identities-azure-resources", "azure-rbac-identity", "plan: managed identity"),
    ("/entra/workload-id", "azure-rbac-identity", "plan: WIF"),
    ("/entra/identity-platform", "azure-rbac-identity", "plan: app registration only (rest of identity platform is tenant/app dev, partial)"),
    ("/entra", "OUT", "plan: Entra tenant management excluded"),
    ("/azure/active-directory-b2c", "OUT", "plan: Entra tenant management (External ID / B2C) excluded"),
    ("/purview", "OUT", "plan: Purview excluded"),
    ("/azure/information-protection", "OUT", "plan: Purview excluded (AIP is part of Purview Information Protection)"),
    ("/fabric", "OUT", "plan: Fabric excluded"),
    ("/power-bi", "OUT", "plan: Power Platform / Fabric (Power BI) excluded"),
    ("/connectors", "azure-apim-integration", "Logic Apps connectors reference (shared with Power Platform); size 1,821 toc nodes - needs decision"),
    ("/azure/sentinel", "OUT", "plan: Sentinel excluded"),
    ("/azure/defender-for-iot", "OUT", "plan: IoT excluded"),
    ("/azure/firmware-analysis", "OUT", "plan: IoT excluded (firmware analysis for IoT/OT devices)"),
    ("/azure/devops", "OUT", "plan: Azure DevOps excluded"),
    ("/azure/azure-arc", "OUT", "plan: Arc excluded"),
    ("/azure/azure-local", "OUT", "plan: Azure Local excluded"),
    ("/azure-stack", "OUT", "plan: Azure Stack excluded"),
    ("/azure/databox-online", "OUT", "plan: Azure Stack excluded (Azure Stack Edge)"),
    ("/azure/azure-edge-hardware-center", "OUT", "plan: Azure Stack excluded (hardware ordering for Stack Edge)"),
    ("/azure/aks-hybrid-edge", "OUT", "plan: Arc / Azure Local excluded (AKS Edge Essentials)"),
    ("/azure/iot", "OUT", "plan: IoT excluded"),
    ("/azure/iot-edge", "OUT", "plan: IoT excluded"),
    ("/azure/iot-central", "OUT", "plan: IoT excluded"),
    ("/azure/iot-hub-device-update", "OUT", "plan: IoT excluded"),
    ("/azure/iot-hub", "OUT", "plan: IoT excluded"),
    ("/azure/iot-operations", "OUT", "plan: IoT excluded"),
    ("/azure/iot-dps", "OUT", "plan: IoT excluded"),
    ("/azure/digital-twins", "OUT", "plan: IoT excluded"),
    ("/azure/certification", "OUT", "plan: IoT excluded (Edge Secured-core)"),
    ("/azure-sphere", "OUT", "plan: IoT excluded"),
    ("/windows/iot", "OUT", "plan: IoT excluded"),
    ("/shows/internet-of-things-show", "OUT", "plan: IoT excluded (video page)"),
    ("/azure/operator-nexus", "OUT", "plan: Operator Nexus excluded"),
    ("/azure/operator-service-manager", "OUT", "operator (telecom) family like Operator Nexus - not named in plan, confirm"),
    ("/azure/azure-vmware", "OUT", "plan: AVS excluded"),
    ("/azure/virtual-desktop", "OUT", "plan: Azure Virtual Desktop excluded"),
    ("/visualstudio", "OUT", "not an Azure service (Visual Studio IDE)"),
    ("/appcenter", "OUT", "retired (App Center retired March 31, 2025)"),
    # --- 計画のスキル ---
    ("/cli/azure", "azure-cli-azd", ""),
    ("/azure/developer/azure-developer-cli", "azure-cli-azd", ""),
    ("/azure/cloud-shell", "azure-cli-azd", ""),
    ("/azure/azure-portal", "azure-cli-azd", "portal is a tool; no RP"),
    ("/azure/copilot", "azure-cli-azd", "Azure Copilot (portal/CLI assistant) - confirm"),
    ("/azure/developer/terraform", "azure-terraform", ""),
    ("/azure/developer/javascript", "azure-sdk-js", ""),
    ("/azure/developer/python", "azure-sdk-python", ""),
    ("/azure/developer/rust", "azure-sdk-rust", ""),
    ("/azure/developer/jenkins", "NEW:azure-developer-tools", "CI tool hosting guide; no planned home"),
    ("/azure/developer", "azure-services-index", "developer hub page (links only)"),
    ("/azure/azure-resource-manager", "azure-bicep-arm", ""),
    ("/azure/templates", "azure-bicep-arm", "ARM/Bicep resource type reference (generated, 61,225 toc nodes) - generate from specs like REST"),
    ("/rest/api/azure", "azure-services-index", "REST reference hub; operations are assigned per provider (assign_providers.tsv)"),
    ("/azure/role-based-access-control", "azure-rbac-identity", ""),
    ("/azure/azure-functions", "azure-functions-host", ""),
    ("/azure/durable-task", "azure-functions-host", "Durable Functions / Durable Task Scheduler"),
    ("/azure/app-service", "azure-app-service-swa", ""),
    ("/azure/static-web-apps", "azure-app-service-swa", ""),
    ("/azure/container-apps", "azure-container-apps-acr", ""),
    ("/azure/container-registry", "azure-container-apps-acr", ""),
    ("/azure/container-instances", "azure-container-apps-acr", "plan names ACI as ambiguous; serverless containers fit Container Apps + ACR"),
    ("/azure/containers", "azure-container-apps-acr", "container services hub page"),
    ("/azure/storage/container-storage", "azure-aks", "Kubernetes-native storage for AKS"),
    ("/azure/storage/elastic-san", "NEW:azure-storage-solutions", "block storage SAN; no planned home"),
    ("/azure/storage-actions", "azure-storage-account", ""),
    ("/azure/storage-discovery", "azure-storage-account", ""),
    ("/azure/storage-mover", "NEW:azure-migrate-transfer", "data migration; no planned home"),
    ("/azure/storage", "azure-storage-account", ""),
    ("/azure/cosmos-db", "azure-cosmos-db-nosql", ""),
    ("/azure/documentdb", "azure-cosmos-db-nosql", "Azure DocumentDB (formerly vCore-based Cosmos DB for MongoDB)"),
    ("/azure/managed-instance-apache-cassandra", "azure-cosmos-db-nosql", "NoSQL family; confirm"),
    ("/azure/azure-sql", "azure-sql-relational", ""),
    ("/azure/postgresql", "azure-sql-relational", ""),
    ("/azure/mysql", "azure-sql-relational", ""),
    ("/azure/dms", "azure-sql-relational", "Database Migration Service (DB migration)"),
    ("/azure/service-bus-messaging", "azure-service-bus-events", ""),
    ("/azure/event-hubs", "azure-service-bus-events", ""),
    ("/azure/event-grid", "azure-service-bus-events", ""),
    ("/azure/azure-relay", "azure-service-bus-events", ""),
    ("/azure/azure-web-pubsub", "azure-service-bus-events", ""),
    ("/azure/azure-signalr", "azure-service-bus-events", ""),
    ("/azure/messaging-services", "azure-service-bus-events", "messaging hub page"),
    ("/azure/azure-monitor", "azure-monitor-insights", ""),
    ("/azure/managed-grafana", "azure-monitor-insights", ""),
    ("/azure/service-health", "azure-monitor-insights", ""),
    ("/azure/sre-agent", "azure-monitor-insights", "ops agent on Monitor data; confirm"),
    ("/azure/foundry", "azure-foundry-models", "docset shared with azure-foundry-agents (Agent Service pages split by toc subtree)"),
    ("/azure/agent-grid", "azure-foundry-agents", "Azure Agent Grid; confirm"),
    ("/azure/networking", "azure-networking", ""),
    ("/azure/virtual-network-manager", "azure-networking", ""),
    ("/azure/virtual-network", "azure-networking", ""),
    ("/azure/virtual-wan", "azure-networking", ""),
    ("/azure/vpn-gateway", "azure-networking", ""),
    ("/azure/expressroute", "azure-networking", ""),
    ("/azure/load-balancer", "azure-networking", ""),
    ("/azure/application-gateway", "azure-networking", ""),
    ("/azure/frontdoor", "azure-networking", "includes Azure CDN"),
    ("/azure/dns", "azure-networking", ""),
    ("/azure/firewall-manager", "azure-networking", ""),
    ("/azure/firewall", "azure-networking", ""),
    ("/azure/web-application-firewall", "azure-networking", ""),
    ("/azure/ddos-protection", "azure-networking", ""),
    ("/azure/private-link", "azure-networking", ""),
    ("/azure/nat-gateway", "azure-networking", ""),
    ("/azure/bastion", "azure-networking", ""),
    ("/azure/network-watcher", "azure-networking", ""),
    ("/azure/route-server", "azure-networking", ""),
    ("/azure/traffic-manager", "azure-networking", ""),
    ("/azure/internet-peering", "azure-networking", ""),
    ("/azure/peering-service", "azure-networking", ""),
    ("/azure/extended-zones", "azure-networking", ""),
    ("/azure/multicloud-interconnect", "azure-networking", ""),
    ("/azure/enclave", "azure-networking", "hub category: networking"),
    ("/azure/aks", "azure-aks", ""),
    ("/azure/kubernetes-fleet", "azure-aks", ""),
    ("/azure/openshift", "azure-aks", "Azure Red Hat OpenShift (Kubernetes); confirm"),
    ("/azure/governance", "azure-governance-cost", "Azure Policy / management groups / Resource Graph (plan: Policy decided here)"),
    ("/azure/cost-management-billing", "azure-governance-cost", ""),
    ("/cloud-computing/finops", "azure-governance-cost", "FinOps guidance"),
    ("/azure/advisor", "azure-governance-cost", ""),
    ("/azure/lighthouse", "azure-governance-cost", ""),
    ("/azure/quotas", "azure-governance-cost", ""),
    ("/azure/compliance", "azure-governance-cost", "compliance offerings docs; confirm"),
    ("/azure/education-hub", "azure-governance-cost", "education subscriptions/credits; confirm"),
    ("/azure/key-vault", "azure-key-vault-security", ""),
    ("/azure/dedicated-hsm", "azure-key-vault-security", ""),
    ("/azure/defender-for-cloud", "azure-key-vault-security", "plan names Defender for Cloud as ambiguous; CSPM/CWPP sits with security"),
    ("/azure/external-attack-surface-management", "azure-key-vault-security", "Defender EASM (not Defender XDR); confirm"),
    ("/azure/confidential-computing", "azure-key-vault-security", ""),
    ("/azure/confidential-ledger", "azure-key-vault-security", ""),
    ("/azure/artifact-signing", "azure-key-vault-security", "code signing service"),
    ("/azure/adaptive-virtual-patching", "azure-key-vault-security", "security; confirm"),
    ("/azure/security", "azure-key-vault-security", ""),
    ("/security/benchmark/azure", "azure-key-vault-security", "Microsoft cloud security benchmark"),
    ("/azure/search", "azure-ai-search-services", ""),
    ("/azure/ai-services", "azure-ai-search-services", "Foundry Tools (formerly Azure AI Services)"),
    ("/azure/azure-video-indexer", "azure-ai-search-services", ""),
    ("/azure/bot-service", "azure-ai-search-services", "Bot Service; confirm (could be azure-foundry-agents)"),
    ("/azure/virtual-machines", "azure-virtual-machines", ""),
    ("/azure/virtual-machine-scale-sets", "azure-virtual-machines", ""),
    ("/azure/azure-compute-fleet", "azure-virtual-machines", ""),
    ("/azure/batch", "azure-virtual-machines", "plan names Batch as ambiguous; HPC compute"),
    ("/azure/cyclecloud", "azure-virtual-machines", "HPC"),
    ("/azure/high-performance-computing", "azure-virtual-machines", "HPC hub"),
    ("/azure/automation", "azure-virtual-machines", "runbooks / VM ops; confirm"),
    ("/azure/update-manager", "azure-virtual-machines", ""),
    ("/azure/azure-change-tracking-inventory", "azure-virtual-machines", ""),
    ("/azure/automanage", "azure-virtual-machines", ""),
    ("/azure/cloud-services-extended-support", "azure-virtual-machines", ""),
    ("/azure/api-management", "azure-apim-integration", ""),
    ("/azure/api-center", "azure-apim-integration", ""),
    ("/azure/ai-gateway", "azure-apim-integration", "AI gateway in API Management"),
    ("/azure/logic-apps", "azure-apim-integration", "plan names Logic Apps as ambiguous; integration"),
    ("/azure/integration-environments", "azure-apim-integration", ""),
    ("/azure/business-process-tracking", "azure-apim-integration", ""),
    ("/azure/connector-namespace", "azure-apim-integration", "confirm"),
    ("/azure/architecture", "azure-architecture", ""),
    ("/azure/well-architected", "azure-architecture", ""),
    ("/azure/cloud-adoption-framework", "azure-architecture", ""),
    ("/azure/reliability", "azure-architecture", "reliability guides per service"),
    ("/azure/site-reliability-engineering", "azure-architecture", ""),
    ("/azure/azure-government", "azure-architecture", "sovereign cloud; confirm"),
    ("/azure/china", "azure-architecture", "sovereign cloud; confirm"),
    ("/azure/synapse-analytics", "azure-analytics", ""),
    ("/azure/data-factory", "azure-analytics", "plan names Data Factory as ambiguous"),
    ("/azure/stream-analytics", "azure-analytics", ""),
    ("/azure/data-explorer", "azure-analytics", "Kusto (do not name a skill azure-kusto: official collision)"),
    ("/azure/hdinsight", "azure-analytics", ""),
    ("/azure/data-share", "azure-analytics", ""),
    ("/analysis-services", "azure-analytics", ""),
    # --- 新設の提案（計画に担当が無い対象範囲内のサービス） ---
    ("/azure/databricks", "NEW:azure-databricks", "6,679 toc nodes, authored by databricks-pr; size/ownership decision needed"),
    ("/azure/machine-learning", "NEW:azure-machine-learning", "plan names Machine Learning as ambiguous; 653 toc nodes"),
    ("/azure/open-datasets", "NEW:azure-machine-learning", ""),
    ("/azure/communication-services", "NEW:azure-communication-services", "plan names it as ambiguous; 764 toc nodes"),
    ("/azure/redis", "NEW:azure-redis", "plan names Redis as ambiguous"),
    ("/azure/azure-cache-for-redis", "NEW:azure-redis", ""),
    ("/azure/azure-app-configuration", "NEW:azure-app-dev-services", "no planned home"),
    ("/azure/azure-maps", "NEW:azure-app-dev-services", "no planned home"),
    ("/azure/notification-hubs", "NEW:azure-app-dev-services", "no planned home"),
    ("/azure/azure-fluid-relay", "NEW:azure-app-dev-services", "no planned home"),
    ("/azure/service-connector", "NEW:azure-app-dev-services", "no planned home"),
    ("/azure/backup", "NEW:azure-backup-recovery", "plan names Backup as ambiguous"),
    ("/azure/site-recovery", "NEW:azure-backup-recovery", ""),
    ("/azure/resiliency", "NEW:azure-backup-recovery", "Resiliency in Azure (formerly Business Continuity Center)"),
    ("/azure/chaos-studio", "NEW:azure-backup-recovery", "resilience testing; confirm"),
    ("/azure/migrate", "NEW:azure-migrate-transfer", "Azure Catalyst (formerly Azure Migrate)"),
    ("/azure/migration", "NEW:azure-migrate-transfer", "migration hub"),
    ("/azure/resource-mover", "NEW:azure-migrate-transfer", ""),
    ("/azure/databox-gateway", "NEW:azure-migrate-transfer", ""),
    ("/azure/databox", "NEW:azure-migrate-transfer", ""),
    ("/azure/import-export", "NEW:azure-migrate-transfer", ""),
    ("/azure/azure-netapp-files", "NEW:azure-storage-solutions", ""),
    ("/azure/azure-managed-lustre", "NEW:azure-storage-solutions", ""),
    ("/azure/app-testing", "NEW:azure-developer-tools", "Azure App Testing (Load Testing + Playwright Workspaces)"),
    ("/azure/dev-box", "NEW:azure-developer-tools", ""),
    ("/azure/deployment-environments", "NEW:azure-developer-tools", ""),
    ("/azure/devtest-labs", "NEW:azure-developer-tools", ""),
    ("/azure/devtest", "NEW:azure-developer-tools", ""),
    ("/azure/lab-services", "NEW:azure-developer-tools", ""),
    ("/azure/healthcare-apis", "NEW:azure-health-data-services", ""),
    ("/azure/health-bot", "NEW:azure-health-data-services", ""),
    ("/azure/service-fabric", "NEW:azure-service-fabric", "523 toc nodes; no planned home"),
    ("/azure/spring-apps", "OUT", "retiring (RETIRE table) -> index only"),
    ("/azure/sap", "NEW:azure-enterprise-workloads", "SAP on Azure; no planned home"),
    ("/azure/azure-large-instances", "NEW:azure-enterprise-workloads", ""),
    ("/azure/oracle", "NEW:azure-enterprise-workloads", "Oracle Database@Azure / Oracle on Azure"),
    ("/azure/nutanix", "NEW:azure-enterprise-workloads", "Nutanix Cloud Clusters (formerly BareMetal Infrastructure path); similar to AVS - confirm"),
    ("/azure/partner-solutions", "NEW:azure-native-isv", "Azure Native ISV Services; confirm in/out"),
    ("/azure/quantum", "NEW:azure-specialized-services", ""),
    ("/azure/planetary-computer", "NEW:azure-specialized-services", ""),
    ("/azure/microsoft-discovery", "NEW:azure-specialized-services", ""),
    ("/azure/energy-data-services", "NEW:azure-specialized-services", ""),
]

# 退役告知（item 6 で公式文を引用したもの）。key -> (status, date, url, decision)
RETIRE = {
    "/azure/governance/blueprints": ("retiring", "2027-01-31", "https://learn.microsoft.com/en-us/azure/governance/blueprints/overview", "index-only"),
    "/azure/spring-apps": ("retiring", "2028-03-31", "https://learn.microsoft.com/en-us/azure/spring-apps/basic-standard/retirement-announcement", "index-only"),
    "/azure/spring-apps/basic-standard": ("retiring", "2028-03-31", "https://learn.microsoft.com/en-us/azure/spring-apps/basic-standard/retirement-announcement", "index-only"),
    "/azure/spring-apps/enterprise": ("retiring", "2028-03-31", "https://learn.microsoft.com/en-us/azure/spring-apps/basic-standard/retirement-announcement", "index-only"),
    "/azure/dev-box": ("retiring", "2028-09-18", "https://learn.microsoft.com/en-us/azure/dev-box/dev-box-retirement-guide", "index-only"),
    "/azure/deployment-environments": ("retiring", "2027-02-22", "https://learn.microsoft.com/en-us/azure/deployment-environments/deployment-environments-retirement-guide", "index-only"),
    "/azure/lab-services": ("retiring", "2027-06-28", "https://learn.microsoft.com/en-us/azure/lab-services/retirement-guide", "index-only"),
    "/azure/data-share": ("retiring", "2029-11-12", "https://learn.microsoft.com/en-us/azure/data-share/retirement", "index-only"),
    "/azure/cloud-services-extended-support": ("retiring", "2027-03-31", "https://learn.microsoft.com/en-us/azure/cloud-services-extended-support/overview", "index-only"),
    "/azure/azure-cache-for-redis": ("retiring", "(date not in quoted sentence)", "https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/cache-overview", "index-only"),
    "/azure/automanage": ("retiring", "2027-09-30", "https://learn.microsoft.com/en-us/azure/automanage/overview-about", "index-only"),
    "/azure/dedicated-hsm": ("retiring", "2028-07-31 (support for existing customers)", "https://learn.microsoft.com/en-us/azure/dedicated-hsm/overview", "index-only"),
    "/azure/ai-services/custom-vision-service": ("retiring", "2028-09-25 (support for existing customers)", "https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/overview", "index-only"),
    "/azure/healthcare-apis/azure-api-for-fhir": ("deprecated", "2026-09-30 (deprecated)", "https://learn.microsoft.com/en-us/azure/healthcare-apis/azure-api-for-fhir/overview", "out"),
    "/azure/data-manager-for-agri": ("retired", "2025-09-01", "https://learn.microsoft.com/en-us/azure/data-manager-for-agri/overview-azure-data-manager-for-agriculture", "out"),
    "/azure/confidential-ledger/managed-confidential-consortium-framework-migration": ("deprecated", "(deprecated; docs moved to archive)", "https://learn.microsoft.com/en-us/azure/managed-ccf/", "out"),
    "/azure/communication-services": ("partial-retiring", "2028-09-30 (impacted services/SDKs)", "https://learn.microsoft.com/en-us/azure/communication-services/acs-retirement-and-breaking-changes-guide", "include+notes"),
    "/azure/communication-services/overview": ("partial-retiring", "2028-09-30 (impacted services/SDKs)", "https://learn.microsoft.com/en-us/azure/communication-services/acs-retirement-and-breaking-changes-guide", "include+notes"),
    "/appcenter": ("retired", "2025-03-31", "https://learn.microsoft.com/en-us/appcenter/retirement", "out"),
}


def match(path):
    for pre, skill, why in RULES:
        if path == pre or path.startswith(pre + "/") or (pre.endswith("/") and path.startswith(pre)):
            return skill, why, pre
    return None, "", ""


def main():
    raw, out_s, out_a, out_r = sys.argv[1:5]
    rows = [ln.rstrip("\n").split("\t") for ln in open(raw, encoding="utf-8")]
    head, body = rows[0], rows[1:]
    # 表示名の重複（"Fundamentals" が Entra と Security の両方にある等）は docs_path を添えて一意にする。キーは docs_path
    ncount = Counter(dict(zip(head, r))["service"] for r in body)
    with open(out_s, "w", encoding="utf-8") as fs, open(out_a, "w", encoding="utf-8") as fa:
        fs.write("\t".join(["service", "docs_path", "toc_nodes", "status", "toc_url", "toc_local_pages", "toc_shared_with",
                            "status_basis", "sources", "hub_categories", "ms_service", "content_repo", "license_tier",
                            "git_commit_id", "all_titles"]) + "\n")
        fa.write("service\tdocs_path\tstatus\tskill\tskill_status\treason\trule_prefix\trest_providers\taz_groups\tsdk_packages\n")
        c = Counter()
        orphans = []
        for r in body:
            d = dict(zip(head, r))
            path, st = d["docs_path"], d["status"]
            if ncount[d["service"]] > 1:
                d["service"] = f"{d['service']} ({path})"
            ret = RETIRE.get(path)
            basis = d["status_basis"]
            if ret:
                st = ret[0]
                basis = f"official notice {ret[1]} ({ret[2]})"
            fs.write("\t".join([d["service"], path, d["toc_nodes"], st, d["toc_url"], d["toc_local_pages"],
                                d["toc_shared_with"], basis, d["sources"], d["hub_categories"], d["ms_service"],
                                d["content_repo"], d["license_tier"], d["git_commit_id"], d["all_titles"]]) + "\n")
            skill, why, pre = match(path)
            if st in ("retired", "deprecated"):
                skill, why = "OUT", st + ": " + basis
            elif st == "dead-link":
                skill, why = "OUT", "dead link (" + basis + "); not a service row - live content is under the parent/renamed docset"
            elif ret and ret[3] == "index-only":
                why = f"retiring {ret[1]} -> index only (azure-services-index carries the notice); deep owner if kept: {skill}"
                skill = "OUT"
            if skill is None:
                orphans.append(path)
                skill, why = "ORPHAN", "no rule"
            sstat = ("out" if skill == "OUT" else "proposed-new" if skill.startswith("NEW:") else
                     "plan" if skill in PLAN else "orphan")
            name = skill[4:] if skill.startswith("NEW:") else skill
            c[sstat] += 1
            fa.write("\t".join([d["service"], path, st, name, sstat, why, pre, "assign_providers.tsv (skill=" + name + ")",
                                "assign_az.tsv (skill=" + name + ")", "assign_sdk.tsv (samples_owner=" + name + ")"]) + "\n")
    with open(out_r, "w", encoding="utf-8") as f:
        f.write("docs_path\tstatus\tdate\turl\tdecision\n")
        for k, v in RETIRE.items():
            f.write("\t".join([k, *v]) + "\n")
    print(f"services={len(body)} assign={dict(c)} orphans={len(orphans)}")
    for o in orphans:
        print("ORPHAN", o)


if __name__ == "__main__":
    main()
