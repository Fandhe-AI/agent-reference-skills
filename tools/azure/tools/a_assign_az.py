#!/usr/bin/env python3 -I
"""az のトップレベルコマンドグループ（part B の az_groups.tsv、core + 拡張）を担当スキルへ割り当てる（Azure Phase 0 part A, item 4）。

計画: 各サービススキルに cli/ を置き担当グループの全コマンド・全フラグを収録する。横断機能（login / config / extension /
interactive 等）は azure-cli-azd。割り当ての単位はトップレベルグループ（サブグループは親に従う）。
`network` は 1,447 コマンドでサブグループ単位に分ける必要があるが、ここではトップレベルの担当（azure-networking）だけを決める。
スキル名の規則は a_assign.py と同じ（NEW: は新設提案、OUT は対象外 + 理由）。

Usage: python3 -I a_assign_az.py <az_groups.tsv> <out_assign_az.tsv>
"""
import sys
from collections import Counter

G = {}


def put(skill, groups, reason=""):
    for g in groups.split():
        if g in G:
            raise SystemExit(f"duplicate group: {g}")
        G[g] = (skill, reason)


put("azure-cli-azd", "account cloud config configure extension feedback find init interactive login logout next rest survey "
                     "upgrade version command-change self-help scenario fzf hack ai-examples cli-translator term ssh portal "
                     "cache", "az CLI cross-cutting / tooling; confirm per group")
put("azure-bicep-arm", "bicep deployment deployment-scripts group resource lock tag managedapp provider custom-providers "
                       "stack stack-whatif resourcemanagement feature ts", "ARM / Bicep / template specs / deployment stacks")
put("azure-rbac-identity", "role ad identity", "")
put("azure-functions-host", "functionapp durabletask")
put("azure-app-service-swa", "webapp appservice staticwebapp")
put("azure-container-apps-acr", "containerapp acr container")
put("azure-storage-account", "storage storage-actions storage-discovery storagesync fileshare sftp")
put("azure-cosmos-db-nosql", "cosmosdb documentdb managed-cassandra mongo-db")
put("azure-sql-relational", "sql postgres mysql dms datamigration horizondb")
put("azure-service-bus-events", "servicebus eventhubs eventgrid relay webpubsub signalr")
put("azure-monitor-insights", "monitor grafana alerts-management")
put("azure-foundry-models", "cognitiveservices", "Foundry resources / deployments (shared with Foundry Tools)")
put("azure-foundry-agents", "agentfabric", "confirm")
put("azure-networking", "network afd cdn dns-resolver private-link peering edge-action network-function dnc interconnect-block "
                        "interconnect-group edge-zones network-analytics appnet", "")
put("azure-aks", "aks fleet aro k8s-configuration k8s-extension", "")
put("azure-governance-cost", "policy guestconfig billing billing-benefits consumption costmanagement reservations quota advisor managedservices "
                             "managementpartner support carbon capacity computelimit relationship service-group "
                             "data-boundary changesafety change-analysis footprint", "")
put("azure-key-vault-security", "keyvault security attestation confidentialledger cloudhsm artifact-signing trustedsigning "
                                "confcom", "")
put("azure-ai-search-services", "search bot vi", "")
put("azure-virtual-machines", "vm vmss disk disk-access disk-encryption-set image sig gallery snapshot restore-point sshkey ppg batch "
                               "automation maintenance compute-fleet compute-recommender computeschedule "
                               "serial-console standby-vm-pool standby-container-group-pool vme", "")
put("azure-apim-integration", "apim apic logic logicapp", "")
put("azure-terraform", "terraform")
put("azure-analytics", "synapse datafactory stream-analytics kusto hdinsight", "")
put("NEW:azure-databricks", "databricks")
put("NEW:azure-machine-learning", "ml")
put("NEW:azure-communication-services", "communication")
put("NEW:azure-redis", "redisenterprise")
put("NEW:azure-app-dev-services", "appconfig maps notification-hub fluid-relay connection", "")
put("NEW:azure-backup-recovery", "backup site-recovery dataprotection chaos resiliency", "")
put("NEW:azure-migrate-transfer", "migrate resource-mover databox import-export storage-mover data-transfer dependency-map offazure", "")
put("NEW:azure-storage-solutions", "netappfiles elastic-san amlfs disk-pool", "")
put("NEW:azure-developer-tools", "lab load", "DevTest Labs (az lab) / Load Testing")
put("NEW:azure-health-data-services", "healthcareapis healthbot")
put("NEW:azure-service-fabric", "sf")
put("NEW:azure-enterprise-workloads", "workloads oracle-database large-instance large-storage-instance baremetalinstance "
                                      "baremetalstorageinstance workload-manager", "")
