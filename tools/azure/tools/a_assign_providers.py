#!/usr/bin/env python3 -I
"""REST リソースプロバイダー（part B の rest_providers.tsv の行 = provider × spec パス）を担当スキルへ割り当てる
（Azure Phase 0 part A, item 4。計画の「provider 単位で取りこぼさないよう割り当て表に REST provider を含める」）。

キーは azure-rest-api-specs の specification/<dir>（spec_path の先頭要素）。同じ dir の resource-manager と data-plane は
原則同じスキルへ行く（コントロールプレーン / データプレーンはスキル内で別ページにする方針）。例外は OVERRIDE（spec_path の接頭辞）で上書きする。
スキル名の規則は a_assign.py と同じ（NEW: は新設提案、OUT は対象外 + 理由）。

Usage: python3 -I a_assign_providers.py <rest_providers.tsv> <out_assign_providers.tsv>
out: provider, plane, spec_path, skill, skill_status, reason, n_ops_stable, n_preview_only（part B の列名変更に追随）
"""
import sys
from collections import Counter

S = {}  # spec dir -> (skill, reason)


def put(skill, dirs, reason=""):
    for d in dirs.split():
        if d in S:
            raise SystemExit(f"duplicate dir in table: {d}")
        S[d] = (skill, reason)


put("azure-cli-azd", "cloudshell portal portalservices")
put("azure-bicep-arm", "resources customproviders solutions deploymentstacks", "ARM core (Microsoft.Resources etc.)")
put("azure-rbac-identity", "authorization msi", "")
put("azure-functions-host", "durabletask")
put("azure-app-service-swa", "web certificateregistration domainregistration", "Microsoft.Web (App Service / Functions / SWA control plane)")
put("azure-container-apps-acr", "app containerregistry containerinstance")
put("azure-storage-account", "storage storageactions storagediscovery storagesync fileshares", "")
put("azure-cosmos-db-nosql", "cosmos-db mongocluster")
put("azure-sql-relational", "sql sqlvirtualmachine postgresql postgresqlhsc mysql datamigration databasewatcher databasefleetmanager horizondb")
put("azure-service-bus-events", "servicebus eventhub eventgrid relay webpubsub signalr schemaregistry")
put("azure-monitor-insights", "monitor applicationinsights operationalinsights alertsmanagement dashboard workloadmonitor "
                              "service-map resourcehealth monitoringservice cloudhealth managedoperations")
put("azure-foundry-models", "cognitiveservices ai inferenceservice", "Microsoft.CognitiveServices / ai data-plane (Foundry + Foundry Tools); split per sub-spec with azure-ai-search-services")
put("azure-networking", "network dns privatedns dnsresolver frontdoor cdn trafficmanager peering networksecurity servicenetworking "
                        "managednetwork azurefleet edgezones")
put("azure-aks", "containerservice kubernetesconfiguration containerstorage redhatopenshift fleet")
put("azure-governance-cost", "guestconfiguration policyinsights management managementgroups resourcegraph billing billingbenefits commerce consumption "
                             "cost-management reservations subscription quota advisor managedservices managementpartner "
                             "costmanagement carbon education changeanalysis appcomplianceautomation computelimit", "")
put("azure-key-vault-security", "keyvault security confidentialledger hardwaresecuritymodules attestation codesigning artifactsigning "
                                "customerlockbox riskiq", "")
put("azure-ai-search-services", "search botservice vi translation", "")
put("azure-virtual-machines", "compute batch maintenance imagebuilder automation computeschedule computebulkactions "
                               "standbypool serialconsole", "")
put("azure-apim-integration", "apimanagement apicenter logic azureintegrationspaces", "")
put("azure-analytics", "synapse datafactory streamanalytics azure-kusto hdinsight analysisservices")
put("NEW:azure-databricks", "databricks")
put("NEW:azure-machine-learning", "machinelearningservices machinelearning")
put("NEW:azure-communication-services", "communication")
put("NEW:azure-redis", "redisenterprise")
put("NEW:azure-app-dev-services", "appconfiguration maps notificationhubs fluidrelay servicelinker")
put("NEW:azure-backup-recovery", "recoveryservices recoveryservicesbackup recoveryservicesdatareplication recoveryservicessiterecovery "
                                 "dataprotection chaos azureresiliencemanagement")
