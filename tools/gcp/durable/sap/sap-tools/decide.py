"""選定の決定表。python3 -I decide.py <inv.tsv> <out sel.tsv> <out unsel.tsv>
sel.tsv: path skill category merge lines fences product / unsel.tsv: path reason"""
import sys, csv
INV, OSEL, OUNS = sys.argv[1:4]
P = "sap/docs/"
CAT = {  # gcp-sap
 "sap-overview": "overview-of-sap-on-google-cloud sap-on-gc-versions sap-certifications filers-for-sap resilience-for-sap tf-for-sap compliance-and-sovereign-controls security-for-sap/iam-for-sap security-for-sap/iam-for-sap-programs checklist-sap checklist-sap-hana checklist-sap-netweaver checklist-sap-other checklist-sap-high-availability rise-overview rise-connectivity rise-extensions sap-business-one-planning-guide sap-business-one-deployment-guide",
 "sap-reference-architectures": "architectures/sap-business-suite-on-ase-or-db2 architectures/sap-business-suite-on-hana architectures/sap-s4hana-on-gcp",
 "hana-planning": "sap-hana-planning-guide sap-hana-os-support sap-hana-dr-planning-guide sap-hana-with-gcnv sap-hana-ha-planning-guide",
 "hana-deployment-terraform": "sap-hana-deployment-guide-tf sap-hana-scaleout-deployment-tf",
 "hana-scaleout-standby": "sap-hana-scaleout-with-standby-nodes-manual-config-sles sap-hana-ha-scaleout-tf-deployment-guide",
 "hana-ha-terraform": "sap-hana-ha-tf-deployment sap-hana-scaleout-ha-tf-deployment",
 "hana-ha-scaleup-pacemaker": "sap-hana-scaleup-ha-manual-config-sles sap-hana-scaleup-ha-manual-config-rhel",
 "hana-ha-scaleout-pacemaker": "sap-hana-scaleout-ha-manual-config-sles sap-hana-ha-scaleout-config-rhel",
 "hana-operations": "sap-hana-operations-guide manage-hana-fast-restart-config upgrade-suse-scale-up-to-angi",
 "bare-metal-solution": "migrate-hana-to-bare-metal-instance backup-recovery-for-hana-on-bare-metal-instances manage-maintenance-events-for-bare-metal-instances netweaver-on-bms-planning netweaver-on-bms-deployment",
 "netweaver-planning": "netweaver-planning-guide netweaver-os-support netweaver-ha-planning-guide netweaver-dr-on-gcp sap-web-dispatcher",
 "netweaver-deployment": "netweaver-deployment-linux-manual netweaver-deployment-linux-tf netweaver-deployment-windows-manual",
 "netweaver-ha-pacemaker": "netweaver-ha-config-sles-tf netweaver-ha-config-rhel-tf",
 "netweaver-operations": "netweaver-operations-guide sap-lama-connector-planning sap-lama-connector-deployment",
 "other-databases-planning": "sap-ase-planning-guide sap-maxdb-planning-guide sap-ibm-db2-planning-guide oracle-planning",
 "other-databases-deployment": "sap-ibm-db2-deployment-guide sap-ibm-db2-deployment-guide-tf sap-ase-deployment-linux-tf oracle-deployment-single-node",
 "other-databases-ha": "sap-maxdb-ha-config-rhel",
 "agent-for-sap-install": "agent-for-sap/latest agent-for-sap/latest/planning agent-for-sap/latest/install-config-on-vm agent-for-sap/latest/install-config-on-bms agent-for-sap/latest/install-manage-on-vm-fleet",
 "agent-for-sap-operations": "agent-for-sap/latest/config-commands agent-for-sap/latest/operations agent-for-sap/latest/troubleshooting agent-for-sap/latest/getting-support-diag-info agent-for-sap/latest/configure-agent-health-metrics agent-for-sap/latest/configure-bare-metal-instances",
 "agent-for-sap-monitoring": "agent-for-sap/latest/monitoring-sap-hana agent-for-sap/latest/configure-sap-hana-monitoring agent-for-sap/latest/process-monitoring agent-for-sap/latest/configure-process-monitoring agent-for-sap/latest/workload-manager-evaluation agent-for-sap/latest/configure-workload-manager-evaluation",
 "agent-for-sap-backup": "agent-for-sap/latest/backint-backup-recovery agent-for-sap/latest/configure-backint-backup-recovery agent-for-sap/latest/disk-snapshot-backup-recovery agent-for-sap/latest/perform-disk-snapshot-backup-recovery",
 "sap-operations-support": "manage-host-errors modifying_vm_configurations show-sap-events-on-dashboard create-metric-based-alerting known-issues troubleshooting/troubleshooting-sap-ha getting-support-from-sap getting-support-gather-diagnostic-info getting-support-diag-info-performance getting-support-diag-info-tf-config getting-support-diag-info-ha-sles getting-support-diag-info-ha-rhel",
}
A = "abap-sdk/"; O = A + "on-premises-or-any-cloud/latest/"; B = A + "btp/latest/"
def ex(pre, s): return " ".join(pre + x for x in s.split())
CAT2 = {  # gcp-sap-apps
 "abap-sdk-overview": "abap-sdk/overview " + ex(O, "quickstart getting-support-diag-info") + " " + ex(B, "quickstart getting-support-diag-info"),
 "abap-sdk-install-config": ex(O, "install-config troubleshooting") + " " + ex(B, "install-config troubleshooting"),
 "abap-sdk-authentication": ex(O, "authentication authentication-access-token authentication-api-keys authentication-cloud-functions authentication-jwt authentication-oauth-client-credentials authentication-wif") + " " + B + "authentication",
 "abap-sdk-quickstarts": ex(O, "quickstart-address-validation quickstart-cloud-functions quickstart-doc-processing quickstart-pubsub quickstart-translation") + " " + ex(B, "quickstart-address-validation quickstart-doc-processing quickstart-pubsub quickstart-translation"),
 "abap-sdk-developer": ex(O, "developer implement-gcs-sap-content-repository") + " " + B + "developer",
 "abap-sdk-eventing-toolkit": ex(O, "eventing-toolkit-for-sap-overview eventing-toolkit-for-sap-configuration eventing-toolkit-for-sap-cloudevents-support eventing-toolkit-for-sap-publish-events eventing-toolkit-for-sap-publish-events-cloud-functions eventing-toolkit-for-sap-publish-events-fcm eventing-toolkit-for-sap-publish-events-integration-connectors eventing-toolkit-for-sap-publish-events-pubsub"),
 "abap-sdk-vertex-ai-setup": "abap-sdk/vertex-ai-sdk-overview " + ex(O, "vertex-ai-sdk/vertex-ai-for-sap-overview vertex-ai-sdk/install-configure-vertex-ai-sdk-abap vertex-ai-sdk/quick-prototyping-with-gemini quickstart-call-vertex-ai-agent vertex-ai-sdk/demos/demos-overview vertex-ai-sdk/demos/generate-multimodal-content vertex-ai-sdk/demos/generate-multimodal-embeddings vertex-ai-sdk/demos/generate-text-content vertex-ai-sdk/demos/generate-text-embeddings") + " " + ex(B, "vertex-ai-sdk/vertex-ai-for-sap-overview vertex-ai-sdk/install-configure-vertex-ai-sdk-abap vertex-ai-sdk/quick-prototyping-with-gemini"),
 "abap-sdk-vertex-ai-models": ex(O, "vertex-ai-sdk/invoke-gemini-models vertex-ai-sdk/invoke-claude-models vertex-ai-sdk/invoke-gemma-models vertex-ai-sdk/use-function-calling") + " " + ex(B, "vertex-ai-sdk/invoke-gemini-models vertex-ai-sdk/use-function-calling"),
 "abap-sdk-vertex-ai-search": ex(O, "vertex-ai-sdk/generate-embeddings vertex-ai-sdk/use-vector-search vertex-ai-sdk/use-feature-store") + " " + ex(B, "vertex-ai-sdk/generate-embeddings vertex-ai-sdk/use-vector-search vertex-ai-sdk/use-feature-store"),
 "abap-sdk-bigquery-toolkit": ex(O, "bq-toolkit-for-sap-overview bq-toolkit-for-sap-configuration bq-toolkit-for-sap-replication bq-toolkit-for-sap-operations bq-toolkit-for-sap-troubleshooting"),
 "abap-sdk-bigquery-ai-ml": ex(O, "bq-ai-ml-sdk/overview bq-ai-ml-sdk/install-configure-bq-ai-ml-sdk-abap bq-ai-ml-sdk/generate-manage-embeddings bq-ai-ml-sdk/get-gemini-insights bq-ai-ml-sdk/perform-vector-search bq-ai-ml-sdk/store-manage-enterprise-queries"),
 "abap-sdk-reference-architectures": ex("architectures/abap-sdk/", "business-insights-with-bigquery-ml data-ingestion-subsystem-sap data-protection-with-cloud-dlp gemini-powered-business-rule-engine google-chat-apps-for-sap interactive-google-chat-apps-for-sap serving-subsystem-sap vector-search-for-intelligent-sap-applications"),
 "bigquery-connector-planning": ex("bq-connector/latest/", "overview planning install"),
 "bigquery-connector-authentication": ex("bq-connector/latest/", "authentication-access-token authentication-jwt authentication-jwt-project-specific-sa"),
 "bigquery-connector-config": ex("bq-connector/latest/", "config-with-bq-storage-write-api config-with-bq-streaming-api config-gcs-file-replication"),
 "bigquery-connector-operations": ex("bq-connector/latest/", "operations migration"),
 "bigquery-connector-troubleshooting": ex("bq-connector/latest/", "troubleshooting getting-support-diag-info"),
 "sap-data-integration": "ai-data-integrations bigquery-replication-from-sap-apps bigquery-sap-export-using-sds cdf-plugin-for-sap sap-datasphere-replication-bigquery-overview sap-datasphere-cds-replication-bigquery sap-datasphere-slt-replication-bigquery",
 "secops-for-sap": ex("secops/", "overview plan-log-ingestion prepare-environment-ingestion ingest-sap-rise-logs ingest-self-managed-sap-logs detect-sap-threats configure-sap-response-integration troubleshooting"),
 "secops-udm-mapping": ex("secops/", "udm-mapping-overview sap-icm-udm-mapping sap-change-document-udm-mapping sap-gateway-udm-mapping sap-hana-audit-udm-mapping sap-security-audit-udm-mapping sap-webdisp-udm-mapping"),
}
MERGE = {  # slug -> merged page name
 "sap-hana-scaleup-ha-manual-config-sles": "hana-scaleup-ha-manual-config", "sap-hana-scaleup-ha-manual-config-rhel": "hana-scaleup-ha-manual-config",
 "sap-hana-scaleout-ha-manual-config-sles": "hana-scaleout-ha-manual-config", "sap-hana-ha-scaleout-config-rhel": "hana-scaleout-ha-manual-config",
 "netweaver-ha-config-sles-tf": "netweaver-ha-config-tf", "netweaver-ha-config-rhel-tf": "netweaver-ha-config-tf",
 "getting-support-diag-info-ha-sles": "getting-support-diag-info-ha", "getting-support-diag-info-ha-rhel": "getting-support-diag-info-ha",
 "architectures/sap-s4hana-on-gcp": "sap-erp-architectures", "architectures/sap-business-suite-on-hana": "sap-erp-architectures", "architectures/sap-business-suite-on-ase-or-db2": "sap-erp-architectures",
 "agent-for-sap/latest/install-config-on-vm": "agent-install-config", "agent-for-sap/latest/install-config-on-bms": "agent-install-config",
 "netweaver-deployment-linux-manual": "netweaver-deployment-manual", "netweaver-deployment-windows-manual": "netweaver-deployment-manual",
 "sap-business-one-planning-guide": "sap-business-one", "sap-business-one-deployment-guide": "sap-business-one",
 O + "quickstart": "abap-sdk-quickstart", B + "quickstart": "abap-sdk-quickstart",
 O + "getting-support-diag-info": "abap-sdk-getting-support-diag-info", B + "getting-support-diag-info": "abap-sdk-getting-support-diag-info",
 O + "developer": "abap-sdk-developer", B + "developer": "abap-sdk-developer",
 O + "vertex-ai-sdk/vertex-ai-for-sap-overview": "vertex-ai-for-sap-overview", B + "vertex-ai-sdk/vertex-ai-for-sap-overview": "vertex-ai-for-sap-overview",
 O + "vertex-ai-sdk/invoke-gemini-models": "vertex-ai-sdk-invoke-gemini-models", B + "vertex-ai-sdk/invoke-gemini-models": "vertex-ai-sdk-invoke-gemini-models",
 O + "vertex-ai-sdk/generate-embeddings": "vertex-ai-sdk-generate-embeddings", B + "vertex-ai-sdk/generate-embeddings": "vertex-ai-sdk-generate-embeddings",
 O + "vertex-ai-sdk/use-vector-search": "vertex-ai-sdk-use-vector-search", B + "vertex-ai-sdk/use-vector-search": "vertex-ai-sdk-use-vector-search",
 O + "vertex-ai-sdk/use-feature-store": "vertex-ai-sdk-use-feature-store", B + "vertex-ai-sdk/use-feature-store": "vertex-ai-sdk-use-feature-store",
 O + "vertex-ai-sdk/quick-prototyping-with-gemini": "vertex-ai-sdk-quick-prototyping", B + "vertex-ai-sdk/quick-prototyping-with-gemini": "vertex-ai-sdk-quick-prototyping",
 "bq-connector/latest/config-with-bq-storage-write-api": "bq-connector-replication-config", "bq-connector/latest/config-with-bq-streaming-api": "bq-connector-replication-config", "bq-connector/latest/config-gcs-file-replication": "bq-connector-replication-config",
 "sap-ase-planning-guide": "ase-maxdb-planning", "sap-maxdb-planning-guide": "ase-maxdb-planning",
 "secops/udm-mapping-overview": "udm-mapping-overview", "secops/sap-icm-udm-mapping": "udm-mapping-overview",
}
DMR = "Deployment Manager の 14 ページ（確定: 選ばない。report-sap.md 1.5）"
UNSEL = {
 "agent-for-sap/latest/install-config": "25 行以下の索引スタブ（install-config-on-vm / -on-bms へのリンクのみ）",
 "automation-for-sap": "25 行以下の索引スタブ（tf-for-sap / dm-templates-for-sap へのリンクのみ）",
 "getting-support-diag-info-sap-bms": "25 行以下のスタブ（BMS の診断情報の案内のみ）",
 "netweaver-deployment-guide-windows": "25 行以下の索引スタブ（manual / dm の選択のみ）",
 "netweaver-deployment-guide-linux": "25 行以下の索引スタブ（manual / tf / dm の選択のみ）",
 "oracle-all-guides": "25 行以下の索引スタブ", "sap-business-one-guides": "25 行以下の索引スタブ",
 "sap-ase-guides": "25 行以下の索引スタブ", "sap-maxdb-guides": "25 行以下の索引スタブ",
 "troubleshooting/troubleshooting-sap-on-gc": "25 行以下の索引スタブ（troubleshooting-sap-ha 等へのリンクのみ）",
 "sap-hana-guides": "索引ページ（### [リンク] の列挙 19 件のみ）", "netweaver-guides": "索引ページ（### [リンク] の列挙 17 件のみ）",
 "sap-ibm-db2-guides": "索引ページ（リンク 4 件のみ）", "checklist-sap-overview": "索引ページ（5 つのチェックリストへのリンクのみ。本文は各 checklist-sap-* に収録）",
 "scp/scp-cf-gcp-service-broker-guide": "旧版・非推奨: 冒頭に \"**DEPRECATED:** This solution is deprecated.\"",
 "sap-ibm-db2-ha-deployment-guide": "DM ベースの手順（### About Deployment Manager・dm-templates の wget。Terraform 版なし。本文の Note は Db2 11.5.8 以降は planning guide の Pacemaker HADR を推奨）",
 "netweaver-ha-config-sles": "DM で VM をデプロイする手順（Deploying the VMs for SAP NetWeaver が dm-templates/sap_nw）。Terraform 版の netweaver-ha-config-sles-tf を残す（brief の DM 言及 HA ページの規則）",
 "netweaver-ha-config-rhel": "DM で VM をデプロイする手順（Deploying the VMs for SAP NetWeaver が dm-templates/sap_nw）。Terraform 版の netweaver-ha-config-rhel-tf を残す",
 "sap-hana-ha-vip-migration-sles": "旧版の構成からの移行手順: alias IP の VIP（2020-11-25 に非推奨となった sap_hana_ha DM テンプレートの構成）を ILB へ移す。予算超過のため外す",
 "sap-hana-ha-vip-migration-rhel": "旧版の構成からの移行手順（RHEL 版）: alias IP の VIP を ILB へ移す。SLES 版と同様に予算超過のため外す",
 "sap-netweaver-ha-vip-migration-for-sles": "旧版の構成からの移行手順: alias IP の VIP を internal passthrough NLB へ移す。予算超過のため外す",
 "sap-netweaver-ha-vip-migration-for-rhel": "旧版の構成からの移行手順（RHEL 版）: alias IP の VIP を internal passthrough NLB へ移す。SLES 版と同様に予算超過のため外す",
 "migrate-hana-pd-to-hyperdisk": "細部の how-to（Persistent Disk から Hyperdisk への 1 回限りの移行手順）。予算超過のため外す。Hyperdisk の推奨は sap-hana-planning-guide に収録",
 "migrate-hana-fs-to-individual-disks": "細部の how-to（unified disk layout から split disk layout への 1 回限りの移行手順）。予算超過のため外す。disk layout の説明は sap-hana-planning-guide に収録",
 "abap-sdk/code-wizard": "本文 0 行（iframe のみ）",
 O.rstrip("/"): "ABAP SDK on-prem 版のランディングページ（#### [リンク] の列挙のみ）",
 B.rstrip("/"): "ABAP SDK BTP 版のランディングページ（#### [リンク] の列挙のみ）",
 "bq-connector/latest": "BigQuery Connector のランディングページ（#### [リンク] の列挙のみ）",
 "bq-connector/latest/authentication": "25 行以下のスタブ（認証方式の選択表のみ。各方式のページに収録）",
 "sap-data-integration-guides": "索引ページ（### [リンク] の列挙 7 件のみ）",
 "architectures/abap-sdk/overview": "索引ページ（ABAP SDK reference architectures 8 件へのリンクと短い導入のみ）",
}
rows = list(csv.DictReader(open(INV), delimiter="\t"))
cat = {}
for d, sk in ((CAT, "gcp-sap"), (CAT2, "gcp-sap-apps")):
    for c, s in d.items():
        for x in s.split():
            assert P + x not in cat, x
            cat[P + x] = (sk, c)
inv = {r["path"]: r for r in rows}
for k in cat: assert k in inv, k
for k in UNSEL: assert P + k in inv, k
for k in MERGE: assert P + k in cat, k
sel = open(OSEL, "w"); un = open(OUNS, "w")
sel.write("path\tskill\tcategory\tmerge\tlines\tfences\tproduct\n"); un.write("path\treason\n")
for r in rows:
    p = r["path"]; s = p[len(P):]
    if p in cat:
        assert s not in UNSEL and r["dm"] != "DM", p
        assert cat[p][0] == r["skill"], (p, cat[p], r["skill"])
        sel.write("\t".join([p, cat[p][0], cat[p][1], MERGE.get(s, ""), r["lines"], r["fences"], r["product"]]) + "\n")
    elif r["dm"] == "DM": un.write(f"{p}\t{DMR}\n")
    elif s in UNSEL: un.write(f"{p}\t{UNSEL[s]}\n")
    else: raise SystemExit("未判定: " + p)
