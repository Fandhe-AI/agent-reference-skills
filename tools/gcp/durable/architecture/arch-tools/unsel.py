"""Usage: python3 -I unsel.py <S> -> 未選定の core ページに理由を付ける（TSV: reason group lines path note）。最後に理由・群ごとの件数と行数。
reason: P = 特定製品の使い方に近い（note に担当スキル）、O = 選定済みページと重複・上限超過、C = 製品横断だが容量で外した（第 2 スキル・後続の候補）。
規則は RULES の上から順に最初に一致したもの（パスの正規表現）。group は第 2 スキル案の見積もり用のまとまり。"""
import re, sys
S = sys.argv[1]; T = S + "/arch-tools"
sel = {l.strip() for l in open(S + "/arch-guides.txt")}
RULES = [
 (r"^architecture/(single-agent-ai-system-adk-cloud-run|multiregional-vms|single-zone-deployment-compute-engine|global-deployment-compute-engine-spanner)$", "O", "archetype-ra", "選定済みページと本文の行の重なりが大きい（overlap.py の包含率 0.5 以上）。deployment-archetypes は regional の 1 本、agentic は multiagent を残した"),
 (r"^architecture/disaster-recovery$", "O", "dr-outages", "3,074 行（2,570 行超）。うち Appendix: Product reference が 2,506 行（99 製品の DR 挙動）。本文 3 節は 553 行"),
 (r"^architecture/dr-scenarios-locality-restricted-data-analytics$", "O", "dr-outages", "DR planning guide の use case。カテゴリ上限（2,514 行）で外した"),
 (r"^architecture/hybrid-multicloud-patterns/other-considerations$", "C", "hybrid-extra", "hybrid-multicloud-patterns の残り（上限）"),
 (r"^architecture/ccn-distributed-apps-design/", "C", "hybrid-extra", "Cross-Cloud Network の他の reference architecture（上限）"),
 (r"^architecture/(authenticating-corporate-users-in-a-hybrid-environment|patterns-for-using-active-directory-in-a-hybrid-environment)$", "C", "identity-extra", "hybrid の認証パターン（製品横断）"),
 (r"^architecture/(configuring-active-directory-for-vms|deploy-an-active-directory-forest)", "P", "-", "gcp-compute（Compute Engine 上の Managed AD / AD の構築手順）"),
 (r"^architecture/identity/", "C", "identity-extra", "Cloud Identity / Workspace の federation の deploy 手順・アカウント統合（gcp-foundation の範囲外。fenced code を持つページが多い）"),
 (r"^architecture/(security-log-analytics|de-identification|automate-malware|tokenizing|pci-dss-and-gke-guide|gke-pci-dss-blueprint|blueprints/serverless|deploy-programmable-gfe|best-practices-securing-applications-and-apis-using-apigee|secure-apps-resources-using-context-aware-access/best-practices|configure-networks-fedramp)", "P", "-", "security"),
 (r"^architecture/migrate-across-regions/", "C", "migration-extra", "Migrate across regions の残り 2 本（上限）"),
 (r"^architecture/(migrate-amazon|migrate-aws|migrating-containers-kubernetes-gke)", "C", "aws-migration", "AWS → Google Cloud の製品対の移行（製品横断だが各対の移行先製品が明確。gcp-hybrid-migration の範囲に入り得る）"),
 (r"^architecture/(blueprints/vmware-engine-blueprint|gcve-advanced-network-security)$", "P", "-", "gcp-hybrid-migration（未定。VMware Engine）"),
 (r"^architecture/(sql-server-alwayson|enterprise-app-oracle|oracle-)", "P", "-", "gcp-compute / gcp-databases-relational（Oracle・SQL Server on Compute Engine、Oracle Database@Google Cloud）"),
 (r"^architecture/multi-cloud-database-management$", "C", "data-extra", "製品横断のマルチクラウド DB 管理"),
 (r"^architecture/(data-mesh|build-data-products-data-mesh|design-self-service-data-platform-data-mesh|discover-consume-data-products-data-mesh|blueprints/deploy_enterprise_data_mesh)$", "C", "data-extra", "Data mesh（BigQuery・Knowledge Catalog 中心。gcp-bigquery / gcp-knowledge-catalog と接する）"),
 (r"^architecture/(scalable-bigquery-backup|blueprints/confidential-data-warehouse)", "P", "-", "gcp-bigquery"),
 (r"^architecture/(storage-advisor|parallel-file-systems-for-hpc|optimize-ai-ml-workloads-)", "C", "storage-extra", "ストレージ選択の設計ガイド（gcp-storage と接する）"),
 (r"^architecture/(hybrid-and-multi-cloud-monitoring|logging-on-premises|monitoring-on-premises|logging-and-monitoring-on-premises)", "C", "observability-extra", "hybrid の監視パターン（BindPlane は第三者製品）"),
 (r"^architecture/(monitoring-metric-export|import-logs-from-storage|stream-logs-from-google-cloud-to-splunk)", "P", "-", "gcp-observability"),
 (r"^architecture/(patterns-for-floating-ip|architectures-high-availability-postgresql|business-continuity-with-cicd)", "C", "reliability-extra", "可用性パターン（製品横断寄り）"),
 (r"^architecture/(multi-agent-private-networking-patterns|networking-for-ai-inference)", "C", "ai-extra", "AI のネットワーク設計（gcp-networking / gcp-load-balancing と接する）"),
 (r"^architecture/agentic-ai-|^architecture/agenticai-", "C", "ai-extra", "Agentic AI の use case（短い）"),
 (r"^architecture/(rag-|gen-ai-|private-connectivity-rag|blueprints/genai-mlops)", "C", "ai-extra", "RAG / 生成 AI の reference architecture（gcp-agent-platform と接する）"),
 (r"^architecture/(genai-|use-generative-ai)", "C", "ai-extra", "生成 AI の use case（短い）"),
 (r"^architecture/(mlops|architecture-for-mlops|guidelines-for-developing|implement-two-tower|cross-silo|building-a-vision)", "P", "-", "gcp-agent-platform-ml（ML 運用・MLOps）"),
 (r"^architecture/(best-practices-for-running-cost-effective-kubernetes|exposing-service-mesh|build-apps-using-gateway|app-development-and-delivery|deploy-guacamole)", "P", "-", "gcp-gke / gcp-devops"),
 (r"^architecture/(chrome-desktop-remote|manage-and-scale-windows-networking|building-a-hybrid-render-farm|resource-management-with-servicenow)", "P", "-", "gcp-compute（個別ワークロードの構築手順）"),
 (r"^architecture/connected-devices", "C", "appdev-extra", "Connected devices（IoT Core 終了後の構成。Pub/Sub・MQTT）"),
 (r"^architecture/(select-managed-container-runtime|web-serving-overview|architecture-decision-records|devops|patterns-practices-identity-access-governance)", "C", "appdev-extra", "アプリ開発の製品横断ガイド"),
 (r"^architecture/blueprints/enterprise-application-blueprint", "C", "appdev-extra", "Enterprise application blueprint（GKE 開発基盤。Terraform 実装は gcp-iac の範囲）"),
]
rows = [l.rstrip("\n").split("\t") for l in open(T + "/cand-view.tsv")]
agg = {}; miss = []
for r in rows:
    if r[0] != "core" or r[5] in sel: continue
    for pat, rs, g, note in RULES:
        if re.search(pat, r[5]):
            if note == "security": note = "gcp-security / gcp-security-compliance / gcp-gke（製品別の手順・blueprint）"
            print(rs, g, r[2], r[5], note, sep="\t"); a = agg.setdefault((rs, g), [0, 0]); a[0] += 1; a[1] += int(r[2]); break
    else: miss.append(r[5])
for k, v in sorted(agg.items()): print("#", *k, *v, sep="\t")
print("#unmatched", len(miss), *miss, sep="\t")