put("NEW:azure-migrate-transfer", "migrate migrateprojects resourcemover databox storageimportexport storagemover azuredatatransfer "
                                  "offazurespringboot")
put("NEW:azure-storage-solutions", "netapp elasticsan storagecache storagepool")
put("NEW:azure-developer-tools", "devtestlabs loadtestservice playwrighttesting")
put("NEW:azure-health-data-services", "healthcareapis healthbot healthdataaiservices")
put("NEW:azure-service-fabric", "servicefabric servicefabricmanagedclusters")
put("NEW:azure-enterprise-workloads", "workloads hanaonazure azurelargeinstance oracle baremetalinfrastructure")
put("NEW:azure-native-isv", "confluent datadog dynatrace elastic informatica newrelic nginx paloaltonetworks liftrqumulo liftrmongodb "
                            "liftrpinecone liftrweightsandbiases liftrcommvault liftrhyperexecute liftrarize anyscale purestorage "
                            "splitio dell azure-native-integrations napster", "Azure Native ISV Services")
put("NEW:azure-specialized-services", "quantum orbitalplanetarycomputer discovery oep mission", "")
# --- 対象外 ---
put("OUT", "azureactivedirectory cpim domainservices verifiedid adhybridhealthservice", "plan: Entra tenant management excluded")
put("OUT", "purview purviewdatagovernace purviewdatagovernance", "plan: Purview excluded")
put("OUT", "securityinsights", "plan: Sentinel excluded")
put("OUT", "fabric powerbidedicated powerbiembedded powerbiprivatelinks powerplatform", "plan: Fabric / Power Platform excluded")
put("OUT", "devops devopsinfrastructure", "plan: Azure DevOps excluded (Managed DevOps Pools docs live under /azure/devops/)")
put("OUT", "hybridcompute hybridkubernetes hybridconnectivity hybridaks azurearcdata azuredata connectedvmware scvmm scom "
           "resourceconnector extendedlocation kubernetesruntime arc", "plan: Arc excluded")
put("OUT", "azurestack azurestackhci azsadmin edge edgemarketplace", "plan: Azure Stack / Azure Local excluded")
put("OUT", "databoxedge edgeorder edgeorderpartner edgeoperator", "plan: Azure Stack excluded (Stack Edge / hardware order)")
put("OUT", "iotcentral iothub iotoperations iotoperationsdataprocessor iotoperationsmq iotoperationsorchestrator deviceprovisioningservices "
           "deviceregistry deviceupdate digitaltwins timeseriesinsights sphere windowsiot fist", "plan: IoT excluded")