put("NEW:azure-native-isv", "confluent datadog dynatrace elastic informatica new-relic nginx palo-alto qumulo pscloud dell napster "
                            "koreai neuroshield", "Azure Native ISV Services")
put("NEW:azure-specialized-services", "quantum planetarycomputer discovery mission orbital", "")
# --- 対象外 ---
put("OUT", "iot dt sphere tsi firmwareanalysis", "plan: IoT excluded")
put("OUT", "aksarc arcappliance arcdata arcgateway arc-multicloud connectedk8s connectedmachine connectedvmware customlocation "
           "k8s-runtime scvmm workload-orchestration workload-orchestration-preview", "plan: Arc excluded")
put("OUT", "stack-hci stack-hci-vm databoxedge edgeorder aldo", "plan: Azure Stack / Azure Local excluded")
put("OUT", "networkcloud networkfabric aosm nexusidentity", "plan: Operator Nexus excluded (AOSM: operator family; confirm)")
put("OUT", "vmware", "plan: AVS excluded")
put("OUT", "desktopvirtualization", "plan: Azure Virtual Desktop excluded")
put("OUT", "devops boards pipelines repos artifacts mdp", "plan: Azure DevOps excluded (azure-devops extension; mdp = Managed DevOps Pools)")
put("OUT", "sentinel purview powerbi fabric", "plan: Sentinel / Purview / Fabric excluded")
put("OUT", "graph graph-services partnercenter", "plan: Microsoft 365 / partner center excluded; confirm")
put("OUT", "mariadb", "retired: Azure Database for MariaDB")
put("OUT", "dls", "retired: Data Lake Storage Gen1 / Data Lake Analytics")
put("OUT", "ams", "retired: Azure Media Services (June 30, 2024)")
put("OUT", "blueprint", "retiring: Azure Blueprints (January 31, 2027) -> index only")
put("OUT", "devcenter", "retiring: Dev Box (18 September 2028) / Deployment Environments (February 22, 2027) -> index only")
put("OUT", "automanage", "retiring: Azure Automanage Best Practices (September 30, 2027) -> index only")
put("OUT", "datashare", "retiring: Azure Data Share (November 12, 2029) -> index only")
put("OUT", "dedicated-hsm", "retiring: Azure Dedicated HSM (existing customers supported until July 31, 2028) -> index only")
put("OUT", "cloud-service", "retiring: Cloud Services (extended support) (March 31, 2027) -> index only")
put("OUT", "hpc-cache", "retired: Azure HPC Cache (docs moved to /previous-versions/)")
put("OUT", "redis", "retiring: Azure Cache for Redis -> index only (Managed Redis = az redisenterprise)")
put("OUT", "spring", "retiring: Azure Spring Apps (March 31, 2028) -> index only")
put("OUT", "mesh", "retired: Service Fabric Mesh")
put("OUT", "internet-analyzer", "retired: Internet Analyzer (March 15, 2024)")
put("OUT", "remote-rendering-account", "Mixed reality (Remote Rendering) - not in plan; confirm")
put("OUT", "acat apr cu mcc managedcleanroom aimanager aiinfraoptimization prototype providerhub site zones alias validate",
    "no Azure docs set identified in this measurement / preview extension; confirm")


def main():
    src, out = sys.argv[1:3]
    rows = [ln.rstrip("\n").split("\t") for ln in open(src, encoding="utf-8")]
    head, body = rows[0], rows[1:]
    c = Counter()
    orph = []
    with open(out, "w", encoding="utf-8") as f:
        f.write("group\tn_commands\tsource\tskill\tskill_status\treason\n")
        for r in body:
            d = dict(zip(head, r))
            g = d["group"]
            sk, why = G.get(g, (None, ""))
            if sk is None:
                sk, why = "ORPHAN", "no rule"
                orph.append(g)
            st = "out" if sk == "OUT" else "proposed-new" if sk.startswith("NEW:") else "orphan" if sk == "ORPHAN" else "plan"
            c[st] += int(d["n_commands"])
            f.write("\t".join([g, d["n_commands"], d.get("source", ""), sk.replace("NEW:", ""), st, why]) + "\n")
    present = set(dict(zip(head, r))["group"] for r in body)
    print(f"groups={len(body)} commands_by_status={dict(c)} orphans={len(orph)} unused_rules={sorted(set(G)-present)}")
    for o in orph:
        print("ORPHAN", o)


if __name__ == "__main__":
    main()