put("OUT", "networkcloud managednetworkfabric hybridnetwork", "plan: Operator Nexus excluded (Nexus / network fabric / AOSM)")
put("OUT", "vmware vmwarecloudsimple", "plan: AVS excluded")
put("OUT", "desktopvirtualization", "plan: Azure Virtual Desktop excluded")
put("OUT", "intune m365securityandcompliance securityandcompliance syntex customer-insights dynamicstelemetry", "plan: Microsoft 365 / Dynamics excluded")
put("OUT", "mariadb", "retired: Azure Database for MariaDB")
put("OUT", "datalake-analytics", "retired: Data Lake Analytics (29 February 2024)")
put("OUT", "datalake-store", "retired: Data Lake Storage Gen1")
put("OUT", "blueprint", "retiring: Azure Blueprints (January 31, 2027) -> index only")
put("OUT", "devcenter", "retiring: Microsoft Dev Box (18 September 2028) / Azure Deployment Environments (February 22, 2027) -> index only")
put("OUT", "labservices", "retiring: Azure Lab Services (June 28, 2027) -> index only")
put("OUT", "datashare", "retiring: Azure Data Share (November 12, 2029; no new accounts) -> index only")
put("OUT", "automanage", "retiring: Azure Automanage Best Practices (September 30, 2027) -> index only")
put("OUT", "redis", "retiring: Azure Cache for Redis (Microsoft.Cache/Redis; retirement timeline announced) -> index only; Managed Redis is redisenterprise")
put("OUT", "datacatalog", "retired: Azure Data Catalog (docs moved to /previous-versions/)")
put("OUT", "appplatform", "retiring: Azure Spring Apps (March 31, 2028) -> index only")
put("OUT", "servicefabricmesh devspaces", "retired (Service Fabric Mesh preview / Dev Spaces)")
put("OUT", "agrifood agricultureplatform", "retired: Data Manager for Agriculture (September 1, 2025)")
put("OUT", "contosowidgetmanager widget", "sample / test spec, not a service")
put("OUT", "scheduler", "retired: Azure Scheduler (spec only; no docs set found in this measurement)")
put("OUT", "programmableconnectivity", "operator (telecom) APIs - confirm")
put("OUT", "awsconnector gcpconnector", "multicloud connectors (Defender/Arc) - confirm")
put("OUT", "marketplace marketplacecatalog marketplacenotifications marketplaceordering saas softwareplan "
           "professionalservice programenrollment", "Marketplace / commerce APIs - not in plan scope; confirm")

put("azure-aks", "developerhub", "Microsoft.DevHub (AKS automated deployments); confirm")
put("azure-networking", "dnc networkfunction github-network", "DelegatedNetwork / Traffic Collector / GitHub.Network (hosted-runner VNet injection); confirm")
put("azure-key-vault-security", "ews", "Microsoft.SecretSyncController (Key Vault secret sync); confirm")
put("azure-virtual-machines", "imds aiinfraoptimization", "Instance Metadata Service / AI infra optimization (preview); confirm")
put("azure-monitor-insights", "operationsmanagement impact", "Log Analytics solutions / impact reporting; confirm")
put("azure-governance-cost", "support help billingtrust relationships", "support tickets / self-help diagnostics / billing; confirm")
put("azure-sql-relational", "mysqldiscovery", "MySQL discovery (migration assessment); confirm")
put("azure-terraform", "terraform", "Microsoft.AzureTerraform (export to Terraform)")
put("azure-architecture", "sovereign", "Microsoft.Sovereign; confirm")
put("NEW:azure-migrate-transfer", "azuredependencymap", "Dependency Map; confirm")
put("NEW:azure-app-dev-services", "onlineexperimentation", "Online Experimentation (preview); confirm")
put("NEW:azure-specialized-services", "orbital manufacturingplatform", "Orbital / manufacturing data solutions; confirm")
put("OUT", "purviewpolicy", "plan: Purview excluded")
put("OUT", "dfp graphservicesprod testbase", "plan: Microsoft 365 / Dynamics excluded")
put("OUT", "windowsesu connectedcache", "IT-pro (Windows ESU / Connected Cache), consistent with windows-* IT-pro exclusion; confirm")
put("OUT", "hybridcloud", "plan: Arc / hybrid excluded; confirm")
put("OUT", "EnterpriseKnowledgeGraph addons applink communitytraining digitalassets engagementfabric platformvalidation "
           "providerhub recommendationsservice", "no Azure docs set identified in this measurement (core/legacy/partner-only); confirm")

# OVERRIDE: spec_path 接頭辞で dir 単位の割り当てを上書きする（同じ dir に複数スキルの製品が同居する場合）
OVERRIDE = [
    ("cognitiveservices/data-plane", "azure-ai-search-services", "Foundry Tools data-plane (Speech/Language/Vision/...)"),
    ("cognitiveservices/data-plane/CustomVision", "OUT", "retiring: Azure Custom Vision (support until 9/25/2028) -> index only"),
    ("cognitiveservices/data-plane/Personalizer", "OUT", "retired: Personalizer (25 August 2026)"),
    ("cognitiveservices/data-plane/OpenAI", "azure-foundry-models", "Azure OpenAI data-plane"),
    ("cognitiveservices/data-plane/AnomalyDetector", "azure-ai-search-services", "retirement status not checked in Phase 0; confirm"),
    ("cognitiveservices/data-plane/MetricsAdvisor", "azure-ai-search-services", "retirement status not checked in Phase 0; confirm"),
    ("cognitiveservices/data-plane/ContentModerator", "azure-ai-search-services", "retirement status not checked in Phase 0; confirm"),
    ("cognitiveservices/data-plane/LUIS", "azure-ai-search-services", "LUIS: Language hub lists it under Deprecated services (CLU is the replacement); confirm"),
    ("ai/data-plane/AIAgents", "azure-foundry-agents", "Foundry Agent Service data-plane"),
    ("ai/data-plane/AIProjects", "azure-foundry-agents", "Foundry projects / agents data-plane"),
    ("ai/data-plane/ContentUnderstanding", "azure-ai-search-services", ""),
    ("ai/data-plane/DocumentIntelligence", "azure-ai-search-services", ""),
    ("ai/data-plane/Face", "azure-ai-search-services", ""),
    ("ai/data-plane/HealthInsights", "OUT", "retired: Azure AI Health Insights"),
    ("ai/data-plane/ImageAnalysis", "azure-ai-search-services", ""),
    ("ai/data-plane/VoiceLive", "azure-ai-search-services", "Speech Voice Live"),
    ("web/resource-manager/Microsoft.Web/StaticWebApps", "azure-app-service-swa", ""),
    ("compute/resource-manager/Microsoft.ContainerService", "azure-aks", "legacy ContainerService spec under compute/"),
    ("resources/resource-manager/Microsoft.Authorization/policy", "azure-governance-cost", "Azure Policy REST lives in resources/ spec dir"),
    ("healthcareapis/", "NEW:azure-health-data-services", "Microsoft.HealthcareApis also hosts Azure API for FHIR (deprecated September 30, 2026): mark its operations deprecated in Notes"),
    ("storagecache/", "NEW:azure-storage-solutions", "Microsoft.StorageCache = Managed Lustre (amlFilesystems) + HPC Cache (retired): drop HPC Cache caches operations; confirm"),
]


def main():
    src, out = sys.argv[1:3]
    rows = [ln.rstrip("\n").split("\t") for ln in open(src, encoding="utf-8")]
    head, body = rows[0], rows[1:]
    c, orphan_dirs = Counter(), Counter()
    with open(out, "w", encoding="utf-8") as f:
        f.write("provider\tplane\tspec_path\tskill\tskill_status\treason\tn_ops_stable\tn_preview_only\n")
        for r in body:
            d = dict(zip(head, r))
            sp = d["spec_path"]
            top = sp.split("/")[0]
            skill, why = S.get(top, (None, ""))
            for pre, sk, w in OVERRIDE:
                if sp.startswith(pre):
                    skill, why = sk, w
            if skill is None:
                skill, why = "ORPHAN", "no rule for spec dir " + top
                orphan_dirs[top] += 1
            st = "out" if skill == "OUT" else "proposed-new" if skill.startswith("NEW:") else "orphan" if skill == "ORPHAN" else "plan"
            c[st] += 1
            f.write("\t".join([d["provider"], d["plane"], sp, skill.replace("NEW:", ""), st, why,
                               d.get("n_ops_stable", ""), d.get("n_preview_only", d.get("n_preview_only_C", ""))]) + "\n")
    used = set(S)
    present = set(r[head.index("spec_path")].split("/")[0] for r in body)
    print(f"provider_rows={len(body)} {dict(c)} orphan_dirs={len(orphan_dirs)} unused_table_dirs={len(used - present)}")
    for k, v in sorted(orphan_dirs.items()):
        print("ORPHAN_DIR", k, v)


if __name__ == "__main__":
    main()
